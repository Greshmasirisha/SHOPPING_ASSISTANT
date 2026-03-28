import pandas as pd

data = pd.read_csv("products.csv")

def recommend_products(category=None, budget=None, brand=None):
    df = data.copy()

    if category:
        df = df[df["category"].str.contains(category, case=False)]

    if brand:
        df = df[df["brand"].str.contains(brand, case=False)]

    if budget:
        df = df[df["price"] <= int(budget)]

    if df.empty:
        return "Sorry 😕 No products found for your preference."

    result = ""
    for _, row in df.iterrows():
        result += f"🛍 {row['name']} ({row['brand']}) - ₹{row['price']}\n"

    return result
