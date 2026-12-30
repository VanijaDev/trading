# Backtesting

Version 10, 2026-12-30. Each update raises the version: see "Versions of this guide" at the end.

You keep the EP Position backtest stats in the Google Sheet "Backtesting with AI", tab MA50. The tab Template table holds the empty template. This folder explains both tabs and holds the scripts that changed and checked them.

| File | Contents |
|---|---|
| `README.md` | The sheet explained: structure, inputs, cell colors, trade list format, metrics, formulas, and how to change and check it |
| `scripts/verify_sheet.py` | Recounts each stat from the lists, and checks the labels, notes, formulas and number formats |
| `scripts/build_half_tp_batch.py` | Builds the batch that added TP 3.5, 4.5 and 5.5 on 2026-12-18 |
| `snapshots/sheet1_2026-12-18.csv` | The values the tab, then named Sheet1, showed on 2026-12-18 at 12:10 (UTC−6): every list, input and stat of the template and the six tables it held then, in the old row layout |

## How you use the sheet

1. Open the chart of Coinbase BTCUSD, the spot pair, in TradingView. The prices in your lists come from it, and you decided on 2026-12-24 to use it for new trades too.
2. Log each trade with the EP Position indicator (`indicators/entry_points/ep_position/ep_position.pine`). Its header explains how to make a record.
3. Paste a setup's records into that setup's Indicator EP Array cell, one trade per line.
4. Fill in the inputs: the STF line in column D, Num of Months, SL (in R) and BE (in R). The inputs and the list have a blue fill.
5. Read the stats. Formulas count them for each TP from 2R to 6R, in half steps.
6. Compare setups tested over the same months by their Best Net Profit (R), and setups tested over a different number of months by their Best Net Profit Annually (R).

Column H of both tabs, "How to use", holds your own instructions:

```text
1. Read notes with descriptions & examples
2. input values in cells with blue background (data format example in note)
The most important statistics params, IMO
The best setup for the pair + TF, SL buffer (not overall)
```

H3, H4 and H5 form the color key: the text in each of them explains the fill it has. "Cell colors" lists the cells with each fill.

## Sheet structure

### Header row and side columns

Row 1 of MA50 holds the headers Pair (A1), Timeframe (B1), Buffer, $ (C1), Details (G1), How to use (H1), Questions (I1) and Notes (J1).

- A:C: the titles above the tables. "Title rows and row groups" explains them.
- G2:G3, Details: "BE: 2R" and "min TP: 3R".
- H2:H5, How to use: your instructions and the color key, quoted in "How you use the sheet".
- I, Questions: your open questions.
- J, Notes: your remarks on the tests.

Rows 6 to 15 are blank, so you can add lines there without moving the tables. Template table has How to use in the same cells, H1:H5, and none of the other headers.

### Tables

MA50 holds 12 tables. Each table has room for four setups, one per column in E:H. The template has its own tab, Template table, and one setup column, E.

The template and each table form a section, and all sections have the same rows. Each section starts at a base row R, the row with "STF: N; BE: 2R; min TP: 3R" in column D. The template's base row reads "STF: _; BE: _R; min TP: _R".

| Base row R | Pair | Timeframe | SL buffer | STF | List cells |
|---|---|---|---|---|---|
| 2, in Template table | Template | | | | E75 |
| 22 | BTC / USD | 1D | $1,000 | 2 | E95:H95 |
| 99 | BTC / USD | 1D | $1,000 | 1 | E172:H172 |
| 176 | BTC / USD | 1D | $500 | 2 | E249:H249 |
| 253 | BTC / USD | 1D | $500 | 1 | E326:H326 |
| 332 | BTC / USD | 4h | $500 | 2 | E405:H405 |
| 409 | BTC / USD | 4h | $500 | 1 | E482:H482 |
| 486 | BTC / USD | 4h | $300 | 2 | E559:H559 |
| 563 | BTC / USD | 4h | $300 | 1 | E636:H636 |
| 642 | BTC / USD | 1h | $300 | 2 | E715:H715 |
| 719 | BTC / USD | 1h | $300 | 1 | E792:H792 |
| 796 | BTC / USD | 1h | $200 | 2 | E869:H869 |
| 873 | BTC / USD | 1h | $200 | 1 | E946:H946 |

Row R+1 (Metric) names the setups. N is the STF number in the table's base row:

