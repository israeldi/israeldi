-- Day-7 retention: free worked SQLite exercise
-- Israel Diego Guerra; prepared with AI assistance.
-- All records are fictional. Run once in a new, empty database.
-- Expected: cohort_size=3, retained_users=1, retention_rate_pct about 33.333333.
-- Full explanation: https://github.com/israeldi/israeldi/blob/main/ds-ml-interview-masterpack-free-preview.md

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
