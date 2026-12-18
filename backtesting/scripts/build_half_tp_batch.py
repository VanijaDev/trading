"""Build the batchUpdate requests that added TP 3.5, 4.5 and 5.5 to Sheet1 on 2026-12-18.

Usage: python3 -I build_half_tp_batch.py SHEET_ID OUT.json [--dry-run]

Don't send this batch to the current sheet. It targets the layout before
2026-12-18, and a second send would insert 126 more rows in the wrong places.
Keep it as the record of that change, and as a starting point for the next one.

Layout before the change, per section with base row R (the "Conf candles" row):
TP rows (3, 4, 5, 6) start at R+10 (Wins), R+15 (BE), R+20 (Win Rate),
R+25 (Profit Factor), R+30 (Net Profit) and R+35 (Expectancy). The template
started at R = 2, the tables at R = 53, 97, 144, 188, 236 and 282.

After the change each block holds 3, 3.5, 4, 4.5, 5, 5.5 and 6, and each section
is 18 rows longer: Wins R+10..R+16, BE R+18..R+24, Win Rate R+26..R+32,
Profit Factor R+34..R+40, Net Profit R+42..R+48, Expectancy R+50..R+56,
Best maxTpR_Potential R+57, Best Net Profit R+58, Indicator EP Array R+60.

The batch runs in four steps:
1. Insert one row under the TP 3, 4 and 5 rows of each block, bottom first, so each
   row index points at the old layout when its insert runs. A row inserted
   inside a range widens the formulas, ARRAYFORMULA inputs and banded ranges that
   span it.
2. Write the TP values and formulas of the template's new rows.
3. Copy the template's TP values into each table, and the template's formulas
   E12:E58 into each table's E:H. The copy moves relative references, so each
   table reads its own list.
4. Reset the number format of the Net Profit and Best rows to automatic, so
   22.5 shows as 22.5. The pattern #,##0.## shows 20 as "20.".

SHEET_ID is the numeric ID of the tab to change: 0 for Sheet1.
--dry-run adds a request that copies Sheet1 to a new tab with ID SHEET_ID and the
title "TP rows test", and writes format tests into J1:J6 of that copy.
"""
import json
import sys

OLD_BASES = [2, 53, 97, 144, 188, 236, 282]  # the template and the six tables
BLOCK_STARTS_OLD = [10, 15, 20, 25, 30, 35]  # offset of each block's TP 3 row
NEW_BLOCK_STARTS = [10, 18, 26, 34, 42, 50]  # offset of each block's TP 3 row after the change
TEMPLATE_LIST = "E62"  # the template's list cell after the change

LET_HEAD = ('=LET(lines, TOCOL(SPLIT({L}, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", '
            '"^\\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, '
            '"maxTpR_Potential:\\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, ')
WINS = LET_HEAD + "SUMPRODUCT(--(potentials >= $D{W}))))"


def new_bases():
    """@returns The base row of each section after the change."""
    return [r + 18 * k for k, r in enumerate(OLD_BASES)]


def template_new_cells():
    """Build the template's new cells.

    @returns A dict that maps (row, column index) to a value or formula; column 3 is D and
             column 4 is E.
    """
    cells = {}
    R = 2
    for half, tp in enumerate([3.5, 4.5, 5.5]):
        i = 2 * half + 1  # position inside the block: 1, 3, 5
        w, b, wr, p, n, e = (R + 10 + i, R + 18 + i, R + 26 + i, R + 34 + i, R + 42 + i, R + 50 + i)
        for row in (w, b, wr, p, n, e):
            cells[(row, 3)] = tp
        cells[(w, 4)] = WINS.format(L=TEMPLATE_LIST, W=w)
        cells[(b, 4)] = f"=E{R + 5}-E{w}-E{R + 6}"
        cells[(p, 4)] = f"=IFERROR(($D{p}*E{w})/(E{R + 6}*E{R + 3}), ($D{p}*E{w}))"
        cells[(n, 4)] = f"=$D{n}*E{w}-E{R + 6}*E{R + 3}"
        cells[(e, 4)] = f"=IFERROR(E{n}/E{R + 5}, 0)"
        # The Win Rate row gets no formula: the ARRAYFORMULA in R+26 fills it.
    return cells