| Column | Setup name |
|---|---|
| E | STF (N) + TTF pattern |
| F | STF (N) + TTF pattern, RSI |
| G | STF (N) + TTF pattern, RSI, divergence |
| H | STF (N), RSI + TTF pattern |

The 1h tables name only the setups in E and F. Their columns G and H hold formulas, but no setup name and no list. The template names its setup "STF (conf_bars_count) + TTF".

On 2026-12-29 the 1D and 4h tables used Num of Months 24, and the 1h tables used 4. All 12 tables used SL (in R) 1 and BE (in R) 2.

### Title rows and row groups

The titles name the pair in column A, the timeframe in column B and the SL buffer in column C. Each table has its own SL buffer title, two rows above its base row. A pair or timeframe title covers the tables under it, down to the next title in its column. One blank row separates each title row or table from the next.

You grouped the rows under the titles on three levels:

| Level | Title row | Rows in the group |
|---|---|---|
| Pair | 16: BTC / USD | 17 to 946 |
| Timeframe | 18: 1D | 19 to 326 |
| Timeframe | 328: 4h | 329 to 636 |
| Timeframe | 638: 1h | 639 to 946 |
| SL buffer | 20: 1D, $1,000 | 21 to 172 |
| SL buffer | 174: 1D, $500 | 175 to 326 |
| SL buffer | 330: 4h, $500 | 331 to 482 |
| SL buffer | 484: 4h, $300 | 485 to 636 |
| SL buffer | 640: 1h, $300 | 641 to 792 |
| SL buffer | 794: 1h, $200 | 795 to 946 |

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
| R+9 to R+18 | 11 to 20 | Wins (maxTpR_Potential ≥ TP) | Header and one formula row per TP |
| R+19 to R+28 | 21 to 30 | BE | Header and one formula row per TP |
| R+29 to R+38 | 31 to 40 | Win Rate | Header and one ARRAYFORMULA that fills the TP rows |
| R+39 to R+48 | 41 to 50 | Profit Factor | Header and one formula row per TP |
| R+49 to R+58 | 51 to 60 | Net Profit (R) | Header and one formula row per TP |
| R+59 to R+68 | 61 to 70 | Expectancy (R per trade) | Header and one formula row per TP |
| R+69 | 71 | Best maxTpR_Potential | Formula |
| R+70 | 72 | Best Net Profit (R) | Formula |
| R+71 | 73 | Best Net Profit Annually (R) | Formula |
| R+72 | 74 | Misc details | Input |
| R+73 | 75 | Indicator EP Array | The trade list |

Each TP block lists the TP values 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5 and 6 in column D.

### Inputs

| Row | Input | Formulas that read it |
|---|---|---|
| R | The STF line in column D | None |
| R+1 | Setup names | None |
| R+2 | Num of Months | Avg Trades/Month and Best Net Profit Annually (R) |
| R+3 | SL (in R) | Profit Factor and Net Profit, and through Net Profit, Expectancy and the three Best rows |
| R+4 | BE (in R) | None: they read each trade's BE from the beR in its record |
| R+72 | Misc details | None |
| R+73 | Indicator EP Array | Each stat |

### Cell colors

The color key in H3:H5 gives three fills a meaning:

| Fill | Key | Cells |
|---|---|---|
| Blue, #c9daf8 | H3: input values | In each section: the STF line (D, row R), and each setup's Num of Months, SL (in R) and BE (in R) (R+2 to R+4) and Indicator EP Array (R+73) |
| Yellow, #fff2cc | H4: the most important stats | In each section: Max number of consecutive losses (R+7), Avg Trades/Month (R+8), Best maxTpR_Potential (R+69), Best Net Profit (R) (R+70) and Best Net Profit Annually (R) (R+71), the label and each setup's value |
| Green, #00ff00 | H5: the best setup for the pair, timeframe and SL buffer | A setup name in row R+1. On 2026-12-29 no setup name has it |

The Metric row (R+1) has a dark green fill, #38761d, with bold white text. In the rows under it, the cells without a blue or yellow fill alternate: white at even offsets from R (R+2, R+4 and so on), and light grey, #f3f3f3, at odd offsets (R+3, R+5 and so on).

In Template table, F3:F75, next to the template, has a pink fill, #f4cccc, and no text.

