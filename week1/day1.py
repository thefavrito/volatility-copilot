
# Exercise 1: predict output BEFORE running
x = 7
y = "3"
print(x + int(y))
print(str(x) + y)

nums = [2, 5, 8, 11]
for n in nums:
    if n % 2 == 0:
        print("E", n)
    else:
        print("O", n)

# Exercise 2: functions + lists
def square_if_even(n):
    if n % 2 == 0:
        return n * n
    return n

values = [1, 2, 3, 4, 5, 6]
result = []

for v in values:
    result.append(square_if_even(v))

print(result)
print(sum(result))

# Exercise 3: strings + dictionary
text = "delhivery_ops_2026"

parts = text.split("_")
info = {
    "company": parts[0],
    "team": parts[1],
    "year": int(parts[2]),
}

print(parts)
print(info)
print(info["company"].upper())
print(info["year"] + 1)

# Exercise 4: Practice
s = "ops_team"
d = {"a": 10, "b": 5}

print(s.split("_"))
print(s.replace("ops", "network"))
print(d["a"] + d["b"])
d["c"] = d["a"] - d["b"]
print(d)

# Exercise 5: Importing csv file

import pandas as pd

df = pd.read_csv("data/olist_orders_dataset.csv")
print(df.shape)
print(df.columns.tolist())
print(df.isnull().sum())
print(df.head(10))
