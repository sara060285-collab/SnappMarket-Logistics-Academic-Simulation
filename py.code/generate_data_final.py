import numpy as np
import pandas as pd
from pathlib import Path

# ============================================================
# Logistics Decision Lab - Synthetic Dataset V2
# Scenario-oriented data generation with zone/time demand,
# order characteristics, customer promises, and fleet context.
#
# IMPORTANT:
# - All distributions and relationships below are simulation
#   assumptions, not observed Snapp! Market operational data.
# - Existing column names are retained for compatibility with
#   the current operational model.
# ============================================================

SEED = 42
N_ORDERS = 50_000
rng = np.random.default_rng(SEED)

# ------------------------------------------------------------
# 1. Demand profile: different order patterns by zone and time
# ------------------------------------------------------------

zones = ["North", "South", "East", "West", "Central"]
time_slots = ["Morning", "Afternoon", "Evening", "Night"]

# Approximate share of all daily orders by zone.
zone_share = {
    "North": 0.20,
    "South": 0.18,
    "East": 0.17,
    "West": 0.15,
    "Central": 0.30,
}

# Conditional time-of-day distribution within each zone.
# Rows do not need to be identical; values in each row sum to 1.
time_profile_by_zone = {
    "North":   [0.16, 0.25, 0.42, 0.17],
    "South":   [0.10, 0.25, 0.45, 0.20],
    "East":    [0.09, 0.27, 0.49, 0.15],
    "West":    [0.12, 0.34, 0.36, 0.18],
    "Central": [0.17, 0.27, 0.41, 0.15],
}

zone = rng.choice(
    zones,
    size=N_ORDERS,
    p=[zone_share[z] for z in zones]
)

time_slot = np.empty(N_ORDERS, dtype=object)
for z in zones:
    mask = zone == z
    time_slot[mask] = rng.choice(
        time_slots,
        size=mask.sum(),
        p=time_profile_by_zone[z]
    )

# Synthetic timestamp within the selected time slot.
# A single synthetic operating day is used for this dataset.
slot_hours = {
    "Morning": (6, 11),       # 06:00-10:59
    "Afternoon": (11, 17),    # 11:00-16:59
    "Evening": (17, 22),      # 17:00-21:59
    "Night": (22, 30),        # 22:00-05:59 (crosses midnight)
}

base_date = pd.Timestamp("2026-01-01")
order_timestamps = []

for slot in time_slot:
    start_hour, end_hour = slot_hours[slot]
    minute_of_slot = int(rng.integers(start_hour * 60, end_hour * 60))
    order_timestamps.append(base_date + pd.Timedelta(minutes=minute_of_slot))

order_timestamp = pd.to_datetime(order_timestamps)

# Demand count for each zone-time cell, attached to each order.
zone_time_counts = (
    pd.DataFrame({"zone": zone, "time_slot": time_slot})
    .groupby(["zone", "time_slot"])
    .size()
    .to_dict()
)
zone_time_order_volume = np.array(
    [zone_time_counts[(z, t)] for z, t in zip(zone, time_slot)]
)

# ------------------------------------------------------------
# 2. Order characteristics
# ------------------------------------------------------------

# 20% single-item orders; 80% multi-item orders.
item_count = np.empty(N_ORDERS, dtype=int)
order_band = rng.choice(
    ["single", "small_multi", "medium_multi", "large_multi"],
    size=N_ORDERS,
    p=[0.20, 0.35, 0.30, 0.15]
)

for band, low, high in [
    ("single", 1, 1),
    ("small_multi", 2, 4),
    ("medium_multi", 5, 8),
    ("large_multi", 9, 15),
]:
    mask = order_band == band
    item_count[mask] = rng.integers(low, high + 1, size=mask.sum())

order_type = np.where(item_count == 1, "Single-item", "Multi-item")

# Customer service/urgency class.
# This is a simulated customer choice, not inferred from actual behavior.
urgency_class = rng.choice(
    ["Express", "Standard"],
    size=N_ORDERS,
    p=[0.25, 0.75]
)
service_type = urgency_class.copy()

promised_delivery_minutes = np.empty(N_ORDERS, dtype=int)

express_mask = urgency_class == "Express"
promised_delivery_minutes[express_mask] = 30