Each color is the cell's own fill, so a copy of the rows inside this spreadsheet carries it. After you insert a row, set the fills by hand where the white and grey rows no longer alternate.

## The trade list

The Indicator EP Array cell (row R+73) of each table column holds one setup's trades, one line per trade, as the note on that label says. Each trade line is a record in the EP Position format. This record comes from the example in the header of `ep_position.pine`:

```text
"ts: 1795964400000; o: 56,399; slBuffer: 300; sl: 55,699; slBufferUsed: 120; beR: 2; minTpR_Expected: 3; maxTpReached: 59,899; maxTpR_Potential: 5; reason: Bounce from MA50",
```

The note on H3, in both tabs, holds your required format example: three comment lines that start with `//` (Strategy, SL buffer and BE), followed by the records.

| Field | Meaning, from the header of `ep_position.pine` |
|---|---|
| ts | Entry time, a UNIX timestamp in milliseconds |
| o | Entry price |
| slBuffer | SL buffer in dollars |
| sl | SL price. 1R is the distance from o to sl |
| slBufferUsed | How much of the SL buffer the price used, 0 if none |
| beR | BE in R |
| minTpR_Expected | The least profit you expect to close at, in R |
| maxTpReached | The furthest price the trade reached before it hit BE. For a losing trade, the furthest price toward profit before it hit the SL, or 0 |
| maxTpR_Potential | Max TP in R the trade could reach: maxTpReached in R, such as 4.25. 0 when maxTpReached is 0 |
| reason | Why you entered |

You take maxTpReached as the furthest price before the trade came back to entry. For an extremely big move, you may take the price where the move paused, so a maxTpReached short of the furthest price isn't a mistake.

For a losing trade, you take the furthest price toward profit after price first hits o and before it hits the SL. A further price from earlier in the entry candle doesn't count. A trade that never went into profit gets 0.

The formulas read three of these fields:

- A line counts as a trade when it starts with `"ts:`, after any spaces. Lines that start with `//` and lines that hold `""` don't count, and an empty list gives 0 in each count.
- `maxTpR_Potential:` holds how far the trade went toward profit, in R. The indicator's table shows the number with up to two decimals (`formatMaxTpRPotential` in `ep_position.pine`), and you type it into the record.
- `beR:` holds the trade's own BE. A trade reaches BE at beR × 1R from o, and closes at entry if price comes back to o after that. One list can hold trades with different BEs.

Each TP row compares maxTpR_Potential with its TP and with beR:

| maxTpR_Potential | Result at that TP | R |
|---|---|---|
| The TP or more | Win | + TP |
| Under the TP, and beR or more | BE, closed at entry | 0 |
| Under the TP and under beR | Loss | − SL (in R) |

At a TP equal to beR, such as 2R with beR 2, a trade wins or loses, and the BE row shows 0.

A trade line with no number after `maxTpR_Potential:`, such as `maxTpR_Potential: __`, makes Losses, Max number of consecutive losses, Wins, BE, Net Profit and the three Best rows show `#N/A`. With no number after `beR:`, all of these but Wins show it.

The other stats hide the error. In both cases, Profit Factor stays blank and Expectancy shows 0.00. With no maxTpR_Potential, Win Rate shows 0.00%. So when you see `#N/A` in a setup, fix its list first. Once the `#N/A` is gone, read its stats.

## Metrics

The notes on the column D labels define the stats, and each table's notes match the template's. Each entry quotes the note and adds what the formula does where the note leaves it out.

### Total Trades (R+5)

No note. The count of trade lines in the list.

### Losses (R+6)

```text
Trades that hit the SL before BE: maxTpR_Potential under beR, 0 included.

Example: beR 2, maxTpR_Potential 2.9, 0, 2.2, 3.7, 45, 1.4 → 2
```

The number holds for each TP at or over beR. At a smaller TP, a trade that reached it counts as a win, even if it hit the SL later. So Profit Factor and Net Profit count the losses per TP: Total Trades − Wins − BE.

### Max number of consecutive losses (R+7)

```text
Longest run of losses in a row. A BE trade breaks the run. Same for every TP at or over beR.

Example: L, L, BE, L = 2
```

The formula counts runs in list order. A trade with maxTpR_Potential at its beR or over it ends a run.

### Avg Trades/Month (R+8)

```text
Total Trades ÷ Num of Months.

Example: 6 ÷ 24 = 0.25
```

