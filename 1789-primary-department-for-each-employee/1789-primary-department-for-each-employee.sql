SELECT employee_id,department_id
FROM(
    SELECT employee_id, department_id,
    ROW_NUMBER() OVER(PARTITION BY employee_id ORDER BY primary_flag) AS rn
    FROM Employee
)t
WHERE rn = 1;