standard_mask = urgency_class == "Standard"
promised_delivery_minutes[standard_mask] = rng.choice(
    [60, 90, 120, 180, 240, 360],
    size=standard_mask.sum(),
    p=[0.08, 0.12, 0.20, 0.25, 0.20, 0.15]
)

# Approximate basket size, for later vehicle/capacity analysis.
# It is an index, not a real weight or volume measurement.
estimated_basket_size = np.clip(
    item_count * rng.uniform(0.7, 1.4, N_ORDERS),
    0.7,
    None
).round(2)

# ------------------------------------------------------------
# 3. Geography, distance, traffic and fleet context
# ------------------------------------------------------------

# Zone-level distance tendencies are deliberately overlapping.
zone_distance_factor = {
    "North": 1.04,
    "South": 0.98,
    "East": 1.06,
    "West": 1.00,
    "Central": 0.90,
}
distance = np.clip(
    rng.gamma(2.2, 1.8, N_ORDERS)
    * np.array([zone_distance_factor[z] for z in zone]),
    0.5,
    15
)

# Traffic multiplier by time slot, with additional zone-level variation.
time_traffic_factor = {
    "Morning": 1.08,
    "Afternoon": 1.13,
    "Evening": 1.28,
    "Night": 0.88,
}
zone_traffic_factor = {
    "North": 1.03,
    "South": 1.00,
    "East": 1.06,
    "West": 1.02,
    "Central": 1.10,
}

traffic_index = (
    np.array([time_traffic_factor[t] for t in time_slot])
    * np.array([zone_traffic_factor[z] for z in zone])
    * rng.normal(1.0, 0.09, N_ORDERS)
)
traffic_index = np.clip(traffic_index, 0.70, 1.65)

traffic_level = np.where(
    traffic_index < 1.00, "Low",
    np.where(traffic_index < 1.20, "Moderate", "High")
)

# Picking time increases with item count, with random variation.
picking_time = np.clip(
    5.5 + item_count * 1.05 + rng.normal(0, 3.0, N_ORDERS),
    4,
    40
)

# Demand-pressure proxy based on zone-time order volume.
# Capacity is synthetic and varies by zone/time; it is not a real roster.
base_bikers_by_zone = {
    "North": 105,
    "South": 95,
    "East": 100,
    "West": 90,
    "Central": 145,
}
time_capacity_factor = {
    "Morning": 0.78,
    "Afternoon": 1.00,
    "Evening": 1.25,
    "Night": 0.62,
}

# Capacity is generated once per zone-time group, so every order
# in the same group sees the same available fleet size.
capacity_by_zone_time = {}
for z in zones:
    for t in time_slots:
        capacity_by_zone_time[(z, t)] = max(
            20,
            int(
                base_bikers_by_zone[z]
                * time_capacity_factor[t]
                * rng.normal(1.0, 0.06)
            )
        )

available_bikers = np.array([
    capacity_by_zone_time[(z, t)] for z, t in zip(zone, time_slot)
])

# A four-hour slot can serve multiple orders per biker.
# This is a simplified utilization proxy for scenario analysis.
estimated_slot_capacity = available_bikers * 7.0
fleet_utilization = np.clip(
    zone_time_order_volume / estimated_slot_capacity,
    0.05,
    1.80
)

# Dispatch wait rises when demand pressure is high.
dispatch_wait = (
    rng.gamma(2.0, 1.0, N_ORDERS)
    + np.maximum(fleet_utilization - 0.75, 0) * 8.0
)
# Express orders receive a probabilistic priority advantage, not a guarantee.
dispatch_wait *= np.where(urgency_class == "Express", 0.82, 1.0)
dispatch_wait = np.clip(dispatch_wait, 0.5, 40)

# Travel time responds to distance and traffic.
travel_time = np.clip(
    (3.5 + distance * rng.normal(3.3, 0.55, N_ORDERS))
    * traffic_index,
    3,
    110
)

