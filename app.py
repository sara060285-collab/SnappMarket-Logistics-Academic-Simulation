
from pathlib import Path
import streamlit as st
import textwrap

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
    st.markdown(
        textwrap.dedent(html).strip(),
        unsafe_allow_html=True
    )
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
st.markdown(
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
        gap: 8px;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label {{
        background: transparent;
        border-radius: 12px;
        padding: 12px 13px;
        transition: 0.2s ease;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {{
        background: #34415C;
    }}

    [data-testid="stSidebar"] [role="radiogroup"] label:has(
        input:checked
    ) {{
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
        margin-top: 35px;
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
    unsafe_allow_html=True
)

# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:

    st.markdown(
        f"""
        <div class="sidebar-brand">
            <div class="sidebar-logo">
                {logo_html}
            </div>
            <div class="sidebar-kicker">LOGISTICS</div>
            <div style="font-size:23px;font-weight:800;color:white;margin-top:4px">
                Decision Lab
            </div>
            <div class="sidebar-subtitle">
                Operations intelligence
            </div>
        </div>
        <div class="sidebar-divider"></div>
        """,
        unsafe_allow_html=True
    )

    st.radio(
        "WORKSPACE",
        ["Problem Statement"],
        index=0,
        label_visibility="visible"
    )

    st.markdown(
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
        unsafe_allow_html=True
    )

# =========================================================
# PAGE HEADER
# =========================================================
st.markdown(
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
    """,
    unsafe_allow_html=True
)

# =========================================================
# CHALLENGE DESCRIPTION
# =========================================================
render_html("""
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
""")
# =========================================================
# BUSINESS CONTEXT METRICS
# =========================================================
st.markdown(
    '<div class="section-title">Business Context</div>'
    '<div class="section-caption">'
    'The key numerical parameters of the challenge'
    '</div>',
    unsafe_allow_html=True
)

m1, m2, m3 = st.columns(3, gap="medium")

with m1:
    st.markdown(
        """
        <div class="metric-card metric-pink">
            <div class="metric-label">Daily Order Volume</div>
            <div class="metric-value">50,000</div>
            <div class="metric-note">Orders per day</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m2:
    st.markdown(
        """
        <div class="metric-card metric-orange">
            <div class="metric-label">Cost Reduction Required</div>
            <div class="metric-value">20%</div>
            <div class="metric-note">Required reduction in logistics cost</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with m3:
    st.markdown(
        """
        <div class="metric-card metric-yellow">
            <div class="metric-label">Required Daily Savings</div>
            <div class="metric-value">100 MT</div>
            <div class="metric-note">Million toman per day</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# =========================================================
# OPERATIONAL PERFORMANCE TABLE
# =========================================================
st.markdown(
    '<div class="section-title">Operational Performance</div>'
    '<div class="section-caption">'
    'Actual performance compared with the required targets'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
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
    """,
    unsafe_allow_html=True
)

# =========================================================
# COST GAP
# =========================================================
st.markdown(
    '<div class="section-title">Cost Reduction Gap</div>'
    '<div class="section-caption">'
    'Current cost compared with the required cost per order'
    '</div>',
    unsafe_allow_html=True
)

c1, c2 = st.columns(2, gap="medium")

with c1:
    st.markdown(
        """
        <div class="financial-card">
            <div class="financial-label">Current Cost per Order</div>
            <div class="financial-value">10,000 T</div>
            <div class="financial-note">
                Current logistics cost for each order
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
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
        """,
        unsafe_allow_html=True
    )

# =========================================================
# CORE BUSINESS QUESTION
# =========================================================
st.markdown(
    """
    <div class="question-card">

        <div class="question-label">
            THE CORE BUSINESS QUESTION
        </div>

        <div class="question-text">
            How would you reduce cost without sacrificing performance?
        </div>

        <div class="question-persian">
            چگونه می‌توان هزینه لجستیک را کاهش داد،
            بدون اینکه عملکرد تحویل و کیفیت خدمات افت کند؟
        </div>

    </div>
    """,
    unsafe_allow_html=True
)

# =========================================================
# FOOTER
# =========================================================
st.markdown(
    """
    <div class="page-footer">
        <span>LOGISTICS DECISION LAB</span>
        <span>Prototype · Challenge Brief</span>
    </div>
    """,
    unsafe_allow_html=True
)
