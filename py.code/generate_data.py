
import numpy as np
import pandas as pd
from pathlib import Path

# Reproducibility
SEED = 42
N_ORDERS = 50_000
rng = np.random.default_rng(SEED)

# 1. Generate operational characteristics
zones = ["North", "South", "East", "West", "Central"]
time_slots = ["Morning", "Afternoon", "Evening", "Night"]

zone = rng.choice(
    zones, size=N_ORDERS,
    p=[0.20, 0.18, 0.17, 0.15, 0.30]
)

time_slot = rng.choice(
    time_slots, size=N_ORDERS,
    p=[0.15, 0.25, 0.45, 0.15]
)

distance = np.clip(
    rng.gamma(2.2, 1.8, N_ORDERS), 0.5, 15
)

picking_time = np.clip(
    rng.normal(12, 4, N_ORDERS), 3, 35
)

dispatch_wait = np.clip(
    rng.gamma(2, 3, N_ORDERS), 0.5, 30
)

travel_time = np.clip(
    4 + distance * rng.normal(4.5, 0.7, N_ORDERS),
    3, 100
)

batch_size = rng.choice(
    [1, 2, 3, 4], size=N_ORDERS,
    p=[0.45, 0.35, 0.15, 0.05]
)

biker_id = rng.integers(1, 2001, N_ORDERS)

# 2. Generate cost components
biker_cost = 4500 + distance * 250 + rng.normal(0, 500, N_ORDERS)
incentive_cost = rng.normal(1400, 350, N_ORDERS)
operational_cost = rng.normal(2500, 400, N_ORDERS)

cost_components = np.column_stack([
    biker_cost, incentive_cost, operational_cost
])

cost_components = np.clip(cost_components, 100, None)
cost_components *= 10000 / cost_components.sum(axis=1).mean()

biker_cost = cost_components[:, 0]
incentive_cost = cost_components[:, 1]
operational_cost = cost_components[:, 2]
total_cost = cost_components.sum(axis=1)

# 3. Baseline KPI flags (synthetic calibration)
def create_flags(success_rate):
    n_success = int(N_ORDERS * success_rate)
    flags = np.zeros(N_ORDERS, dtype=int)
    flags[:n_success] = 1
    rng.shuffle(flags)
    return flags

dt60_flag = create_flags(0.93)
tt60_flag = create_flags(0.97)
hyper_delay_flag = create_flags(0.008)

# 4. Build dataset
df = pd.DataFrame({
    "order_id": np.arange(1, N_ORDERS + 1),
    "zone": zone,
    "time_slot": time_slot,
    "distance_km": distance.round(2),
    "picking_time_min": picking_time.round(2),
    "dispatch_wait_min": dispatch_wait.round(2),
    "travel_time_min": travel_time.round(2),
    "total_time_min": (picking_time + dispatch_wait + travel_time).round(2),
    "batch_size": batch_size,
    "biker_id": biker_id,
    "biker_cost": biker_cost.round(2),
    "incentive_cost": incentive_cost.round(2),
    "operational_cost": operational_cost.round(2),
    "total_cost": total_cost.round(2),
    "dt60_flag": dt60_flag,
    "tt60_flag": tt60_flag,
    "hyper_delay_flag": hyper_delay_flag
})

# 5. Export dataset
output_path = Path("data/synthetic_orders.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

# 6. Display summary
print("\nDATASET GENERATED SUCCESSFULLY")
print("--------------------------------")
print("Number of orders:", len(df))
print("Average cost:", round(df["total_cost"].mean(), 2))
print("DT60:", round(df["dt60_flag"].mean() * 100, 2), "%")
print("TT60:", round(df["tt60_flag"].mean() * 100, 2), "%")
print("Hyper Delay:", round(df["hyper_delay_flag"].mean() * 100, 2), "%")
print("Saved to:", output_path)
print("\nDataset preview:")
print(df.head())
