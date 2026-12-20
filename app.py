from dash import Dash, html, dcc
import plotly.express as px
import pandas as pd

from analytics import (
    get_total_sales,
    get_customer_count,
    get_product_count,
    get_AOV,
    build_sales_trend_chart
)

total_sales = get_total_sales()
customer_count = get_customer_count()
product_count = get_product_count()
average_order_value = get_AOV()
sales_fig = build_sales_trend_chart()


app = Dash(__name__)

app.layout = html.Div([

    html.H1("Retail Analytics Dashboard",className="dashboard-header"),

    html.Div([

        html.Div([
            html.H4("Total Sales",className="kpi-title"),
            html.H2(f"£{total_sales:,.0f}",className="kpi-value")],
            className="kpi-card"
                    ),

        html.Div([
            html.H4("Customers",className="kpi-title"),
            html.H2(f"{customer_count:,.0f}",className="kpi-value")],
            className="kpi-card"
                    ),

        html.Div([
            html.H4("Products",className="kpi-title"),
            html.H2(f"{product_count:,.0f}",className="kpi-value")],
            className="kpi-card"
                    ),

        html.Div([
            html.H4("AOV",className="kpi-title"),
            html.H2(f"£{average_order_value:,.0f}",className="kpi-value")],
            className="kpi-card"
                    )

    ],
    className="kpi-row"
    ),


    html.Div(
        [
            html.H3("Sales Trend",style={"textAlign":"center"}),
            dcc.Graph(figure = sales_fig)
        ],

        style = {
                "marginTop": "20px",
                "borderRadius": "10px",
                "height": "400px",
                "padding": "10px"
        }

    )

])


if __name__ == "__main__":
    app.run(debug = True)