def grid(sheet_id, r1, r2, c1, c2):
    """Build a GridRange.

    @param sheet_id Numeric tab ID.
    @param r1 First row, counted from 1.
    @param r2 Last row, counted from 1, included.
    @param c1 First column index, A = 0.
    @param c2 Column index after the last column.
    @returns The GridRange dict.
    """
    return {"sheetId": sheet_id, "startRowIndex": r1 - 1, "endRowIndex": r2,
            "startColumnIndex": c1, "endColumnIndex": c2}


def build(sheet_id, dry_run):
    """Build the requests.

    @param sheet_id Numeric ID of the tab to change.
    @param dry_run True to copy Sheet1 to that tab first and add format tests in J1:J6.
    @returns The list of batchUpdate requests, in the order they must run.
    """
    reqs = []
    if dry_run:
        reqs.append({"duplicateSheet": {"sourceSheetId": 0, "newSheetId": sheet_id,
                                        "newSheetName": "TP rows test", "insertSheetIndex": 1}})
    # 1. Insert one row under the TP 3, 4 and 5 rows of each block, bottom first.
    starts = []
    for R in OLD_BASES:
        for s in BLOCK_STARTS_OLD:
            for j in range(3):
                starts.append(R + s + j)  # TP row counted from 1 = index of the row under it
    for idx in sorted(starts, reverse=True):
        reqs.append({"insertDimension": {"range": {"sheetId": sheet_id, "dimension": "ROWS",
                                                   "startIndex": idx, "endIndex": idx + 1},
                                         "inheritFromBefore": True}})
    # 2. Template: TP values in D and formulas in E of the new rows.
    cells = template_new_cells()
    for r in sorted({r for r, _ in cells}):
        values = [{"userEnteredValue": {"numberValue": cells[(r, 3)]}}]
        if (r, 4) in cells:
            values.append({"userEnteredValue": {"formulaValue": cells[(r, 4)]}})
        reqs.append({"updateCells": {"start": {"sheetId": sheet_id, "rowIndex": r - 1, "columnIndex": 3},
                                     "rows": [{"values": values}], "fields": "userEnteredValue"}})
    # 3. Tables: copy the template's TP values block by block, and its formulas E12:E58.
    for R in new_bases()[1:]:
        for s in NEW_BLOCK_STARTS:
            reqs.append({"copyPaste": {"source": grid(sheet_id, 2 + s, 2 + s + 6, 3, 4),
                                       "destination": grid(sheet_id, R + s, R + s + 6, 3, 4),
                                       "pasteType": "PASTE_VALUES"}})
        reqs.append({"copyPaste": {"source": grid(sheet_id, 12, 58, 4, 5),
                                   "destination": grid(sheet_id, R + 10, R + 56, 4, 8),
                                   "pasteType": "PASTE_FORMULA"}})
    # 4. Automatic number format for the Net Profit rows and the two Best rows.
    for k, R in enumerate(new_bases()):
        c2 = 5 if k == 0 else 8
        for r1, r2 in ((R + 42, R + 48), (R + 57, R + 58)):
            reqs.append({"repeatCell": {"range": grid(sheet_id, r1, r2, 4, c2),
                                        "cell": {"userEnteredFormat": {}},
                                        "fields": "userEnteredFormat.numberFormat"}})
    if dry_run:
        tests = [(22.5, "#,##0.##"), (20, "#,##0.##"), (-1, "#,##0.##"),
                 (22.5, "#,##0.#"), (20, "#,##0.#"), (20, "0.##")]
        for i, (v, pat) in enumerate(tests):
            reqs.append({"updateCells": {"start": {"sheetId": sheet_id, "rowIndex": i, "columnIndex": 9},
                                         "rows": [{"values": [{"userEnteredValue": {"numberValue": v},
                                                               "userEnteredFormat": {"numberFormat": {"type": "NUMBER", "pattern": pat}}}]}],
                                         "fields": "userEnteredValue,userEnteredFormat.numberFormat"}})
    return reqs


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or (len(sys.argv) == 4 and sys.argv[3] != "--dry-run"):
        print(__doc__)
        sys.exit(2)
    requests = build(int(sys.argv[1]), "--dry-run" in sys.argv)
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        json.dump(requests, f, separators=(",", ":"), ensure_ascii=False)
    kinds = {}
    for r in requests:
        kind = next(iter(r))
        kinds[kind] = kinds.get(kind, 0) + 1
    print(sys.argv[2], kinds, "requests:", len(requests))
