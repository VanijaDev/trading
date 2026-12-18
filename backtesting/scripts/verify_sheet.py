"""Check the backtest sheet: labels, formulas, number formats and every stat.

Usage: python3 -I verify_sheet.py GRID.json

GRID.json is a get_spreadsheet read of Sheet1 with grid data: the file the Google
Sheets connector saves ({"content": {"sheets": [...]}}) or a Sheets API response
({"sheets": [...]}). Read the range Sheet1!A1:J<last row> with these fields:

    sheets.properties.gridProperties
    sheets.bandedRanges.range
    sheets.data.startRow
    sheets.data.startColumn
    sheets.data.rowData.values.userEnteredValue
    sheets.data.rowData.values.formattedValue
    sheets.data.rowData.values.note
    sheets.data.rowData.values.userEnteredFormat.numberFormat
    sheets.data.rowData.values.userEnteredFormat.textFormat

The script finds each section by the "Indicator EP Array" label in column D: the
section's base row R is that row minus 60. The section at R = 2 is the template and
uses column E. Each other section is a table and uses columns E:H. For each section
and column the script checks:

1. The labels in column D, and the TP values 3, 3.5, 4, 4.5, 5, 5.5 and 6 in bold in
   each TP block.
2. Each formula from Total Trades (R+5) to Best Net Profit (R+58) against its pattern.
3. Each shown number against a count the script makes from the list's text.
4. Number formats, and black text in the Wins rows.

It prints the banded ranges, the offsets of the column D labels that carry a note,
and each problem it finds. Exit status: 0 with no problems, 1 with problems.
"""
import json
import re
import sys

COLS = "ABCDEFGHIJ"
TPS = [3, 3.5, 4, 4.5, 5, 5.5, 6]
# Offset of each TP block's first row (TP 3) from the section's base row.
BLOCKS = {"Wins": 10, "BE": 18, "Win Rate": 26, "Profit Factor": 34, "Net Profit": 42, "Expectancy": 50}
# Column D label per offset from the base row.
LABELS = {1: "Metric", 2: "Num of Months", 3: "SL (in R)", 4: "BE (in R)", 5: "Total Trades", 6: "Losses",
          7: "Max number of consecutive losses", 8: "Avg Trades/Month",
          9: "Wins (maxTpR_Potential ≥ TP)", 17: "BE", 25: "Win Rate", 33: "Profit Factor",
          41: "Net Profit (R)", 49: "Expectancy (R per trade)", 57: "Best maxTpR_Potential",
          58: "Best Net Profit (R)", 59: "Misc details", 60: "Indicator EP Array"}
# Number format pattern per TP block. None is the automatic format.
FORMATS = {"Wins": "#,##0", "BE": "#,##0", "Win Rate": "0.00%", "Profit Factor": "#,##0.00",
           "Net Profit": None, "Expectancy": "#,##0.00"}
# Start of the formulas that read the list. {L} is the list cell, such as E62.
LET_HEAD = ('=LET(lines, TOCOL(SPLIT({L}, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", '
            '"^\\s*""ts:")), ')
POTENTIALS = ('potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\\s*([0-9.]+)"))), '
              'IF(ISERROR(ROWS(records)), 0, ')


def load(path):
    """Read a grid read file.

    @param path Path to the JSON file.
    @returns The sheet object, and a dict that maps (row, column index) to the cell; rows
             count from 1 and column A is 0.
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    sheet = data.get("content", data)["sheets"][0]
    cells = {}
    for block in sheet.get("data", []):
        start, col0 = block.get("startRow", 0), block.get("startColumn", 0)
        for i, row in enumerate(block.get("rowData", [])):
            for c, cell in enumerate(row.get("values", [])):
                cells[(start + i + 1, col0 + c)] = cell
    return sheet, cells


def entered(cell):
    """@returns The cell's formula, text or number as entered, or None."""
    value = (cell or {}).get("userEnteredValue") or {}
    return value.get("formulaValue", value.get("stringValue", value.get("numberValue")))


def formula(cell):
    """@returns The cell's formula, or None."""
    return ((cell or {}).get("userEnteredValue") or {}).get("formulaValue")


def number_format(cell):
    """@returns The cell's number format pattern, or None for the automatic format."""
    return (cell or {}).get("userEnteredFormat", {}).get("numberFormat", {}).get("pattern")


def shown(cell):
    """@returns The text the cell shows, or an empty string."""
    return (cell or {}).get("formattedValue", "")


def to_number(text):
    """Read a shown number such as 1,234, 2.5 or 33.33%.

    @param text Shown text.
    @returns The number. Raises ValueError for text that isn't a number.
    """
    text = text.replace(",", "")
    if text.endswith("%"):
        return float(text[:-1]) / 100
    return float(text)


