# Why does an empty machine show one reading?

[Open the interactive SQLite worksheet](https://israeldi.github.io/practice/sql-count-readings-by-machine/) to switch among the three counts.

Machine A has two reading records, including one with a blank measurement. Machine B has one reading. Machine C has none. The report needs to keep all three machines and count the reading records for each.

A `LEFT JOIN` keeps Machine C in the result by returning one row with `NULL` in the reading columns. That row contributes to `COUNT(*)`. To count records from the reading table, count `r.reading_id`, a column populated on every genuine reading record. Counting `r.measurement` answers a different question. Machine A has two records and one recorded measurement. [SQLite aggregate functions](https://sqlite.org/lang_aggfunc.html#count)

Run the [SQLite script](Count-Readings-by-Machine.sql) in an empty in-memory database.

```sh
sqlite3 -column -header :memory: < Count-Readings-by-Machine.sql
```

| Machine | `COUNT(*)` | `COUNT(r.reading_id)` | `COUNT(r.measurement)` |
| --- | ---: | ---: | ---: |
| A | 2 | 2 | 1 |
| B | 1 | 1 | 1 |
| C | 1 | 0 | 0 |

**Try a change.** Add `(104, 'C', NULL)` to `readings` and run it again. Machine C still contributes one joined row. It now has one reading record and zero recorded measurements.

For another worked example, compare [error per reading and error per machine in R](https://israeldi.github.io/r-tutorials/average-error-across-groups/).

## Keep practicing SQL

[Try the day-7 retention exercise](https://israeldi.github.io/practice/sql-day-7-retention/#predict-and-check-the-answer) to see how duplicate activity and cohort membership affect the rate.

[Subscribe to Python and SQL Practice Notes on LinkedIn](https://www.linkedin.com/newsletters/python-and-sql-practice-notes-7535889081625624576/) for new worked exercises.
