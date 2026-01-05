import pandas as pd

df_clean=pd.read_csv("../data/sales_data_clean.csv",parse_dates=["order_date"])

#time feature

df_clean["year"]=df_clean["order_date"].dt.year
df_clean["month"]=df_clean["order_date"].dt.month
df_clean["month_name"]=df_clean["order_date"].dt.strftime("%b")
df_clean["quarter"]=df_clean["order_date"].dt.to_period("Q")

#core metrics

total_revenue=df_clean["revenue"].sum()
total_orders=df_clean["order_id"].nunique()
aov=total_revenue/total_orders

#monthly revenue

monthly_revenue=(
    df_clean.groupby(["year","month","month_name"])["revenue"].sum().reset_index().sort_values(["year","month"])
    )

monthly_revenue["mom_revenue_pct"]=monthly_revenue["revenue"].pct_change()*100

#save output

monthly_revenue.to_csv("../output/monthly_revenue.csv",index=False)

#product revenue

product_revenue=(
    df_clean.groupby("product")["revenue"].sum().sort_values(ascending=False).reset_index()
    )
product_revenue["contribution_pct"]=(
    product_revenue["revenue"]/total_revenue*100
    )
#save

product_revenue.to_csv("../output/product_revenue.csv",index=False)

#region revenue

region_revenue=(
    df_clean.groupby("region")["revenue"].sum().sort_values(ascending=False).reset_index()
    )

#save

region_revenue.to_csv("../output/region_revenue.csv",index=False)

#categorical revenue

category_revenue=(
    df_clean.groupby("category")["revenue"].sum().sort_values(ascending=False).reset_index()
    )
#save
category_revenue.to_csv("../output/category_revenue.csv",index=False)

