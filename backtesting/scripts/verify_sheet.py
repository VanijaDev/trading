"""Check the backtest sheet: labels, notes, formulas, number formats and every stat.

Usage: python3 -I verify_sheet.py GRID.json

GRID.json is a get_spreadsheet read of the tabs Template table and MA50 with grid data: the
file the Google Sheets connector saves ({"content": {"sheets": [...]}}) or a Sheets API
response ({"sheets": [...]}). Read both tabs in one call, with the ranges
'Template table'!A1:J75 and MA50!A1:J<last row>, and these fields:

    sheets.properties.title
    sheets.properties.gridProperties
    sheets.data.startRow
    sheets.data.startColumn
    sheets.data.rowData.values.userEnteredValue
    sheets.data.rowData.values.effectiveValue
    sheets.data.rowData.values.note
    sheets.data.rowData.values.userEnteredFormat.numberFormat
    sheets.data.rowData.values.userEnteredFormat.textFormat

The script finds each section by its labels in column D, such as "Total Trades" five
rows under the section's base row R. The section in Template table is the template, at
R = 2, and uses column E. Each section in MA50 is a table and uses columns E:H. For each
section and column the script checks:

1. The STF line in column D (R), and its number in the table's setup names (R+1).
2. The labels in column D, their notes against the template's notes, and the TP values
   2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5 and 6 in bold in each TP block.
3. Each formula from Total Trades (R+5) to Best Net Profit Annually (R+71) against its
   pattern.
4. The list: one record, // comment or "" per line, and a plain number in each record's
   maxTpR_Potential and beR.
5. Each number in those rows against a count the script makes from the list's text. A list
   with trades needs an SL and a Num of Months.
6. The number format and the black text of those rows.

It prints each problem it finds. Exit status: 0 with no problems, 1 with problems.
"""
import json
import re
import sys

COLS = "ABCDEFGHIJ"
TEMPLATE_TAB, TABLES_TAB = "Template table", "MA50"
TEMPLATE = 2  # base row of the template in its tab
TPS = [2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6]
# The layout: column D label per offset from a section's base row. The TP rows of a block
# follow its label. The offsets below come from this table.
LABELS = {1: "Metric", 2: "Num of Months", 3: "SL (in R)", 4: "BE (in R)", 5: "Total Trades", 6: "Losses",
          7: "Max number of consecutive losses", 8: "Avg Trades/Month",
          9: "Wins (maxTpR_Potential ≥ TP)", 19: "BE", 29: "Win Rate", 39: "Profit Factor",
          49: "Net Profit (R)", 59: "Expectancy (R per trade)", 69: "Best maxTpR_Potential",
          70: "Best Net Profit (R)", 71: "Best Net Profit Annually (R)", 72: "Misc details",
          73: "Indicator EP Array"}
ROW = {label: offset for offset, label in LABELS.items()}
MONTHS, SL = ROW["Num of Months"], ROW["SL (in R)"]
TOTAL, LOSSES = ROW["Total Trades"], ROW["Losses"]
LONGEST, AVG_TRADES = ROW["Max number of consecutive losses"], ROW["Avg Trades/Month"]
BEST_TP, BEST_NET = ROW["Best maxTpR_Potential"], ROW["Best Net Profit (R)"]
BEST_ANNUAL, LIST = ROW["Best Net Profit Annually (R)"], ROW["Indicator EP Array"]
# Offset of each TP block's first row, TP 2.
WINS, BE = ROW["Wins (maxTpR_Potential ≥ TP)"] + 1, ROW["BE"] + 1
WIN_RATE, PROFIT_FACTOR = ROW["Win Rate"] + 1, ROW["Profit Factor"] + 1
NET, EXPECTANCY = ROW["Net Profit (R)"] + 1, ROW["Expectancy (R per trade)"] + 1
BLOCKS = (WINS, BE, WIN_RATE, PROFIT_FACTOR, NET, EXPECTANCY)
# Number format pattern of each stat. A block's pattern covers its TP rows. None is the
# automatic format.
FORMATS = {TOTAL: "#,##0", LOSSES: "#,##0", LONGEST: "#,##0", AVG_TRADES: "#,##0.00", WINS: "#,##0",
           BE: "#,##0", WIN_RATE: "0.00%", PROFIT_FACTOR: "#,##0.00", NET: None, EXPECTANCY: "#,##0.00",
           BEST_TP: None, BEST_NET: None, BEST_ANNUAL: None}
