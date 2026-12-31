
from pathlib import Path
import streamlit as st
import textwrap
import pandas as pd
import plotly.express as px
import numpy as np
# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Problem Statement | Logistics Decision Lab",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "snapp-market-color.svg"

# =========================================================
# LOAD DATASET
# =========================================================
DATA_PATH = BASE_DIR / "data" / "synthetic_orders_v2.csv"

orders = pd.read_csv(DATA_PATH)
# =========================================================
# COLOR PALETTE
# =========================================================
NAVY = "#1F2A44"
PINK = "#D93678"
ORANGE = "#E97845"
YELLOW = "#E7C84B"
BLUE = "#6FAED6"
BG = "#F4F6FA"
TEXT = "#263247"
MUTED = "#7A8495"

# =========================================================
#HTML READER

def render_html(html):
    st.html(textwrap.dedent(html).strip())
# =========================================================

# =========================================================
# LOAD AND RECOLOR LOGO
# =========================================================
logo_html = ""

if LOGO_PATH.exists():
    logo_svg = textwrap.dedent(
    LOGO_PATH.read_text(encoding="utf-8")
).strip()    
    logo_svg = logo_svg.replace("#FF600A", PINK)
    logo_html = logo_svg
else:
    logo_html = """
    <div style="font-size:25px;font-weight:800;color:white">
        Snapp! Market
    </div>
    """

# =========================================================
# GLOBAL CSS
# =========================================================
render_html(
    f"""
    <style>

    @import url(
      'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
    );

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}

    .stApp {{
        background: {BG};
        color: {TEXT};
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }}

    /* Hide Streamlit default decoration */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}

    /* SIDEBAR */
    [data-testid="stSidebar"] {{
        background: {NAVY};
        min-width: 245px;
        max-width: 245px;
    }}

    [data-testid="stSidebar"] > div:first-child {{
        background: {NAVY};
    }}
/* Sidebar vertical positioning */
[data-testid="stSidebar"] [data-testid="stSidebarContent"] {{
    padding-top: 1rem !important;
}}

[data-testid="stSidebar"] .block-container {{
    padding-top: 0.5rem !important;
    padding-bottom: 1rem !important;
}}
    [data-testid="stSidebar"] * {{
        color: white;
    }}

    .sidebar-brand {{
        padding: 14px 8px 22px 8px;
    }}

    .sidebar-logo {{
        display: flex;
        align-items: center;
        justify-content: flex-start;
        min-height: 65px;
        margin-bottom: 12px;
    }}

    .sidebar-logo svg {{
        width: 155px;
        height: auto;
        max-height: 65px;
    }}

    .sidebar-kicker {{
        color: #AEBBD0;
        font-size: 10px;
        letter-spacing: 2px;
        font-weight: 700;
        margin-top: 12px;
    }}

    .sidebar-subtitle {{
        color: #AEBBD0;
        font-size: 12px;
        margin-top: 5px;
    }}

    [data-testid="stSidebar"] [data-testid="stRadio"] > label {{
        color: #AEBBD0;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 12px;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] {{
    display: flex;
    flex-direction: column;
    gap: 6px;
}}

[data-testid="stSidebar"] [role="radiogroup"] label {{
    display: flex;
    align-items: center;
    background: transparent;
    border-radius: 12px;
    padding: 10px 13px;
    min-height: 42px;
    margin-bottom: 0;
    transition: background 0.2s ease;
}}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {{
    background: #34415C;
}}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {{
    background: {PINK};
}}

[data-testid="stSidebar"] [role="radiogroup"] label p {{
    font-size: 13px;
    font-weight: 600;
}}

    .sidebar-divider {{
        height: 1px;
        background: #3B4861;
        margin: 22px 0;
    }}

    .sidebar-bottom {{
        background: linear-gradient(135deg, #293754, #4B244B);
        border-radius: 15px;
        padding: 16px;
        margin-top: 20px;
    }}

    .sidebar-bottom-title {{
        font-size: 14px;
        font-weight: 800;
        color: white;
    }}

    .sidebar-bottom-text {{
        font-size: 11px;
        color: #D1D9E8;
        margin-top: 6px;
        line-height: 1.6;
    }}

    /* PAGE HEADER */
    .page-kicker {{
        color: {PINK};
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.7px;
        margin-bottom: 8px;
    }}

    .page-title {{
        color: {NAVY};
        font-size: 34px;
        font-weight: 800;
        letter-spacing: -1px;
        margin: 0;
    }}

    .page-subtitle {{
        color: {MUTED};
        font-size: 14px;
        margin-top: 8px;
        margin-bottom: 24px;
    }}


/* DATASET HEADER */
.dataset-header {{
    background: linear-gradient(
        115deg,
        #F9D9E7 0%,
        #FCECF3 65%,
        #FFF0E8 100%
    );
    
    border: 1px solid #F4D2E0;
    border-radius: 18px;
    padding: 25px 28px;
    margin: 10px 0 22px 0;
}}

.dataset-header .page-kicker {{
    color: #A51E57;
}}

.dataset-header .page-title {{
    color: #1F2A44;
}}

.dataset-header .page-subtitle {{
    margin-bottom: 0;
}}
    /* CHALLENGE BANNER */
    .challenge-banner {{
        background: linear-gradient(
            115deg,
            #F9D9E7 0%,
            #FCECF3 65%,
            #FFF0E8 100%
        );
        border: 1px solid #F4D2E0;
        border-radius: 18px;
        padding: 25px 28px;
        margin: 10px 0 22px 0;
        position: relative;
        overflow: hidden;
    }}

    .challenge-banner::after {{
        content: "";
        position: absolute;
        width: 190px;
        height: 190px;
        border-radius: 50%;
        background: rgba(217,54,120,0.08);
        right: -45px;
        top: -80px;
    }}

    .challenge-label {{
        color: #A51E57;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.5px;
        margin-bottom: 10px;
    }}

    .challenge-title {{
        color: {NAVY};
        font-size: 23px;
        font-weight: 800;
        margin-bottom: 10px;
    }}

    .challenge-description {{
        color: #46536B;
        font-size: 14px;
        line-height: 1.8;
        max-width: 850px;
    }}

    /* METRIC CARDS */
    .metric-card {{
        background: white;
        border: 1px solid #E9EDF3;
        border-radius: 15px;
        padding: 18px 17px;
        min-height: 125px;
        box-shadow: 0 4px 14px rgba(31,42,68,0.035);
    }}

    .metric-label {{
        color: {MUTED};
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 10px;
    }}

    .metric-value {{
        color: {NAVY};
        font-size: 27px;
        font-weight: 800;
        letter-spacing: -0.7px;
    }}

    .metric-note {{
        color: {MUTED};
        font-size: 10px;
        margin-top: 7px;
    }}

    .metric-pink {{ border-top: 4px solid {PINK}; }}
    .metric-orange {{ border-top: 4px solid {ORANGE}; }}
    .metric-yellow {{ border-top: 4px solid {YELLOW}; }}
    .metric-blue {{ border-top: 4px solid {BLUE}; }}

    /* SECTION HEADINGS */
    .section-title {{
        color: {NAVY};
        font-size: 18px;
        font-weight: 800;
        margin-top: 28px;
        margin-bottom: 5px;
    }}

    .section-caption {{
        color: {MUTED};
        font-size: 12px;
        margin-bottom: 15px;
    }}

    /* KPI TABLE */
    .kpi-table {{
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        background: white;
        border: 1px solid #E9EDF3;
        border-radius: 14px;
        overflow: hidden;
        font-size: 13px;
    }}

    .kpi-table th {{
        background: #F0F3F8;
        color: #637087;
        text-align: left;
        padding: 14px 15px;
        font-size: 11px;
        font-weight: 700;
    }}

    .kpi-table td {{
        padding: 15px;
        border-top: 1px solid #EDF0F5;
        color: {TEXT};
        font-weight: 500;
    }}

    .kpi-table td:first-child {{
        font-weight: 700;
        color: {NAVY};
    }}

    .status-good {{
        color: #16865D;
        background: #E6F5EE;
        padding: 5px 9px;
        border-radius: 20px;
        font-size: 10px;
        font-weight: 700;
        white-space: nowrap;
    }}

    .status-bad {{
        color: #C42D60;
        background: #FCE8F1;
        padding: 5px 9px;
        border-radius: 20px;
        font-size: 10px;
        font-weight: 700;
        white-space: nowrap;
    }}

    /* FINANCIAL IMPACT */
    .financial-card {{
        background: white;
        border: 1px solid #E9EDF3;
        border-radius: 15px;
        padding: 20px;
        height: 100%;
    }}

    .financial-label {{
        color: {MUTED};
        font-size: 12px;
        font-weight: 600;
    }}

    .financial-value {{
        color: {PINK};
        font-size: 25px;
        font-weight: 800;
        margin-top: 9px;
    }}

    .financial-note {{
        color: {MUTED};
        font-size: 11px;
        margin-top: 7px;
    }}

    /* CORE QUESTION */
    .question-card {{
        background: {NAVY};
        border-radius: 17px;
        padding: 25px 27px;
        margin-top: 22px;
        color: white;
        position: relative;
        overflow: hidden;
    }}

    .question-card::after {{
        content: "";
        position: absolute;
        width: 160px;
        height: 160px;
        border-radius: 50%;
        background: rgba(217,54,120,0.18);
        right: -40px;
        bottom: -90px;
    }}

    .question-label {{
        color: #F48BB5;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.5px;
        margin-bottom: 12px;
    }}

    .question-text {{
        color: white;
        font-size: 21px;
        font-weight: 800;
        line-height: 1.6;
        max-width: 900px;
    }}

    .question-persian {{
        color: #DCE3EF;
        font-size: 13px;
        line-height: 1.8;
        margin-top: 12px;
    }}

    /* FOOTER */
    .page-footer {{
        border-top: 1px solid #E5EAF1;
        margin-top: 35px;
        padding-top: 15px;
        color: {MUTED};
        font-size: 10px;
        display: flex;
        justify-content: space-between;
    }}

    @media (max-width: 850px) {{
        .page-title {{ font-size: 27px; }}
        .challenge-title {{ font-size: 19px; }}
        .metric-value {{ font-size: 23px; }}
        .question-text {{ font-size: 17px; }}
    }}

    </style>
    """,
    
)

# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:

    render_html(
        f"""
        <div style="
            width:100%;
            display:flex;
            justify-content:center;
            align-items:center;
            padding:18px 0 12px 0;
        ">
            <div style="
                font-family:Arial, sans-serif;
                font-size:30px;
                font-weight:900;
                line-height:1.15;
                letter-spacing:-1.2px;
                color:{PINK};
                text-align:center;
            ">
                Snapp<span style="
                    font-weight:900;
                    color:{PINK};
                ">!</span>
                <span style="
                    display:block;
                    font-size:27px;
                    font-weight:800;
                    letter-spacing:-0.8px;
                    margin-top:1px;
                    color:{PINK};
                ">Market</span>
            </div>
        </div>

        <div class="sidebar-brand">
            <div class="sidebar-kicker">LOGISTICS</div>
            <div style="
                font-size:23px;
                font-weight:800;
                color:white;
                margin-top:4px;
            ">
                Decision Lab
            </div>
            <div class="sidebar-subtitle">
                Operations intelligence
            </div>
        </div>

        <div class="sidebar-divider"></div>
        """
    )
    selected_page = st.radio(
    "WORKSPACE",
    [
    "Problem Statement",
    "Dataset",
    "Operational Diagnosis",
    "Scenario Analytics"
    ],
    index=0,
    label_visibility="visible"
)

    render_html(
        """
        <div class="sidebar-divider"></div>

        <div class="sidebar-bottom">
            <div class="sidebar-bottom-title">
                Logistics Decision Lab
            </div>
            <div class="sidebar-bottom-text">
                Smarter Decisions.<br>
                Lower Costs.
            </div>
        </div>
        """,
        
    )

if selected_page == "Problem Statement":

    # =========================================================
    # PAGE HEADER
    # =========================================================
    render_html(
        """
        <div class="page-kicker">
            SNAPP! MARKET · LOGISTICS OPTIMIZATION
        </div>

        <div class="page-title">
            Problem Statement
        </div>

        <div class="page-subtitle">
            Understanding the business challenge, operational targets
            and required cost reduction.
        </div>
        """
    )

    # =========================================================
    # CHALLENGE DESCRIPTION
    # =========================================================
    render_html(
        """
        <div class="challenge-banner">

            <div class="challenge-label">
                YOUR CHALLENGE
            </div>

            <div class="challenge-title">
                You are the Head of Logistics. What would you do?
            </div>

            <div class="challenge-description">
                Delivery performance is on target.
                But delivery cost is too high.
                The challenge is to reduce logistics costs
                without sacrificing delivery performance.
            </div>

        </div>
        """
    )

    # =========================================================
    # BUSINESS CONTEXT METRICS
    # =========================================================
    render_html(
        """
        <div class="section-title">Business Context</div>
        <div class="section-caption">
            The key numerical parameters of the challenge
        </div>
        """
    )

    m1, m2, m3 = st.columns(3, gap="medium")

    with m1:
        render_html(
            """
            <div class="metric-card metric-pink">
                <div class="metric-label">Daily Order Volume</div>
                <div class="metric-value">50,000</div>
                <div class="metric-note">Orders per day</div>
            </div>
            """
        )

    with m2:
        render_html(
            """
            <div class="metric-card metric-orange">
                <div class="metric-label">Cost Reduction Required</div>
                <div class="metric-value">20%</div>
                <div class="metric-note">
                    Required reduction in logistics cost
                </div>
            </div>
            """
        )

    with m3:
        render_html(
            """
            <div class="metric-card metric-yellow">
                <div class="metric-label">Required Daily Savings</div>
                <div class="metric-value">100 MT</div>
                <div class="metric-note">Million toman per day</div>
            </div>
            """
        )

    # =========================================================
    # OPERATIONAL PERFORMANCE TABLE
    # =========================================================
    render_html(
        """
        <div class="section-title">Operational Performance</div>
        <div class="section-caption">
            Actual performance compared with the required targets
        </div>
        """
    )

    render_html(
        """
        <table class="kpi-table">

            <thead>
                <tr>
                    <th>KPI</th>
                    <th>Actual</th>
                    <th>Target</th>
                    <th>Status</th>
                </tr>
            </thead>

            <tbody>
                <tr>
                    <td>DT60</td>
                    <td>93%</td>
                    <td>≥ 90%</td>
                    <td><span class="status-good">On target</span></td>
                </tr>

                <tr>
                    <td>TT60</td>
                    <td>97%</td>
                    <td>≥ 96%</td>
                    <td><span class="status-good">On target</span></td>
                </tr>

                <tr>
                    <td>Hyper Delay</td>
                    <td>0.8%</td>
                    <td>≤ 1%</td>
                    <td><span class="status-good">On target</span></td>
                </tr>

                <tr>
                    <td>Cost per Order</td>
                    <td>10,000 T</td>
                    <td>≤ 8,000 T</td>
                    <td><span class="status-bad">Above target</span></td>
                </tr>
            </tbody>

        </table>
        """
    )

    # =========================================================
    # COST GAP
    # =========================================================
    render_html(
        """
        <div class="section-title">Cost Reduction Gap</div>
        <div class="section-caption">
            Current cost compared with the required cost per order
        </div>
        """
    )

    c1, c2 = st.columns(2, gap="medium")

    with c1:
        render_html(
            """
            <div class="financial-card">
                <div class="financial-label">Current Cost per Order</div>
                <div class="financial-value">10,000 T</div>
                <div class="financial-note">
                    Current logistics cost for each order
                </div>
            </div>
            """
        )

    with c2:
        render_html(
            """
            <div class="financial-card">
                <div class="financial-label">Target Cost per Order</div>
                <div class="financial-value" style="color:#6FAED6">
                    8,000 T
                </div>
                <div class="financial-note">
                    Maximum desired logistics cost for each order
                </div>
            </div>
            """
        )

    # =========================================================
    # CORE BUSINESS QUESTION
    # =========================================================
    render_html(
        """
        <div class="question-card">

            <div class="question-label">
                THE CORE BUSINESS QUESTION
            </div>

            <div class="question-text">
                How would you reduce cost without sacrificing performance?
            </div>

        </div>
        """
    )

    # =========================================================
    # FOOTER
    # =========================================================
    render_html(
        """
        <div class="page-footer">
            <span>LOGISTICS DECISION LAB</span>
            <span>Prototype · Challenge Brief</span>
        </div>
        """
    )