# Vehicle assignment is probabilistic, not a hard-coded rule.
# Large baskets are more likely to receive a car/van; Express is
# somewhat more likely to use a motorcycle when feasible.
vehicle_probability = (
    0.08
    + 0.035 * np.maximum(item_count - 3, 0)
    + 0.025 * (urgency_class == "Standard")
)
vehicle_probability = np.clip(vehicle_probability, 0.08, 0.62)
vehicle_type = np.where(
    rng.random(N_ORDERS) < vehicle_probability,
    rng.choice(["Car", "Van"], size=N_ORDERS, p=[0.75, 0.25]),
    "Motorcycle"
)

# Preserve the original batch_size concept:
# number of orders grouped in an operational batch, not item_count.
batch_size = rng.choice(
    [1, 2, 3, 4],
    size=N_ORDERS,
    p=[0.45, 0.35, 0.15, 0.05]
)

biker_id = rng.integers(1, 2001, N_ORDERS)

# ------------------------------------------------------------
# 4. Actual delivery time and customer promise performance
# ------------------------------------------------------------

actual_delivery_minutes = picking_time + dispatch_wait + travel_time
total_time = actual_delivery_minutes

delivery_gap_min = actual_delivery_minutes - promised_delivery_minutes
promise_met_flag = (delivery_gap_min <= 0).astype(int)

# ------------------------------------------------------------
# 5. Cost components
# ------------------------------------------------------------

vehicle_cost_factor = np.where(
    vehicle_type == "Motorcycle", 1.0,
    np.where(vehicle_type == "Car", 1.35, 1.55)
)

biker_cost_raw = (
    3900
    + distance * 220
    + 450 * (vehicle_cost_factor - 1)
    + np.maximum(fleet_utilization - 0.85, 0) * 650
    + rng.normal(0, 450, N_ORDERS)
)

incentive_cost_raw = (
    900
    + np.maximum(fleet_utilization - 0.70, 0) * 850
    + 220 * (urgency_class == "Express")
    + rng.normal(0, 260, N_ORDERS)
)

operational_cost_raw = (
    1900
    + item_count * 65
    + 250 * (vehicle_type != "Motorcycle")
    + 180 * (traffic_level == "High")
    + rng.normal(0, 320, N_ORDERS)
)

cost_components = np.column_stack([
    biker_cost_raw,
    incentive_cost_raw,
    operational_cost_raw
])
cost_components = np.clip(cost_components, 100, None)

# Retain the previous dataset's average CPO calibration of 10,000.
# This keeps the baseline comparable while preserving relative
# cost differences between orders.
cost_components *= 10000 / cost_components.sum(axis=1).mean()

biker_cost = cost_components[:, 0]
incentive_cost = cost_components[:, 1]
operational_cost = cost_components[:, 2]
total_cost = cost_components.sum(axis=1)

# Simulated customer delivery fee/revenue. Kept separate from
# operational cost so CPO is not confused with customer revenue.
customer_delivery_fee = np.where(
    urgency_class == "Express",
    rng.normal(1800, 250, N_ORDERS),
    rng.normal(700, 150, N_ORDERS)
)
customer_delivery_fee = np.clip(customer_delivery_fee, 200, None)

# ------------------------------------------------------------
# 6. Baseline KPI flags
# ------------------------------------------------------------
# DT60 and TT60 are calculated from the simulated operational times.
# Dispatch wait represents order creation to biker acceptance.
dt60_flag = (actual_delivery_minutes <= 60).astype(int)
tt60_minutes = picking_time + travel_time
tt60_flag = (tt60_minutes <= 60).astype(int)

# Hyper Delay remains a calibrated synthetic indicator because the
# source challenge does not provide zone-level ETA / X-minute rules.
def create_calibrated_flags(success_rate, pressure_penalty=0.0):
    score = (
        rng.normal(0, 1, N_ORDERS)
        - pressure_penalty * np.maximum(fleet_utilization - 0.75, 0)
        - 0.10 * (traffic_level == "High")
    )
    threshold = np.quantile(score, 1 - success_rate)
    return (score >= threshold).astype(int)

hyper_delay_flag = 1 - create_calibrated_flags(0.992, pressure_penalty=0.35)

# ------------------------------------------------------------
# 7. Build dataset
# ------------------------------------------------------------

