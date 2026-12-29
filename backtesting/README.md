# Backtesting

Version 6, 2026-12-28. Each update raises the version: see "Versions of this guide" at the end.

You keep the EP Position backtest stats in the Google Sheet "Backtesting with AI", tab Sheet1. This folder explains the whole sheet and holds the scripts that changed and checked it.

| File | Contents |
|---|---|
| `README.md` | The sheet explained: structure, inputs, cell colors, trade list format, metrics, formulas, and how to change and check it |
| `scripts/verify_sheet.py` | Recounts each stat from the lists, and checks the labels, notes, formulas and number formats |
| `scripts/build_half_tp_batch.py` | Builds the batch that added TP 3.5, 4.5 and 5.5 on 2026-12-18 |
| `snapshots/sheet1_2026-12-18.csv` | The values Sheet1 showed on 2026-12-18 at 12:10 (UTC−6): every list, input and stat of the template and the six tables it held then, in the old row layout |

## How you use the sheet

1. Open the chart of Coinbase BTCUSD, the spot pair, in TradingView. The prices in your lists come from it, and you decided on 2026-12-24 to use it for new trades too.
2. Log each trade with the EP Position indicator (`indicators/entry_points/ep_position/ep_position.pine`). Its header explains how to make a record.
3. Paste a setup's records into that setup's Indicator EP Array cell, one trade per line.
4. Fill in the inputs: the STF line in column D, Num of Months, SL (in R) and BE (in R). The inputs and the list have a blue fill.
5. Read the stats. Formulas count them for each TP from 3R to 6R, in half steps.
6. Compare setups tested over the same months by their Best Net Profit (R), and setups tested over a different number of months by their Best Net Profit Annually (R).

Column H of the sheet, "How to use", holds your own instructions:

```text
1. Read notes with descriptions & examples
2. input values in cells with blue background (data format example in note)
The most important statistics params, IMO
The best setup for the pair + TF, SL buffer (not overall)
```

H3, H4 and H5 form the color key: the text in each of them explains the fill it has. "Cell colors" lists the cells with each fill.

## Sheet structure

### Header row and side columns

Row 1 holds the headers Pair (A1), Timeframe (B1), Buffer, $ (C1), Details (G1), How to use (H1) and Questions (I1).

- A:C: the titles above the tables. "Title rows and row groups" explains them.
- G2:G3, Details: "BE: 2R" and "min TP: 3R".
- H2:H5, How to use: your instructions and the color key, quoted in "How you use the sheet".
- I, Questions: your open questions.

### Tables

Sheet1 holds a template and 12 tables. The template uses column E. Each table has room for four setups, one per column in E:H.

Each section starts at a base row R, the row with "STF: N; BE: 2R; min TP: 3R" in column D. The template's base row reads "STF: _; BE: _R; min TP: _R".

| Base row R | Pair | Timeframe | SL buffer | STF | List cells |
|---|---|---|---|---|---|
| 2 | Template | | | | E63 |
| 72 | BTC / USD | 1D | $1,000 | 2 | E133:H133 |
| 137 | BTC / USD | 1D | $1,000 | 1 | E198:H198 |
| 202 | BTC / USD | 1D | $500 | 2 | E263:H263 |
| 267 | BTC / USD | 1D | $500 | 1 | E328:H328 |
| 334 | BTC / USD | 4h | $500 | 2 | E395:H395 |
| 399 | BTC / USD | 4h | $500 | 1 | E460:H460 |
| 464 | BTC / USD | 4h | $300 | 2 | E525:H525 |
| 529 | BTC / USD | 4h | $300 | 1 | E590:H590 |
| 596 | BTC / USD | 1h | $300 | 2 | E657:H657 |
| 661 | BTC / USD | 1h | $300 | 1 | E722:H722 |
| 726 | BTC / USD | 1h | $200 | 2 | E787:H787 |
| 791 | BTC / USD | 1h | $200 | 1 | E852:H852 |

Row R+1 (Metric) names the setups. N is the STF number in the table's base row:

| Column | Setup name |
|---|---|
| E | STF (N) + TTF pattern |
| F | STF (N) + TTF pattern, RSI |
| G | STF (N) + TTF pattern, RSI, divergence |
| H | STF (N), RSI + TTF pattern |

