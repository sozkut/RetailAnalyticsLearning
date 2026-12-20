import pandas as pd
import sqlite3

conn = sqlite3.connect("database/superstore.db")

df = pd.read_sql(
    "SELECT ol.Sales," \
    "pr.[Product Name]," \
    "c.[Customer Name] " \
    "FROM orderLines ol " \
    "JOIN products pr ON ol.[Product ID] = pr.[Product ID] " \
    "JOIN orders o ON ol.[Order ID] = o.[Order ID] " \
    "JOIN customers c ON o.[Customer ID] = c.[Customer ID] ",
    conn
)

#Show total sales by Category.


sales_by_category_df = pd.read_sql('''
SELECT pr.Category,
SUM(ol.Sales) AS [Total Sales]
FROM orderLines ol
JOIN products pr ON ol.[Product ID] = pr.[Product ID]
GROUP BY pr.Category
ORDER BY [Total Sales] desc

''',conn
)

# TOP 5 Products By Sales

top_five_products = pd.read_sql('''
SELECT pr.[Product Name],
SUM(ol.Sales) AS [Total Sales]
FROM orderLines ol
JOIN products pr ON ol.[Product ID] = pr.[Product ID]
GROUP BY pr.[Product Name]
ORDER BY [Total Sales] desc
LIMIT 5

''',conn
)

#Sales by customer

sales_by_customer = pd.read_sql('''
SELECT cs.[Customer Name],
SUM(ol.Sales) AS [Total Sales]
FROM orderLines ol
JOIN orders ord ON ord.[Order ID] = ol.[Order ID]
JOIN customers cs ON cs.[Customer ID] = ord.[Customer ID]
GROUP BY cs.[Customer Name]
ORDER BY [Total Sales] desc
LIMIT 5

''',conn
)


#Sales by month

sales_by_month = pd.read_sql('''
SELECT CONCAT(strftime('%Y', [Order Date]),'-',strftime('%m', [Order Date])) AS [Year Month],
SUM(ol.Sales) AS [Total Sales]
FROM orderLines ol
JOIN orders ord ON ord.[Order ID] = ol.[Order ID]
GROUP BY [Year Month]
ORDER BY [Year Month] asc
LIMIT 15

''',conn
)

#TOP Categories per region

top_categories_by_region = pd.read_sql('''
SELECT *
FROM (
    SELECT
        ord.Region,
        pr.Category,
        SUM(ol.Sales) AS TotalSales,
        RANK() OVER (
            PARTITION BY ord.Region
            ORDER BY SUM(ol.Sales) DESC
        ) AS Rank
    FROM orderLines ol
    JOIN orders ord ON ol.[Order ID] = ord.[Order ID]
    JOIN products pr ON pr.[Product ID] = ol.[Product ID]
    GROUP BY ord.Region, pr.Category
)
WHERE Rank = 1

''',conn
)


#top 3 customers within each region by sales.

top_customers_by_region = pd.read_sql('''
SELECT *
FROM (
    SELECT
        ord.Region,
        cs.[Customer Name],
        SUM(ol.Sales) AS TotalSales,
        RANK() OVER (
            PARTITION BY ord.Region
            ORDER BY SUM(ol.Sales) DESC
        ) AS Rank
    FROM orderLines ol
    JOIN orders ord ON ol.[Order ID] = ord.[Order ID]
    JOIN customers cs ON cs.[Customer ID] = ord.[Customer ID]
    GROUP BY ord.Region, cs.[Customer Name]
)
WHERE Rank <= 3

''',conn
)

#Best sales month per region

sales_by_month_and_region = pd.read_sql('''
SELECT [Region],
[Year Month]
FROM
(
    SELECT ord.Region As [Region],
    CONCAT(strftime('%Y', [Order Date]),'-',strftime('%m', [Order Date])) AS [Year Month],
    RANK() OVER
    (
    PARTITION BY ord.Region
    ORDER BY SUM(ol.Sales) desc
    ) AS rank

FROM orderLines ol
JOIN orders ord ON ord.[Order ID] = ol.[Order ID]
GROUP BY [Year Month], Region
)
WHERE rank = 1

''',conn
)

#top-selling product in each category.

top_selling_product_by_category = pd.read_sql('''
SELECT *
FROM
(
SELECT pr.[Category],
pr.[Product Name],
SUM(ol.Sales) AS [Total Sales],
RANK() OVER
(
PARTITION BY pr.[Category]
ORDER BY SUM(ol.Sales) desc
) AS rank
FROM orderLines ol
JOIN products pr ON pr.[Product ID] = ol.[Product ID]
GROUP BY pr.Category, pr.[Product Name]
)
WHERE rank = 1

''', conn)


#top-selling sub-category within each category.

top_subcategory_by_category = pd.read_sql('''
SELECT Category,
SubCategory,
[Total Sales]
FROM
(
SELECT pr.Category AS Category,
pr.[Sub-Category] AS SubCategory,
SUM(ol.Sales) AS [Total Sales],
RANK() OVER
(
PARTITION BY pr.Category
ORDER BY SUM(ol.Sales) desc
) AS rank
FROM orderLines ol
JOIN products pr ON pr.[Product ID] = ol.[Product ID]
GROUP BY pr.Category, pr.[Sub-Category]
)
WHERE rank = 1
''',conn)