df = pd.DataFrame({
    # Existing fields retained for compatibility
    "order_id": np.arange(1, N_ORDERS + 1),
    "zone": zone,
    "time_slot": time_slot,
    "distance_km": distance.round(2),
    "picking_time_min": picking_time.round(2),
    "dispatch_wait_min": dispatch_wait.round(2),
    "travel_time_min": travel_time.round(2),
    "total_time_min": total_time.round(2),
    "batch_size": batch_size,
    "biker_id": biker_id,
    "biker_cost": biker_cost.round(2),
    "incentive_cost": incentive_cost.round(2),
    "operational_cost": operational_cost.round(2),
    "total_cost": total_cost.round(2),
    "dt60_flag": dt60_flag,
    "tt60_flag": tt60_flag,
    "hyper_delay_flag": hyper_delay_flag,

    # New order/customer fields
    "order_timestamp": order_timestamp,
    "item_count": item_count,
    "order_type": order_type,
    "urgency_class": urgency_class,
    "service_type": service_type,
    "promised_delivery_minutes": promised_delivery_minutes,
    "actual_delivery_minutes": actual_delivery_minutes.round(2),
    "tt60_elapsed_minutes": tt60_minutes.round(2),
    "delivery_gap_min": delivery_gap_min.round(2),
    "promise_met_flag": promise_met_flag,
    "estimated_basket_size": estimated_basket_size,

    # New demand/fleet/traffic fields
    "zone_time_order_volume": zone_time_order_volume,
    "available_bikers": available_bikers,
    "fleet_utilization": fleet_utilization.round(3),
    "traffic_index": traffic_index.round(3),
    "traffic_level": traffic_level,
    "vehicle_type": vehicle_type,

    # Customer revenue kept separate from operational cost
    "customer_delivery_fee": customer_delivery_fee.round(2),
})

# ------------------------------------------------------------
# 8. Export V2 separately; do not overwrite the original dataset
# ------------------------------------------------------------

output_path = Path("data/synthetic_orders_v2.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_path, index=False)

# ------------------------------------------------------------
# 9. Validation summaries
# ------------------------------------------------------------

print("\nDATASET V2 GENERATED SUCCESSFULLY")
print("--------------------------------")
print("Number of orders:", len(df))
print("Number of columns:", len(df.columns))
print("Average operational cost/order:", round(df["total_cost"].mean(), 2))
print("DT60:", round(df["dt60_flag"].mean() * 100, 2), "%")
print("TT60:", round(df["tt60_flag"].mean() * 100, 2), "%")
print("Hyper Delay:", round(df["hyper_delay_flag"].mean() * 100, 2), "%")
print("Promise met:", round(df["promise_met_flag"].mean() * 100, 2), "%")
print("Express promise met:", round(
    df.loc[df["service_type"] == "Express", "promise_met_flag"].mean() * 100, 2
), "%")
print("Standard promise met:", round(
    df.loc[df["service_type"] == "Standard", "promise_met_flag"].mean() * 100, 2
), "%")

print("\nOrders by zone:")
print(df["zone"].value_counts())

print("\nOrders by time slot:")
print(df["time_slot"].value_counts())

print("\nZone x time order counts:")
print(pd.crosstab(df["zone"], df["time_slot"]))

print("\nOrder type share:")
print((df["order_type"].value_counts(normalize=True) * 100).round(2))

print("\nUrgency class share:")
print((df["urgency_class"].value_counts(normalize=True) * 100).round(2))

print("\nPromised delivery time distribution:")
print((df["promised_delivery_minutes"].value_counts(normalize=True) * 100).sort_index().round(2))

print("\nAverage actual delivery time by service:")
print(df.groupby("service_type")["actual_delivery_minutes"].mean().round(2))

print("\nAverage cost by vehicle:")
print(df.groupby("vehicle_type")["total_cost"].mean().round(2))

print("\nMissing values:", int(df.isna().sum().sum()))
print("Duplicate order IDs:", int(df["order_id"].duplicated().sum()))
print("Capacity values consistent within zone-time groups:",
      bool((df.groupby(["zone", "time_slot"])["available_bikers"].nunique() == 1).all()))
print("Time equation errors:", int((
    (df["picking_time_min"] + df["dispatch_wait_min"] + df["travel_time_min"]
     - df["total_time_min"]).abs() > 0.02
).sum()))
print("Saved to:", output_path)

print("\nDataset preview:")
print(df.head())