The 1h tables name only the setups in E and F. Their columns G and H hold formulas, but no setup name and no list. The template names its setup "STF (conf_bars_count) + TTF".

On 2026-12-24 the 1D and 4h tables used Num of Months 24, and the 1h tables used 4. All 12 tables used SL (in R) 1 and BE (in R) 2.

### Title rows and row groups

The titles name the pair in column A, the timeframe in column B and the SL buffer in column C. Each table has its own SL buffer title, two rows above its base row. A pair or timeframe title covers the tables under it, down to the next title in its column. One blank row separates each title row or table from the next.

You grouped the rows under the titles on three levels:

| Level | Title row | Rows in the group |
|---|---|---|
| Pair | 66: BTC / USD | 67 to 852 |
| Timeframe | 68: 1D | 69 to 328 |
| Timeframe | 330: 4h | 331 to 590 |
| Timeframe | 592: 1h | 593 to 852 |
| SL buffer | 70: 1D, $1,000 | 71 to 198 |
| SL buffer | 200: 1D, $500 | 201 to 328 |
| SL buffer | 332: 4h, $500 | 333 to 460 |
| SL buffer | 462: 4h, $300 | 463 to 590 |
| SL buffer | 594: 1h, $300 | 595 to 722 |
| SL buffer | 724: 1h, $200 | 725 to 852 |

Each SL buffer group holds two tables: STF 2, then STF 1 with its own title row. A group's title row stands above the group, so you still see that title after you collapse the group.

### Rows in each section

| Rows | Template rows | Column D label | Cells in E:H |
|---|---|---|---|
| R+1 | 3 | Metric | Setup names |
| R+2 | 4 | Num of Months | Input |
| R+3 | 5 | SL (in R) | Input |
| R+4 | 6 | BE (in R) | Input |
| R+5 | 7 | Total Trades | Formula |
| R+6 | 8 | Losses | Formula |
| R+7 | 9 | Max number of consecutive losses | Formula |
| R+8 | 10 | Avg Trades/Month | Formula |
| R+9 to R+16 | 11 to 18 | Wins (maxTpR_Potential ≥ TP) | Header and one formula row per TP |
| R+17 to R+24 | 19 to 26 | BE | Header and one formula row per TP |
| R+25 to R+32 | 27 to 34 | Win Rate | Header and one ARRAYFORMULA that fills the TP rows |
| R+33 to R+40 | 35 to 42 | Profit Factor | Header and one formula row per TP |
| R+41 to R+48 | 43 to 50 | Net Profit (R) | Header and one formula row per TP |
| R+49 to R+56 | 51 to 58 | Expectancy (R per trade) | Header and one formula row per TP |
| R+57 | 59 | Best maxTpR_Potential | Formula |
| R+58 | 60 | Best Net Profit (R) | Formula |
| R+59 | 61 | Best Net Profit Annually (R) | Formula |
| R+60 | 62 | Misc details | Input |
| R+61 | 63 | Indicator EP Array | The trade list |

Each TP block lists the TP values 3, 3.5, 4, 4.5, 5, 5.5 and 6 in column D.

### Inputs

| Row | Input | Formulas that read it |
|---|---|---|
| R | The STF line in column D | None |
| R+1 | Setup names | None |
| R+2 | Num of Months | Avg Trades/Month and Best Net Profit Annually (R) |
| R+3 | SL (in R) | Profit Factor and Net Profit, and through Net Profit, Expectancy and the three Best rows |
| R+4 | BE (in R) | None |
| R+60 | Misc details | None |
| R+61 | Indicator EP Array | Each stat |

### Cell colors

The color key in H3:H5 gives three fills a meaning:

| Fill | Key | Cells |
|---|---|---|
| Blue, #c9daf8 | H3: input values | In each section: the STF line (D, row R), and each setup's Num of Months, SL (in R) and BE (in R) (R+2 to R+4) and Indicator EP Array (R+61) |
| Yellow, #fff2cc | H4: the most important stats | In each section: Max number of consecutive losses (R+7), Avg Trades/Month (R+8), Best maxTpR_Potential (R+57), Best Net Profit (R) (R+58) and Best Net Profit Annually (R) (R+59), the label and each setup's value |
| Green, #00ff00 | H5: the best setup for the pair, timeframe and SL buffer | A setup name in row R+1. On 2026-12-24 no setup name has it |

