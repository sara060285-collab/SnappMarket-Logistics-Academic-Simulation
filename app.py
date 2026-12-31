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
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Load Data
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent
orders = pd.read_csv(BASE_DIR / "data" / "synthetic_orders_v2.csv")
scenarios = pd.read_csv(BASE_DIR / "outputs" / "scenario_results.csv")

# -----------------------------
# Theme and Styling
# -----------------------------
NAVY = "#1F2A44"
PINK = "#D93678"
ORANGE = "#E97845"
YELLOW = "#E7C84B"
BLUE = "#6FAED6"
BG = "#F4F6FA"
TEXT = "#263247"
MUTED = "#7A8495"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', Arial, sans-serif; }
.stApp { background: #F4F6FA; color: #263247; }
.block-container { max-width: 1500px; padding-top: 1.6rem; padding-bottom: 3rem; }
[data-testid="stHeader"] { background: rgba(244,246,250,0.92); }

/* Sidebar */
[data-testid="stSidebar"] { background: #1F2A44; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span { color: #F7F8FC !important; }
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: #FFFFFF !important; }
[data-testid="stSidebar"] [role="radiogroup"] { gap: 0.55rem; }
[data-testid="stSidebar"] [role="radio"] { padding: 0.55rem 0.65rem; border-radius: 10px; }

/* Hero */
.hero {
  background: linear-gradient(112deg, #D93678 0%, #E97845 100%);
  border-radius: 22px;
  padding: 30px 34px;
  color: #FFFFFF;
  margin: 0.2rem 0 1.25rem 0;
  box-shadow: 0 12px 28px rgba(217,54,120,0.16);
}
.hero-kicker { font-size: 11px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; opacity: .88; margin-bottom: 8px; }
.hero-title { font-size: 34px; line-height: 1.18; font-weight: 800; margin: 0; color: #FFFFFF; }
.hero-subtitle { font-size: 14px; margin-top: 10px; color: rgba(255,255,255,.91); }

/* KPI cards */
[data-testid="stMetric"] {
  background: #FFFFFF;
  border: 1px solid #E9EDF3;
  border-radius: 16px;
  padding: 18px 20px;
  min-height: 112px;
  box-shadow: 0 5px 18px rgba(31,42,68,.045);
}
[data-testid="stMetricLabel"] { color: #7A8495 !important; font-size: 12px; font-weight: 600; }
[data-testid="stMetricValue"] { color: #1F2A44 !important; font-size: 27px; font-weight: 800; }

/* Section headings and chart containers */
.section-heading { color: #1F2A44; font-size: 19px; font-weight: 750; margin: 1.35rem 0 .25rem 0; }
.section-caption { color: #8992A1; font-size: 12px; margin-bottom: .65rem; }
[data-testid="stPlotlyChart"] { background: #FFFFFF; border: 1px solid #E9EDF3; border-radius: 16px; padding: 10px 10px 2px 10px; box-shadow: 0 5px 18px rgba(31,42,68,.035); }

/* Decision card */
.decision-card {
  background: #1F2A44;
  color: #FFFFFF;
  border-radius: 18px;
  padding: 23px 26px;
  margin-top: 1rem;
  box-shadow: 0 9px 24px rgba(31,42,68,.12);
}
.decision-eyebrow { color: #F2A2C1; font-size: 11px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; }
.decision-title { color: #FFFFFF; font-size: 21px; font-weight: 750; margin: 7px 0 8px 0; }
.decision-copy { color: #DCE3EF; font-size: 13px; line-height: 1.65; }
.decision-stat { color: #FFFFFF; font-size: 25px; font-weight: 800; margin-top: 5px; }
.decision-label { color: #AEBBD0; font-size: 11px; }

/* Notices and controls */
[data-testid="stAlert"] { border-radius: 12px; }
.stSelectbox > div > div { border-radius: 10px; }
hr { border-color: #E5EAF1; }

@media (max-width: 800px) {
  .hero { padding: 23px 22px; }
  .hero-title { font-size: 27px; }
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# Sidebar Navigation
# -----------------------------
st.sidebar.markdown("<div style='padding:10px 2px 18px 2px'><div style='font-size:11px;letter-spacing:2px;color:#AEBBD0;font-weight:700'>LOGISTICS</div><div style='font-size:23px;font-weight:800;color:white;margin-top:5px'>Decision Lab</div><div style='font-size:12px;color:#AEBBD0;margin-top:5px'>Operations intelligence</div></div>", unsafe_allow_html=True)
st.sidebar.markdown("<div style='height:1px;background:#3B4861;margin:8px 0 18px 0'></div>", unsafe_allow_html=True)
page = st.sidebar.radio("WORKSPACE", ["Executive Overview", "Scenario Analysis"], label_visibility="visible")
st.sidebar.markdown("<div style='position:fixed;bottom:28px;color:#AEBBD0;font-size:11px'>LOGISTICS DECISION LAB<br>Prototype · Synthetic data</div>", unsafe_allow_html=True)

# -----------------------------
# Shared calculations
# -----------------------------
daily_orders = len(orders)
avg_cost = orders["total_cost"].mean()
dt60 = orders["dt60_flag"].mean() * 100
tt60 = orders["tt60_flag"].mean() * 100
hd = orders["hyper_delay_flag"].mean() * 100

# -----------------------------
# Executive Overview
# -----------------------------
if page == "Executive Overview":
    st.markdown("""
    <div class="hero">
      <div class="hero-kicker">Operations intelligence · Executive workspace</div>
      <div class="hero-title">Logistics Decision Lab</div>
      <div class="hero-subtitle">Scenario-Based Cost Optimization &amp; Decision Support System</div>
    </div>
    """, unsafe_allow_html=True)

    st.info("Prototype using synthetic data. Scenario KPI sensitivities are experimental assumptions, not validated causal relationships.")

    st.markdown('<div class="section-heading">Executive Overview</div><div class="section-caption">Baseline operational and cost performance</div>', unsafe_allow_html=True)
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("DAILY ORDERS", f"{daily_orders:,}")
    k2.metric("COST / ORDER", f"{avg_cost:,.0f} T")
    k3.metric("DT60", f"{dt60:.2f}%")
    k4.metric("TT60", f"{tt60:.2f}%")
    k5.metric("HYPER DELAY", f"{hd:.2f}%")

    st.markdown('<div class="section-heading">Operational Performance</div><div class="section-caption">Cost composition and delivery KPI status</div>', unsafe_allow_html=True)
    left, right = st.columns([1, 1.25], gap="large")

    with left:
        cost_data = pd.DataFrame({
            "Cost Component": ["Biker Cost", "Incentive Cost", "Operational Cost"],
            "Average Cost": [orders["biker_cost"].mean(), orders["incentive_cost"].mean(), orders["operational_cost"].mean()],
        })
        fig_cost = px.pie(
            cost_data, names="Cost Component", values="Average Cost", hole=0.64,
            color="Cost Component",
            color_discrete_map={"Biker Cost": PINK, "Incentive Cost": ORANGE, "Operational Cost": BLUE},
        )
        fig_cost.update_traces(textposition="outside", textinfo="percent", hovertemplate="%{label}<br>%{value:,.0f} T<extra></extra>")
        fig_cost.update_layout(
            title={"text": "Cost Structure", "x": 0.04, "font": {"size": 15, "color": NAVY}},
            margin=dict(t=55, b=20, l=20, r=20), height=330,
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", y=-0.12, x=0.05, font=dict(size=10)),
            font=dict(family="Inter, Arial", color=TEXT),
        )
        st.plotly_chart(fig_cost, use_container_width=True)

    with right:
        performance = pd.DataFrame({"KPI": ["DT60", "TT60", "Hyper Delay"], "Actual": [dt60, tt60, hd], "Target": [90, 96, 1]})
        fig_kpi = go.Figure()
        fig_kpi.add_trace(go.Bar(name="Actual", x=performance["KPI"], y=performance["Actual"], marker_color=PINK, marker_line_width=0))
        fig_kpi.add_trace(go.Bar(name="Target", x=performance["KPI"], y=performance["Target"], marker_color=BLUE, marker_line_width=0))
        fig_kpi.update_layout(
            title={"text": "Actual Performance vs Target", "x": 0.04, "font": {"size": 15, "color": NAVY}},
            barmode="group", height=330, margin=dict(t=55, b=35, l=20, r=20),
            yaxis_title="Percentage (%)", yaxis=dict(gridcolor="#EDF0F5", zeroline=False),
            xaxis=dict(showgrid=False), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", y=-0.2, x=0.05, font=dict(size=10)),
            font=dict(family="Inter, Arial", color=TEXT),
        )
        st.plotly_chart(fig_kpi, use_container_width=True)

    # Decision summary is sourced from the existing scenario output.
    combined_rows = scenarios[scenarios["scenario"].astype(str).str.strip().eq("Combined Strategy")]
    if not combined_rows.empty:
        combined = combined_rows.iloc[0]
        cost_value = float(combined["cost_per_order"])
        reduction_value = float(combined["cost_reduction_pct"])
        saving_value = float(combined["daily_saving_toman"])
        operational_ok = bool(combined.get("operational_feasible", False))
        cost_ok = bool(combined.get("cost_feasible", False))
        status_text = "Operational KPIs meet the modeled limits" if operational_ok else "Operational KPI limits are not all met"
        gap_text = "Cost target achieved" if cost_ok else "Cost target of 8,000 T per order is not yet achieved"
        st.markdown(f"""
        <div class="decision-card">
          <div class="decision-eyebrow">Executive decision note</div>
          <div class="decision-title">Combined Strategy · Best modeled cost reduction</div>
          <div class="decision-copy">The combined scenario reduces modeled cost per order by {reduction_value:.2f}% and estimates daily savings of {saving_value/1_000_000:.2f} million Toman. {status_text}. {gap_text}. These are simulation outputs, not measured business results.</div>
          <div style="display:flex;gap:34px;flex-wrap:wrap;margin-top:17px">
            <div><div class="decision-label">MODELED COST / ORDER</div><div class="decision-stat">{cost_value:,.0f} T</div></div>
            <div><div class="decision-label">COST REDUCTION</div><div class="decision-stat">{reduction_value:.2f}%</div></div>
            <div><div class="decision-label">DAILY SAVINGS</div><div class="decision-stat">{saving_value/1_000_000:.2f}M T</div></div>
          </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.warning("Combined Strategy was not found in scenario_results.csv. Review the scenario names to display the executive decision note.")

# -----------------------------
# Scenario Analysis
# -----------------------------
elif page == "Scenario Analysis":
    st.markdown("""
    <div class="hero">
      <div class="hero-kicker">What-if modeling · Decision workspace</div>
      <div class="hero-title">Scenario Analysis</div>
      <div class="hero-subtitle">Compare operational strategies and evaluate their modeled business impact.</div>
    </div>
    """, unsafe_allow_html=True)
    st.info("Scenario outputs are based on synthetic data and experimental sensitivity assumptions; they should not be interpreted as validated causal forecasts.")

    selected_scenario = st.selectbox("Select Scenario", scenarios["scenario"].tolist())
    selected = scenarios[scenarios["scenario"] == selected_scenario].iloc[0]

    a, b, c = st.columns(3)
    a.metric("COST PER ORDER", f'{selected["cost_per_order"]:,.2f} T')
    b.metric("COST REDUCTION", f'{selected["cost_reduction_pct"]:.2f}%')
    c.metric("DAILY SAVINGS", f'{selected["daily_saving_toman"]/1_000_000:.2f}M T')

    st.markdown('<div class="section-heading">Scenario Cost Comparison</div><div class="section-caption">Modeled cost per order across all tested strategies</div>', unsafe_allow_html=True)
    fig_scenario = px.bar(
        scenarios, x="scenario", y="cost_per_order", text_auto=".0f",
        color="scenario", color_discrete_sequence=[PINK, ORANGE, BLUE, YELLOW, NAVY],
    )
    fig_scenario.add_hline(y=8000, line_dash="dash", line_color=ORANGE, annotation_text="Target: 8,000 T", annotation_position="top left")
    fig_scenario.update_layout(showlegend=False, height=390, margin=dict(t=25, b=75, l=20, r=20),
        yaxis_title="Cost per Order (T)", xaxis_title="", xaxis_tickangle=-15,
        yaxis=dict(gridcolor="#EDF0F5", zeroline=False), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Arial", color=TEXT))
    st.plotly_chart(fig_scenario, use_container_width=True)

    st.markdown('<div class="section-heading">Delivery KPI Comparison</div><div class="section-caption">Select a service KPI to compare scenario outcomes against its target</div>', unsafe_allow_html=True)
    kpi_column = st.selectbox("Select KPI", ["DT60_pct", "TT60_pct", "Hyper_Delay_pct"])
    target_values = {"DT60_pct": 90, "TT60_pct": 96, "Hyper_Delay_pct": 1}
    fig = px.bar(scenarios, x="scenario", y=kpi_column, text_auto=".2f", color="scenario",
        color_discrete_sequence=[PINK, ORANGE, BLUE, YELLOW, NAVY])
    fig.add_hline(y=target_values[kpi_column], line_dash="dash", line_color=ORANGE, annotation_text="Target")
    fig.update_layout(showlegend=False, height=370, margin=dict(t=25, b=75, l=20, r=20),
        xaxis_title="", yaxis_title="Percentage (%)", xaxis_tickangle=-15,
        yaxis=dict(gridcolor="#EDF0F5", zeroline=False), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Arial", color=TEXT))
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="section-heading">Scenario Feasibility Assessment</div><div class="section-caption">Detailed output generated by the operational model</div>', unsafe_allow_html=True)
    st.dataframe(scenarios, use_container_width=True, hide_index=True)

st.markdown("<div style='text-align:center;color:#9AA3B2;font-size:11px;padding:26px 0 4px 0'>LOGISTICS DECISION LAB · ENGINEERING PROTOTYPE · SYNTHETIC DATA</div>", unsafe_allow_html=True)
