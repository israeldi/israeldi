# Follow an annual bill across two monthly budgets

In January a fictional household moves $120 into a reserve for a bill, then pays the bill from that reserve in February. Follow both months to see when cash moves out of the household and when money becomes unavailable for other uses.

## Run the free exercise

Download [sample.csv](https://raw.githubusercontent.com/israeldi/israeldi/main/wealth-budget-check/sample.csv) and [check_budget.py](https://raw.githubusercontent.com/israeldi/israeldi/main/wealth-budget-check/check_budget.py) into the same folder. Read the script before running it. It reads the CSV and prints a table. Python 3.10 or newer is sufficient, and the exercise runs offline with no packages or account.

```sh
python3 check_budget.py
```

| Month | Version | Cash change | Change in unassigned money | Closing bill reserve |
| --- | --- | ---: | ---: | ---: |
| January | Plan | $530 | $410 | $120 |
| January | Actual | $410 | $290 | $120 |
| February | Plan | $410 | $530 | $0 |
| February | Actual | $410 | $530 | $0 |

January’s actual income was $60 below plan and ordinary spending was $60 above plan. The $120 set-aside was the same in both cases, leaving $290 unassigned instead of $410. The reserve transfer kept cash within the household. February’s payment reduced cash by $120, and the reserve fell by the same amount. That bill had already been assigned in January, so February’s payment leaves February’s change in unassigned money at $530.

The script reconciles each month using **cash change = change in unassigned money + change in bill reserve**. The opening bill reserve starts at zero, and the two balances for plan and actual carry forward separately. To experiment, save a copy of the CSV, change February’s actual bill to $100, and run `python3 check_budget.py my-example.csv`. February’s actual cash increase becomes $430 and $20 remains reserved. The change in unassigned money stays at $530. The CSV uses unsigned dollar amounts and a single bill reserve. Amounts are fictional.

[Read the full public January example and see the optional Wealth-Building Blueprint bundle](https://israeldi.github.io/ultimate-wealth-building-blueprint/). [Follow revisions to this exercise via Atom](https://github.com/israeldi/israeldi/commits/main/wealth-budget-check.atom).