The Metric row (R+1) has a dark green fill, #38761d, with bold white text. In the rows under it, the cells without a blue or yellow fill alternate: white at even offsets from R (R+2, R+4 and so on), and light grey, #f3f3f3, at odd offsets (R+3, R+5 and so on).

F3:F63, next to the template, has a pink fill, #f4cccc, and no text.

Each color is the cell's own fill, so a copy of the rows inside this spreadsheet carries it. After you insert a row, set the fills by hand where the white and grey rows no longer alternate.

## The trade list

The Indicator EP Array cell (row R+61) of each table column holds one setup's trades, one line per trade, as the note on that label says. Each trade line is a record in the EP Position format. This record comes from the example in the header of `ep_position.pine`:

```text
"ts: 1795964400000; o: 56,399; slBuffer: 300; sl: 55,699; slBufferUsed: 120; beR: 2; minTpR_Expected: 3; maxTpReached: 59,899; maxTpR_Potential: 5; reason: Bounce from MA50",
```

The note on H3 in the sheet holds your required format example: three comment lines that start with `//` (Strategy, SL buffer and BE), followed by the records.

| Field | Meaning, from the header of `ep_position.pine` |
|---|---|
| ts | Entry time, a UNIX timestamp in milliseconds |
| o | Entry price |
| slBuffer | SL buffer in dollars |
| sl | SL price. 1R is the distance from o to sl |
| slBufferUsed | How much of the SL buffer the price used, 0 if none |
| beR | BE in R |
| minTpR_Expected | The least profit you expect to close at, in R |
| maxTpReached | The furthest price the trade reached before it hit BE, or 0 for a losing trade |
| maxTpR_Potential | Max TP in R that the trade would reach before it hit BE, or 0 for a losing trade |
| reason | Why you entered |

You take maxTpReached as the furthest price before the trade came back to BE. For an extremely big move, you may take the price where the move paused, so a maxTpReached short of the furthest price isn't a mistake.

The formulas read two of these fields:

- A line counts as a trade when it starts with `"ts:`, after any spaces. Lines that start with `//` and lines that hold `""` don't count, and an empty list gives 0 in each count.
- A trade's result is the number after `maxTpR_Potential:`. The indicator's table shows the number with up to two decimals (`formatMaxTpRPotential` in `ep_position.pine`), and you type it into the record.

A trade line with no number after `maxTpR_Potential:`, such as `maxTpR_Potential: __`, makes Losses, Max number of consecutive losses and Wins show `#N/A`. A broken line can't skew the counts that way.

## Metrics

The notes on the column D labels define the stats, and each table's notes match the template's. Each entry quotes the note and adds what the formula does where the note leaves it out.

### Total Trades (R+5)

No note. The count of trade lines in the list.

### Losses (R+6)

No note. The count of trades with maxTpR_Potential 0.

### Max number of consecutive losses (R+7)

```text
Longest run of losses in a row. A BE trade breaks the run. Same for every TP.

Example: L, L, BE, L = 2
```

The formula counts runs in list order. Any trade with maxTpR_Potential over 0 ends a run.

### Avg Trades/Month (R+8)

```text
Total Trades ÷ Num of Months.

Example: 6 ÷ 24 = 0.25
```

### Wins (maxTpR_Potential ≥ TP), R+10 to R+16

```text
Trades whose maxTpR_Potential reached the TP. Count per TP.

Example:
maxTpR_Potential 2.9, 0, 2.2, 3.7, 45, 0

→ 3R: 2 · 4R: 1
```

### BE, R+18 to R+24

```text
Trades that reached BE but not the TP, closed at entry (0R). Total − Wins − Losses.

Example: 3R: 6 − 2 − 2 = 2 · 4R: 6 − 1 − 2 = 3
```

### Win Rate, R+26 to R+32

```text
Wins ÷ Total Trades, per TP.

Example: 3R: 2 ÷ 6 = 33.33%
```

### Profit Factor, R+34 to R+40

```text
(Wins × TP) ÷ (Losses × SL), per TP. Above 1 = profitable.
Blank when there are no losses.

Example: 3R: (2 × 3) ÷ (2 × 1) = 3.00
```

A list with no trades has no losses, so its cells stay blank too.

### Net Profit (R), R+42 to R+48

```text
Total R the trade list earned: Wins × TP − Losses × SL, per TP.

Example: 3R: 2 × 3 − 2 × 1 = +4R
```

