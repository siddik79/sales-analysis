import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = r"C:\Users\siddhik\Desktop\sales-analysis\data\sales.csv"
REPORTS = ROOT / 'reports'
REPORTS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
df['sales'] = df['quantity'] * df['price']

total_sales = df['sales'].sum()
best_product = df.groupby('product')['sales'].sum().idxmax()

print("Total Sales:", total_sales)
print("Best Selling Product:", best_product)

df.to_csv(REPORTS / 'processed.csv', index=False)

plt.bar(df['product'], df['sales'])
plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("Sales by Product")
plt.tight_layout()
plt.savefig(REPORTS / 'sales_chart.png')
