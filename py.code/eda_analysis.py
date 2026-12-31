
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
df = pd.read_csv("data/synthetic_orders_v2.csv")

Path("outputs").mkdir(exist_ok=True)

print("=" * 50)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# 1. Cost structure
print("\n1. COST STRUCTURE")

cost_columns = [
    "biker_cost",
    "incentive_cost",
    "operational_cost"
]

cost_summary = df[cost_columns].mean().round(2)
cost_summary["total_cost"] = df["total_cost"].mean().round(2)

print(cost_summary)

cost_share = (
    df[cost_columns].mean() /
    df["total_cost"].mean() * 100
).round(2)

print("\nCost Share (%):")
print(cost_share)

# 2. Cost by zone
print("\n2. COST BY ZONE")

zone_analysis = df.groupby("zone").agg(
    orders=("order_id", "count"),
    avg_cost=("total_cost", "mean"),
    avg_distance=("distance_km", "mean"),
    avg_total_time=("total_time_min", "mean")
).round(2)

print(zone_analysis.sort_values("avg_cost", ascending=False))
zone_analysis.to_csv("outputs/zone_analysis.csv")

# 3. Cost by time slot
print("\n3. COST BY TIME SLOT")

time_analysis = df.groupby("time_slot").agg(
    orders=("order_id", "count"),
    avg_cost=("total_cost", "mean"),
    avg_distance=("distance_km", "mean"),
    avg_total_time=("total_time_min", "mean")
).round(2)

print(time_analysis)
time_analysis.to_csv("outputs/time_analysis.csv")

# 4. Operational relationships
print("\n4. CORRELATION ANALYSIS")

correlation_columns = [
    "distance_km",
    "picking_time_min",
    "dispatch_wait_min",
    "travel_time_min",
    "batch_size",
    "total_cost"
]

correlation = df[correlation_columns].corr().round(2)
print(correlation)

correlation.to_csv("outputs/correlation_matrix.csv")

# 5. V2 Operational Analysis

print("\n5. V2 OPERATIONAL ANALYSIS")

print("\nOrder Type Distribution (%)")
print(df["order_type"].value_counts(normalize=True).mul(100).round(2))

print("\nPromise Achievement by Service Type (%)")
promise_analysis = (
    df.groupby("service_type")["promise_met_flag"]
    .mean().mul(100).round(2)
)
print(promise_analysis)

print("\nAverage Delivery Time by Service Type")
print(
    df.groupby("service_type")["actual_delivery_minutes"]
    .mean().round(2)
)

print("\nAverage Cost by Vehicle Type")
print(
    df.groupby("vehicle_type")["total_cost"]
    .mean().round(2)
)

print("\nAverage Fleet Utilization by Zone")
print(
    df.groupby("zone")["fleet_utilization"]
    .mean().mul(100).round(2)
)

print("\nAverage Traffic Index by Time Slot")
print(
    df.groupby("time_slot")["traffic_index"]
    .mean().round(2)
)

# 5. Visualizations
plt.figure(figsize=(8, 5))
cost_share.plot(kind="bar")
plt.title("Average Cost Component Share")
plt.ylabel("Percentage (%)")
plt.xlabel("Cost Component")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("outputs/cost_structure.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
zone_analysis["avg_cost"].sort_values().plot(kind="barh")
plt.title("Average Cost per Order by Zone")
plt.xlabel("Cost (Toman)")
plt.tight_layout()
plt.savefig("outputs/cost_by_zone.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
time_analysis["avg_cost"].plot(kind="bar")
plt.title("Average Cost per Order by Time Slot")
plt.ylabel("Cost (Toman)")
plt.tight_layout()
plt.savefig("outputs/cost_by_time.png", dpi=150)
plt.close()

print("\nEDA COMPLETED SUCCESSFULLY")
print("Results saved in outputs/")
