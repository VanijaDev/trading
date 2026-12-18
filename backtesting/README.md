# Backtesting

You keep the EP Position backtest stats in the Google Sheet "Trading backtesting tmp", tab Sheet1. You paste a trade list into a table's Indicator EP Array cell, and formulas fill in the stats for each TP. This folder holds the guide to those formulas and the scripts that changed and checked the sheet.

| File | Contents |
|---|---|
| `README.md` | Sheet layout, formulas, counting rules, and steps to change the sheet |
| `scripts/verify_sheet.py` | Recounts each stat from the lists, and checks the labels, formulas and number formats |
| `scripts/build_half_tp_batch.py` | Builds the batch that added TP 3.5, 4.5 and 5.5 on 2026-12-18 |

## Layout

Sheet1 holds a template and six tables. The template uses column E. Each table compares up to four setups, one per column in E:H, and its title rows name the pair, timeframe and SL buffer.

Each section starts at a base row R, the row with "Conf candles: …; BE: …R; min TP: …R" in column D. The template starts at R = 2, and the tables at R = 71, 133, 198, 260, 326 and 390.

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
| R+59 | 61 | Misc details | Input |
| R+60 | 62 | Indicator EP Array | The trade list |

Each TP block lists the TP values 3, 3.5, 4, 4.5, 5, 5.5 and 6 in column D. Eleven labels in column D carry a note that defines the stat.

## Counting rules

- A trade is a line of the list that starts with `"ts:`, after any spaces. Lines that start with `//` and lines that hold `""` don't count. An empty list gives 0 in each count.
- A trade's result is the number after `maxTpR_Potential:`. The indicator writes it with up to two decimals (`formatR` in `indicators/entry_points/ep_position/ep_position.pine`).
- Loss: maxTpR_Potential is 0.
- Win at a TP: maxTpR_Potential is the TP or more.
- BE at a TP: Total Trades − Wins − Losses. These trades reached BE, missed the TP, and closed at 0R.
- Max number of consecutive losses: the longest run of losses in list order. Any other trade ends the run.
- Win Rate: Wins ÷ Total Trades.
- Profit Factor: (TP × Wins) ÷ (Losses × SL), or TP × Wins for a list with no losses.
- Net Profit: TP × Wins − Losses × SL, in R.
- Expectancy: Net Profit ÷ Total Trades.
- Best maxTpR_Potential: the TP with the highest Net Profit. On a tie the smaller TP wins: MATCH returns the first maximum, and the TPs run in ascending order.
- Best Net Profit: the highest Net Profit. Both Best cells stay blank for a list with no trades.

A trade line with no number after `maxTpR_Potential:`, such as `maxTpR_Potential: __`, makes Losses, Max number of consecutive losses and Wins show `#N/A`. A broken line can't skew the counts that way.

## Formulas

The template's formulas in column E, as the sheet holds them. Each table holds the same formulas, moved to its own columns and rows.

Total Trades, E7:

```
=LET(lines, TOCOL(SPLIT(E62, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), IFERROR(ROWS(records), 0))
```

Losses, E8:

```
=LET(lines, TOCOL(SPLIT(E62, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, SUMPRODUCT(--(potentials = 0))))
```

Max number of consecutive losses, E9:

```
=LET(lines, TOCOL(SPLIT(E62, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, MAX(SCAN(0, potentials, LAMBDA(lossRun, potential, IF(potential = 0, lossRun + 1, 0))))))
```

Wins at the TP in D12, E12. E13 to E18 hold the same formula with `$D13` to `$D18`:

```
=LET(lines, TOCOL(SPLIT(E62, CHAR(10))), records, FILTER(lines, REGEXMATCH(lines & "", "^\s*""ts:")), potentials, ARRAYFORMULA(VALUE(REGEXEXTRACT(records, "maxTpR_Potential:\s*([0-9.]+)"))), IF(ISERROR(ROWS(records)), 0, SUMPRODUCT(--(potentials >= $D12))))
```

Inside these formulas, SPLIT cuts the list into lines, FILTER keeps the trade lines, and REGEXEXTRACT takes the number after `maxTpR_Potential:`. SUMPRODUCT counts the matches, and SCAN keeps a running count of losses in a row.

The other rows take one TP row of each block, so the row in E20 pairs with E12, E28 with E12, and so on:

| Stat | First cell | Formula | Other rows |
|---|---|---|---|
| Avg Trades/Month | E10 | `=IFERROR(E7/E4, 0)` | |
| BE | E20 | `=E7-E12-E8` | E21:E26 use E13:E18 |
| Win Rate | E28 | `=ARRAYFORMULA(IFERROR(E12:E18/E7, 0))` | Fills E28:E34 |
| Profit Factor | E36 | `=IFERROR(($D36*E12)/(E8*E5), ($D36*E12))` | E37:E42 use $D37:$D42 and E13:E18 |
| Net Profit | E44 | `=$D44*E12-E8*E5` | E45:E50 use $D45:$D50 and E13:E18 |
| Expectancy | E52 | `=IFERROR(E44/E7, 0)` | E53:E58 use E45:E50 |
| Best maxTpR_Potential | E59 | `=IF(E7=0,"",INDEX($D44:$D50,MATCH(MAX(E44:E50),E44:E50,0)))` | |
| Best Net Profit | E60 | `=IF(E7=0,"",MAX(E44:E50))` | |

Number formats: Wins and BE use `#,##0`, Win Rate uses `0.00%`, and Profit Factor and Expectancy use `#,##0.00`. Net Profit and both Best rows use the automatic format, which shows 22.5 as 22.5 and 18 as 18. The pattern `#,##0.##` shows 20 as "20.".

## Change the sheet

Each formula uses relative row references, with `$D` to fix the TP column. That has two effects:

- A pasted copy of a whole table reads its own cells, because each reference moves with it.
- A formula copied one row down breaks, because its Total Trades, Losses, SL and list references move down a row with it. Write each new formula from the patterns in the Formulas section.

### Add a table

1. Copy a whole table, from its title rows down to its Indicator EP Array row.
2. Paste it under the last table.
3. Replace the setup names, the inputs and the list.
4. Run the steps in "Check the sheet". `verify_sheet.py` finds the new table by its "Indicator EP Array" label, as long as the table keeps its rows in the same order.

### Add a TP value

The 2026-12-18 change took these steps, and `scripts/build_half_tp_batch.py` sent them as one batch:

1. Insert one row inside each TP block of the template and of each table, between two TPs.
2. Type the TP value into column D of each new row.
3. Write the template's formulas in the new rows from the patterns in the Formulas section.
4. Paste the template's TP blocks into each table's E:H as formulas, without formats.
5. Update `TPS`, `BLOCKS` and `LABELS` in `scripts/verify_sheet.py` to the new rows, and run the steps in "Check the sheet".

A row inserted between two TPs widens the Win Rate ARRAYFORMULA and both Best ranges, as the 2026-12-18 change showed. After you add a row under TP 6, check that those three formulas include it.

### Rename a record field

The list formulas look for the field names `ts:` and `maxTpR_Potential:`. After you rename one of them in `FIELD_NAMES` (`indicators/entry_points/ep_position/ep_position.pine`, line 146):

1. In the sheet, open Edit > Find and replace, turn on "Also search within formulas", and replace the old name with the new one.
2. Update the labels and notes that name the field, such as "Wins (maxTpR_Potential ≥ TP)".
3. Update `LET_HEAD`, `POTENTIALS` and `parse_list` in `scripts/verify_sheet.py`.

## Check the sheet

1. Read Sheet1 with the Google Sheets connector: `get_spreadsheet`, range `Sheet1!A1:J<last row>`, with the fields listed at the top of `scripts/verify_sheet.py`. Save the result to a file.
2. Run `python3 -I backtesting/scripts/verify_sheet.py <file>`.
3. Look for `problems: 0`. Each problem line names a cell, the value or formula the script expects, and the one it found.

On 2026-12-18 the script checked 1,175 numbers: 47 rows in each of the 25 columns.

## The 2026-12-18 change

maxTpR_Potential carries up to two decimals, and the MinTp input steps by 0.5R (`ep_position.pine`, line 171), so a half-step TP can earn more than the whole TPs next to it. The change added TP 3.5, 4.5 and 5.5 to each TP block, including BE, in the template and all six tables. It ran as one batch of 200 requests: 126 row inserts, 18 template cell writes, 42 copies into the tables and 14 number format resets. The batch ran on a copy of Sheet1 and passed the checks. The same batch on Sheet1 passed the same checks.
