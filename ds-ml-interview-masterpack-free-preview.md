# Day-7 retention: get the cohort and denominator right

## A free worked SQL exercise

**By Israel Diego Guerra.** Prepared with AI assistance. The SQL was executed against the fictional fixture below. This example uses SQLite and is useful on its own; the complete setup, query and expected output are included here.

**Notebook option:** [Open the complete Jupyter notebook](ds-ml-interview-masterpack-free-preview.ipynb) to inspect the executed outputs or run all cells in Python 3 with `sqlite3`. All data and checks are included.

**Visual overview:** [Watch the 48-second SQL cohort lesson](https://www.youtube.com/shorts/9cIiwEyw29U) to see why user 3 is excluded and why users 2 and 4 stay in the denominator. Silent animation with English captions; fictional data and AI assistance are disclosed.

**Check your prediction first:** [Open the interactive cohort exercise](https://israeldi.github.io/practice/sql-day-7-retention/#predict-and-check-the-answer) to select the cohort and test your retention rate before running the SQL.

### Run the example in your browser

Open [SQLite Fiddle](https://sqlite.org/fiddle/) in a new tab. If it opens at a terminal prompt, choose **Toggle view** to show the input box and **Run** button. Copy the [complete SQL script](ds-ml-interview-masterpack-free-preview.sql) into its SQL input and choose **Run**. The script combines the setup and query below, so no local installation is needed. Expect **3** cohort members, **1** retained user and approximately **33.33%** retention.

Before rerunning the complete setup, use **Reset DB** for this fictional example or start a fresh Fiddle tab. You can also run the SQL in your own SQLite environment.

### The interview question

Given `user_activity(user_id, activity_date)`, calculate the percentage of users whose **first observed activity** is January 1, 2026 and who return exactly seven days later, on January 8.

Before coding, clarify three things:

1. Does “day-7 retention” mean activity exactly on day 7, or at any time during the first seven days? This example means exactly day 7.
2. What defines the cohort: signup, first purchase, or first observed activity? Our schema only supports first observed activity. A true signup metric needs an authoritative signup date.
3. Can activity records repeat, and is the observation history complete? This fixture contains duplicates. The calculation assumes earlier history and the full return date are available.

Dates below are validated `YYYY-MM-DD` strings in one agreed business timezone. If the source contains timestamps, normalize them to the intended calendar dates first.

### 1. Create the miniature dataset

Run this setup once in a new, empty SQLite database. All records are fictional.

```sql
CREATE TABLE user_activity (
    user_id INTEGER,
    activity_date TEXT
);
INSERT INTO user_activity VALUES
    (1, '2026-01-01'), (1, '2026-01-01'),
    (1, '2026-01-08'), (1, '2026-01-08'),
    (2, '2026-01-01'), (2, '2026-01-07'),
    (3, '2025-12-31'), (3, '2026-01-01'),
    (3, '2026-01-08'),
    (4, '2026-01-01'), (4, '2026-01-09');
```

User 1 has duplicate rows on both relevant dates. User 2 returns a day early. User 3 was already active in December. User 4 returns a day late.

### 2. Calculate the rate

The first stage finds each user's first observed activity date. The cohort then includes only users first seen on January 1. The return-day set is deduplicated before the left join so each retained user counts once.

```sql
-- SQLite. Dates are validated ISO YYYY-MM-DD text.
WITH params AS (
    SELECT '2026-01-01' AS cohort_date
),
first_activity AS (
    SELECT user_id, MIN(activity_date) AS first_activity_date
    FROM user_activity
    WHERE user_id IS NOT NULL AND activity_date IS NOT NULL
    GROUP BY user_id
),
cohort AS (
    SELECT f.user_id
    FROM first_activity AS f
    CROSS JOIN params AS p
    WHERE f.first_activity_date = p.cohort_date
),
retained_users AS (
    SELECT DISTINCT a.user_id
    FROM user_activity AS a
    CROSS JOIN params AS p
    WHERE a.activity_date = date(p.cohort_date, '+7 days')
      AND a.user_id IS NOT NULL
)
SELECT
    COUNT(c.user_id) AS cohort_size,
    COUNT(r.user_id) AS retained_users,
    100.0 * COUNT(r.user_id) / NULLIF(COUNT(c.user_id), 0)
        AS retention_rate_pct
FROM cohort AS c
LEFT JOIN retained_users AS r ON r.user_id = c.user_id;
```

### 3. Check the output

| cohort_size | retained_users | retention_rate_pct |
| ---: | ---: | ---: |
| 3 | 1 | 33.333333333333336 |

The displayed precision above is the result returned by the verified SQLite run. Rounded to two decimals, retention is **33.33%**.

- The cohort is users **1, 2 and 4**. User 3 is excluded because their first observed activity is December 31.
- Only user **1** returns exactly on January 8. Their repeated rows do not increase the numerator.
- Users 2 and 4 remain in the denominator even though neither satisfies the exact return-day rule.

### What this demonstrates

Selecting all users active on January 1 answers a different question: it includes returning users such as user 3. Joining raw activity rows also risks multiplying counts. Start with the correct unit—unique cohort members—and preserve nonreturning members with a left join.

`NULLIF` makes an empty cohort explicit. If there are no cohort members, the counts are zero and the percentage is `NULL`, not 0%. Similarly, a short history cannot tell you whether an apparently new user actually joined earlier. State that limitation rather than silently calling this signup retention.

For performance, explain the grouping and join stages before proposing indexes. The execution plan and data distribution determine actual costs; the presence of a CTE does not guarantee that its result is materialized in memory.

**Primary references:** [SQLite date functions](https://www.sqlite.org/lang_datefunc.html), [NULLIF](https://www.sqlite.org/lang_corefunc.html#nullif), and [CTE behavior](https://www.sqlite.org/lang_with.html).

## Try a second worked exercise

[Choose a model threshold when scores tie at a hard review limit](ds-ml-interview-masterpack-threshold-ties.md). This free companion needs no account, software installation, private data or purchase. Predict the three-versus-five review result before reading the solution; use the full worked table to check your answer. It is a fictional arithmetic exercise, not a customer outcome.

## Free practice newsletter

[Practice Python sets with a fictional checkout log](https://israeldi.github.io/practice/python-data-science-exercises/#try-the-python-sets-exercise-on-this-page), or subscribe to [Python and SQL Practice Notes on LinkedIn](https://www.linkedin.com/newsletters/python-and-sql-practice-notes-7535889081625624576/).

## Optional: the complete interview pack

This free exercise is complete and can be used without signing up. If its approach is useful, the **Data Science & ML Interview Masterpack** is an optional **$79** purchase: [view the full pack](https://diego612.gumroad.com/l/rhbce?utm_source=github&utm_medium=organic&utm_campaign=masterpack-sql-preview).

The full pack contains **4 coding problems (2 SQLite and 2 pandas), 30 technical Q&A, 3 system-design cases, a take-home notebook and scripts, and behavioral guidance**. It is authored by Israel Diego Guerra with AI-assisted drafting and development. Purchasing is optional; it does not guarantee interview or hiring outcomes.
