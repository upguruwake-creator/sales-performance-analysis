import pandas as pd
import numpy as np
import random
from datetime import datetime,timedelta
import os

np.random.seed(42)

#configuration

num_rows=5000
start_date=datetime(2024,1,1)
end_date=datetime(2024,12,31)

products = {
    "Electronics": {
        "Laptop": 75000,
        "Smartphone": 40000,
        "Headphones": 3000
    },
    "Furniture": {
        "Office Chair": 12000,
        "Desk": 20000,
        "Bookshelf": 9000
    },
    "Accessories": {
        "Backpack": 2500,
        "Mouse": 1200,
        "Keyboard": 1800
    }
}

regions=["North", "South", "East", "West"]

region_weight=[0.35, 0.25, 0.15, 0.25]

data=[]

for i in range(num_rows):
    category=random.choice(list(products.keys()))
    product=random.choice(list(products[category].keys()))
    base_price=products[category][product]

    price=round(np.random.normal(base_price,base_price*0.1),2)
    price=max(price,100)

    quantity=np.random.randint(1,8 if category=="Electronics" else 20)

    order_date=start_date+timedelta(
        days=random.randint(0,(end_date-start_date).days)
        )
    region=random.choices(regions,weights=region_weight)[0]

    revenue=round(price*quantity,2)

    data.append({
        "order_id":f"ORD-{100000+i}",
        "order_date": order_date.date(),
        "product": product,
        "category": category,
        "region": region,
        "quantity": quantity,
        "price": price,
        "revenue": revenue
    })

df=pd.DataFrame(data)

# intro to duplicates

df=pd.concat([df,df.sample(50)],ignore_index=True)

#save
os.makedirs("data",exist_ok=True)

df.to_csv("data/sales_data.csv", index=False)

print("Synthetic enterprise sales dataset created successfully.")
print(df.head())