def expected_formulas(R, X):
    """Build the formula each cell of one column should hold.

    @param R Base row of the section.
    @param X Column letter, such as E.
    @returns A dict that maps each row from R+5 to R+58 that holds a formula to that formula.
    """
    head = LET_HEAD.format(L=f"{X}{R + 60}")
    f = {R + 5: head + "IFERROR(ROWS(records), 0))",
         R + 6: head + POTENTIALS + "SUMPRODUCT(--(potentials = 0))))",
         R + 7: head + POTENTIALS
         + "MAX(SCAN(0, potentials, LAMBDA(lossRun, potential, IF(potential = 0, lossRun + 1, 0))))))",
         R + 8: f"=IFERROR({X}{R + 5}/{X}{R + 2}, 0)",
         R + 26: f"=ARRAYFORMULA(IFERROR({X}{R + 10}:{X}{R + 16}/{X}{R + 5}, 0))",
         R + 57: f'=IF({X}{R + 5}=0,"",INDEX($D{R + 42}:$D{R + 48},'
                 f'MATCH(MAX({X}{R + 42}:{X}{R + 48}),{X}{R + 42}:{X}{R + 48},0)))',
         R + 58: f'=IF({X}{R + 5}=0,"",MAX({X}{R + 42}:{X}{R + 48}))'}
    for i in range(len(TPS)):
        w, b, p, n, e = (R + 10 + i, R + 18 + i, R + 34 + i, R + 42 + i, R + 50 + i)
        f[w] = head + POTENTIALS + f"SUMPRODUCT(--(potentials >= $D{w}))))"
        f[b] = f"={X}{R + 5}-{X}{w}-{X}{R + 6}"
        f[p] = f"=IFERROR(($D{p}*{X}{w})/({X}{R + 6}*{X}{R + 3}), ($D{p}*{X}{w}))"
        f[n] = f"=$D{n}*{X}{w}-{X}{R + 6}*{X}{R + 3}"
        f[e] = f"=IFERROR({X}{n}/{X}{R + 5}, 0)"
    return f


def parse_list(text):
    """Read the trades of a list cell.

    @param text The list cell's text.
    @returns The maxTpR_Potential of each line that starts with "ts:, in list order. A trade
             line with no number after maxTpR_Potential: gives None.
    """
    out = []
    for line in (text or "").split("\n"):
        if re.match(r'^\s*"ts:', line):
            m = re.search(r"maxTpR_Potential:\s*([0-9.]+)", line)
            out.append(float(m.group(1)) if m else None)
    return out


def expected_values(potentials, sl):
    """Count the stats of one list, the way the sheet's formulas define them.

    @param potentials maxTpR_Potential of each trade, in list order.
    @param sl SL in R.
    @returns A dict of the stats. The TP stats hold one value per TP in TPS.
    """
    n = len(potentials)
    losses = sum(v == 0 for v in potentials)
    run = longest = 0
    for v in potentials:
        run = run + 1 if v == 0 else 0
        longest = max(longest, run)
    wins = [sum(v >= tp for v in potentials) for tp in TPS]
    net = [tp * w - losses * sl for tp, w in zip(TPS, wins)]
    best_net = max(net) if n else None
    return {"total": n, "losses": losses, "longest": longest, "wins": wins,
            "be": [n - w - losses for w in wins],
            "win_rate": [w / n if n else 0 for w in wins],
            "profit_factor": [(tp * w) / (losses * sl) if losses * sl else tp * w for tp, w in zip(TPS, wins)],
            "net": net,
            "expectancy": [x / n if n else 0 for x in net],
            "best_tp": TPS[net.index(best_net)] if n else None,
            "best_net": best_net}


