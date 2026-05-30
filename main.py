import pandas as pd

file_path = 'Grocery_Inventory_and_Sales_Dataset.csv'

try:
    df = pd.read_csv(file_path)
    print("成功讀取資料檔案！\n")
except FileNotFoundError:
    print(f"錯誤：找不到檔案 '{file_path}'。")
    exit()

print("--- 作業結果 ---")

stock_col = [c for c in df.columns if 'stock' in c.lower() or 'quantity' in c.lower()][0]
price_col = [c for c in df.columns if 'price' in c.lower() or 'unit' in c.lower()][0]
product_col = [c for c in df.columns if 'product' in c.lower() or 'name' in c.lower()][0]
sales_col = [c for c in df.columns if 'sold' in c.lower() or 'sales' in c.lower()][0]

df[price_col] = df[price_col].astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False)
df[price_col] = pd.to_numeric(df[price_col], errors='coerce')

df[stock_col] = df[stock_col].astype(str).str.replace(',', '', regex=False)
df[stock_col] = pd.to_numeric(df[stock_col], errors='coerce')

df[sales_col] = df[sales_col].astype(str).str.replace(',', '', regex=False)
df[sales_col] = pd.to_numeric(df[sales_col], errors='coerce')

df = df.dropna(subset=[stock_col, price_col, sales_col])

df['Total_Inventory_Value'] = df[stock_col] * df[price_col]
print("(1) 每個商品的總庫存價值 (前五筆紀錄)：")
print(df[[product_col, stock_col, price_col, 'Total_Inventory_Value']].head())

print("-" * 50)

best_seller = df.groupby(product_col)[sales_col].sum().idxmax()
total_sales = df.groupby(product_col)[sales_col].sum().max()
print(f"(2) 最暢銷的商品是：【{best_seller}】，總銷量為：{int(total_sales)}")

print("-" * 50)

df['Revenue'] = df[sales_col] * df[price_col]
total_revenue = df['Revenue'].sum()
discounted_revenue = total_revenue * 0.9

print(f"原始總收入：{total_revenue:,.2f}")
print(f"(3) 9 折後的總收入為：{discounted_revenue:,.2f}")