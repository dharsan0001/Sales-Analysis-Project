
CREATE DATABASE SalesTrendDB;
use  SalesTrendDB;
--total sales
SELECT TOP 10 * FROM Sheet1$;
SELECT SUM(Sales) AS TotalSales
FROM Sheet1$;
--total profit
SELECT SUM(Profit) AS TotalProfit
FROM Sheet1$;
--region sales
SELECT Region,
       SUM(Sales) AS RegionSales
FROM Sheet1$
GROUP BY Region
ORDER BY RegionSales DESC;
--order placed
SELECT 
    MONTH(OrderDate) AS Month,
    SUM(Sales) AS MonthlySales
FROM Sheet1$
GROUP BY MONTH(OrderDate)
ORDER BY Month;
--total sales
SELECT Category,
       SUM(Sales) AS TotalSales,
       SUM(Profit) AS TotalProfit
FROM Sheet1$
GROUP BY Category;




;



