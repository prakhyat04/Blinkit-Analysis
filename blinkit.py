import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Category": ["Fruits", "Fruits", "Dairy", "Dairy", "Snacks", "Snacks", "Beverages", "Beverages"],
    "Item": ["Apple", "Banana", "Milk", "Cheese", "Chips", "Biscuits", "Cola", "Juice"],
    "Sales": [120, 90, 200, 150, 300, 250, 180, 220],
    "Orders": [30, 25, 40, 35, 80, 70, 60, 65]
}

df = pd.DataFrame(data)

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure()
category_sales.plot(kind="bar")
plt.title("Category-wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.show()

plt.figure()
plt.pie(category_sales, labels=category_sales.index, autopct="%1.1f%%")
plt.title("Sales Distribution")
plt.show()

top_items = df.sort_values(by="Sales", ascending=False)

plt.figure()
plt.bar(top_items["Item"], top_items["Sales"])
plt.xticks(rotation=45)
plt.title("Top Items")
plt.show()

plt.figure()
plt.scatter(df["Orders"], df["Sales"])
plt.title("Orders vs Sales")
plt.xlabel("Orders")
plt.ylabel("Sales")
plt.show()