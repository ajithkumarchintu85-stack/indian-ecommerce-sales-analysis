-- Indian E-Commerce (Diwali) Sales Analysis - 5 business queries
-- Table: sales (loaded from the cleaned Diwali Sales dataset)

-- Q1_total_sales_and_orders
SELECT ROUND(SUM(Amount), 2) AS total_sales, SUM(Orders) AS total_orders
FROM sales;

-- Q2_top5_states_by_sales
SELECT State, ROUND(SUM(Amount), 2) AS sales
FROM sales
GROUP BY State
ORDER BY sales DESC
LIMIT 5;

-- Q3_top5_categories_by_sales
SELECT Product_Category, ROUND(SUM(Amount), 2) AS sales
FROM sales
GROUP BY Product_Category
ORDER BY sales DESC
LIMIT 5;

-- Q4_sales_by_gender
SELECT Gender, ROUND(SUM(Amount), 2) AS sales, SUM(Orders) AS orders
FROM sales
GROUP BY Gender
ORDER BY sales DESC;

-- Q5_sales_by_age_group
SELECT "Age Group" AS age_group, ROUND(SUM(Amount), 2) AS sales
FROM sales
GROUP BY "Age Group"
ORDER BY sales DESC;

