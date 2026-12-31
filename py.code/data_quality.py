
import pandas as pd

# Load Dataset V2
df = pd.read_csv("data/synthetic_orders_v2.csv")

print("=" * 50)
print("DATA QUALITY ASSESSMENT - DATASET V2")
print("=" * 50)

# 1. Dataset Dimensions
print("\n1. Dataset Dimensions")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Missing Values
print("\n2. Missing Values")
print(df.isnull().sum())
print("Total missing values:", df.isnull().sum().sum())

# 3. Duplicate Records
print("\n3. Duplicate Records")
print("Duplicate rows:", df.duplicated().sum())
print("Duplicate order IDs:", df["order_id"].duplicated().sum())

# 4. Numeric Summary
print("\n4. Numeric Summary")
print(df.describe().round(2))

# 5. Logical Validation
print("\n5. Logical Validation")

checks = {
    "Negative distance": (df["distance_km"] < 0).sum(),
    "Negative total cost": (df["total_cost"] < 0).sum(),
    "Invalid batch size": (~df["batch_size"].isin([1, 2, 3, 4])).sum(),
    "Invalid item count": (df["item_count"] < 1).sum(),
    "Invalid order type": (~df["order_type"].isin(["Single-item", "Multi-item"])).sum(),
    "Invalid urgency class": (~df["urgency_class"].isin(["Express", "Standard"])).sum(),
    "Invalid service type": (~df["service_type"].isin(["Express", "Standard"])).sum(),
    "Invalid promise flag": (~df["promise_met_flag"].isin([0, 1])).sum(),
    "Invalid DT60 flag": (~df["dt60_flag"].isin([0, 1])).sum(),
    "Invalid TT60 flag": (~df["tt60_flag"].isin([0, 1])).sum(),
    "Invalid Hyper Delay flag": (~df["hyper_delay_flag"].isin([0, 1])).sum(),
    "Invalid fleet utilization": ((df["fleet_utilization"] < 0.05) | (df["fleet_utilization"] > 1.80)).sum(),    "Invalid traffic index": (df["traffic_index"] <= 0).sum(),
    "Invalid delivery time": (df["actual_delivery_minutes"] < 0).sum(),
    "Invalid promised time": (df["promised_delivery_minutes"] <= 0).sum()
}

for check, count in checks.items():
    print(f"{check}: {count}")

# 6. KPI Summary
print("\n6. BASELINE KPIs")

print("Average cost per order:",
      round(df["total_cost"].mean(), 2), "Toman")

print("DT60:",
      round(df["dt60_flag"].mean() * 100, 2), "%")

print("TT60:",
      round(df["tt60_flag"].mean() * 100, 2), "%")

print("Hyper Delay:",
      round(df["hyper_delay_flag"].mean() * 100, 2), "%")

print("Promise Met:",
      round(df["promise_met_flag"].mean() * 100, 2), "%")

# 7. New V2 Variables
print("\n7. DATASET V2 ANALYSIS")

print("\nOrder Type Distribution (%)")
print(df["order_type"].value_counts(normalize=True).mul(100).round(2))

print("\nUrgency Distribution (%)")
print(df["urgency_class"].value_counts(normalize=True).mul(100).round(2))

print("\nPromise Met by Service Type (%)")
print(
    df.groupby("service_type")["promise_met_flag"]
    .mean().mul(100).round(2)
)

print("\nAverage Delivery Time by Service Type")
print(
    df.groupby("service_type")["actual_delivery_minutes"]
    .mean().round(2)
)

print("\nAverage Fleet Utilization (%)")
print(round(df["fleet_utilization"].mean() * 100, 2))

print("\nDATA QUALITY ASSESSMENT COMPLETED")
