import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

# Generate 1000 transactions
transactions = []
start_date = datetime(2025, 5, 1, 8, 0, 0)

for i in range(1000):
    # Random timestamp across 7 days, between 8 AM and 8 PM
    days_offset = np.random.randint(0, 7)
    hours_offset = np.random.randint(8, 21)
    minutes_offset = np.random.choice([0, 15, 30, 45])
    timestamp = start_date + timedelta(days=days_offset, hours=hours_offset, minutes=minutes_offset)
    
    store = np.random.choice(['Downtown', 'Uptown', 'Westside'])
    product = np.random.choice([
        'Latte', 'Cappuccino', 'Americano', 'Mocha', 
        'Croissant', 'Muffin', 'Bagel', 'Sandwich'
    ], p=[0.25, 0.15, 0.10, 0.10, 0.10, 0.10, 0.10, 0.10])
    
    quantity = np.random.randint(1, 4)
    price = {
        'Latte': 4.50, 'Cappuccino': 4.50, 'Americano': 3.50, 'Mocha': 5.00,
        'Croissant': 3.00, 'Muffin': 2.50, 'Bagel': 3.50, 'Sandwich': 6.50
    }[product]
    
    # Introduce data errors
    if np.random.random() < 0.05:  # 5% missing customer_id
        customer_id = None
    else:
        customer_id = np.random.randint(1000, 2000)
    
    if np.random.random() < 0.03:  # 3% negative quantity
        quantity = -quantity
    
    if np.random.random() < 0.04:  # 4% price typo (too low or too high)
        price = price * np.random.choice([0.1, 0.5, 10, 20])
    
    transactions.append({
        'transaction_id': i + 1,
        'timestamp': timestamp,
        'store_location': store,
        'product_name': product,
        'quantity': quantity,
        'price': price,
        'customer_id': customer_id
    })

df = pd.DataFrame(transactions)

# Add duplicate rows (2%)
duplicate_indices = np.random.choice(df.index, size=int(0.02 * len(df)), replace=False)
df_duplicates = pd.concat([df, df.loc[duplicate_indices]], ignore_index=True)

# Shuffle rows
df_final = df_duplicates.sample(frac=1, random_state=42).reset_index(drop=True)

# Save to CSV
df_final.to_csv('coffee_shop_sales_raw.csv', index=False)
print("✅ File 'coffee_shop_sales_raw.csv' created with 1020ish rows (including duplicates)")
print(f"Shape: {df_final.shape}")