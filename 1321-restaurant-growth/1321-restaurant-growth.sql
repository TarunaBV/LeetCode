WITH daily AS(
    SELECT visited_on,
        SUM(amount) AS daily_amt
    FROM Customer
    GROUP BY visited_on
),

weekly AS(
    SELECT visited_on,
    SUM(daily_amt) OVER (
        ORDER BY visited_on
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS weekly_amt,
    ROW_NUMBER() OVER (ORDER BY visited_on) AS week
    FROM daily
) 

SELECT visited_on,
    weekly_amt AS amount,
    ROUND(weekly_amt/7.0, 2) AS average_amount
FROM weekly
WHERE week >= 7
ORDER BY visited_on;
