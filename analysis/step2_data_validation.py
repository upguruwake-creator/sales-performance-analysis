
#load csv data

import pandas as pd
df=pd.read_csv("../data/sales_data.csv")
print("rows",df.shape[0])
print("columns",df.shape[1])

#basic schema check
print(df.info())

#find duplicate
dup_count=df.duplicated().sum()
print("Duplicate rows",dup_count)

#business rules validation
df["quantity"]=pd.to_numeric(df["quantity"],errors="coerce")
df["price"]=pd.to_numeric(df["price"],errors="coerce")
df["revenue"]=pd.to_numeric(df["revenue"],errors="coerce")


invalid_quantity=df[df["quantity"]<=0]

invalid_price=df[df["price"]<=0]

invalid_revenue=df[
    abs(df["revenue"]-(df["price"]*df["quantity"]))>1
    ]

df["order_date"]=pd.to_datetime(df["order_date"],errors="coerce")
                    
invalid_date=df[df["order_date"].isna()]

#summary

print("\nvalidation summary")
print("invalid quantity rows:",len(invalid_quantity))
print("invalid price rows:",len(invalid_price))
print("invalid revenue rows:",len(invalid_revenue))
print("invalid order date rows:",len(invalid_date))

#clean the data
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

df_clean=df.drop_duplicates()
df_clean=df_clean[
    (df_clean["quantity"]>0)&
    (df_clean["price"]>0)&
    ((df_clean["revenue"] - df_clean["quantity"] * df_clean["price"]).abs()<1 )&
    (~df_clean["order_date"].isna())
]

#before and after cleaning

print("\nRows before cleaning:",df.shape[0])
print("Rows after cleaning:",df_clean.shape[0])

print("duplicate rows:",dup_count)

print(df.dtypes)

#save to csv

df_clean.to_csv("../data/sales_data_clean.csv",index=False)

