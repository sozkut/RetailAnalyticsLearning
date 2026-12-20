import sqlite3
import pandas as pd
import plotly.express as px

DB_PATH = "database/superstore.db"

def get_connection():
    return sqlite3.connect(DB_PATH)


def get_total_sales():
    conn = get_connection()
    query = '''
    SELECT SUM(Sales) As TotalSales
    FROM orderLines
    '''

    value = pd.read_sql(query,conn).iloc[0]["TotalSales"]

    conn.close()

    return value


def get_customer_count():
    conn = get_connection()
    query = '''
    SELECT COUNT(*) AS customerCount
    FROM customers
    '''

    value = pd.read_sql(query,conn).iloc[0]["customerCount"]

    conn.close()

    return value


def get_product_count():
    conn = get_connection()
    query = '''
    SELECT COUNT(*) AS productCount
    FROM products
    '''

    value = pd.read_sql(query,conn).iloc[0]["productCount"]

    conn.close()

    return value

def get_AOV():
    conn= get_connection()
    query = '''
    SELECT SUM(Sales)/COUNT(DISTINCT[Order ID]) AS AOV
    FROM orderLines
    '''

    value = pd.read_sql(query,conn).iloc[0]["AOV"]

    conn.close()

    return value


def build_sales_trend_chart():
    conn = get_connection()
    query = """
        SELECT
            CONCAT(
                strftime('%Y', ord.[Order Date]),
                '-',
                strftime('%m', ord.[Order Date])
            ) AS [Year Month],
            SUM(ol.Sales) AS [Total Sales]
        FROM orderLines ol
        JOIN orders ord
            ON ord.[Order ID] = ol.[Order ID]
        GROUP BY [Year Month]
        ORDER BY [Year Month]
        """


    df = pd.read_sql(query,conn)

    conn.close()

    fig = px.line(
        df,
        x="Year Month",
        y="Total Sales",
        title = "Sales Trend"
    )

    fig.update_layout(
        paper_bgcolor="#2F3E36",
        plot_bgcolor="#2F3E36",
        font=dict(
            family="Segoe UI",
            color="#E8ECE8"
        )
    )

    fig.update_traces(
        line_color = "#39FF14",
        line_width = 3
    )

    fig.update_xaxes(
        gridcolor="#4A5C50"
    )

    fig.update_yaxes(
        gridcolor="#4A5C50"
    )

    return fig



def build_sales_by_region_chart():
    conn = get_connection()
    query = """
        SELECT ord.region,
        SUM(ol.Sales) AS totalSales
        FROM orderLines ol
        JOIN orders ord ON ord.[Order ID] = ol.[Order ID]
        GROUP BY ord.region
        ORDER BY SUM(ol.Sales) DESC
        """


    df = pd.read_sql(query,conn)

    conn.close()

    fig = px.bar(
    df,
    x="totalSales",
    y="region",
    orientation="h",
    title = "Sales By Region"
    )

    fig.update_layout(
        paper_bgcolor="#2F3E36",
        plot_bgcolor="#2F3E36",
        font=dict(
            family="Segoe UI",
            color="#E8ECE8"
        )
    )

    fig.update_traces(
        marker_color="#39FF14",
        marker_line_color="#2F3E36",
        marker_line_width=1
    )



    fig.update_yaxes(
        autorange="reversed",
        gridcolor="#4A5C50")

    fig.update_xaxes(
    gridcolor="#4A5C50")

    return fig



def build_sales_by_category_chart():
    conn = get_connection()
    query = """
        SELECT p.Category,
        SUM(ol.Sales) AS totalSales
        FROM orderLines ol
        JOIN products p ON p.[Product ID] = ol.[Product ID]
        GROUP BY p.Category
        ORDER BY SUM(ol.Sales) DESC
        """


    df = pd.read_sql(query,conn)

    conn.close()

    fig = px.pie(
    df,
    name = "Category",
    values = "totalSales",
    hole = 0.5,
    title = "Sales By Category"
    )

    fig.update_layout(
        paper_bgcolor="#2F3E36",
        plot_bgcolor="#2F3E36",
        font=dict(
            family="Segoe UI",
            color="#E8ECE8"
        )
    )

    fig.update_traces(
        marker_color="#39FF14",
        marker_line_color="#2F3E36",
        marker_line_width=1
    )



    fig.update_yaxes(
        autorange="reversed",
        gridcolor="#4A5C50")

    fig.update_xaxes(
    gridcolor="#4A5C50")

    return fig