import pandas as pd
import sqlite3

df = pd.read_csv("data/train.csv")

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%d/%m/%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%d/%m/%Y"
)

conn = sqlite3.connect("superstore.db")


#Creating data frames
products = df[["Product ID","Product Name","Category","Sub-Category"]].drop_duplicates()

customers = df[["Customer ID","Customer Name","Segment"]].drop_duplicates()

orders = df[["Order ID","Order Date","Ship Date","Ship Mode","Customer ID","Postal Code","Country","City","State","Region"]].drop_duplicates()

order_lines = df[["Row ID","Order ID","Product ID","Sales"]].drop_duplicates()

#creating tables in db
products.to_sql("products",
                conn,
                if_exists="replace",
                    index=False
                )

customers.to_sql("customers",
                conn,
                if_exists="replace",
                    index=False
                )

orders.to_sql("orders",
                conn,
                if_exists="replace",
                    index=False
                )

order_lines.to_sql("orderLines",
                conn,
                if_exists="replace",
                    index=False
                )


conn.close()

print("Database created successfully")