# Parts of the formulas that read the list. {L} is the list cell, such as E75.
LET_HEAD = ('=LET(lines, TOCOL(SPLIT({L}, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", '
            '"^\\s*""ts:")), ')
POTENTIALS = 'potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\\s*([0-9.]+)"))), '
BREAK_EVENS = 'breakEvens, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, ";\\s*beR\\s*:\\s*([0-9.]+)"))), '
NO_TRADES = "IF(ISERROR(ROWS(records)), 0, "  # 0 for a list with no trades


def load(path):
    """Read a grid read file.

    @param path Path to the JSON file.
    @returns A dict that maps each tab's name to the tab's grid size and cells. The cells are
             a dict that maps (row, column index) to the cell; rows count from 1 and column A
             is 0.
    """
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    tabs = {}
    for sheet in data.get("content", data)["sheets"]:
        cells = {}
        for block in sheet.get("data", []):
            start, col0 = block.get("startRow", 0), block.get("startColumn", 0)
            for i, row in enumerate(block.get("rowData", [])):
                for c, cell in enumerate(row.get("values", [])):
                    cells[(start + i + 1, col0 + c)] = cell
        tabs[sheet["properties"]["title"]] = sheet["properties"].get("gridProperties"), cells
    return tabs


def entered(cell):
    """@returns The cell's formula, text or number as entered, or None."""
    value = (cell or {}).get("userEnteredValue") or {}
    return value.get("formulaValue", value.get("stringValue", value.get("numberValue")))


def formula(cell):
    """@returns The cell's formula, or None."""
    return ((cell or {}).get("userEnteredValue") or {}).get("formulaValue")


def result(cell):
    """@returns The unrounded number or the text the cell holds after its formula ran, an
             error as text, such as "#REF", or None for a blank cell."""
    value = (cell or {}).get("effectiveValue") or {}
    if "errorValue" in value:
        return "#" + value["errorValue"].get("type", "ERROR")
    return value.get("numberValue", value.get("stringValue"))


def number_format(cell):
    """@returns The cell's number format pattern, its type if it has no pattern, or None for the
             automatic format."""
    fmt = (cell or {}).get("userEnteredFormat", {}).get("numberFormat", {})
    return fmt.get("pattern", fmt.get("type"))


def text_format(cell):
    """@returns The cell's text format, such as {"bold": True}, or an empty dict."""
    return (cell or {}).get("userEnteredFormat", {}).get("textFormat", {})


def expected_formulas(R, X):
    """Build the formula each cell of one column should hold.

    @param R Base row of the section.
    @param X Column letter, such as E.
    @returns A dict that maps the offset of each row that holds a formula to that formula.
    """
    def at(offset):
        return f"{X}{R + offset}"

    last = len(TPS) - 1
    head = LET_HEAD.format(L=at(LIST))
    both = head + POTENTIALS + BREAK_EVENS
    net = f"{at(NET)}:{at(NET + last)}"
    f = {TOTAL: head + "IFERROR(ROWS(records), 0))",
         LOSSES: both + NO_TRADES + "SUMPRODUCT(--(potentials < breakEvens))))",
         LONGEST: both + "losses, ARRAYFORMULA(--(potentials < breakEvens)), " + NO_TRADES
         + "MAX(SCAN(0, losses, LAMBDA(lossRun, loss, IF(loss = 1, lossRun + 1, 0))))))",
         AVG_TRADES: f"=IFERROR({at(TOTAL)}/{at(MONTHS)}, 0)",
         WIN_RATE: f"=ARRAYFORMULA(IFERROR({at(WINS)}:{at(WINS + last)}/{at(TOTAL)}, 0))",
         BEST_TP: f'=IF({at(TOTAL)}=0,"",INDEX($D{R + NET}:$D{R + NET + last},MATCH(MAX({net}),{net},0)))',
         BEST_NET: f'=IF({at(TOTAL)}=0,"",MAX({net}))',
         BEST_ANNUAL: f'=IF(OR({at(TOTAL)}=0,{at(MONTHS)}=0),"",{at(BEST_NET)}/{at(MONTHS)}*12)'}
    for i in range(len(TPS)):
        wins, tp = at(WINS + i), f"$D{R + WINS + i}"
        risk = f"({at(TOTAL)}-{wins}-{at(BE + i)})*{at(SL)}"
        profit = f"$D{R + PROFIT_FACTOR + i}*{wins}"
        f[WINS + i] = head + POTENTIALS + NO_TRADES + f"SUMPRODUCT(--(potentials >= {tp}))))"
        f[BE + i] = both + NO_TRADES + f"SUMPRODUCT((potentials < {tp}) * (potentials >= breakEvens))))"
        f[PROFIT_FACTOR + i] = f'=IFERROR(({profit})/({risk}), "")'
        f[NET + i] = f"=$D{R + NET + i}*{wins}-{risk}"
        f[EXPECTANCY + i] = f"=IFERROR({at(NET + i)}/{at(TOTAL)}, 0)"
    return f


