import pandas as pd

# Exercise 1: Loops

num = [1,2,3,4,5]
result = []

for n in num:
    if n % 2 == 0: 
        result.append(n)

print(result)

# Exercise 2: Strings & Dictionaries

string1 = "mumbai_hub_2026"
parts = string1.split("_")

info = {"city": parts[0], "type": parts[1], "year": int(parts[2])}

print(info["city"].upper())
print(info["year"]+2)

# Exercise 3: Load & Inspect OList orders dataset

df = pd.read_csv("week1/data/olist_orders_dataset.csv")

print(df.shape)
print(df.columns.tolist())
print(df.isnull().sum())

print(df.head(3))

df["order_delivered_customer_date"] = pd.to_datetime(df["order_delivered_customer_date"])

df2018 = df[df["order_delivered_customer_date"].dt.year == 2018]

df_delivered = df2018[df2018["order_status"] == "delivered"]

df_delivered_month = df_delivered.groupby(df_delivered["order_delivered_customer_date"].dt.month).size()

print (df_delivered_month)

print(df["order_delivered_customer_date"].max())