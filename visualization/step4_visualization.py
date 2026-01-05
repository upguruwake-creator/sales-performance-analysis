import pandas as pd
import matplotlib.pyplot as plt

monthly=pd.read_csv("../output/monthly_revenue.csv")
product=pd.read_csv("../output/product_revenue.csv")
category=pd.read_csv("../output/category_revenue.csv")
region=pd.read_csv("../output/region_revenue.csv")

#plt monthly revenue trend

plt.figure()
plt.plot(monthly["month_name"],monthly["revenue"])
plt.title("Monthly revenue trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.show()

#month over month growth

plt.figure()
plt.bar(monthly["month_name"],monthly["mom_revenue_pct"])
plt.title("Month over month growth(%)")
plt.xlabel("Month")
plt.ylabel("Growth(%)")
plt.show()

#top 5 product

top_products=product.head(5)
plt.figure()
plt.bar(top_products["product"],top_products["revenue"])
plt.title("Top 5 products")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.show()

#revenue by region

plt.figure()
plt.bar(region["region"],region["revenue"])
plt.title("Revenue by region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.show()

#category contribution

plt.figure()
plt.pie(
    category["revenue"],
    labels=category["category"],
    autopct="%1.1f%%"
)
plt.title("Revenue shared by every Category")
plt.show()
