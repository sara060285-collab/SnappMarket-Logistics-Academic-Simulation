
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Logistics Decision Lab",
    page_icon="📦",
    layout="wide"
)

# -----------------------------
# Load Data
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent

orders = pd.read_csv(BASE_DIR / "data" / "synthetic_orders.csv")
scenarios = pd.read_csv(BASE_DIR / "outputs" / "scenario_results.csv")

# -----------------------------
# Styling
# -----------------------------
st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F4F6FA;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Typography */
h1, h2, h3 {
    color: #1F2A44;
    font-family: 'Arial', sans-serif;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #1F2A44;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E9EDF3;
    padding: 22px 20px;
    border-radius: 16px;
    box-shadow: 0 3px 12px rgba(31, 42, 68, 0.05);
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #718096;
    font-size: 14px;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #1F2A44;
    font-weight: 700;
}

/* Select boxes */
.stSelectbox > div > div {
    border-radius: 10px;
}

/* Buttons */
.stButton > button {
    background-color: #D93678;
    color: white;
    border: none;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #E5EAF1;
}

/* Info messages */
[data-testid="stAlert"] {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Header
# -----------------------------
st.title("📦 Logistics Decision Lab")
st.caption(
    "Scenario-Based Cost Optimization & Decision Support System"
)

st.info(
    "Prototype using synthetic data. "
    "Scenario KPI sensitivities are experimental assumptions, "
    "not validated causal relationships."
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Executive Overview",
        "Scenario Analysis"
    ]
)

# -----------------------------
# Executive Overview
# -----------------------------
if page == "Executive Overview":

    st.header("Executive Overview")

    daily_orders = len(orders)
    avg_cost = orders["total_cost"].mean()

    dt60 = orders["dt60_flag"].mean() * 100
    tt60 = orders["tt60_flag"].mean() * 100
    hd = orders["hyper_delay_flag"].mean() * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Daily Orders",
        f"{daily_orders:,}"
    )

    col2.metric(
        "Cost / Order",
        f"{avg_cost:,.0f} T"
    )

    col3.metric(
        "DT60",
        f"{dt60:.2f}%"
    )

    col4.metric(
        "TT60",
        f"{tt60:.2f}%"
    )

    st.divider()

    # Cost Structure
    st.subheader("Cost Structure Analysis")

    cost_data = pd.DataFrame({
        "Cost Component": [
            "Biker Cost",
            "Incentive Cost",
            "Operational Cost"
        ],
        "Average Cost": [
            orders["biker_cost"].mean(),
            orders["incentive_cost"].mean(),
            orders["operational_cost"].mean()
        ]
    })

    fig_cost = px.pie(
        cost_data,
        names="Cost Component",
        values="Average Cost",
        hole=0.5,
        title="Average Cost Distribution"
    )

    st.plotly_chart(fig_cost, use_container_width=True)

    st.subheader("Operational Performance")

    performance = pd.DataFrame({
        "KPI": ["DT60", "TT60", "Hyper Delay"],
        "Actual": [dt60, tt60, hd],
        "Target": [90, 96, 1]
    })

    fig_kpi = go.Figure()

    fig_kpi.add_trace(go.Bar(
        name="Actual",
        x=performance["KPI"],
        y=performance["Actual"]
    ))

    fig_kpi.add_trace(go.Bar(
        name="Target",
        x=performance["KPI"],
        y=performance["Target"]
    ))

    fig_kpi.update_layout(
        barmode="group",
        title="Actual Performance vs Target",
        yaxis_title="Percentage (%)"
    )

    st.plotly_chart(fig_kpi, use_container_width=True)

# -----------------------------
# Scenario Analysis
# -----------------------------
elif page == "Scenario Analysis":

    st.header("Scenario Analysis")

    st.write(
        "Compare alternative operational strategies "
        "and evaluate their business impact."
    )

    selected_scenario = st.selectbox(
        "Select Scenario",
        scenarios["scenario"].tolist()
    )

    selected = scenarios[
        scenarios["scenario"] == selected_scenario
    ].iloc[0]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Cost per Order",
        f'{selected["cost_per_order"]:,.2f} T'
    )

    col2.metric(
        "Cost Reduction",
        f'{selected["cost_reduction_pct"]:.2f}%'
    )

    col3.metric(
        "Daily Savings",
        f'{selected["daily_saving_toman"]/1_000_000:.2f} M T'
    )

    st.divider()

    # Scenario Cost Comparison
    st.subheader("Cost Comparison")

    fig_scenario = px.bar(
        scenarios,
        x="scenario",
        y="cost_per_order",
        color="cost_per_order",
        title="Cost per Order Across Scenarios",
        text_auto=".0f"
    )

    fig_scenario.add_hline(
        y=8000,
        line_dash="dash",
        line_color="red",
        annotation_text="Target: 8,000 T"
    )

    st.plotly_chart(
        fig_scenario,
        use_container_width=True
    )

    # KPI Comparison
    st.subheader("Delivery KPI Comparison")

    kpi_column = st.selectbox(
        "Select KPI",
        ["DT60_pct", "TT60_pct", "Hyper_Delay_pct"]
    )

    target_values = {
        "DT60_pct": 90,
        "TT60_pct": 96,
        "Hyper_Delay_pct": 1
    }

    fig = px.bar(
        scenarios,
        x="scenario",
        y=kpi_column,
        title=f"{kpi_column} Across Scenarios",
        text_auto=".2f"
    )

    fig.add_hline(
        y=target_values[kpi_column],
        line_dash="dash",
        line_color="red",
        annotation_text="Target"
    )

    st.plotly_chart(fig, use_container_width=True)

    # Feasibility Table
    st.subheader("Scenario Feasibility Assessment")

    st.dataframe(
        scenarios,
        use_container_width=True,
        hide_index=True
    )
