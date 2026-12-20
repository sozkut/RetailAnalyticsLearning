import pandas as pd

df = pd.read_csv("data/train.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"],format="%d/%m/%Y")

sales_by_region = df.groupby("Region")["Sales"].sum()

#Show sales by region sorted from highest sales to lowest sales.

sales_by_region_ranked = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

#sales grouped by region and category
grouped_reg_cat = df.groupby(["Region","Category"])["Sales"].sum()

#top 10 products by sales

top_ten_products = df.groupby("Product Name")["Sales"].sum().reset_index().sort_values(by="Sales",ascending=False).head(10)


#furniture sales

furniture_sales_by_region = df[df["Category"]=="Furniture"].groupby("Region")["Sales"].sum()

no_of_records_per_region = df.value_counts("Region")

#Furniture sales in west

furniture_sales_west = df[(df["Category"] == "Furniture") & (df["Region"] == "West")]["Sales"].sum()


#average sales per order.
average_sales_per_order = df["Sales"].sum()/df["Order ID"].nunique()


#top_selling_category
top_selling_category = df.groupby("Category")["Sales"].sum().idxmax()

#top 5 categories by sales
top_five = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(5).index

#number of distinct products in each category
distinct_products_by_category = df.groupby("Category")["Product ID"].nunique()

#Average sales by region
average_sales_by_region = df.groupby("Region")["Sales"].mean()

#total and average sales by region
total_and_average_sales_region = df.groupby("Region")["Sales"].agg(['sum','mean'])

#percentage of total sales by region
sales_by_region_stats = df.groupby("Region")["Sales"].agg(['sum','mean']).reset_index()
sales_by_region_stats["% Contribution"] = (sales_by_region_stats["sum"]/sales_by_region_stats["sum"].sum())*100
sales_by_region_stats = sales_by_region_stats.rename(columns = 
                                                     {"sum" : "Total Sales",
                                                      "mean" : "Average Sales"})

for col in ["Total Sales","Average Sales"]:
    sales_by_region_stats[col] = (sales_by_region_stats[col].map('{:,.2f}'.format))

sales_by_region_stats["% Contribution"] = (sales_by_region_stats["% Contribution"].map('{:.2f}%'.format))


#top sub-category per category
#top_sub_categories = df.groupby(["Category","Sub-Category"])["Sales"].idxmax()
top_sub_categories = df.groupby(["Category","Sub-Category"])["Sales"].sum().reset_index()

top_sub_categories["Rank"] = (top_sub_categories.groupby("Category")["Sales"].rank(ascending=False))

top_sub_categories = top_sub_categories[top_sub_categories["Rank"]<=3]

top_sub_categories = top_sub_categories.sort_values(["Category","Rank"])

#top 3 products in west
west_product_ranking = df[df["Region"] == "West"]
west_product_ranking = west_product_ranking.groupby("Product ID")["Sales"].sum().sort_values(ascending=False).head(3).reset_index()

#Show the top 3 products in each region.
top_three_per_region = df.groupby(["Region","Product ID"])["Sales"].sum().reset_index()
top_three_per_region["Rank"] = (top_three_per_region.groupby("Region")["Sales"].rank(ascending=False))
top_three_per_region = top_three_per_region[top_three_per_region["Rank"]<=3]
top_three_per_region = top_three_per_region.sort_values(["Region","Rank"])

#Show the best sales month for each region.
df["yearmonth"] = df["Order Date"].dt.to_period("M")
best_month_by_region = df.groupby(["Region","yearmonth"])["Sales"].sum().reset_index()
best_month_by_region["Rank"] = (best_month_by_region.groupby("Region")["Sales"].rank(ascending=False))
best_month_by_region = best_month_by_region[best_month_by_region["Rank"]==1]


print(best_month_by_region)