### Wins (maxTpR_Potential ≥ TP), R+10 to R+18

```text
Trades whose maxTpR_Potential reached the TP. Count per TP.

Example:
maxTpR_Potential 2.9, 0, 2.2, 3.7, 45, 1.4

→ 3R: 2 · 4R: 1
```

### BE, R+20 to R+28

```text
Trades that reached BE but not the TP, closed at entry (0R): maxTpR_Potential at or over beR and under the TP. 0 for a TP at BE or under it.

Example: beR 2, maxTpR_Potential 2.9, 0, 2.2, 3.7, 45, 1.4 → 3R: 2 · 4R: 3
```

### Win Rate, R+30 to R+38

```text
Wins ÷ Total Trades, per TP.

Example: 3R: 2 ÷ 6 = 33.33%
```

### Profit Factor, R+40 to R+48

```text
(Wins × TP) ÷ (Losses × SL), per TP. Above 1 = profitable.
Losses = Total Trades − Wins − BE of the same TP.
Blank when there are no losses.

Example: 3R: (2 × 3) ÷ (2 × 1) = 3.00
```

A list with no trades has no losses, so its cells stay blank too.

### Net Profit (R), R+50 to R+58

```text
Total R the trade list earned: Wins × TP − Losses × SL, per TP.
Losses = Total Trades − Wins − BE of the same TP.

Example: 3R: 2 × 3 − 2 × 1 = +4R
```

### Expectancy (R per trade), R+60 to R+68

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

### Best maxTpR_Potential (R+69)

```text
TP with the highest Net Profit. On a tie, the smaller TP.

Example:
· 3R +4
· 4R +2
· 5R +3
· 6R +4 → 3
```

MATCH returns the first maximum, and the TPs run in ascending order, so a tie goes to the smaller TP. The cell stays blank for a list with no trades.

### Best Net Profit (R), R+70

```text
Highest Net Profit across the TPs. Compare setups tested over the same months with it.

Example: lowerTF Pattern +4R vs + RSI +7R → + RSI earns more
```

The cell stays blank for a list with no trades.

### Best Net Profit Annually (R), R+71

```text
Best Net Profit (R) for 12 months: Best Net Profit (R) ÷ Num of Months × 12. Compare setups tested over a different number of months with it.

Example:
· 24 months: 20 ÷ 24 × 12 = +10R
· 4 months: 8 ÷ 4 × 12 = +24R
```

The formula doesn't round. The cell stays blank for a list with no trades, and when Num of Months is 0.

## Formulas

The formulas in column E of Template table, as the sheet holds them. Each table in MA50 holds the same formulas, moved to its own columns and rows.

Total Trades, E7:

```
=LET(lines, TOCOL(SPLIT(E75, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), IFERROR(ROWS(records), 0))
```

Losses, E8:

```
=LET(lines, TOCOL(SPLIT(E75, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), breakEvens, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, ";\s*beR\s*:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, SUMPRODUCT(--(potentials < breakEvens))))
```

Max number of consecutive losses, E9:

```
=LET(lines, TOCOL(SPLIT(E75, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), breakEvens, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, ";\s*beR\s*:\s*([0-9.]+)"))), losses, ARRAYFORMULA(--(potentials < breakEvens)), IF(ISERROR(ROWS(records)), 0, MAX(SCAN(0, losses, LAMBDA(lossRun, loss, IF(loss = 1, lossRun + 1, 0))))))
```

Wins at the TP in D12, E12. E13 to E20 hold the same formula with `$D13` to `$D20`:

```
=LET(lines, TOCOL(SPLIT(E75, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, SUMPRODUCT(--(potentials >= $D12))))
```

BE at the TP in D12, E22. E23 to E30 hold the same formula with `$D13` to `$D20`:

```
=LET(lines, TOCOL(SPLIT(E75, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), breakEvens, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, ";\s*beR\s*:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, SUMPRODUCT((potentials < $D12) * (potentials >= breakEvens))))
```

Inside these formulas, SPLIT cuts the list into lines, FILTER keeps the trade lines, and REGEXEXTRACT takes the numbers after `maxTpR_Potential:` and `beR:`. The beR pattern starts at the semicolon before the field, so a beR you mention in a reason doesn't count. SUMPRODUCT counts the matches, and SCAN keeps a running count of losses in a row.

