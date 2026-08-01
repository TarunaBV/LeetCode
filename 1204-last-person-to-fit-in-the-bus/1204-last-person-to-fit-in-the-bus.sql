SELECT person_name
FROM (
    SELECT person_name,turn,
    SUM(weight) OVER (ORDER BY turn) AS s
    FROM Queue
) t
WHERE s <= 1000
ORDER BY turn DESC
LIMIT 1;