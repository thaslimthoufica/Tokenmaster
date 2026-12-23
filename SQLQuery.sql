USE TokenMaster;
GO
WITH c AS (
    SELECT feature, COUNT(*) AS calls, SUM(cost_usd) AS cost
    FROM requests
    GROUP BY feature
),
r AS (
    SELECT feature, SUM(revenue_usd) AS revenue
    FROM revenue
    GROUP BY feature
)
SELECT c.feature, c.calls, c.cost, r.revenue,
       r.revenue - c.cost AS net,
       ROUND(CAST(r.revenue - c.cost AS FLOAT) / CAST(c.cost AS FLOAT), 2) AS roi
FROM c
JOIN r ON c.feature = r.feature
ORDER BY roi DESC;