The other rows take one TP row of each block, so the row in E42 pairs with E12 and E22, E43 with E13 and E23, and so on. `E7-E12-E22` is the number of losses at that TP: Total Trades − Wins − BE.

| Stat | First cell | Formula | Other rows |
|---|---|---|---|
| Avg Trades/Month | E10 | `=IFERROR(E7/E4, 0)` | |
| Win Rate | E32 | `=ARRAYFORMULA(IFERROR(E12:E20/E7, 0))` | Fills E32:E40 |
| Profit Factor | E42 | `=IFERROR(($D42*E12)/((E7-E12-E22)*E5), "")` | E43:E50 use $D43:$D50, E13:E20 and E23:E30 |
| Net Profit | E52 | `=$D52*E12-(E7-E12-E22)*E5` | E53:E60 use $D53:$D60, E13:E20 and E23:E30 |
| Expectancy | E62 | `=IFERROR(E52/E7, 0)` | E63:E70 use E53:E60 |
| Best maxTpR_Potential | E71 | `=IF(E7=0,"",INDEX($D52:$D60,MATCH(MAX(E52:E60),E52:E60,0)))` | |
| Best Net Profit | E72 | `=IF(E7=0,"",MAX(E52:E60))` | |
| Best Net Profit Annually | E73 | `=IF(OR(E7=0,E4=0),"",E72/E4*12)` | |

Wins and BE read the TP in the Wins block, and Profit Factor reads the one in its own block. Net Profit and Best maxTpR_Potential read the TP in the Net Profit block. The TPs of the BE, Win Rate and Expectancy blocks are labels.

### Number formats

Total Trades, Losses, Max number of consecutive losses, Wins and BE use `#,##0`. Avg Trades/Month, Profit Factor and Expectancy use `#,##0.00`, and Win Rate uses `0.00%`. Net Profit and the three Best rows use the automatic format, which shows 22.5 as 22.5 and 18 as 18. The pattern `#,##0.##` shows 20 as "20.".

## Change the sheet

Each formula uses relative row references, with `$D` to fix the TP column. That has two effects:

- A pasted copy of a whole table reads its own cells, because each reference moves with it.
- A formula copied one row down breaks, because its Total Trades, SL and list references move down a row with it. Write each new formula from the patterns in the Formulas section.

### Add a table

1. For a new pair or timeframe, type its title in column A or B, in a row of its own under the last table. Leave one blank row above it.
2. Copy a whole table, from its SL buffer title row down to its Indicator EP Array row.
3. Paste it under the last row with text. Leave one blank row between them.
4. Replace the SL buffer title, the STF line, the setup names, the inputs and the list. The colors come with the copy.
5. Group the new rows on the levels listed in "Title rows and row groups".
6. Run the steps in "Check the sheet". `verify_sheet.py` finds the new table by its labels in column D, as long as the table keeps its rows in the same order.

To start from the template instead, take these steps in place of 2 to 4:

1. Type the SL buffer title in column C. Leave one blank row above it and one under it.
2. Copy D2:E75 from Template table and paste it in column D, two rows under the title.
3. Copy the new cells of column E into F:H.
4. Fill in the STF line, the setup names, the inputs and the lists.

### Test another TP

Type the new TP over an old one, such as 7 over 6, in all six TP blocks of the table. Keep the TPs in ascending order: on a tie, Best maxTpR_Potential shows the first one. `verify_sheet.py` expects the nine TPs listed in "Rows in each section" and reports any other one.

### Add a TP value

The 2026-12-18 change took steps 1 to 4, and `scripts/build_half_tp_batch.py` sent them as one batch:

1. Insert one row inside each TP block of the template in Template table and of each table in MA50, between two TPs.
2. Type the TP value into column D of each new row.
3. Write the template's formulas in the new rows from the patterns in the Formulas section.
4. Paste the template's TP blocks into each table's E:H as formulas, without formats.
5. Set the fills by hand where the white and grey rows no longer alternate.
6. Update `TPS` and the offsets in `LABELS` in `scripts/verify_sheet.py` to the new rows, and run the steps in "Check the sheet".

A row inserted between two TPs widens the ranges in Win Rate, Best maxTpR_Potential and Best Net Profit (R), as the 2026-12-18 change showed. After you add a row above TP 2 or under TP 6, check that those three formulas include it.

### Rename a record field