def parse_list(text):
    """Read the trades of a list cell.

    @param text The list cell's text.
    @returns The maxTpR_Potential and the beR of each line that starts with "ts:, in list
             order. A field that isn't a plain number, such as 3.72, gives None.
    """
    trades = []
    for line in str(text or "").split("\n"):
        if re.match(r'^\s*"ts:', line):
            fields = {}
            for part in line.split(";"):
                name, _, value = part.partition(":")
                fields.setdefault(name.strip(), value)
            numbers = [re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*"?,?\s*', fields.get(name, ""))
                       for name in ("maxTpR_Potential", "beR")]
            trades.append(tuple(float(m.group(1)) if m else None for m in numbers))
    return trades


def expected_values(trades, sl, months):
    """Count the stats of one list, the way the notes in the sheet define them. A trade wins at
    a TP it reached. If it reached its beR instead, it closes at entry. If not, it loses SL.

    @param trades maxTpR_Potential and beR of each trade, in list order.
    @param sl SL in R.
    @param months Num of Months.
    @returns A dict that maps the offset of each stat's row to its value. None is a blank cell.
    """
    n = len(trades)
    losses = [potential < be for potential, be in trades]
    run = longest = 0
    for is_loss in losses:
        run = run + 1 if is_loss else 0
        longest = max(longest, run)
    wins = [sum(potential >= tp for potential, _ in trades) for tp in TPS]
    closed_on_be = [sum(be <= potential < tp for potential, be in trades) for tp in TPS]
    lost = [(n - w - b) * sl for w, b in zip(wins, closed_on_be)]
    net = [tp * w - r for tp, w, r in zip(TPS, wins, lost)]
    best_net = max(net) if n else None
    values = {TOTAL: n, LOSSES: sum(losses), LONGEST: longest, AVG_TRADES: n / months if months else 0,
              BEST_TP: TPS[net.index(best_net)] if n else None, BEST_NET: best_net,
              BEST_ANNUAL: best_net / months * 12 if n and months else None}
    for i, (tp, w) in enumerate(zip(TPS, wins)):
        values[WINS + i] = w
        values[BE + i] = closed_on_be[i]
        values[WIN_RATE + i] = w / n if n else 0
        values[PROFIT_FACTOR + i] = tp * w / lost[i] if lost[i] else None
        values[NET + i] = net[i]
        values[EXPECTANCY + i] = net[i] / n if n else 0
    return values


def check_labels(cells, R, columns, template, bad):
    """Check column D and the setup names of one section.

    @param cells Cell map of the section's tab, from load().
    @param R Base row of the section.
    @param columns Column letters to check.
    @param template Cell map of the tab Template table.
    @param bad Function that records a problem message.
    """
    line = entered(cells.get((R, 3)))
    stf = re.match(r"STF: (\w+); BE: [\w.]+; min TP: [\w.]+$", str(line))
    if not stf:
        bad(f"D{R}: want 'STF: N; BE: NR; min TP: NR', got {line!r}")
    elif cells is not template:
        for X in columns:
            name = entered(cells.get((R + 1, COLS.index(X))))
            if name and f"STF ({stf.group(1)})" not in str(name):
                bad(f"{X}{R + 1}: {name!r} doesn't name STF ({stf.group(1)}), the number in D{R}")
    for off, label in LABELS.items():
        cell, model = cells.get((R + off, 3)) or {}, template.get((TEMPLATE + off, 3)) or {}
        if entered(cell) != label:
            bad(f"D{R + off}: want {label!r}, got {entered(cell)!r}")
        if cell.get("note") != model.get("note"):
            bad(f"D{R + off}: the note differs from the template's note, D{TEMPLATE + off} in {TEMPLATE_TAB}")
    for start in BLOCKS:
        for i, tp in enumerate(TPS):
            cell = cells.get((R + start + i, 3))
            if entered(cell) != tp:
                bad(f"D{R + start + i} ({LABELS[start - 1]}): want {tp}, got {entered(cell)!r}")
            if not text_format(cell).get("bold"):
                bad(f"D{R + start + i}: the TP value isn't bold")