### Expectancy (R per trade), R+50 to R+56

```text
Average R per trade: Net Profit ÷ Total Trades. > 0 = edge.

Example: 3R: 4 ÷ 6 = +0.67R

Reference:
· < 0R losing
· 0–0.6R trend funds
· 0.6–0.9R top funded traders
· ~1.5R Tharp "good system"

Valid only after 30–100 trades
```

### Best maxTpR_Potential (R+57)

```text
TP with the highest Net Profit. On a tie, the smaller TP.

Example:
· 3R +4
· 4R +2
· 5R +3
· 6R +4 → 3
```

MATCH returns the first maximum, and the TPs run in ascending order, so a tie goes to the smaller TP. The cell stays blank for a list with no trades.

### Best Net Profit (R), R+58

```text
Highest Net Profit across the TPs. Compare setups tested over the same months with it.

Example: lowerTF Pattern +4R vs + RSI +7R → + RSI earns more
```

The cell stays blank for a list with no trades.

### Best Net Profit Annually (R), R+59

```text
Best Net Profit (R) for 12 months: Best Net Profit (R) ÷ Num of Months × 12. Compare setups tested over a different number of months with it.

Example:
· 24 months: 20 ÷ 24 × 12 = +10R
· 4 months: 8 ÷ 4 × 12 = +24R
```

The formula doesn't round. The cell stays blank for a list with no trades, and when Num of Months is 0.

## Formulas

The template's formulas in column E, as the sheet holds them. Each table holds the same formulas, moved to its own columns and rows.

Total Trades, E7:

```
=LET(lines, TOCOL(SPLIT(E63, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), IFERROR(ROWS(records), 0))
```

Losses, E8:

```
=LET(lines, TOCOL(SPLIT(E63, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, SUMPRODUCT(--(potentials = 0))))
```

Max number of consecutive losses, E9:

```
=LET(lines, TOCOL(SPLIT(E63, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, MAX(SCAN(0, potentials, LAMBDA(lossRun, potential, IF(potential = 0, lossRun + 1, 0))))))
```

Wins at the TP in D12, E12. E13 to E18 hold the same formula with `$D13` to `$D18`:

```
=LET(lines, TOCOL(SPLIT(E63, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, SUMPRODUCT(--(potentials >= $D12))))
```

Inside these formulas, SPLIT cuts the list into lines, FILTER keeps the trade lines, and REGEXEXTRACT takes the number after `maxTpR_Potential:`. SUMPRODUCT counts the matches, and SCAN keeps a running count of losses in a row.

The other rows take one TP row of each block, so the row in E20 pairs with E12, E28 with E12, and so on:

| Stat | First cell | Formula | Other rows |
|---|---|---|---|
| Avg Trades/Month | E10 | `=IFERROR(E7/E4, 0)` | |
| BE | E20 | `=E7-E12-E8` | E21:E26 use E13:E18 |
| Win Rate | E28 | `=ARRAYFORMULA(IFERROR(E12:E18/E7, 0))` | Fills E28:E34 |
| Profit Factor | E36 | `=IFERROR(($D36*E12)/(E8*E5), "")` | E37:E42 use $D37:$D42 and E13:E18 |
| Net Profit | E44 | `=$D44*E12-E8*E5` | E45:E50 use $D45:$D50 and E13:E18 |
| Expectancy | E52 | `=IFERROR(E44/E7, 0)` | E53:E58 use E45:E50 |
| Best maxTpR_Potential | E59 | `=IF(E7=0,"",INDEX($D44:$D50,MATCH(MAX(E44:E50),E44:E50,0)))` | |
| Best Net Profit | E60 | `=IF(E7=0,"",MAX(E44:E50))` | |
| Best Net Profit Annually | E61 | `=IF(OR(E7=0,E4=0),"",E60/E4*12)` | |

### Number formats

Total Trades, Losses, Max number of consecutive losses, Wins and BE use `#,##0`. Avg Trades/Month, Profit Factor and Expectancy use `#,##0.00`, and Win Rate uses `0.00%`. Net Profit and the three Best rows use the automatic format, which shows 22.5 as 22.5 and 18 as 18. The pattern `#,##0.##` shows 20 as "20.".

## Change the sheet

