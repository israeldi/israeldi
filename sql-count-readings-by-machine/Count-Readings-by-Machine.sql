WITH machines (machine_id) AS (
    VALUES ('A'), ('B'), ('C')
), readings (reading_id, machine_id, measurement) AS (
    VALUES (101, 'A', 12.5), (102, 'A', NULL), (103, 'B', 8.4)
)
SELECT m.machine_id,
       COUNT(*) AS joined_rows,
       COUNT(r.reading_id) AS recorded_readings,
       COUNT(r.measurement) AS measured_values
FROM machines AS m
LEFT JOIN readings AS r ON r.machine_id = m.machine_id
GROUP BY m.machine_id
ORDER BY m.machine_id;
