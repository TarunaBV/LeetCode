DELETE FROM Person
WHERE id in (
    SELECT id
    FROM(
        SELECT id,
        ROW_NUMBER() OVER (PARTITION BY email ORDER BY id) AS rn
        FROM Person
    )t
    WHERE rn > 1
)