elif selected_page == "Dataset":

    # =========================================================
    # DATASET PAGE HEADER
    # =========================================================
    render_html(
        """
        <div class="dataset-header">

            <div class="page-kicker">
                LOGISTICS DATA · EXPLORATORY ANALYSIS
            </div>

            <div class="page-title">
                Dataset Review
            </div>

            <div class="page-subtitle">
                This dataset contains simulated order-level logistics
                records designed for an academic optimization study.
                It represents operational conditions and cost structures
                through synthetic data, not actual company records.
            </div>

        </div>
        """
    )

    # =========================================================
    # DATA PREVIEW
    # =========================================================
    render_html(
        """
        <div class="section-title">Data Preview</div>
        <div class="section-caption">
            First five records from the logistics dataset
        </div>
        """
    )

    st.dataframe(
        orders.head(5),
        use_container_width=True,
        hide_index=True
    )

    # =========================================================
    # DATASET SUMMARY
    # =========================================================
    render_html(
        """
        <div class="section-title">Dataset at a Glance</div>
        <div class="section-caption">
            Overall structure and coverage of the dataset
        </div>
        """
    )

    total_rows = len(orders)
    total_columns = len(orders.columns)
    missing_values = int(orders.isnull().sum().sum())
    duplicate_rows = int(orders.duplicated().sum())

    k1, k2, k3, k4 = st.columns(4, gap="medium")

    with k1:
        st.metric("Total Orders", f"{total_rows:,}")

    with k2:
        st.metric("Variables", f"{total_columns:,}")

    with k3:
        st.metric("Missing Values", f"{missing_values:,}")

    with k4:
        st.metric("Duplicate Rows", f"{duplicate_rows:,}")


    
    # =========================================================
    # EXPLORATORY DATA ANALYSIS
    # =========================================================

    NAVY = "#1F2A44"
    PINK = "#D93678"
    ORANGE = "#E97845"
    BLUE = "#6FAED6"
    YELLOW = "#E7C84B"

    CHART_BG = "#F4F6FA"
    TEXT_COLOR = "#263247"
    MUTED_COLOR = "#7A8495"

    render_html(
        """
        <div class="section-title">Exploratory Data Analysis</div>
        <div class="section-caption">
            Understanding demand patterns, delivery performance,
            operational costs, and traffic conditions
        </div>
        """
    )

    def style_chart(fig, title):
        fig.update_layout(
            title=dict(
                text=title,
                font=dict(size=17, color=NAVY)
            ),
            paper_bgcolor=CHART_BG,
            plot_bgcolor=CHART_BG,
            font=dict(
                family="Inter",
                color=TEXT_COLOR,
                size=12
            ),
            margin=dict(l=20, r=20, t=60, b=30),
            xaxis=dict(
                showgrid=False,
                zeroline=False
            ),
            yaxis=dict(
                showgrid=True,
                gridcolor="#E2E6EE",
                zeroline=False
            ),
            showlegend=False
        )
        return fig

    # ---------------------------------------------------------
    # 1. ORDER DISTRIBUTION BY ZONE
    # ---------------------------------------------------------

    st.subheader("01 · Order Distribution by Zone")

    zone_demand = (
        orders.groupby("zone")
        .size()
        .reset_index(name="orders")
        .sort_values("orders", ascending=False)
    )

    fig1 = px.bar(
        zone_demand,
        x="zone",
        y="orders",
        color_discrete_sequence=[PINK]
    )

    fig1.update_traces(
        marker_line_width=0,
        opacity=0.9
    )

    style_chart(fig1, "Order Volume Across Delivery Zones")
    st.plotly_chart(fig1, use_container_width=True)

    busiest_zone = zone_demand.iloc[0]["zone"]
    busiest_share = zone_demand.iloc[0]["orders"] / total_rows * 100

    st.caption(
        f"Insight: {busiest_zone} has the highest order volume, "
        f"representing {busiest_share:.1f}% of total orders. "
        "This concentration should be considered in regional capacity planning."
    )

    # ---------------------------------------------------------
    # 2. ORDER DISTRIBUTION BY TIME SLOT
    # ---------------------------------------------------------

    st.subheader("02 · Demand by Time Slot")

    time_order = ["Morning", "Afternoon", "Evening", "Night"]

    time_demand = (
        orders.groupby("time_slot")
        .size()
        .reindex(time_order, fill_value=0)
        .reset_index()
    )

    time_demand.columns = ["time_slot", "orders"]

    fig2 = px.bar(
        time_demand,
        x="time_slot",
        y="orders",
        color_discrete_sequence=[BLUE]
    )

    fig2.update_traces(
        marker_line_width=0,
        opacity=0.9
    )

    style_chart(fig2, "Order Volume by Time of Day")
    st.plotly_chart(fig2, use_container_width=True)

    peak_period = time_demand.loc[
        time_demand["orders"].idxmax(), "time_slot"
    ]

    st.caption(
        f"Insight: {peak_period} is the busiest time slot. "
        "Fleet and workforce allocation should account for this demand pattern."
    )

    # ---------------------------------------------------------
    # 3. OPERATIONAL COST STRUCTURE
    # ---------------------------------------------------------

    st.subheader("03 · Operational Cost Structure")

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

    fig3 = px.bar(
        cost_data,
        x="Cost Component",
        y="Average Cost",
        color="Cost Component",
        color_discrete_map={
            "Biker Cost": PINK,
            "Incentive Cost": ORANGE,
            "Operational Cost": BLUE
        }
    )

    fig3.update_traces(
        marker_line_width=0,
        opacity=0.9
    )

    style_chart(fig3, "Average Cost Components per Order")
    st.plotly_chart(fig3, use_container_width=True)

    highest_cost = cost_data.loc[
        cost_data["Average Cost"].idxmax(), "Cost Component"
    ]

    st.caption(
        f"Insight: {highest_cost} is the largest average cost component. "
        "It may represent an important opportunity for cost optimization."
    )

    # ---------------------------------------------------------
    # 4. DELIVERY TIME BY URGENCY CLASS
    # ---------------------------------------------------------

    st.subheader("04 · Delivery Performance by Urgency")

    urgency_performance = (
        orders.groupby("urgency_class")["actual_delivery_minutes"]
        .mean()
        .reset_index()
        .sort_values("actual_delivery_minutes", ascending=False)
    )

    fig4 = px.bar(
        urgency_performance,
        x="urgency_class",
        y="actual_delivery_minutes",
        color_discrete_sequence=[ORANGE]
    )

    fig4.update_traces(
        marker_line_width=0,
        opacity=0.9
    )

    style_chart(fig4, "Average Delivery Time by Urgency Class")
    st.plotly_chart(fig4, use_container_width=True)

    slowest_class = urgency_performance.iloc[0]["urgency_class"]
    slowest_time = urgency_performance.iloc[0]["actual_delivery_minutes"]

    st.caption(
        f"Insight: {slowest_class} orders have the highest average "
        f"delivery time at {slowest_time:.1f} minutes. "
        "This group may require further operational investigation."
    )

    # ---------------------------------------------------------
    # 5. TRAFFIC IMPACT ON TRAVEL TIME
    # ---------------------------------------------------------

    st.subheader("05 · Traffic Impact on Travel Time")

    traffic_analysis = (
        orders.groupby("traffic_level")["travel_time_min"]
        .mean()
        .reset_index()
    )

    traffic_analysis["traffic_level"] = pd.Categorical(
        traffic_analysis["traffic_level"],
        categories=["Low", "Medium", "High"],
        ordered=True
    )

    traffic_analysis = traffic_analysis.sort_values("traffic_level")

    fig5 = px.bar(
        traffic_analysis,
        x="traffic_level",
        y="travel_time_min",
        color_discrete_sequence=[NAVY]
    )

    fig5.update_traces(
        marker_line_width=0,
        opacity=0.9
    )

    style_chart(fig5, "Average Travel Time under Traffic Conditions")
    st.plotly_chart(fig5, use_container_width=True)

    highest_traffic = traffic_analysis.loc[
        traffic_analysis["travel_time_min"].idxmax(),
        "traffic_level"
    ]

    highest_travel_time = traffic_analysis["travel_time_min"].max()

    st.caption(
        f"Insight: {highest_traffic} traffic conditions have the highest "
        f"average travel time ({highest_travel_time:.1f} minutes). "
        "Traffic should be considered in delivery planning."
    )