def check_section(cells, R, columns, bad):
    """Check one section.

    @param cells Cell map from load().
    @param R Base row of the section.
    @param columns Column letters to check.
    @param bad Function that records a problem message.
    @returns The count of shown numbers checked.
    """
    for off, label in LABELS.items():
        got = entered(cells.get((R + off, 3)))
        if got != label:
            bad(f"D{R + off}: want {label!r}, got {got!r}")
    for name, start in BLOCKS.items():
        for i, tp in enumerate(TPS):
            cell = cells.get((R + start + i, 3))
            if entered(cell) != tp:
                bad(f"D{R + start + i} ({name}): want {tp}, got {entered(cell)!r}")
            if not (cell or {}).get("userEnteredFormat", {}).get("textFormat", {}).get("bold"):
                bad(f"D{R + start + i}: the TP value isn't bold")
    checked = 0
    for X in columns:
        ci = COLS.index(X)
        # 2. Formulas.
        want_formulas = expected_formulas(R, X)
        for row in range(R + 5, R + 59):
            got, want = formula(cells.get((row, ci))), want_formulas.get(row)
            if got != want:
                bad(f"{X}{row}: formula\n     want {want}\n     got  {got}")
        # 3. Shown numbers.
        potentials = parse_list(entered(cells.get((R + 60, ci))))
        if None in potentials:
            bad(f"{X}{R + 60}: a trade line has no number after maxTpR_Potential:")
            continue
        try:
            sl = to_number(shown(cells.get((R + 3, ci))))
        except ValueError:
            bad(f"{X}{R + 3}: SL shows {shown(cells.get((R + 3, ci)))!r}, not a number")
            continue
        s = expected_values(potentials, sl)
        pairs = [(R + 5, s["total"], 0), (R + 6, s["losses"], 0), (R + 7, s["longest"], 0)]
        for i in range(len(TPS)):
            pairs += [(R + 10 + i, s["wins"][i], 0), (R + 18 + i, s["be"][i], 0),
                      (R + 26 + i, s["win_rate"][i], 0.00005), (R + 34 + i, s["profit_factor"][i], 0.005),
                      (R + 42 + i, s["net"][i], 0), (R + 50 + i, s["expectancy"][i], 0.005)]
        for row, want, tolerance in pairs:
            text = shown(cells.get((row, ci)))
            try:
                got = to_number(text)
            except ValueError:
                bad(f"{X}{row}: shows {text!r}, want {want}")
                continue
            if abs(got - want) > tolerance + 1e-9:
                bad(f"{X}{row}: shows {text!r}, want {want}")
            checked += 1
        for row, want in ((R + 57, s["best_tp"]), (R + 58, s["best_net"])):
            text = shown(cells.get((row, ci)))
            want_text = "" if want is None else f"{want:g}"
            if text != want_text:
                bad(f"{X}{row}: shows {text!r}, want {want_text!r}")
            checked += 1
        # Net Profit shows halves, such as 22.5, without rounding.
        for i in range(len(TPS)):
            text = shown(cells.get((R + 42 + i, ci)))
            if text != f"{s['net'][i]:g}":
                bad(f"{X}{R + 42 + i}: Net Profit shows {text!r}, want {s['net'][i]:g}")
        # 4. Number formats, and black text in the Wins rows.
        for name, start in BLOCKS.items():
            for i in range(len(TPS)):
                cell = cells.get((R + start + i, ci))
                if number_format(cell) != FORMATS[name]:
                    bad(f"{X}{R + start + i}: format {number_format(cell)!r}, want {FORMATS[name]!r}")
                if name == "Wins":
                    color = (cell or {}).get("userEnteredFormat", {}).get("textFormat", {}).get("foregroundColorStyle")
                    if color != {"rgbColor": {}}:
                        bad(f"{X}{R + start + i}: text color {color}, want black")
        for row in (R + 57, R + 58):
            if number_format(cells.get((row, ci))) is not None:
                bad(f"{X}{row}: format {number_format(cells.get((row, ci)))!r}, want automatic")
    return checked


def main(path):
    """Run every check on one grid read file and print the result.

    @param path Path to the JSON file.
    @returns The exit status: 0 with no problems, 1 with problems.
    """
    sheet, cells = load(path)
    problems = []
    print("grid:", sheet.get("properties", {}).get("gridProperties"))
    bands = sorted((b["range"]["startRowIndex"] + 1, b["range"]["endRowIndex"],
                    COLS[b["range"]["startColumnIndex"]], COLS[b["range"]["endColumnIndex"] - 1])
                   for b in sheet.get("bandedRanges", []))
    print("banded ranges:", ", ".join(f"{c1}{r1}:{c2}{r2}" for r1, r2, c1, c2 in bands))
    bases = sorted(r - 60 for (r, c), cell in cells.items() if c == 3 and entered(cell) == "Indicator EP Array")
    print("sections (base rows):", bases)
    if not bases:
        problems.append("no 'Indicator EP Array' label in column D")
    checked = 0
    for R in bases:
        columns = ["E"] if R == 2 else ["E", "F", "G", "H"]
        checked += check_section(cells, R, columns, problems.append)
        noted = [off for off in range(61) if (cells.get((R + off, 3)) or {}).get("note")]
        print(f"R={R}: notes on column D labels at offsets {noted}")
    print("numbers checked:", checked)
    print("problems:", len(problems))
    for p in problems[:100]:
        print(" -", p)
    return 1 if problems else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