The list formulas look for the field names `ts:`, `beR` and `maxTpR_Potential:`. After you rename one of them in `FIELD_NAMES` (`indicators/entry_points/ep_position/ep_position.pine`, line 152):

1. In the sheet, open Edit > Find and replace, turn on "Match case" and "Also search within formulas", and replace the old name with the new one in Template table and in MA50. Without "Match case", a search for beR also finds the ber in "Max number of consecutive losses".
2. Update the labels and notes that name the field, such as "Wins (maxTpR_Potential ≥ TP)".
3. In `scripts/verify_sheet.py`, replace the old name with the new one everywhere, with matching case.

### Copy the sheet to another Google account

Rows pasted into a spreadsheet of another account lose their colors. Copy the whole file instead:

1. In your account, open Share and set General access to "Anyone with the link".
2. In the other account, open the link and choose File > Make a copy.
3. In your account, set General access back to "Restricted".

## Check the sheet

1. Read both tabs in one call with the Google Sheets connector: `get_spreadsheet`, ranges `'Template table'!A1:J75` and `MA50!A1:J<last row>`, with the fields listed at the top of `scripts/verify_sheet.py`. Save the result to a file.
2. Run `python3 -I backtesting/scripts/verify_sheet.py <file>`.
3. Look for `problems: 0`. Each problem line names a tab, a cell and what the script found wrong there.

On 2026-12-30 the script checked 2,989 numbers: 61 rows in each of the 49 setup columns, 1 in Template table and 48 in MA50. It doesn't check the cell colors, the title rows or the row groups.

## Sheet history

The cells and rows in an entry follow the layout of its date.

### 2026-12-17: formulas for the counts

Formulas replaced the hand-typed Total Trades, Losses, Max number of consecutive losses and Wins in the template and the six tables. You chose to count consecutive losses in list order, and to show formula cells in black text.

### 2026-12-18: TP 3.5, 4.5 and 5.5

maxTpR_Potential carries up to two decimals, and the MinTp input steps by 0.5R (`ep_position.pine`, line 178), so a half-step TP can earn more than the whole TPs next to it. The change added TP 3.5, 4.5 and 5.5 to each TP block, including BE, in the template and all six tables. It ran as one batch of 200 requests: 126 row inserts, 18 template cell writes, 42 copies into the tables and 14 number format resets. The batch ran on a copy of Sheet1 and passed the checks. The same batch on Sheet1 passed the same checks.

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

### 2026-12-29: small TPs and losing trades

Each losing trade had maxTpR_Potential 0, so the sheet couldn't show the small TPs it reached. EP Position takes a maxTpReached for losing trades since this date, and you asked for the same in the sheet. You had renamed the tab from Sheet1 to MA50 before the change.

- Each TP block got TP 2 and 2.5. Each section grew by 12 rows, and the tab from 1,440 to 1,596 rows.
- A loss is a trade with maxTpR_Potential under its beR. Before the change, it was a trade with maxTpR_Potential 0. The change rewrote Losses, Max number of consecutive losses, BE, Profit Factor and Net Profit, and the notes on those labels and on Wins.
- 181 records of losing trades, in 24 lists, got a maxTpReached and a maxTpR_Potential. The prices come from Coinbase BTCUSD candles, without the cents. For one move, the price is the one you had typed in another list. You settled the entries that the candles left open. The 4 records of the trade of Oct 2, 2026 18:30 UTC keep 0, because price never went into profit after the entry.

Each stat for TP 3 to 6 stayed the same. In the first setup of the first table (list in E157), TP 2 earns 8R, so its Best rows moved from 7R at TP 3.5 to 8R at TP 2. Four setups hold only losing trades, so their TPs tie, and Best maxTpR_Potential shows 2 there.

The change went into the tab "Test maxTpReached update" first and passed the checks there. One batch of 86 requests then took it to MA50: 13 row inserts, 13 copies of the stat rows from the test tab, 58 replacements in the lists, and 2 requests that hid the new rows in the collapsed 4h and 1h groups. Rows that a batch inserts into a collapsed group stay visible until you hide them. The batch ran on a copy of MA50 first, and passed the same checks there and on MA50.

### 2026-12-29: corrections in five trades

A check against Coinbase candles found wrong values in 18 records of five trades. You approved these corrections (entry times in UTC):