elif selected_page == "Operational Diagnosis":

    # =========================================================
    # OPERATIONAL DIAGNOSIS HEADER
    # =========================================================

    render_html(
        """
        <div class="dataset-header">

            <div class="page-kicker">
                LOGISTICS DATA · ROOT CAUSE ANALYSIS
            </div>

            <div class="page-title">
                Operational Diagnosis
            </div>

            <div class="page-subtitle">
                Identifying operational drivers of delivery costs
                and developing data-supported improvement strategies.
            </div>

        </div>
        """
    )

    # =========================================================
    # ROOT CAUSE ANALYSIS DIAGRAM
    # =========================================================

    st.components.v1.html(
    
        """
        <div style="
            background:#F4F6FA;
            border:1px solid #E2E6EE;
            border-radius:18px;
            padding:18px;
            margin-top:12px;
            overflow-x:auto;
        ">

        <svg xmlns="http://www.w3.org/2000/svg"
             viewBox="0 0 1600 900"
             width="100%"
             role="img"
             aria-label="Root Cause Analysis diagram">

        <defs>
            <marker id="arrow" markerWidth="8" markerHeight="8"
                    refX="6" refY="3" orient="auto">
                <path d="M0,0 L6,3 L0,6"
                      fill="none" stroke="#7A8495"
                      stroke-width="1.2"/>
            </marker>
        </defs>

        <style>
            .box {
                stroke-width: 1.8;
                rx: 16;
            }

            .category {
                font-family: Inter, Arial, sans-serif;
                font-size: 17px;
                font-weight: 700;
                letter-spacing: 0.5px;
            }

            .content {
                font-family: Inter, Arial, sans-serif;
                font-size: 19px;
                font-weight: 600;
                fill: #263247;
            }

            .problem-text {
                fill: white;
            }

            .connector {
                fill: none;
                stroke: #7A8495;
                stroke-width: 2;
                marker-end: url(#arrow);
            }

            .legend-text {
                font-family: Inter, Arial, sans-serif;
                font-size: 15px;
                fill: #263247;
                font-weight: 500;
            }

        </style>

        <!-- PROBLEM BOX -->

        <rect x="450" y="25" width="700" height="115"
              rx="20" fill="#1F2A44"/>

        <text x="800" y="58" text-anchor="middle"
              class="category" fill="#E7C84B">
            Problem
        </text>

        <text x="800" y="91" text-anchor="middle"
              class="content problem-text">
            Delivery cost per order: 10,000 tomans
        </text>

        <text x="800" y="119" text-anchor="middle"
              class="content problem-text">
            Target: 8,000 tomans or less
        </text>


       

        <!-- TOP CONNECTORS -->

        <path d="M800 140 V180 H280 V205"
              class="connector"/>
        <path d="M800 140 V205"
              class="connector"/>
        <path d="M800 140 V180 H1320 V205"
              class="connector"/>


        <!-- COLUMN 1: WHY -->

        <rect x="45" y="205" width="470" height="95"
              class="box" fill="#FCE7F0" stroke="#D93678"/>

        <text x="280" y="235" text-anchor="middle"
              class="category" fill="#D93678">
            Why is the cost high?
        </text>

        <text x="280" y="273" text-anchor="middle"
              class="content">
            Too few orders per trip
        </text>


        <!-- COLUMN 1: ROOT CAUSE -->

        <path d="M280 300 V325" class="connector"/>

        <rect x="45" y="325" width="470" height="95"
              class="box" fill="#FCE7F0" stroke="#D93678"/>

        <text x="280" y="355" text-anchor="middle"
              class="category" fill="#D93678">
            Possible root cause
        </text>

        <text x="280" y="393" text-anchor="middle"
              class="content">
            Orders are assigned separately
        </text>


        <!-- COLUMN 1: EVIDENCE -->

        <path d="M280 420 V445" class="connector"/>

        <rect x="45" y="445" width="470" height="105"
              class="box" fill="#E8F3FA" stroke="#6FAED6"/>

        <text x="280" y="477" text-anchor="middle"
              class="category" fill="#397FA8">
            Data evidence
        </text>

        <text x="280" y="518" text-anchor="middle"
              class="content">
            45% of orders are delivered alone
        </text>


        <!-- COLUMN 1: SOLUTION -->

        <path d="M280 550 V575" class="connector"/>

        <rect x="45" y="575" width="470" height="135"
              class="box" fill="#FCEDE5" stroke="#E97845"/>

        <text x="280" y="605" text-anchor="middle"
              class="category" fill="#C45B2D">
            Proposed solution
        </text>

        <text x="280" y="645" text-anchor="middle"
              class="content">
            Order clustering
        </text>

        <text x="280" y="678" text-anchor="middle"
              class="content" font-size="16">
            Urgent, scheduled, same-route orders
        </text>


        <!-- COLUMN 2: WHY -->

        <rect x="565" y="205" width="470" height="95"
              class="box" fill="#FCE7F0" stroke="#D93678"/>

        <text x="800" y="235" text-anchor="middle"
              class="category" fill="#D93678">
            Why is the cost high?
        </text>

        <text x="800" y="273" text-anchor="middle"
              class="content">
            Delivery routes are scattered
        </text>


        <!-- COLUMN 2: ROOT CAUSE -->

        <path d="M800 300 V325" class="connector"/>

        <rect x="565" y="325" width="470" height="95"
              class="box" fill="#FCE7F0" stroke="#D93678"/>

        <text x="800" y="355" text-anchor="middle"
              class="category" fill="#D93678">
            Possible root cause
        </text>

        <text x="800" y="393" text-anchor="middle"
              class="content">
            Assignment is not zone-based
        </text>


        <!-- COLUMN 2: EVIDENCE -->

        <path d="M800 420 V445" class="connector"/>

        <rect x="565" y="445" width="470" height="105"
              class="box" fill="#E8F3FA" stroke="#6FAED6"/>

        <text x="800" y="477" text-anchor="middle"
              class="category" fill="#397FA8">
            Data evidence
        </text>

        <text x="800" y="510" text-anchor="middle"
              class="content">
            Orders over 6 km: 19% of orders,
        </text>

        <text x="800" y="535" text-anchor="middle"
              class="content">
            about 30% of cost above target
        </text>


        <!-- COLUMN 2: SOLUTION -->

        <path d="M800 550 V575" class="connector"/>

        <rect x="565" y="575" width="470" height="135"
              class="box" fill="#FCEDE5" stroke="#E97845"/>

        <text x="800" y="605" text-anchor="middle"
              class="category" fill="#C45B2D">
            Proposed solution
        </text>

        <text x="800" y="645" text-anchor="middle"
              class="content">
            Neighborhood clustering
        </text>

        <text x="800" y="678" text-anchor="middle"
              class="content">
            Based on order density and distance
        </text>


        <!-- COLUMN 3: WHY -->

        <rect x="1085" y="205" width="470" height="95"
              class="box" fill="#FCE7F0" stroke="#D93678"/>

        <text x="1320" y="235" text-anchor="middle"
              class="category" fill="#D93678">
            Why is the cost high?
        </text>

        <text x="1320" y="273" text-anchor="middle"
              class="content">
            Riders stay idle
        </text>


        <!-- COLUMN 3: ROOT CAUSE -->

        <path d="M1320 300 V325" class="connector"/>

        <rect x="1085" y="325" width="470" height="95"
              class="box" fill="#FCE7F0" stroke="#D93678"/>

        <text x="1320" y="355" text-anchor="middle"
              class="category" fill="#D93678">
            Possible root cause
        </text>

        <text x="1320" y="393" text-anchor="middle"
              class="content">
            Shifts do not match demand
        </text>


        <!-- COLUMN 3: EVIDENCE -->

        <path d="M1320 420 V445" class="connector"/>

        <rect x="1085" y="445" width="470" height="105"
              class="box" fill="#E8F3FA" stroke="#6FAED6"/>

        <text x="1320" y="477" text-anchor="middle"
              class="category" fill="#397FA8">
            Data evidence
        </text>

        <text x="1320" y="518" text-anchor="middle"
              class="content">
            Evening holds about 45% of daily orders
        </text>


        <!-- COLUMN 3: SOLUTION -->

        <path d="M1320 550 V575" class="connector"/>

        <rect x="1085" y="575" width="470" height="135"
              class="box" fill="#FCEDE5" stroke="#E97845"/>

        <text x="1320" y="605" text-anchor="middle"
              class="category" fill="#C45B2D">
            Proposed solution
        </text>

        <text x="1320" y="645" text-anchor="middle"
              class="content">
            Vehicle Mix Optimization
        </text>

        <text x="1320" y="678" text-anchor="middle"
              class="content">
            Rider numbers matched to demand
        </text>


        <!-- MERGING CONNECTORS -->

        <path d="M280 710 V745 H800"
              fill="none" stroke="#7A8495" stroke-width="2"/>

        <path d="M800 710 V745"
              fill="none" stroke="#7A8495" stroke-width="2"/>

        <path d="M1320 710 V745 H800"
              fill="none" stroke="#7A8495" stroke-width="2"/>

        <path d="M800 745 V770" class="connector"/>


        <!-- GOAL BOX -->

        <rect x="350" y="770" width="900" height="105"
              rx="20" fill="#1F2A44"/>

        <text x="800" y="800" text-anchor="middle"
              class="category" fill="#E7C84B">
            Goal
        </text>

        <text x="800" y="832" text-anchor="middle"
              class="content problem-text">
            Lower delivery cost while keeping DT60 ≥ 90%,
        </text>

        <text x="800" y="858" text-anchor="middle"
              class="content problem-text">
            TT60 ≥ 96%, Hyper Delay ≤ 1%
        </text>

        </svg>

        <div style="
            font-family:Inter,Arial,sans-serif;
            font-size:12px;
            color:#7A8495;
            text-align:center;
            padding:12px 8px 2px;
        ">
            Root causes are hypotheses to be validated through a pilot.
            Evidence is based on a synthetic dataset.
        </div>

        </div>
                """,
        height=980,
        scrolling=False
    )