def check_column(cells, R, X, bad):
    """Check the formulas, numbers and formats of one setup.

    @param cells Cell map of the section's tab, from load().
    @param R Base row of the section.
    @param X Column letter of the setup.
    @param bad Function that records a problem message.
    @returns The count of numbers checked.
    """
    def cell(offset):
        return cells.get((R + offset, COLS.index(X)))

    want_formulas = expected_formulas(R, X)
    for off in range(TOTAL, BEST_ANNUAL + 1):
        got, want = formula(cell(off)), want_formulas.get(off)
        if got != want:
            bad(f"{X}{R + off}: formula\n     want {want}\n     got  {got}")
    for start, pattern in FORMATS.items():
        for off in range(start, start + (len(TPS) if start in BLOCKS else 1)):
            if number_format(cell(off)) != pattern:
                bad(f"{X}{R + off}: format {number_format(cell(off))!r}, want {pattern or 'automatic'!r}")
            color = text_format(cell(off)).get("foregroundColorStyle")
            if color not in (None, {"rgbColor": {}}):
                bad(f"{X}{R + off}: text color {color}, want black")
    text = str(entered(cell(LIST)) or "")
    for line in text.split("\n"):
        if line.strip() and not re.match(r'\s*("ts:|//|"")', line) or line.count('"ts:') > 1:
            bad(f'{X}{R + LIST}: want one record, // comment or "" per line, got {line.strip()[:60]!r}')
    trades = parse_list(text)
    broken = [i for i, trade in enumerate(trades, 1) if None in trade]
    if broken:
        bad(f"{X}{R + LIST}: want '; beR: N;' and '; maxTpR_Potential: N;' with plain numbers in trades {broken}")
        return 0
    # A formula reads a blank input as 0.
    sl, months = result(cell(SL)) or 0, result(cell(MONTHS)) or 0
    for off, value in ((SL, sl), (MONTHS, months)):
        if not isinstance(value, (int, float)):
            bad(f"{X}{R + off}: want a number, got {value!r}")
            return 0
        if trades and not value:
            bad(f"{X}{R + off}: blank or 0, and the list holds trades")
    values = expected_values(trades, sl, months)
    for off, want in values.items():
        got = result(cell(off))
        if want is None:
            same = got in (None, "")
        else:
            same = isinstance(got, (int, float)) and abs(got - want) < 1e-9
        if not same:
            bad(f"{X}{R + off}: the sheet has {got!r}, want {'a blank cell' if want is None else want}")
    return len(values)


def main(path):
    """Run every check on one grid read file and print the result.

    @param path Path to the JSON file.
    @returns The exit status: 0 with no problems, 1 with problems.
    """
    tabs = load(path)
    problems = []
    checked = 0
    template = tabs.get(TEMPLATE_TAB, (None, {}))[1]
    for tab, columns in ((TEMPLATE_TAB, "E"), (TABLES_TAB, "EFGH")):
        grid, cells = tabs.get(tab, (None, {}))
        # Any label finds its section, so a section with a damaged label still gets its checks.
        bases = sorted({r - ROW[entered(cell)] for (r, c), cell in cells.items() if c == 3 and entered(cell) in ROW})
        print(f"{tab}: grid {grid}, sections (base rows) {bases}")
        found = []
        if not bases:
            found.append("no section in this file")
        elif tab == TEMPLATE_TAB and bases != [TEMPLATE]:
            found.append(f"D{TEMPLATE}: want the template at this base row and no other section, got {bases}")
        for R in bases:
            check_labels(cells, R, columns, template, found.append)
            checked += sum(check_column(cells, R, X, found.append) for X in columns)
        problems += [f"{tab}, {message}" for message in found]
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