Each formula uses relative row references, with `$D` to fix the TP column. That has two effects:

- A pasted copy of a whole table reads its own cells, because each reference moves with it.
- A formula copied one row down breaks, because its Total Trades, Losses, SL and list references move down a row with it. Write each new formula from the patterns in the Formulas section.

### Add a table

1. For a new pair or timeframe, type its title in column A or B, in a row of its own under the last table. Leave one blank row above it.
2. Copy a whole table, from its SL buffer title row down to its Indicator EP Array row.
3. Paste it under the last row with text. Leave one blank row between them.
4. Replace the SL buffer title, the STF line, the setup names, the inputs and the list. The colors come with the copy.
5. Group the new rows on the levels listed in "Title rows and row groups".
6. Run the steps in "Check the sheet". `verify_sheet.py` finds the new table by its "Indicator EP Array" label, as long as the table keeps its rows in the same order.

### Add a TP value

The 2026-12-18 change took steps 1 to 4, and `scripts/build_half_tp_batch.py` sent them as one batch:

1. Insert one row inside each TP block of the template and of each table, between two TPs.
2. Type the TP value into column D of each new row.
3. Write the template's formulas in the new rows from the patterns in the Formulas section.
4. Paste the template's TP blocks into each table's E:H as formulas, without formats.
5. Set the fills by hand where the white and grey rows no longer alternate.
6. Update `TPS` and the offsets in `LABELS` in `scripts/verify_sheet.py` to the new rows, and run the steps in "Check the sheet".

A row inserted between two TPs widens the ranges in Win Rate, Best maxTpR_Potential and Best Net Profit (R), as the 2026-12-18 change showed. After you add a row under TP 6, check that those three formulas include it.

### Rename a record field

The list formulas look for the field names `ts:` and `maxTpR_Potential:`. After you rename one of them in `FIELD_NAMES` (`indicators/entry_points/ep_position/ep_position.pine`, line 149):

1. In the sheet, open Edit > Find and replace, turn on "Also search within formulas", and replace the old name with the new one.
2. Update the labels and notes that name the field, such as "Wins (maxTpR_Potential ≥ TP)".
3. Update `LET_HEAD`, `POTENTIALS`, `LABELS` and `parse_list` in `scripts/verify_sheet.py`.

### Copy the sheet to another Google account

Rows pasted into a spreadsheet of another account lose their colors. Copy the whole file instead:

1. In your account, open Share and set General access to "Anyone with the link".
2. In the other account, open the link and choose File > Make a copy.
3. In your account, set General access back to "Restricted".

## Check the sheet

1. Read Sheet1 with the Google Sheets connector: `get_spreadsheet`, range `Sheet1!A1:J<last row>`, with the fields listed at the top of `scripts/verify_sheet.py`. Save the result to a file.
2. Run `python3 -I backtesting/scripts/verify_sheet.py <file>`.
3. Look for `problems: 0`. Each problem line names a cell and what the script found wrong there.

On 2026-12-24 the script checked 2,401 numbers: 49 rows in each of the 49 columns. It doesn't check the cell colors, the title rows or the row groups.

## Sheet history

### 2026-12-17: formulas for the counts

Formulas replaced the hand-typed Total Trades, Losses, Max number of consecutive losses and Wins in the template and the six tables. You chose to count consecutive losses in list order, and to show formula cells in black text.

### 2026-12-18: TP 3.5, 4.5 and 5.5

maxTpR_Potential carries up to two decimals, and the MinTp input steps by 0.5R (`ep_position.pine`, line 175), so a half-step TP can earn more than the whole TPs next to it. The change added TP 3.5, 4.5 and 5.5 to each TP block, including BE, in the template and all six tables. It ran as one batch of 200 requests: 126 row inserts, 18 template cell writes, 42 copies into the tables and 14 number format resets. The batch ran on a copy of Sheet1 and passed the checks. The same batch on Sheet1 passed the same checks.

### 2026-12-18: cell colors

As the key in H3 describes, you gave the template's inputs and list a blue fill. You reset the inputs' text color from blue to the default and added the H4 line to the key. One batch of 12 requests copied the fill and the text color to the inputs and lists of the six tables: 96 cells. The tables' Conf candles lines had the blue fill before the change.

### Between 2026-12-18 and 2026-12-23: six more tables and new names