| Entry | Lists | Correction |
|---|---|---|
| Mar 13, 2025 09:00 | E467, E544, E621, E698 | `slBufferUsed` 500 or 300, now 0: price didn't reach the SL buffer |
| Nov 10, 2025 21:00 | E544, F544, E698, F698 | `maxTpReached` 105,222, now 105,464 |
| Jan 28, 2026 07:00 | E467, F467, E621, F621 | `maxTpReached` 88,733, now 89,195 |
| Nov 5, 2026 12:00 | E234, F234, E388, F388 | `o` 80,347, now 80,302 |
| Nov 24, 2026 00:45 | E854, E1008 | `maxTpReached` 61,603, now 61,170 |

The last four trades had an `o` outside their entry candle:

- Three of them are losing trades: Nov 10, 2025, Jan 28, 2026 and Nov 24, 2026. The old maxTpReached counted from the entry candle. The new one counts from the moment price first hits `o`, as in the other losing trades.
- On Nov 5, 2026, price last hit 80,347 at 10:31, before the entry candle opened, and it hadn't come back by 2026-12-29. 80,302 is the open of that candle.

maxTpR_Potential follows the new prices. No stat changed: the three losing trades stay under 2R, and the trade of Nov 5, 2026 stays a win at each TP.

### 2026-12-30: the template in its own tab

The template stood on top of MA50. You asked for it in a tab of its own, and for 10 blank rows above "BTC / USD", so a new line there doesn't move the tables.

- Template table got the template in the same cells as before, D2:F75, and a copy of How to use, H1:H5.
- MA50 kept Details, How to use, Questions and Notes. The change cleared D2:F75 and deleted rows 6 to 67, so each title, table and row group moved up 62 rows. The tab went from 1,596 to 1,534 rows.

The batch ran on a copy of MA50 first and passed the checks there. After it ran on MA50, each cell outside the template had the same value, formula, result, note and format as before, with the formulas pointing 62 rows higher. No stat changed.

### 2026-12-30: maxTpReached of one trade

You asked for a correction in the short of Aug 23, 2025 01:00 UTC:

| Lists | SL buffer | `maxTpReached` | `maxTpR_Potential` |
|---|---|---|---|
| E405, F405, E482, F482 | $500 | 108,670, now 107,250 | 4.94, now 5.86 |
| E559, F559, E636, F636 | $300 | 108,670, now 107,250 | 5.67, now 6.72 |

108,670 was the low of Aug 26. On Coinbase candles, price fell to 107,250 on Sep 1 at 04:45 UTC, and first came back to `o`, 116,361, on Sep 12 at 00:50 UTC.

In the $500 setups, Net Profit (R) rose by 5 at TP 5 and by 5.5 at TP 5.5. In the $300 setups, it rose by 6 at TP 6. Best Net Profit (R) stayed the same in all eight setups.

## Versions of this guide

Each update raises the version number at the top of this file and adds an entry here. The commit of each version carries the git tag `backtesting-vN`, such as `backtesting-v1`.

### Version 10, 2026-12-30

Adds the correction of one maxTpReached to "Sheet history". `verify_sheet.py` and the snapshot stay the same.

### Version 9, 2026-12-30

Matches the sheet after the change of 2026-12-30: the tab Template table, the blank rows 6 to 15 in MA50, and the new rows of the tables, lists, titles and groups. Adds how to start a table from the template. The snapshot stays the one of 2026-12-18.

`verify_sheet.py` reads both tabs from one file, names the tab in each problem line, and reports a tab without sections.

### Version 8, 2026-12-29

Adds the corrections in five trades to "Sheet history". `verify_sheet.py` and the snapshot stay the same.

### Version 7, 2026-12-29

Matches the tab after the change of 2026-12-29: its name MA50, TP 2 and 2.5, the moved rows, the new formulas and notes, and how you pick maxTpReached for a losing trade. Adds column J (Notes), and what each stat shows when a trade line has no number. In `ep_position.pine`, `FIELD_NAMES` moved to line 152 and the MinTp input to line 178. The snapshot stays the one of 2026-12-18.

`verify_sheet.py` expects the new layout and counts a loss against beR. It reports four mistakes it used to miss: a damaged "Indicator EP Array" label, a list line that no formula counts, a typo in maxTpR_Potential or beR, and a blank SL or Num of Months in a setup with trades.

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
