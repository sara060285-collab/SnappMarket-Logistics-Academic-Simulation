
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Load baseline synthetic dataset
# --------------------------------------------------

df = pd.read_csv("data/synthetic_orders_v2.csv")

# --------------------------------------------------
# 2. Assumed KPI sensitivity coefficients
# These are experimental assumptions, NOT measured
# causal relationships from Snapp! Market.
# --------------------------------------------------

DT60_PP_PER_MIN_SAVED = 0.5
TT60_PP_PER_MIN_DELAY = 0.5
HD_PP_PER_MIN_DELAY = 0.15
HD_PP_PER_MIN_DISPATCH_SAVED = 0.05


def run_scenario(
    data,
    scenario_name,
    picking_reduction_pct=0,
    dispatch_reduction_pct=0,
    biker_cost_reduction_pct=0,
    operational_cost_reduction_pct=0,
    batch_delay_min=0
):
    """
    Evaluate one operational scenario.

    Percentage inputs must be between 0 and 1.
    Example: 0.10 means 10%.
    """

    # Validate inputs
    percentages = [
        picking_reduction_pct,
        dispatch_reduction_pct,
        biker_cost_reduction_pct,
        operational_cost_reduction_pct
    ]

    if any(p < 0 or p > 1 for p in percentages):
        raise ValueError("Percentage inputs must be between 0 and 1.")

    if batch_delay_min < 0:
        raise ValueError("Batch delay cannot be negative.")

    
    # Baseline average cost components
    avg_biker_cost = data["biker_cost"].mean()
    avg_incentive_cost = data["incentive_cost"].mean()
    avg_operational_cost = data["operational_cost"].mean()

    # 3. Calculate scenario cost
    baseline_total_cost = data["total_cost"].mean()

    biker_cost_saving = avg_biker_cost * biker_cost_reduction_pct
    operational_cost_saving = avg_operational_cost * operational_cost_reduction_pct

    new_total_cost = (
        baseline_total_cost
        - biker_cost_saving
        - operational_cost_saving
    )

    # 4. Estimate operational time changes
    avg_picking_time = data["picking_time_min"].mean()
    avg_dispatch_wait = data["dispatch_wait_min"].mean()

    picking_minutes_saved = avg_picking_time * picking_reduction_pct
    dispatch_minutes_saved = avg_dispatch_wait * dispatch_reduction_pct

    # 5. Baseline KPIs from the synthetic dataset
    baseline_dt60 = data["dt60_flag"].mean() * 100
    baseline_tt60 = data["tt60_flag"].mean() * 100
    baseline_hd = data["hyper_delay_flag"].mean() * 100

    # 6. Scenario KPI estimates
    dt60_change = (
        DT60_PP_PER_MIN_SAVED
        * (picking_minutes_saved + dispatch_minutes_saved)
        - DT60_PP_PER_MIN_SAVED * batch_delay_min
    )

    tt60_change = -TT60_PP_PER_MIN_DELAY * batch_delay_min

    hd_change = (
        HD_PP_PER_MIN_DELAY * batch_delay_min
        - HD_PP_PER_MIN_DISPATCH_SAVED * dispatch_minutes_saved
    )

    scenario_dt60 = max(0, min(100, baseline_dt60 + dt60_change))
    scenario_tt60 = max(0, min(100, baseline_tt60 + tt60_change))
    scenario_hd = max(0, min(100, baseline_hd + hd_change))

    # 7. Business impact
    cost_saving = baseline_total_cost - new_total_cost

    saving_percentage = (
        cost_saving / baseline_total_cost
    ) * 100

    daily_saving = cost_saving * len(data)


    # 8. Scenario feasibility evaluation
    cost_target_met = new_total_cost <= 8000
    dt60_target_met = scenario_dt60 >= 90
    tt60_target_met = scenario_tt60 >= 96
    hd_target_met = scenario_hd <= 1

    operational_feasible = (
        dt60_target_met
        and tt60_target_met
        and hd_target_met
    )

    overall_target_met = (
        cost_target_met
        and operational_feasible
    )


    return {
        "scenario": scenario_name,
        "cost_per_order": round(new_total_cost, 2),
        "cost_saving_per_order": round(cost_saving, 2),
        "cost_reduction_pct": round(saving_percentage, 2),
        "daily_saving_toman": round(daily_saving, 2),
        "DT60_pct": round(scenario_dt60, 2),
        "TT60_pct": round(scenario_tt60, 2),
        "Hyper_Delay_pct": round(scenario_hd, 2), 
        "Cost_Target_Met": cost_target_met,
        "DT60_Target_Met": dt60_target_met,
        "TT60_Target_Met": tt60_target_met,
        "HD_Target_Met": hd_target_met,
        "Operational_Feasible": operational_feasible,
        "Overall_Target_Met": overall_target_met

    }




# --------------------------------------------------
# 9. Define scenarios
# --------------------------------------------------

scenarios = [
    {
        "scenario_name": "Baseline"
    },
    {
        "scenario_name": "Picking Improvement",
        "picking_reduction_pct": 0.15
    },
    {
        "scenario_name": "Dispatch Optimization",
        "dispatch_reduction_pct": 0.20,
        "biker_cost_reduction_pct": 0.03
    },
    {
        "scenario_name": "Batching",
        "biker_cost_reduction_pct": 0.10,
        "batch_delay_min": 1.5
    },
    {
        "scenario_name": "Combined Strategy",
        "picking_reduction_pct": 0.15,
        "dispatch_reduction_pct": 0.20,
        "biker_cost_reduction_pct": 0.15,
        "operational_cost_reduction_pct": 0.05,
        "batch_delay_min": 1.0
    }
]

# --------------------------------------------------
# 10. Run scenario engine
# --------------------------------------------------

results = []

for scenario in scenarios:
    results.append(run_scenario(df, **scenario))

results_df = pd.DataFrame(results)

# --------------------------------------------------
# 11. Save and display results
# --------------------------------------------------

Path("outputs").mkdir(exist_ok=True)

results_df.to_csv(
    "outputs/scenario_results.csv",
    index=False
)

print("=" * 60)
print("LOGISTICS SCENARIO EVALUATION")
print("=" * 60)

print(results_df.to_string(index=False))

print("\nSCENARIO EVALUATION COMPLETED")
print("Saved to: outputs/scenario_results.csv")