#running total for company

# running_total = pd.read_sql('''
# SELECT [Year Month],
# [Total Sales],
# SUM([Total Sales]) OVER(
# ORDER BY [Year Month] ASC
# ) AS [Running Total]

# FROM

# (SELECT CONCAT(strftime('%Y', ord.[Order Date]),'-',strftime('%m', ord.[Order Date])) AS [Year Month],
# SUM(ol.Sales) AS [Total Sales]
# FROM orderLines ol
# JOIN orders ord ON ol.[Order ID] = ord.[Order ID]
# GROUP BY [Year Month])
# ''',conn
# )


running_total = pd.read_sql('''
SELECT CONCAT(strftime('%Y', ord.[Order Date]),'-',strftime('%m', ord.[Order Date])) AS [Year Month],
SUM(ol.Sales) AS [Total Sales],
SUM(SUM(ol.Sales)) OVER(
ORDER BY CONCAT(strftime('%Y', ord.[Order Date]),'-',strftime('%m', ord.[Order Date])) ASC
) AS [Running Total]
FROM orderLines ol
JOIN orders ord ON ol.[Order ID] = ord.[Order ID]
GROUP BY CONCAT(strftime('%Y', ord.[Order Date]),'-',strftime('%m', ord.[Order Date]))
''',conn
)

#Running total per region

running_total_by_region = pd.read_sql('''
SELECT [Region],
[Year Month],
[Total Sales],
SUM([Total Sales]) OVER(
PARTITION BY [Region]
ORDER BY [Year Month] ASC) AS [Running Total]
FROM
(
SELECT ord.[Region] AS [Region],
CONCAT(strftime('%Y', ord.[Order Date]),'-',strftime('%m', ord.[Order Date])) AS [Year Month],
SUM(ol.Sales) AS [Total Sales]
FROM orderLines ol
JOIN orders ord ON ol.[Order ID] = ord.[Order ID]
GROUP BY CONCAT(strftime('%Y', ord.[Order Date]),'-',strftime('%m', ord.[Order Date])),ord.[Region]
)
ORDER BY [Region],[Year Month] ASC
''',conn)


# Customer sales info (name,total sales, average sales of segment, difference from segment)

customer_sales_info = pd.read_sql('''
SELECT [Segment],
[Customer],
[Total Sales],
AVG([Total Sales]) OVER(
PARTITION BY [Segment]) AS [SegmentAvg],
[Total Sales] - AVG([Total Sales]) OVER(
PARTITION BY [Segment])  AS [Difference]

FROM

(
SELECT c.[Segment] AS [Segment],
c.[Customer Name] AS [Customer],
SUM(ol.Sales) AS [Total Sales]
FROM orderLines ol
JOIN orders ord ON ol.[Order ID] = ord.[Order ID]
JOIN customers c ON ord.[Customer ID] = c.[Customer ID]
GROUP BY c.[Customer Name],c.[Segment]
)

''',conn
)


# Customer sales info2 (name,total sales, percentage contribution to their segment)

customer_segment_contribution = pd.read_sql(
'''
SELECT [Segment],
[Customer],
[Total Sales],
SUM([Total Sales]) OVER(
PARTITION BY [Segment]
) AS [Segment Sales],
ROUND(
([Total Sales]*100)/(SUM([Total Sales]) OVER (PARTITION BY [Segment])),2
) AS [% Contribution]

FROM

(
SELECT c.[Segment] AS [Segment],
c.[Customer Name] AS [Customer],
SUM(ol.Sales) AS [Total Sales]
FROM orderLines ol
JOIN orders ord ON ord.[Order ID] = ol.[Order ID]
JOIN customers c ON c.[Customer ID] = ord.[Customer ID]
GROUP BY c.[Segment], c.[Customer Name]
)
''',conn
)


# Customer sales info3 (name,total sales, rank within segment, total customers in segment)

customer_segment_rank = pd.read_sql('''
SELECT Segment,
Customer,
[Total Sales],
Rank,
COUNT(*) OVER (PARTITION BY Segment) AS [Customers In Segment]

FROM

(
SELECT c.Segment AS Segment,
c.[Customer Name] AS Customer,
SUM(ol.Sales) AS [Total Sales],
RANK() OVER(
PARTITION BY c.Segment
ORDER BY SUM(ol.Sales) DESC) AS Rank
FROM orderLines ol
JOIN orders ord ON ord.[Order ID] = ol.[Order ID]
JOIN customers c ON c.[Customer ID] = ord.[Customer ID]
GROUP BY c.Segment,c.[Customer Name]
)

''',conn)

#Better customer comparison. Segment, Customer, Total Sales, Total Sales of one better customer

better_customer_comparison = pd.read_sql('''

SELECT c.Segment AS Segment,
c.[Customer Name] AS Customer,
SUM(ol.Sales) AS [Total Sales],
LAG(SUM(ol.Sales),1) OVER 
(
PARTITION BY Segment
ORDER BY sum(ol.Sales) DESC
) AS [Better Customer Sales]

FROM

orderLines ol
JOIN orders ord ON ord.[Order ID] = ol.[Order ID]
JOIN customers c ON c.[Customer ID] = ord.[Customer ID]

GROUP BY c.Segment,c.[Customer Name]

''',conn)


print(better_customer_comparison)

