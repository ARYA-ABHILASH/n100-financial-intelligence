-- =====================================================
-- N100 Financial Intelligence Platform
-- Exploratory SQL Queries
-- =====================================================

-- 1. Total Companies
SELECT COUNT(*) AS total_companies
FROM companies;

-- 2. Latest Sales by Company
SELECT company_id, year, sales
FROM profitandloss
ORDER BY sales DESC
LIMIT 20;

-- 3. Highest ROE
SELECT company_id, roe_calculated
FROM financial_ratios
ORDER BY roe_calculated DESC
LIMIT 20;

-- 4. Highest ROCE
SELECT company_id, roce_calculated
FROM financial_ratios
ORDER BY roce_calculated DESC
LIMIT 20;

-- 5. Companies with Negative Net Profit
SELECT company_id, year, net_profit
FROM profitandloss
WHERE net_profit < 0;

-- 6. Top Health Score
SELECT company_id, health_score
FROM financial_ratios
ORDER BY health_score DESC
LIMIT 20;

-- 7. Sector-wise Company Count
SELECT broad_sector, COUNT(*) AS companies
FROM sectors
GROUP BY broad_sector
ORDER BY companies DESC;

-- 8. Highest Debt Companies
SELECT company_id, borrowings
FROM balancesheet
ORDER BY borrowings DESC
LIMIT 20;

-- 9. Cash Flow Summary
SELECT company_id,
SUM(net_cash_flow) AS total_cashflow
FROM cashflow
GROUP BY company_id
ORDER BY total_cashflow DESC;

-- 10. Average Sales Per Year
SELECT year,
AVG(sales) AS average_sales
FROM profitandloss
GROUP BY year
ORDER BY year;