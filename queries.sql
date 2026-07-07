1. Top 5 Fund Houses by AUM
SELECT fund_house,
SUM(aum_crore)
FROM scheme_performance
GROUP BY fund_house
ORDER BY SUM(aum_crore) DESC
LIMIT 5;

 2. Average NAV per Month
SELECT
strftime('%Y-%m',date),
AVG(nav)
FROM nav_history
GROUP BY strftime('%Y-%m',date);

 3. Transactions by State
SELECT
state,
COUNT(*)
FROM investor_transactions
GROUP BY state;

 4. Funds with Expense Ratio < 1%
SELECT
scheme_name,
expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct<1;

 5. SIP Transactions
SELECT COUNT(*)
FROM investor_transactions
WHERE transaction_type='SIP';

6. Transactions by Gender
SELECT gender,COUNT(*)
FROM investor_transactions
GROUP BY gender;

 7. Funds by Category
SELECT category,COUNT(*)
FROM fund_master
GROUP BY category;

8. Average Expense Ratio
SELECT AVG(expense_ratio_pct)
FROM scheme_performance;

9. Risk Grade Distribution
SELECT risk_grade,COUNT(*)
FROM scheme_performance
GROUP BY risk_grade;

 10. Top 5 Schemes by 5-Year Return
SELECT scheme_name,return_5yr_pct
FROM scheme_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;