You added six tables: 4h $500 and 4h $300 with STF 1, and 1h $300 and 1h $200 with STF 2 and STF 1. You also renamed Conf candles to STF in the base rows, and TTF and LTF to STF and TTF in the setup names.

### 2026-12-23: Best Net Profit Annually (R)

You asked for a stat that compares setups tested over a different number of months. The change added one row under Best Net Profit (R) in the template and all 12 tables, which moved Misc details and Indicator EP Array one row down. It ran as one batch of 39 requests: 13 row inserts, 13 labels with their notes and 13 formula ranges. The batch ran on a copy of Sheet1 first. You chose to show the exact value, without rounding.

### 2026-12-23: plain cell colors

Rows you copied into another spreadsheet came without their colors. The white and grey rows came from Google Sheets' Alternating colors, 13 ranges that covered the fills of the cells under them. The change removed the 13 ranges and gave 137 cells the color they showed as their own fill, so the sheet looks the same as before. Avg Trades/Month (R+8) had a yellow fill under its range and showed white, and you kept it white.

A copy into another tab of the same spreadsheet keeps the colors. A paste into a spreadsheet of another Google account still loses them: see "Copy the sheet to another Google account".

### 2026-12-24: titles, row groups and yellow rows

You renamed the file from "Trading backtesting tmp" to "Backtesting with AI". You gave the two 1D tables without an SL buffer title their own (C135 and C265), put one blank row between each title row or table and the next, and grouped the rows by pair, timeframe and SL buffer. Sheet1 grew from 1,432 to 1,440 rows, and the 11 tables under the first one moved down by 1 to 8 rows.

You also gave Max number of consecutive losses and Avg Trades/Month the yellow fill, and changed the yellow from #ffe599 to #fff2cc.

### 2026-12-24: Profit Factor without losses

For a list with no losses, Profit Factor showed Wins × TP, which looks like a ratio and isn't one. You chose a blank cell. One batch of 26 requests changed the formula in the template and all 12 tables (343 cells) and the note on the 13 Profit Factor labels. 175 cells went blank, 56 of them in lists that hold trades.

### 2026-12-24: three typos in the lists

You approved three fixes: `slBufferUsed` of one trade in E722 (0, now 280), `sl` of one trade in E328 and F328 (89,304, now 89,305), and the old field name `slUsed` in 14 lines of E133, F133, E263 and F263 and in the H3 note (now `slBufferUsed`). The formulas read none of these fields, so no stat changed.

### 2026-12-24: the example in the H3 note

You approved two fixes in the note: `sl` of the last trade (116,410, now 117,410) and the setup name in the Strategy line (TTF (2) + LTF, now STF (2) + TTF). The example now equals the list in E133. No formula reads the note, so no stat changed.

## Versions of this guide

Each update raises the version number at the top of this file and adds an entry here. The commit of each version carries the git tag `backtesting-vN`, such as `backtesting-v1`.

### Version 6, 2026-12-28

Follows the new Other list and its checkbox in EP Position: `FIELD_NAMES` is now on line 149 of `ep_position.pine`, and the MinTp input on line 175. `verify_sheet.py` and the snapshot stay the same.

### Version 5, 2026-12-24

Follows the fixes in the H3 note: the example has the current names, so the sentence about the older names is gone. `verify_sheet.py` and the snapshot stay the same.

### Version 4, 2026-12-24

Matches the sheet of 2026-12-24: its new name, the title rows and row groups, the moved tables, the five yellow rows, and the blank Profit Factor for a list with no losses. Adds the chart your prices come from, Coinbase BTCUSD. `verify_sheet.py` expects the new Profit Factor formula. The snapshot stays the one of 2026-12-18.

### Version 3, 2026-12-23

Matches the sheet of 2026-12-23: 12 tables, the STF and TTF names, Best Net Profit Annually (R) and the plain cell colors. Adds how you pick maxTpReached and how to copy the sheet to another Google account. `verify_sheet.py` follows the new layout and checks the notes too. The snapshot stays the one of 2026-12-18.

### Version 2, 2026-12-18

Adds "Cell colors" and the history of the color change, quotes column H as it reads at 12:10, adds the Conf candles line to the inputs, and updates the snapshot of Sheet1 to 12:10.

### Version 1, 2026-12-18

The first version: the whole sheet explained, the check scripts, and the first snapshot of Sheet1.