elif selected_page == "Scenario Analytics":

    import random
    import plotly.express as px

    # =========================================================
    # SCENARIO ANALYTICS HEADER
    # =========================================================

    render_html("""
    <div class="dataset-header">
        <div class="page-kicker">LOGISTICS DATA · SCENARIO ANALYSIS</div>
        <div class="page-title">Scenario Analytics</div>
        <div class="page-subtitle">
            Exploring different operational scenarios to identify
            opportunities for improving logistics performance.
        </div>
    </div>
    """)

    # =========================================================
    # SCENARIO SELECTOR
    # =========================================================

    selected_scenario = st.selectbox(
        "SELECT A SCENARIO",
        [
            "Neighborhood Clustering",
            "Orders Clustering",
            "Vehicle Mix Optimization"
        ],
        index=0
    )

    if selected_scenario == "Neighborhood Clustering":

        # =====================================================
        # 1. COLORS AND CONFIGURATION
        # =====================================================

        ZONE_COLORS = {
            "Central": "#E7C84B",
            "North": "#6FAED6",
            "South": "#78B98A",
            "East": "#D93678",
            "West": "#E97845"
        }

        NAVY = "#1F2A44"
        TEXT = "#263247"
        MUTED = "#7A8495"

        zone_order = ["Central", "North", "South", "East", "West"]
        slot_order = ["Morning", "Afternoon", "Evening", "Night"]

        # =====================================================
        # 2. LOAD AND VALIDATE DATA
        # =====================================================

        required_columns = [
            "order_id",
            "zone",
            "time_slot",
            "available_bikers",
            "fleet_utilization",
            "biker_cost",
            "incentive_cost",
            "operational_cost",
            "total_cost",
            "distance_km",
            "item_count",
            "urgency_class",
            "vehicle_type",
            "traffic_level",
            "picking_time_min",
            "dispatch_wait_min",
            "travel_time_min"
        ]

        missing_columns = [
            c for c in required_columns if c not in orders.columns
        ]

        if missing_columns:
            st.error(
                "Dataset is missing required columns: "
                + ", ".join(missing_columns)
            )
            st.stop()

        data = orders.copy()

        data = data[
            data["zone"].isin(zone_order)
            & data["time_slot"].isin(slot_order)
        ].copy()

        if data.empty:
            st.error("No valid records found in the dataset.")
            st.stop()

        # =====================================================
        # 3. PAGE STYLING
        # =====================================================

        render_html("""
        <style>

        .zone-card {
            padding: 17px 15px;
            border-radius: 15px;
            min-height: 120px;
            margin-bottom: 10px;
            border: 1px solid rgba(31,42,68,0.07);
        }

        .zone-card-name {
            font-size: 12px;
            font-weight: 800;
            letter-spacing: 1px;
            color: #1F2A44;
            text-transform: uppercase;
        }

        .zone-card-number {
            font-size: 27px;
            font-weight: 800;
            color: #1F2A44;
            margin-top: 12px;
            line-height: 1.2;
        }

        .zone-card-share {
            font-size: 12px;
            color: #344054;
            margin-top: 5px;
            font-weight: 600;
        }

        .scenario-panel-title {
            font-size: 18px;
            font-weight: 800;
            color: #1F2A44;
            margin: 8px 0 3px 0;
        }

        .result-card {
            background: #FFFFFF;
            border: 1px solid #E5E9F0;
            border-radius: 13px;
            padding: 15px;
            min-height: 105px;
        }

        .result-label {
            color: #7A8495;
            font-size: 10px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: .5px;
        }

        .result-value {
            color: #1F2A44;
            font-size: 22px;
            font-weight: 800;
            margin-top: 9px;
            line-height: 1.3;
        }

        .result-detail {
            color: #7A8495;
            font-size: 10px;
            margin-top: 4px;
        }

        .conclusion-box {
            background: #FFFDF5;
            border-left: 4px solid #E7C84B;
            border-radius: 10px;
            padding: 17px 20px;
            color: #344054;
            font-size: 14px;
            line-height: 2;
            direction: rtl;
            text-align: right;
            margin-top: 18px;
        }

        .section-divider {
            height: 1px;
            background: #E8EBF0;
            margin: 22px 0;
        }

        </style>
        """)

        # =====================================================
        # 4. DAILY ORDER DISTRIBUTION
        # =====================================================

        zone_daily_orders = (
            data.groupby("zone")["order_id"]
            .count()
            .reindex(zone_order, fill_value=0)
        )

        total_daily_orders = int(zone_daily_orders.sum())

        st.markdown(
            '<div class="scenario-panel-title">'
            'Daily Order Distribution by Zone</div>',
            unsafe_allow_html=True
        )

        st.caption(
            f"{total_daily_orders:,} orders across five operational zones."
        )

        zone_columns = st.columns(5)

        for col, zone in zip(zone_columns, zone_order):

            with col:

                count = int(zone_daily_orders[zone])
                share = count / total_daily_orders * 100

                render_html(f"""
                <div class="zone-card"
                     style="background:{ZONE_COLORS[zone]}">

                    <div class="zone-card-name">{zone}</div>

                    <div class="zone-card-number">
                        {count:,}
                    </div>

                    <div class="zone-card-share">
                        {share:.1f}% of daily orders
                    </div>

                </div>
                """)

        # =====================================================
        # 5. OPTIMIZATION MODEL
        # =====================================================

        st.markdown(
            '<div class="scenario-panel-title">'
            'Courier Allocation Optimization</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "The total fleet is fixed within each time slot. "
            "Couriers are redistributed between zones to minimize "
            "modeled pressure-related operating costs."
        )

        # The dataset stores a slightly different available_bikers
        # value for individual orders. Median is used as the
        # representative current fleet for each zone-time group.

        group_stats = (
            data.groupby(["time_slot", "zone"])
            .agg(
                Orders=("order_id", "count"),
                Current_Couriers=("available_bikers", "median")
            )
            .reset_index()
        )

        group_stats["Current_Couriers"] = (
            group_stats["Current_Couriers"]
            .round()
            .clip(lower=1)
            .astype(int)
        )

        # Estimate the common cost scaling factor used by the
        # synthetic dataset generator.
        #
        # This reconstructs expected raw costs before the common
        # calibration factor was applied.

        vehicle_factor = np.where(
            data["vehicle_type"].eq("Motorcycle"),
            1.0,
            np.where(
                data["vehicle_type"].eq("Car"),
                1.35,
                1.55
            )
        )

        raw_biker_expected = (
            3900
            + data["distance_km"] * 220
            + 450 * (vehicle_factor - 1)
            + np.maximum(data["fleet_utilization"] - 0.85, 0) * 650
        )

        raw_incentive_expected = (
            900
            + np.maximum(data["fleet_utilization"] - 0.70, 0) * 850
            + 220 * data["urgency_class"].eq("Express").astype(int)
        )

        raw_operational_expected = (
            1900
            + data["item_count"] * 65
            + 250 * data["vehicle_type"].ne("Motorcycle").astype(int)
            + 180 * data["traffic_level"].eq("High").astype(int)
        )

        expected_raw_total = (
            raw_biker_expected
            + raw_incentive_expected
            + raw_operational_expected
        ).sum()

        cost_scale = (
            data["total_cost"].sum() / expected_raw_total
        )

        # =====================================================
        # 6. PRESSURE COST FUNCTION
        # =====================================================

        def pressure_cost_for_group(group, courier_count):

            utilization = (
                len(group) / (courier_count * 7.0)
            )

            biker_pressure = (
                np.maximum(utilization - 0.85, 0) * 650
            )

            incentive_pressure = (
                np.maximum(utilization - 0.70, 0) * 850
            )

            return (
                len(group)
                * (biker_pressure + incentive_pressure)
                * cost_scale
            )

        # =====================================================
        # 7. EXACT INTEGER ALLOCATION USING DYNAMIC PROGRAMMING
        # =====================================================

        def optimize_slot(slot_data):

            slot_groups = {}

            for zone in zone_order:

                group = slot_data[
                    slot_data["zone"] == zone
                ].copy()

                if group.empty:
                    return None

                slot_groups[zone] = group

            current_allocation = {}

            for zone in zone_order:

                group = slot_groups[zone]

                current_allocation[zone] = int(
                    group["available_bikers"].median().round()
                )

            total_fleet = sum(current_allocation.values())

            # Dynamic programming:
            # State = number of couriers allocated so far.
            # Value = minimum cost and secondary deviation score.

            dp = {
                0: (0.0, 0, ())
            }

            for zone in zone_order:

                group = slot_groups[zone]
                next_dp = {}

                remaining_zones = (
                    len(zone_order) - zone_order.index(zone) - 1
                )

                for used, state in dp.items():

                    old_cost, old_deviation, old_choices = state

                    min_couriers = 1
                    max_couriers = (
                        total_fleet - used - remaining_zones
                    )

                    for couriers in range(
                        min_couriers,
                        max_couriers + 1
                    ):

                        new_used = used + couriers

                        group_cost = pressure_cost_for_group(
                            group,
                            couriers
                        )

                        deviation = abs(
                            couriers - current_allocation[zone]
                        )

                        candidate = (
                            old_cost + group_cost,
                            old_deviation + deviation,
                            old_choices + (couriers,)
                        )

                        existing = next_dp.get(new_used)

                        if (
                            existing is None
                            or candidate[:2] < existing[:2]
                        ):
                            next_dp[new_used] = candidate

                dp = next_dp

            best = dp.get(total_fleet)

            if best is None:
                return None

            optimized_allocation = dict(
                zip(zone_order, best[2])
            )

            return current_allocation, optimized_allocation

        # =====================================================
        # 8. OPTIMIZE ALL TIME SLOTS
        # =====================================================

        allocation_results = []

        allocation_lookup = {}

        for slot in slot_order:

            slot_data = data[
                data["time_slot"] == slot
            ].copy()

            if slot_data.empty:
                continue

            result = optimize_slot(slot_data)

            if result is None:
                st.error(
                    f"Could not optimize allocation for {slot}."
                )
                st.stop()

            current_allocation, optimized_allocation = result

            allocation_lookup[slot] = optimized_allocation

            for zone in zone_order:

                group = slot_data[
                    slot_data["zone"] == zone
                ]

                current = current_allocation[zone]
                proposed = optimized_allocation[zone]

                allocation_results.append({
                    "Time Slot": slot,
                    "Zone": zone,
                    "Orders": len(group),
                    "Current Couriers": current,
                    "Allocated Couriers": proposed,
                    "Change": proposed - current,
                    "Orders/Courier Before": len(group) / current,
                    "Orders/Courier After": len(group) / proposed
                })

        allocation_df = pd.DataFrame(allocation_results)

        # =====================================================
        # 9. RECOMPUTE COST AND DELIVERY PERFORMANCE
        # =====================================================

        data["optimized_couriers"] = data.apply(
            lambda row: allocation_lookup[
                row["time_slot"]
            ][row["zone"]],
            axis=1
        )

        data["zone_time_order_volume"] = (
        data.groupby(["time_slot", "zone"])["order_id"]
        .transform("count")
    )
        data["new_utilization"] = (
            data["zone_time_order_volume"]
            / (data["optimized_couriers"] * 7.0)
        )

        old_pressure = (
            np.maximum(data["fleet_utilization"] - 0.85, 0) * 650
            + np.maximum(data["fleet_utilization"] - 0.70, 0) * 850
        )

        new_pressure = (
            np.maximum(data["new_utilization"] - 0.85, 0) * 650
            + np.maximum(data["new_utilization"] - 0.70, 0) * 850
        )

        data["optimized_total_cost"] = (
            data["total_cost"]
            + (new_pressure - old_pressure) * cost_scale
        )

        data["optimized_total_cost"] = (
            data["optimized_total_cost"].clip(lower=0)
        )

        # Recalculate dispatch wait using the same pressure
        # relationship as the original synthetic generator.

        old_dispatch_pressure = (
            np.maximum(data["fleet_utilization"] - 0.75, 0) * 8
        )

        new_dispatch_pressure = (
            np.maximum(data["new_utilization"] - 0.75, 0) * 8
        )

        data["optimized_dispatch_wait"] = (
            data["dispatch_wait_min"]
            + new_dispatch_pressure
            - old_dispatch_pressure
        ).clip(0.5, 40)

        data["optimized_delivery_time"] = (
            data["picking_time_min"]
            + data["optimized_dispatch_wait"]
            + data["travel_time_min"]
        )

        baseline_delivery_time = (
            data["picking_time_min"]
            + data["dispatch_wait_min"]
            + data["travel_time_min"]
        )

        dt60_before = (
            baseline_delivery_time <= 60
        ).mean() * 100

        dt60_after = (
            data["optimized_delivery_time"] <= 60
        ).mean() * 100

        # =====================================================
        # 10. WHOLE-DAY COST RESULTS
        # =====================================================

        baseline_total_cost = data["total_cost"].sum()
        optimized_total_cost = data["optimized_total_cost"].sum()

        baseline_cpo = baseline_total_cost / len(data)
        optimized_cpo = optimized_total_cost / len(data)

        total_savings = (
            baseline_total_cost - optimized_total_cost
        )

        saving_percentage = (
            total_savings / baseline_total_cost * 100
            if baseline_total_cost else 0
        )

        daily_cost_target = 8000
        target_reduction = 20.0

        target_savings = (
            (baseline_cpo - daily_cost_target) * len(data)
        )

        target_progress = (
            total_savings / target_savings * 100
            if target_savings > 0 else 0
        )

        target_progress = float(
            np.clip(target_progress, 0, 100)
        )

        # =====================================================
        # 11. COURIER ALLOCATION PANEL
        # =====================================================

        map_col, allocation_col = st.columns(2, gap="large")

        with map_col:

            st.markdown(
                '<div class="scenario-panel-title">'
                'Tehran Zone Map</div>',
                unsafe_allow_html=True
            )

            st.caption(
                "Schematic representation of operational zones."
            )

            map_path = BASE_DIR / "assets" / "tehran_map_navy.png"

            if map_path.exists():

                st.image(
                    str(map_path),
                    use_container_width=True
                )

            else:

                st.warning(
                    "Map image not found. Place "
                    "tehran_map_navy.png inside the assets folder."
                )

        with allocation_col:

            st.markdown(
                '<div class="scenario-panel-title">'
                'Optimized Courier Allocation</div>',
                unsafe_allow_html=True
            )

            st.caption(
                "Select a time slot to inspect the optimized "
                "distribution of the existing fleet."
            )

            selected_slot = st.radio(
                "TIME SLOT",
                slot_order,
                index=2,
                horizontal=True,
                key="neighborhood_time_slot"
            )

            selected_allocation = allocation_df[
                allocation_df["Time Slot"] == selected_slot
            ].copy()

            total_orders_slot = int(
                selected_allocation["Orders"].sum()
            )

            total_current_slot = int(
                selected_allocation["Current Couriers"].sum()
            )

            total_proposed_slot = int(
                selected_allocation["Allocated Couriers"].sum()
            )

            summary_col1, summary_col2 = st.columns(2)

            with summary_col1:

                st.metric(
                    "Total Orders",
                    f"{total_orders_slot:,}"
                )

            with summary_col2:

                st.metric(
                    "Total Couriers",
                    f"{total_current_slot} → {total_proposed_slot}"
                )

            display_allocation = selected_allocation[
                [
                    "Zone",
                    "Orders",
                    "Current Couriers",
                    "Allocated Couriers",
                    "Change",
                    "Orders/Courier Before",
                    "Orders/Courier After"
                ]
            ].copy()

            display_allocation.columns = [
                "Zone",
                "Orders",
                "Current",
                "Allocated",
                "Change",
                "Before",
                "After"
            ]

            display_allocation["Before"] = (
                display_allocation["Before"].round(1)
            )

            display_allocation["After"] = (
                display_allocation["After"].round(1)
            )

            st.dataframe(
                display_allocation,
                use_container_width=True,
                hide_index=True,
                height=250
            )

            # =================================================
            # ALLOCATION COMPARISON CHART
            # =================================================

            chart_df = selected_allocation.melt(
                id_vars=["Zone"],
                value_vars=[
                    "Current Couriers",
                    "Allocated Couriers"
                ],
                var_name="Stage",
                value_name="Couriers"
            )

            fig = px.bar(
                chart_df,
                x="Zone",
                y="Couriers",
                color="Stage",
                barmode="group",
                color_discrete_map={
                    "Current Couriers": "#AEB6C3",
                    "Allocated Couriers": NAVY
                },
                category_orders={
                    "Zone": zone_order,
                    "Stage": [
                        "Current Couriers",
                        "Allocated Couriers"
                    ]
                }
            )

            fig.update_layout(
                height=290,
                margin=dict(l=10, r=10, t=15, b=10),
                paper_bgcolor="white",
                plot_bgcolor="white",
                font=dict(
                    family="Inter, Arial",
                    color=TEXT,
                    size=11
                ),
                legend=dict(
                    orientation="h",
                    yanchor="bottom",
                    y=1.02,
                    xanchor="left",
                    x=0
                ),
                xaxis_title=None,
                yaxis_title="Number of Couriers"
            )

            fig.update_yaxes(
                gridcolor="#EDF0F4",
                zeroline=False
            )

            fig.update_xaxes(showgrid=False)

            st.plotly_chart(
                fig,
                use_container_width=True,
                config={"displayModeBar": False}
            )

            if total_current_slot == total_proposed_slot:

                st.success(
                    "Fleet size preserved. No couriers were added or removed."
                )

            else:

                st.error(
                    "Fleet validation failed."
                )

        # =====================================================
        # 12. FULL ALLOCATION TABLE
        # =====================================================

        st.markdown(
            '<div class="section-divider"></div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="scenario-panel-title">'
            'Complete Daily Allocation Plan</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Optimized courier distribution across all five zones "
            "and four time slots."
        )

        st.dataframe(
            allocation_df.round(1),
            use_container_width=True,
            hide_index=True,
            height=390
        )

        # =====================================================
        # 13. SCENARIO RESULT
        # =====================================================

        st.markdown(
            '<div class="section-divider"></div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="scenario-panel-title">'
            'Scenario Result</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Whole-day assessment based on the optimized allocation."
        )

        if total_savings >= 0:

            saving_value = f"{total_savings:,.0f} T"
            saving_detail = f"{saving_percentage:.2f}% cost reduction"

        else:

            saving_value = f"{abs(total_savings):,.0f} T"
            saving_detail = (
                f"{abs(saving_percentage):.2f}% cost increase"
            )

        result_metrics = [
            (
                "Total Orders",
                f"{len(data):,}",
                "Orders in the dataset"
            ),
            (
                "Total Fleet",
                f"{allocation_df['Current Couriers'].sum():,}",
                "Fixed total fleet across all slots"
            ),
            (
                "Cost per Order · Before",
                f"{baseline_cpo:,.0f} T",
                "Baseline CPO"
            ),
            (
                "Cost per Order · After",
                f"{optimized_cpo:,.0f} T",
                "Optimized CPO"
            ),
            (
                "Total Cost Saving",
                saving_value,
                saving_detail
            ),
            (
                "DT60 · Before",
                f"{dt60_before:.2f}%",
                "Time-based delivery within 60 min"
            ),
            (
                "DT60 · After",
                f"{dt60_after:.2f}%",
                "Recalculated delivery time"
            ),
            (
                "Cost Target",
                "8,000 T",
                "Target cost per order"
            )
        ]

        metric_rows = [
            st.columns(4),
            st.columns(4)
        ]

        for i, (label, value, detail) in enumerate(result_metrics):

            row = i // 4
            col = i % 4

            with metric_rows[row][col]:

                render_html(f"""
                <div class="result-card">

                    <div class="result-label">{label}</div>

                    <div class="result-value">{value}</div>

                    <div class="result-detail">{detail}</div>

                </div>
                """)

        # =====================================================
        # 14. COST TARGET PROGRESS
        # =====================================================

        st.markdown(
            '<div class="scenario-panel-title" '
            'style="font-size:15px;margin-top:22px;">'
            'Progress Toward Cost Reduction Target'
            '</div>',
            unsafe_allow_html=True
        )

        st.progress(target_progress / 100)

        progress_col1, progress_col2 = st.columns(2)

        with progress_col1:

            st.caption(
                f"Target progress: {target_progress:.1f}%"
            )

        with progress_col2:

            st.caption(
                "Target: 20% reduction in cost per order"
            )

        # =====================================================
        # 15. CONCLUSION
        # =====================================================

        if total_savings > 0:

            conclusion = (
                f"مدل تخصیص مجدد پیک‌ها توانسته است با ثابت نگه داشتن "
                f"تعداد کل ناوگان، هزینه عملیاتی را به میزان "
                f"{total_savings:,.0f} تومان کاهش دهد. "
                f"درصد کاهش هزینه برابر با {saving_percentage:.2f} درصد است. "
                f"این نتیجه نشان می‌دهد که بازتوزیع پیک‌ها بین نواحی "
                f"و بازه‌های زمانی می‌تواند بخشی از فشار هزینه را کاهش دهد."
            )

        elif total_savings < 0:

            conclusion = (
                f"با وجود ثابت ماندن تعداد کل پیک‌ها، تخصیص جدید "
                f"هزینه مدل‌شده را به میزان {abs(total_savings):,.0f} "
                f"تومان افزایش داده است. بنابراین این بازتوزیع، "
                f"در چارچوب فرضیات فعلی مدل، راهکار کاهنده هزینه نیست."
            )

        else:

            conclusion = (
                "تخصیص جدید در چارچوب تابع هزینه فعلی، تغییری در "
                "هزینه کل ایجاد نکرده است. تعداد کل پیک‌ها ثابت مانده "
                "و بازتوزیع انجام شده است."
            )

        render_html(f"""
        <div class="conclusion-box">
            {conclusion}
        </div>
        """)

        # =====================================================
        # 16. MODEL ASSUMPTIONS
        # =====================================================

        with st.expander("Model assumptions and limitations"):

            st.markdown("""
            - The total courier fleet is fixed separately within each time slot.
            - Couriers can be redistributed between the five operational zones.
            - The optimization minimizes pressure-related biker and incentive costs.
            - The cost adjustment uses the common calibration factor estimated
              from the synthetic dataset.
            - Dispatch waiting time is adjusted using the original pressure
              relationship in the data generator.
            - The dataset is synthetic and does not represent actual company
              operations.
            - This model does not include geographic travel between zones,
              courier shift scheduling, or a minimum service-level constraint.
            - DT60 is recalculated from modeled delivery time and is not the
              original calibrated dt60_flag.
            """)

        # =====================================================
        # 17. FOOTER
        # =====================================================

        st.markdown(
            """
            <div style="
                text-align:center;
                color:#8992A0;
                font-size:10px;
                padding:22px 0 8px 0;
            ">
                Academic Simulation · All data shown on this page
                is synthetic and does not represent actual
                Snapp! Market operations.
            </div>
            """,
            unsafe_allow_html=True
        )

    
    elif selected_scenario == "Orders Clustering":

        # =====================================================
        # ORDERS CLUSTERING
        # =====================================================

        st.markdown(
            "## Orders Clustering"
        )

        st.caption(
            "Express delivery vs. consolidated order dispatch"
        )

        st.info(
            "Academic simulation using synthetic logistics data. "
            "Route duration and shared courier cost are modeled assumptions."
        )

        # -----------------------------------------------------
        # SIMULATION FUNCTION
        # -----------------------------------------------------

        @st.cache_data(show_spinner=False)
        def simulate_order_clustering(data, target_batch_size):

            data = data.copy()

            data["order_timestamp"] = pd.to_datetime(
                data["order_timestamp"]
            )

            express = data[
                data["urgency_class"] == "Express"
            ].copy()

            standard = data[
                data["urgency_class"] == "Standard"
            ].copy()

            standard = standard.sort_values(
                ["zone", "order_timestamp"]
            )

            total_standard_cost_before = standard["total_cost"].sum()

            total_standard_cost_after = 0
            standard_dispatches = 0
            consolidated_orders = 0
            standard_sla_met = 0

            batch_sizes = []
            batch_records = []

            batch_id = 1

            # -------------------------------------------------
            # GROUP ORDERS BY ZONE
            # -------------------------------------------------

            for zone, zone_data in standard.groupby("zone"):

                records = zone_data.to_dict("records")

                i = 0

                while i < len(records):

                    group = [records[i]]

                    first_time = records[i]["order_timestamp"]

                    j = i + 1

                    # -----------------------------------------
                    # TRY TO ADD ORDERS TO CURRENT BATCH
                    # -----------------------------------------

                    while (
                        j < len(records)
                        and len(group) < target_batch_size
                    ):

                        candidate = records[j]

                        waiting_time = (
                            candidate["order_timestamp"] - first_time
                        ).total_seconds() / 60

                        # Maximum waiting window: 6 hours
                        if waiting_time > 360:
                            break

                        proposed_group = group + [candidate]

                        dispatch_time = max(
                            order["order_timestamp"]
                            for order in proposed_group
                        )

                        # Approximate shared route duration
                        route_duration = (
                            sum(
                                order["picking_time_min"]
                                for order in proposed_group
                            )
                            +
                            max(
                                order["travel_time_min"]
                                for order in proposed_group
                            )
                        )

                        # Check SLA for every order in the batch
                        feasible = True

                        for order in proposed_group:

                            waiting = (
                                dispatch_time - order["order_timestamp"]
                            ).total_seconds() / 60

                            predicted_delivery = (
                                waiting + route_duration
                            )

                            if (
                                predicted_delivery
                                > order["promised_delivery_minutes"]
                            ):
                                feasible = False
                                break

                        if feasible:
                            group.append(candidate)
                            j += 1

                        else:
                            break

                    # -----------------------------------------
                    # CALCULATE BATCH COST AND SLA
                    # -----------------------------------------

                    group_df = pd.DataFrame(group)

                    group_size = len(group)

                    dispatch_time = group_df[
                        "order_timestamp"
                    ].max()

                    route_duration = (
                        group_df["picking_time_min"].sum()
                        +
                        group_df["travel_time_min"].max()
                    )

                    predicted_times = []

                    for _, order in group_df.iterrows():

                        waiting = (
                            dispatch_time - order["order_timestamp"]
                        ).total_seconds() / 60

                        predicted_times.append(
                            waiting + route_duration
                        )

                    sla_count = sum(
                        predicted <= promised
                        for predicted, promised in zip(
                            predicted_times,
                            group_df["promised_delivery_minutes"]
                        )
                    )

                    standard_sla_met += sla_count

                    # One biker cost per batch
                    batch_cost = (
                        group_df["biker_cost"].mean()
                        +
                        group_df["incentive_cost"].sum()
                        +
                        group_df["operational_cost"].sum()
                    )

                    total_standard_cost_after += batch_cost

                    standard_dispatches += 1
                    consolidated_orders += group_size

                    batch_sizes.append(group_size)

                    batch_records.append({
                        "Batch ID": batch_id,
                        "Zone": zone,
                        "Orders": group_size,
                        "Dispatch Time": dispatch_time,
                        "Estimated Route Time (min)": round(
                            route_duration, 1
                        ),
                        "Batch Cost": round(batch_cost, 2),
                        "SLA Met": sla_count,
                        "SLA Rate (%)": round(
                            sla_count / group_size * 100, 2
                        )
                    })

                    batch_id += 1

                    i += group_size

            # -------------------------------------------------
            # EXPRESS COST AND SLA
            # -------------------------------------------------

            express_cost = express["total_cost"].sum()

            # Recalculate Express SLA from delivery duration and promised time.
            # Do not rely on the pre-existing promise_met_flag for the simulation.
            express_sla = (
                express["actual_delivery_minutes"]
                <= express["promised_delivery_minutes"]
            ).sum()

            # -------------------------------------------------
            # FINAL KPIs
            # -------------------------------------------------

            total_cost_before = data["total_cost"].sum()

            total_cost_after = (
                express_cost + total_standard_cost_after
            )

            cost_saving = (
                total_cost_before - total_cost_after
            )

            saving_pct = (
                cost_saving / total_cost_before * 100
                if total_cost_before > 0 else 0
            )

            total_sla_met = express_sla + standard_sla_met

            sla_pct = (
                total_sla_met / len(data) * 100
            )

            baseline_sla_met = (
                data["actual_delivery_minutes"]
                <= data["promised_delivery_minutes"]
            ).sum()
            baseline_sla_pct = baseline_sla_met / len(data) * 100
            express_sla_pct = (
                express_sla / len(express) * 100 if len(express) else 0
            )
            standard_sla_pct = (
                standard_sla_met / len(standard) * 100 if len(standard) else 0
            )

            return {
                "express_orders": len(express),
                "standard_orders": len(standard),
                "consolidated_orders": consolidated_orders,
                "standard_dispatches": standard_dispatches,
                "total_dispatches": (
                    len(express) + standard_dispatches
                ),
                "cost_before": total_cost_before,
                "cost_after": total_cost_after,
                "cost_saving": cost_saving,
                "saving_pct": saving_pct,
                "sla_pct": sla_pct,
                "baseline_sla_pct": baseline_sla_pct,
                "express_sla_pct": express_sla_pct,
                "standard_sla_pct": standard_sla_pct,
                "avg_cost_before": total_cost_before / len(data),
                "avg_cost_after": total_cost_after / len(data),
                "dispatches_avoided": len(standard) - standard_dispatches,
                "batch_sizes": batch_sizes,
                "batch_details": pd.DataFrame(batch_records)
            }

        # -----------------------------------------------------
        # SCENARIO CONTROLS
        # -----------------------------------------------------

        st.divider()

        st.subheader("Clustering Configuration")

        control_col1, control_col2 = st.columns(2)

        with control_col1:

            selected_batch_size = st.select_slider(
                "Target Batch Size",
                options=[2, 3, 4],
                value=3
            )

        with control_col2:

            st.metric(
                "Maximum Waiting Window",
                "6 Hours"
            )

        # -----------------------------------------------------
        # RUN SELECTED SCENARIO
        # -----------------------------------------------------

        result = simulate_order_clustering(
            orders,
            selected_batch_size
        )

        st.divider()

        st.subheader("Operational Results")

        # -----------------------------------------------------
        # KPI CARDS
        # -----------------------------------------------------

        k1, k2, k3, k4 = st.columns(4)

        k1.metric(
            "Express Orders",
            f'{result["express_orders"]:,}'
        )

        k2.metric(
            "Consolidated Orders",
            f'{result["consolidated_orders"]:,}'
        )

        k3.metric(
            "Total Dispatches",
            f'{result["total_dispatches"]:,}'
        )

        k4.metric(
            "Cost Reduction",
            f'{result["saving_pct"]:.2f}%'
        )

        # -----------------------------------------------------
        # RESPONSE ANALYSIS
        # -----------------------------------------------------

        st.divider()
        st.subheader("Cost & Service-Level Analysis")

        metric_cols = st.columns(4)
        metric_cols[0].metric(
            "Cost Before",
            f'{result["cost_before"]:,.0f}'
        )
        metric_cols[1].metric(
            "Cost After",
            f'{result["cost_after"]:,.0f}',
            delta=f'{result["cost_saving"]:,.0f}',
            delta_color="normal"
        )
        metric_cols[2].metric(
            "Average Cost / Order",
            f'{result["avg_cost_after"]:,.0f}',
            delta=f'{result["avg_cost_after"] - result["avg_cost_before"]:,.0f}',
            delta_color="inverse"
        )
        metric_cols[3].metric(
            "Dispatches Avoided",
            f'{result["dispatches_avoided"]:,}'
        )

        st.caption(
            "Cost values use the dataset's synthetic cost units. "
            "A batch is modeled as one courier cost plus the summed "
            "incentive and operational costs of its orders."
        )

        sla_col1, sla_col2, sla_col3 = st.columns(3)
        sla_col1.metric(
            "Baseline SLA",
            f'{result["baseline_sla_pct"]:.2f}%'
        )
        sla_col2.metric(
            "Express SLA After",
            f'{result["express_sla_pct"]:.2f}%'
        )
        sla_col3.metric(
            "Standard SLA After",
            f'{result["standard_sla_pct"]:.2f}%'
        )

        st.markdown("#### Cost Comparison")
        cost_comparison = pd.DataFrame({
            "Scenario": ["Before clustering", "After clustering"],
            "Total Cost": [result["cost_before"], result["cost_after"]],
            "Average Cost per Order": [
                result["avg_cost_before"], result["avg_cost_after"]
            ]
        })
        st.bar_chart(
            cost_comparison.set_index("Scenario")[
                ["Total Cost", "Average Cost per Order"]
            ],
            height=300
        )

        st.markdown("#### Batch Size Distribution")
        if result["batch_sizes"]:
            batch_distribution = (
                pd.Series(result["batch_sizes"], name="Batch Size")
                .value_counts()
                .sort_index()
                .rename_axis("Orders per Dispatch")
                .reset_index(name="Number of Dispatches")
            )
            st.bar_chart(
                batch_distribution.set_index("Orders per Dispatch"),
                height=260
            )
            st.caption(
                f'Average standard batch size: '
                f'{sum(result["batch_sizes"]) / len(result["batch_sizes"]):.2f} orders.'
            )
        else:
            st.warning("No standard batches were generated.")

        st.markdown("#### Batch-Level Details")
        if not result["batch_details"].empty:
            st.dataframe(
                result["batch_details"].head(100),
                use_container_width=True,
                hide_index=True
            )
            if len(result["batch_details"]) > 100:
                st.caption(
                    f'Showing first 100 of {len(result["batch_details"]):,} batches.'
                )
        else:
            st.info("No batch detail records are available.")

        st.markdown("#### Interpretation")
        if result["cost_saving"] > 0:
            st.success(
                f'Under the current simulation assumptions, clustering reduces '
                f'total modeled cost by {result["cost_saving"]:,.0f} '
                f'({result["saving_pct"]:.2f}%), or '
                f'{result["avg_cost_before"] - result["avg_cost_after"]:,.2f} '
                f'per order on average.'
            )
        elif result["cost_saving"] < 0:
            st.warning(
                f'Under the current simulation assumptions, clustering increases '
                f'total modeled cost by {abs(result["cost_saving"]):,.0f} '
                f'({abs(result["saving_pct"]):.2f}%).'
            )
        else:
            st.info("The modeled total cost is unchanged.")

        sla_change = result["sla_pct"] - result["baseline_sla_pct"]
        if sla_change >= 0:
            st.info(
                f'Overall modeled SLA changes from '
                f'{result["baseline_sla_pct"]:.2f}% to '
                f'{result["sla_pct"]:.2f}% '
                f'(change: +{sla_change:.2f} percentage points).'
            )
        else:
            st.warning(
                f'Overall modeled SLA changes from '
                f'{result["baseline_sla_pct"]:.2f}% to '
                f'{result["sla_pct"]:.2f}% '
                f'(change: {sla_change:.2f} percentage points).'
            )

        st.caption(
            "Interpretation is limited to this synthetic simulation. "
            "The shared-route duration and one-courier-per-batch cost are "
            "simplifying assumptions, not measured operational outcomes."
        )

    elif selected_scenario == "Vehicle Mix Optimization":

        st.markdown("## Vehicle Mix Optimization")
        st.caption("Assumption-based comparison of vehicle allocation scenarios")
        st.info(
            "Academic simulation using synthetic order data. The dataset does not "
            "contain actual fleet counts, vehicle capacities, or vehicle-specific "
            "delivery-time measurements. Results below are scenario estimates, "
            "not operational facts."
        )

        required_vehicle_cols = [
            "vehicle_type", "distance_km", "item_count", "traffic_level",
            "total_cost", "biker_cost", "operational_cost"
        ]
        missing_vehicle_cols = [
            c for c in required_vehicle_cols if c not in orders.columns
        ]

        if missing_vehicle_cols:
            st.error(
                "Vehicle Mix cannot run because required columns are missing: "
                + ", ".join(missing_vehicle_cols)
            )
        else:
            vehicle_data = orders.copy()
            vehicle_data["vehicle_type"] = vehicle_data["vehicle_type"].astype(str)

            st.markdown("### Scenario Assumptions")
            a1, a2, a3 = st.columns(3)
            with a1:
                motorcycle_capacity = st.number_input(
                    "Motorcycle order capacity", min_value=1, max_value=10,
                    value=2, step=1
                )
            with a2:
                car_capacity = st.number_input(
                    "Car order capacity", min_value=1, max_value=20,
                    value=5, step=1
                )
            with a3:
                van_capacity = st.number_input(
                    "Van order capacity", min_value=1, max_value=40,
                    value=12, step=1
                )

            b1, b2, b3 = st.columns(3)
            with b1:
                car_cost_factor = st.number_input(
                    "Car cost multiplier", min_value=1.0, max_value=3.0,
                    value=1.35, step=0.05
                )
            with b2:
                van_cost_factor = st.number_input(
                    "Van cost multiplier", min_value=1.0, max_value=3.0,
                    value=1.55, step=0.05
                )
            with b3:
                max_motorcycle_distance = st.number_input(
                    "Motorcycle distance limit (km)", min_value=1.0,
                    max_value=50.0, value=8.0, step=0.5
                )

            # Transparent heuristic: retain the current type unless an order's
            # size/distance suggests a larger assumed capacity is needed.
            def assign_vehicle(row):
                if row["item_count"] > car_capacity:
                    return "Van"
                if row["item_count"] > motorcycle_capacity or row["distance_km"] > max_motorcycle_distance:
                    return "Car"
                return "Motorcycle"

            vehicle_data["proposed_vehicle"] = vehicle_data.apply(assign_vehicle, axis=1)
            vehicle_data["current_vehicle"] = vehicle_data["vehicle_type"]

            # Cost proxy: keep observed total cost as the anchor. For changed
            # assignments, adjust the observed biker+operational portion using
            # the user-selected vehicle factor. This is explicitly an estimate.
            vehicle_factor = {"Motorcycle": 1.0, "Car": car_cost_factor, "Van": van_cost_factor}
            current_factor = vehicle_data["current_vehicle"].map(
                lambda x: vehicle_factor.get(x, 1.0)
            )
            proposed_factor = vehicle_data["proposed_vehicle"].map(vehicle_factor)
            adjustable_cost = (
                vehicle_data["biker_cost"] + vehicle_data["operational_cost"]
            )
            vehicle_data["estimated_proposed_cost"] = (
                vehicle_data["total_cost"]
                + adjustable_cost * (proposed_factor / current_factor - 1)
            )
            unchanged = vehicle_data["current_vehicle"] == vehicle_data["proposed_vehicle"]
            vehicle_data.loc[unchanged, "estimated_proposed_cost"] = vehicle_data.loc[
                unchanged, "total_cost"
            ]

            current_cost = vehicle_data["total_cost"].sum()
            proposed_cost = vehicle_data["estimated_proposed_cost"].sum()
            savings = current_cost - proposed_cost
            count = len(vehicle_data)

            st.markdown("### Fleet Mix & Load")
            fleet_summary = pd.DataFrame({
                "Vehicle": ["Motorcycle", "Car", "Van"],
                "Current Orders": [
                    (vehicle_data["current_vehicle"] == v).sum()
                    for v in ["Motorcycle", "Car", "Van"]
                ],
                "Proposed Orders": [
                    (vehicle_data["proposed_vehicle"] == v).sum()
                    for v in ["Motorcycle", "Car", "Van"]
                ],
                "Assumed Capacity": [
                    motorcycle_capacity, car_capacity, van_capacity
                ]
            })
            fleet_summary["Capacity Units (Period Total)"] = (
                fleet_summary["Proposed Orders"] /
                fleet_summary["Assumed Capacity"]
            ).apply(lambda x: int(__import__("math").ceil(x)))
            fleet_summary["Average Orders per Capacity Unit"] = (
                fleet_summary["Proposed Orders"] /
                fleet_summary["Capacity Units (Period Total)"].replace(0, 1)
            ).round(2)

            kpi = st.columns(4)
            kpi[0].metric("Current Total Cost", f"{current_cost:,.0f}")
            kpi[1].metric("Estimated Proposed Cost", f"{proposed_cost:,.0f}")
            kpi[2].metric("Estimated Savings", f"{savings:,.0f}")
            kpi[3].metric("Saving per Order", f"{savings / count:,.2f}" if count else "—")

            st.dataframe(fleet_summary, use_container_width=True, hide_index=True)
            st.bar_chart(
                fleet_summary.set_index("Vehicle")[["Current Orders", "Proposed Orders"]],
                height=280
            )

            st.markdown("### Per-Order Estimate")
            st.dataframe(
                vehicle_data[[
                    "order_id", "current_vehicle", "proposed_vehicle",
                    "total_cost", "estimated_proposed_cost"
                ]].assign(
                    Estimated_Saving=lambda x: x["total_cost"] - x["estimated_proposed_cost"]
                ).head(100),
                use_container_width=True,
                hide_index=True
            )
            st.caption(
                "Vehicle assignment is a rule-based heuristic. Cost multipliers and "
                "capacities are user-defined assumptions. Capacity units are calculated over "
                "the full dataset period and are not a concurrent fleet-size estimate. "
                "The dataset cannot validate real fleet requirements, route feasibility, or SLA impact."
            )

