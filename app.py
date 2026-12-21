import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# URBANPULSE | URBAN INFRASTRUCTURE INTELLIGENCE PLATFORM
# ============================================================

st.set_page_config(
    page_title="UrbanPulse | Intelligence Platform",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# FILE PATHS
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR, "data", "processed", "infrastructure_requests.csv"
)

PRIORITY_PATH = os.path.join(
    BASE_DIR, "outputs", "maintenance_priority_scores.csv"
)

ASSET_COLORS = {
    "Roads & Pavements": "#38BDF8",
    "Traffic Signals": "#3B82F6",
    "Water Systems": "#60A5FA",
    "Streetlights": "#818CF8",
    "Sewer Systems": "#2563EB",
    "Road Signage": "#A5B4FC"
}

# ============================================================
# URBANPULSE | ELECTRIC BLUE DESIGN SYSTEM
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --blue: #38BDF8;
    --blue-light: #60A5FA;
    --blue-dark: #2563EB;
    --white: #FFFFFF;
    --text: #E2F0FF;
    --muted: #B8D5EE;
    --border: rgba(56,189,248,0.30);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    color: var(--text);
}

/* ============================================================
   DIGITAL CITY BACKGROUND
============================================================ */

.stApp,
[data-testid="stAppViewContainer"] {
    background-color: #030B1A !important;

    background-image:
        radial-gradient(ellipse at 50% 0%,
            rgba(37,99,235,0.28), transparent 42%),
        radial-gradient(ellipse at 5% 55%,
            rgba(14,116,220,0.20), transparent 38%),
        radial-gradient(ellipse at 95% 75%,
            rgba(56,189,248,0.15), transparent 38%),
        radial-gradient(ellipse at 50% 100%,
            rgba(30,64,175,0.20), transparent 45%),
        linear-gradient(rgba(56,145,255,0.055) 1px, transparent 1px),
        linear-gradient(90deg, rgba(56,145,255,0.055) 1px, transparent 1px),
        linear-gradient(145deg,#071A35 0%,#030B1A 55%,#0A2345 100%) !important;

    background-size:
        auto, auto, auto, auto, 48px 48px, 48px 48px, auto !important;

    background-attachment: fixed !important;
}

.main,
.main .block-container {
    background: transparent !important;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1600px;
}

header[data-testid="stHeader"] {
    background: rgba(3,11,26,0.88);
}

/* ============================================================
   SIDEBAR
============================================================ */

[data-testid="stSidebar"] {
    background:
        radial-gradient(ellipse at 20% 0%,
            rgba(37,99,235,0.24), transparent 45%),
        linear-gradient(180deg,#0B1F3A,#050E1E) !important;

    border-right: 1px solid rgba(56,189,248,0.35);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.4rem;
}

[data-testid="stSidebar"] * {
    color: #EAF7FA;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 29px;
    font-weight: 700;
    letter-spacing: -1.3px;
    color: white !important;
}

.brand span {
    color: #38BDF8 !important;
}

.brand-caption {
    font-size: 10px;
    letter-spacing: 2.5px;
    color: #A9C9E8 !important;
    text-transform: uppercase;
    margin-top: 4px;
}

.sidebar-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #60A5FA !important;
    margin-top: 24px;
    margin-bottom: 12px;
}

[data-testid="stSidebar"] .stRadio label {
    color: #DCEBF0 !important;
    font-size: 13px;
}

[data-testid="stSidebar"] .stRadio > div {
    gap: 7px;
}

/* ============================================================
   PAGE HEADINGS
============================================================ */

.urban-hero {
    position: relative;
    overflow: hidden;
    padding: 32px 35px;
    margin-bottom: 25px;
    border-radius: 16px;

    background:
        radial-gradient(ellipse at 90% 0%,
            rgba(37,99,235,0.25), transparent 42%),
        linear-gradient(110deg,
            rgba(7,30,62,0.98),
            rgba(4,17,38,0.96));

    border: 1px solid rgba(56,189,248,0.40);

    box-shadow:
        0 14px 40px rgba(0,0,0,0.30),
        inset 0 1px 0 rgba(255,255,255,0.06);
}

.urban-hero::before {
    content: "";
    position: absolute;
    right: -30px;
    top: -80px;
    width: 300px;
    height: 300px;
    border: 1px solid rgba(56,189,248,0.12);
    border-radius: 50%;
    box-shadow:
        0 0 0 35px rgba(56,189,248,0.025),
        0 0 0 70px rgba(56,189,248,0.02);
    pointer-events: none;
}

.urban-hero::after {
    content: "";
    position: absolute;
    left: 0;
    bottom: 0;
    height: 2px;
    width: 100%;
    background: linear-gradient(
        90deg,transparent,#2563EB,#38BDF8,transparent
    );
}

.urban-eyebrow {
    color: #60A5FA !important;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.7px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.urban-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(29px,3vw,40px);
    font-weight: 700;
    letter-spacing: -1.4px;
    line-height: 1.2;
    color: #FFFFFF !important;
    margin: 0;
}

.urban-accent {
    height: 4px;
    width: 78px;
    border-radius: 20px;
    margin-top: 15px;
    background: linear-gradient(90deg,#2563EB,#38BDF8);
    box-shadow: 0 0 15px rgba(56,189,248,0.55);
}

.urban-description {
    color: #C8DEE6 !important;
    font-size: 13px;
    line-height: 1.8;
    max-width: 850px;
    margin-top: 14px;
}

.urban-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 9px;
    margin-top: 19px;
}

.urban-tag {
    padding: 6px 11px;
    border: 1px solid rgba(56,189,248,0.32);
    border-radius: 5px;
    background: rgba(37,99,235,0.16);
    color: #BFDBFE !important;
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 1.1px;
}

/* ============================================================
   SECTION HEADINGS
============================================================ */

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 19px;
    font-weight: 600;
    color: #FFFFFF !important;
    margin: 22px 0 12px;
}

.section-subtitle {
    font-size: 12px;
    color: #BBD1DB !important;
    margin-top: -8px;
    margin-bottom: 15px;
}

/* ============================================================
   KPI CARDS
============================================================ */

.kpi-card {
    position: relative;
    overflow: hidden;

    background:
        radial-gradient(circle at 100% 0%,
            rgba(37,99,235,0.20),transparent 48%),
        linear-gradient(145deg,
            rgba(17,43,79,0.98),
            rgba(5,20,43,0.98));

    border: 1px solid rgba(56,189,248,0.35);
    border-radius: 13px;
    padding: 19px;
    min-height: 115px;

    box-shadow:
        0 9px 25px rgba(0,0,0,0.22),
        inset 0 1px 0 rgba(255,255,255,0.05);
}

.kpi-card::after {
    content: "";
    position: absolute;
    top: 0;
    right: 0;
    width: 55px;
    height: 2px;
    background: #38BDF8;
    box-shadow: 0 0 12px #38BDF8;
}

.kpi-label {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.1px;
    color: #C5DCE5 !important;
    text-transform: uppercase;
}

.kpi-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 28px;
    font-weight: 700;
    color: #FFFFFF !important;
    margin-top: 10px;
    line-height: 1.15;
}

.kpi-note {
    color: #60A5FA !important;
    font-size: 10px;
    margin-top: 8px;
}

/* ============================================================
   INSIGHT PANELS
============================================================ */

.insight {
    background: linear-gradient(
        110deg,
        rgba(13,43,82,0.97),
        rgba(5,20,43,0.97)
    );

    border: 1px solid rgba(56,189,248,0.25);
    border-left: 3px solid #38BDF8;
    border-radius: 9px;
    padding: 16px 18px;
    margin: 12px 0;
}

.insight-title {
    color: #60A5FA !important;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 7px;
}

.insight-text {
    color: #E5F1F5 !important;
    font-size: 13px;
    line-height: 1.7;
}

/* ============================================================
   METRICS
============================================================ */

div[data-testid="stMetric"] {
    background: rgba(9,29,58,0.96);
    border: 1px solid rgba(56,189,248,0.30);
    padding: 15px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] p {
    color: #D3E6EC !important;
}

div[data-testid="stMetricValue"] {
    color: white !important;
    font-family: 'Space Grotesk', sans-serif;
}

/* ============================================================
   INPUTS
============================================================ */

.stSelectbox label,
.stMultiSelect label,
.stTextInput label,
.stSlider label {
    color: #D8EAF0 !important;
    font-size: 12px !important;
}

.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {
    background: #102E42;
}

.stSelectbox div[data-baseweb="select"] *,
.stMultiSelect div[data-baseweb="select"] * {
    color: white !important;
}

.stTextInput input {
    background: #102C40 !important;
    color: white !important;
    border: 1px solid #347087 !important;
}

.stTextInput input::placeholder {
    color: #AFC8D2 !important;
}

/* ============================================================
   BUTTONS
============================================================ */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(100deg,#1D4ED8,#0284C7);
    color: white !important;
    border: 1px solid #38BDF8;
    border-radius: 8px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: linear-gradient(100deg,#2563EB,#0EA5E9);
    border-color: #7DD3FC;
    box-shadow: 0 0 14px rgba(56,189,248,0.25);
}

/* ============================================================
   URBANPULSE | PREMIUM BLUE DATA TABLES
============================================================ */

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(56,189,248,0.48) !important;
    border-radius: 14px !important;
    overflow: hidden !important;
    background: #07172B !important;
    box-shadow:
        0 10px 28px rgba(0,0,0,0.28),
        0 0 18px rgba(37,99,235,0.12) !important;
    transition: all 0.3s ease;
}

div[data-testid="stDataFrame"]:hover {
    border-color: rgba(56,189,248,0.75) !important;
    box-shadow:
        0 12px 32px rgba(0,0,0,0.32),
        0 0 22px rgba(56,189,248,0.15) !important;
}

[data-testid="stTable"] {
    background: #07172B !important;
    border: 1px solid rgba(56,189,248,0.38) !important;
    border-radius: 14px !important;
    overflow: hidden !important;
}

[data-testid="stTable"] table {
    border-collapse: separate !important;
    border-spacing: 0 !important;
    width: 100% !important;
}

[data-testid="stTable"] thead th {
    background: #12345B !important;
    color: #7DD3FC !important;
    font-weight: 700 !important;
    letter-spacing: 0.5px !important;
    border-bottom: 2px solid #2563EB !important;
    padding: 13px 15px !important;
}

[data-testid="stTable"] tbody td {
    background: #091B31 !important;
    color: #E5F2FF !important;
    border-bottom: 1px solid rgba(56,189,248,0.14) !important;
    padding: 12px 15px !important;
}

[data-testid="stTable"] tbody tr:nth-child(even) td {
    background: #0D2340 !important;
}

[data-testid="stTable"] tbody tr:hover td {
    background: #153A65 !important;
    color: #FFFFFF !important;
}

[data-testid="stCaptionContainer"] {
    color: #A9C9E8 !important;
    font-size: 11px !important;
}

.stRadio label,
.stRadio p {
    color: #E1EDF2 !important;
}

/* ============================================================
   GENERAL TEXT
============================================================ */

[data-testid="stMarkdownContainer"] p {
    color: #D6E8EE;
}

[data-testid="stAlert"] {
    background: #102B4B;
    color: #F1F8FA;
    border: 1px solid #347087;
}

hr {
    border-color: rgba(56,189,248,0.22);
}

/* ============================================================
   SEQUENTIAL PAGE TRANSITION
============================================================ */

@keyframes urbanPageReveal {
    from {
        opacity: 0;
        transform: translateY(16px);
        filter: blur(2px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
        filter: blur(0);
    }
}

.main .block-container {
    animation: urbanPageReveal 0.65s ease-out both;
}

[data-testid="stSidebar"] {
    animation: urbanPageReveal 0.45s ease-out both;
}

/* ============================================================
   FOOTER
============================================================ */

.footer {
    text-align: center;
    color: #A5C2CD !important;
    font-size: 10px;
    letter-spacing: 1px;
    padding: 30px 0 5px;
}

@media (prefers-reduced-motion: reduce) {
    .main .block-container,
    [data-testid="stSidebar"] {
        animation: none !important;
    }
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# DATA LOADING
# ============================================================

@st.cache_data
def load_data():

    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Missing dataset: {DATA_PATH}")

    if not os.path.exists(PRIORITY_PATH):
        raise FileNotFoundError(f"Missing priority file: {PRIORITY_PATH}")

    data = pd.read_csv(DATA_PATH)
    priority_data = pd.read_csv(PRIORITY_PATH)

    for col in ["created_date", "closed_date"]:
        if col in data.columns:
            data[col] = pd.to_datetime(data[col], errors="coerce")

    for col in ["latitude", "longitude", "resolution_hours"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")

    for col in [
        "total_requests", "open_requests", "open_share",
        "median_resolution_hours", "priority_score"
    ]:
        if col in priority_data.columns:
            priority_data[col] = pd.to_numeric(
                priority_data[col], errors="coerce"
            )

    return data, priority_data


try:
    df, priority = load_data()
except Exception as error:
    st.error(f"Unable to load UrbanPulse data: {error}")
    st.info("Check that both CSV files exist in their repository folders.")
    st.stop()

# ============================================================
# REUSABLE FUNCTIONS
# ============================================================

def closed_mask(data):

    if "status" in data.columns:
        return (
            data["status"].astype(str).str.lower().str.strip()
            .eq("closed")
        )

    if "is_closed" in data.columns:
        return data["is_closed"].fillna(False).astype(bool)

    if "closed_date" in data.columns:
        return data["closed_date"].notna()

    return pd.Series(False, index=data.index)


def fmt_num(value):
    return f"{value:,.0f}"


def fmt_pct(value):
    return f"{value:.1f}%"


def kpi_card(label, value, note=""):

    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-note">{note}</div>
    </div>
    """, unsafe_allow_html=True)


def page_header(kicker, title, description):

    st.markdown(f"""
    <div class="urban-hero">
        <div class="urban-eyebrow">
            URBANPULSE / {kicker}
        </div>
        <h1 class="urban-title">{title}</h1>
        <div class="urban-accent"></div>
        <div class="urban-description">{description}</div>
        <div class="urban-meta">
            <span class="urban-tag">JANUARY 2024 DATA</span>
            <span class="urban-tag">URBAN INTELLIGENCE</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


def section(title, subtitle=None):

    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:
        st.markdown(
            f'<div class="section-subtitle">{subtitle}</div>',
            unsafe_allow_html=True
        )


def chart_style(fig, height=350):

    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(5,20,32,0.82)",

        font=dict(
            family="DM Sans",
            color="#F0F8FA",
            size=13
        ),

        title_font=dict(
            family="Space Grotesk",
            color="#FFFFFF",
            size=17
        ),

        margin=dict(l=20, r=45, t=45, b=45),

        legend=dict(
            bgcolor="rgba(5,20,32,0.92)",
            font=dict(color="#F0F8FA", size=12),
            title_font=dict(color="#60A5FA")
        ),

        hoverlabel=dict(
            bgcolor="#123B4C",
            font_color="#FFFFFF",
            bordercolor="#38BDF8",
            font_size=13
        )
    )

    fig.update_xaxes(
        title_font=dict(color="#FFFFFF", size=13),
        tickfont=dict(color="#EAF5F8", size=12),
        gridcolor="rgba(170,220,230,0.17)",
        linecolor="#6A95A5",
        zerolinecolor="#6A95A5",
        automargin=True
    )

    fig.update_yaxes(
        title_font=dict(color="#FFFFFF", size=13),
        tickfont=dict(color="#EAF5F8", size=12),
        gridcolor="rgba(170,220,230,0.17)",
        linecolor="#6A95A5",
        zerolinecolor="#6A95A5",
        automargin=True
    )

    fig.update_traces(
        selector=dict(type="bar"),
        textfont=dict(color="#FFFFFF", size=12)
    )

    return fig

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:4px 0 18px 0;">
        <div class="brand">URBAN<span>PULSE</span></div>
        <div class="brand-caption">Infrastructure intelligence</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="sidebar-label">PLATFORM NAVIGATION</div>',
        unsafe_allow_html=True
    )

    pages = [
        "City Command",
        "Geospatial Intelligence",
        "Infrastructure Analytics",
        "Maintenance Command",
        "Service Performance",
        "Request Explorer",
        "Data Quality"
    ]

    page = st.radio(
        "Navigation",
        pages,
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown(
        '<div class="sidebar-label">DATA FILTERS</div>',
        unsafe_allow_html=True
    )

    borough_options = (
        sorted(df["borough"].dropna().astype(str).unique())
        if "borough" in df.columns else []
    )

    asset_options = (
        sorted(df["asset_group"].dropna().astype(str).unique())
        if "asset_group" in df.columns else []
    )

    selected_boroughs = st.multiselect(
        "Borough",
        borough_options,
        default=borough_options
    )

    selected_assets = st.multiselect(
        "Infrastructure category",
        asset_options,
        default=asset_options
    )

    st.markdown("---")

    st.markdown("""
    <div style="font-size:10px;color:#C0D4DE;line-height:1.9;">
        <b style="color:#60A5FA;">DATA SOURCE</b><br>
        NYC 311 Service Requests<br>
        Dataset: erm2-nwe9<br>
        Historical period: January 2024
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# GLOBAL FILTERS
# ============================================================

filtered = df.copy()

if "borough" in filtered.columns:
    filtered = filtered[
        filtered["borough"].astype(str).isin(selected_boroughs)
    ]

if "asset_group" in filtered.columns:
    filtered = filtered[
        filtered["asset_group"].astype(str).isin(selected_assets)
    ]

closed = closed_mask(filtered)

total = len(filtered)
total_closed = int(closed.sum())
open_count = total - total_closed

closure_rate = (
    total_closed / total * 100 if total else 0
)

filtered_priority = priority.copy()

if "borough" in filtered_priority.columns:
    filtered_priority = filtered_priority[
        filtered_priority["borough"].astype(str).isin(selected_boroughs)
    ]

if "asset_group" in filtered_priority.columns:
    filtered_priority = filtered_priority[
        filtered_priority["asset_group"].astype(str).isin(selected_assets)
    ]

# ============================================================
# PAGE 1: CITY COMMAND
# ============================================================

if page == "City Command":

    page_header(
        "URBAN OPERATIONS / OVERVIEW",
        "City Command Centre",
        "A consolidated intelligence view of infrastructure requests, "
        "service performance and maintenance priorities across New York City."
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi_card("Infrastructure requests", fmt_num(total), "Filtered records")

    with c2:
        kpi_card("Open requests", fmt_num(open_count), "Not marked closed")

    with c3:
        kpi_card("Closure rate", fmt_pct(closure_rate), "Based on request status")

    with c4:
        categories = (
            filtered["asset_group"].nunique()
            if "asset_group" in filtered.columns else 0
        )
        kpi_card("Asset categories", str(categories), "Infrastructure groups")

    section(
        "Operational overview",
        "Infrastructure distribution and service demand"
    )

    left, right = st.columns([1.45, 1])

    with left:

        if "asset_group" in filtered.columns:

            asset_counts = (
                filtered.groupby("asset_group")
                .size()
                .reset_index(name="requests")
                .sort_values("requests", ascending=True)
            )

            fig = px.bar(
                asset_counts,
                x="requests",
                y="asset_group",
                orientation="h",
                color="asset_group",
                color_discrete_map=ASSET_COLORS,
                text="requests"
            )

            fig.update_traces(
                texttemplate="%{text:,.0f}",
                textposition="outside",
                cliponaxis=False
            )

            fig.update_layout(
                showlegend=False,
                xaxis_title="Number of requests",
                yaxis_title=""
            )

            st.plotly_chart(
                chart_style(fig, 380),
                use_container_width=True
            )

    with right:

        if "borough" in filtered.columns:

            borough_counts = (
                filtered.groupby("borough")
                .size()
                .reset_index(name="requests")
                .sort_values("requests", ascending=False)
            )

            fig = px.pie(
                borough_counts,
                names="borough",
                values="requests",
                hole=0.68,
                color_discrete_sequence=[
                    "#38BDF8", "#3B82F6", "#60A5FA",
                    "#818CF8", "#2563EB", "#A5B4FC"
                ]
            )

            fig.update_traces(
                textposition="outside",
                textinfo="percent",
                textfont=dict(color="#FFFFFF", size=12)
            )

            fig.update_layout(
                legend=dict(
                    orientation="h",
                    y=-0.15,
                    font=dict(color="#FFFFFF")
                )
            )

            st.plotly_chart(
                chart_style(fig, 380),
                use_container_width=True
            )

    section(
        "Priority intelligence",
        "Highest-ranked borough and asset combinations"
    )

    if not filtered_priority.empty:

        top_priority = filtered_priority.sort_values(
            "priority_score", ascending=False
        ).head(5)

        st.dataframe(
            top_priority,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No priority records match the current filters.")

    st.markdown("""
    <div class="insight">
        <div class="insight-title">Operational interpretation</div>
        <div class="insight-text">
        Maintenance priority scores combine request volume, open-request
        share and median recorded resolution time. They represent relative
        review priorities, not predictions of physical infrastructure failure.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# PAGE 2: GEOSPATIAL INTELLIGENCE
# ============================================================

elif page == "Geospatial Intelligence":

    page_header(
        "SPATIAL ANALYTICS / CITY MAP",
        "Geospatial Intelligence",
        "Explore the geographic distribution of reported infrastructure "
        "issues and identify areas with concentrated service demand."
    )

    map_data = filtered.copy()

    if {"latitude", "longitude"}.issubset(map_data.columns):

        map_data = map_data.dropna(
            subset=["latitude", "longitude"]
        )

        map_data = map_data[
            map_data["latitude"].between(40.4, 41.0)
            & map_data["longitude"].between(-74.3, -73.6)
        ]

    else:
        map_data = pd.DataFrame()

    m1, m2, m3 = st.columns(3)

    with m1:
        kpi_card("Mapped requests", fmt_num(len(map_data)), "Valid NYC coordinates")

    with m2:
        boroughs_mapped = (
            map_data["borough"].nunique()
            if "borough" in map_data.columns else 0
        )
        kpi_card("Boroughs represented", str(boroughs_mapped), "Within current filters")

    with m3:
        coverage = len(map_data) / len(filtered) * 100 if len(filtered) else 0
        kpi_card("Coordinate coverage", fmt_pct(coverage), "Of filtered records")

    section(
        "Infrastructure location map",
        "Each point represents a reported service request"
    )

    if not map_data.empty:

        color_field = (
            "asset_group"
            if "asset_group" in map_data.columns
            else None
        )

        hover_fields = [
            col for col in [
                "borough",
                "asset_group",
                "complaint_type",
                "status",
                "created_date",
                "incident_zip"
            ]
            if col in map_data.columns
        ]

        fig = px.scatter_map(
            map_data,
            lat="latitude",
            lon="longitude",
            color=color_field,
            hover_name=(
                "complaint_type"
                if "complaint_type" in map_data.columns
                else None
            ),
            hover_data=hover_fields,
            color_discrete_map=ASSET_COLORS,
            zoom=9.4,
            center={"lat": 40.7128, "lon": -73.95},
            map_style="carto-darkmatter",
            opacity=0.72
        )

        fig.update_traces(marker=dict(size=7))

        fig.update_layout(
            height=650,
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=5, b=0),
            legend=dict(
                bgcolor="rgba(7,24,36,.90)",
                font=dict(color="#FFFFFF")
            )
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("No valid coordinates are available for the selected filters.")

    section("Geographic demand profile")

    if {"borough", "asset_group"}.issubset(filtered.columns):

        borough_asset = (
            filtered.groupby(["borough", "asset_group"])
            .size()
            .reset_index(name="requests")
        )

        fig = px.bar(
            borough_asset,
            x="borough",
            y="requests",
            color="asset_group",
            barmode="stack",
            color_discrete_map=ASSET_COLORS
        )

        fig.update_layout(
            xaxis_title="Borough",
            yaxis_title="Requests"
        )

        st.plotly_chart(
            chart_style(fig, 390),
            use_container_width=True
        )

# ============================================================
# PAGE 3: INFRASTRUCTURE ANALYTICS
# ============================================================

elif page == "Infrastructure Analytics":

    page_header(
        "ASSET INTELLIGENCE / ANALYTICS",
        "Infrastructure Analytics",
        "Understand infrastructure demand, asset distribution and "
        "borough-level differences across the selected records."
    )

    section("Asset category analysis")

    if "asset_group" in filtered.columns:

        asset_summary = (
            filtered.groupby("asset_group")
            .size()
            .reset_index(name="total_requests")
            .sort_values("total_requests", ascending=False)
        )

        fig = px.bar(
            asset_summary,
            x="asset_group",
            y="total_requests",
            color="asset_group",
            color_discrete_map=ASSET_COLORS,
            text="total_requests"
        )

        fig.update_traces(textposition="outside", cliponaxis=False)

        fig.update_layout(
            showlegend=False,
            xaxis_title="Infrastructure category",
            yaxis_title="Requests"
        )

        st.plotly_chart(
            chart_style(fig, 370),
            use_container_width=True
        )

    section("Borough × infrastructure matrix")

    if {"borough", "asset_group"}.issubset(filtered.columns):

        matrix = pd.crosstab(
            filtered["borough"],
            filtered["asset_group"]
        )

        fig = px.imshow(
            matrix,
            text_auto=True,
            aspect="auto",
            color_continuous_scale=[
                "#102033", "#1D4ED8", "#38BDF8"
            ],
            labels={
                "x": "Infrastructure category",
                "y": "Borough",
                "color": "Requests"
            }
        )

        fig.update_layout(height=390)

        st.plotly_chart(
            chart_style(fig, 390),
            use_container_width=True
        )

        st.dataframe(matrix, use_container_width=True)

    section("Infrastructure summary")

    if "asset_group" in filtered.columns:

        summary = (
            filtered.groupby("asset_group")
            .size()
            .reset_index(name="total_requests")
        )

        if "status" in filtered.columns:

            closed_by_asset = (
                filtered.assign(_closed=closed)
                .groupby("asset_group")["_closed"]
                .sum()
                .reset_index(name="closed_requests")
            )

            summary = summary.merge(
                closed_by_asset,
                on="asset_group",
                how="left"
            )

        st.dataframe(
            summary.sort_values("total_requests", ascending=False),
            use_container_width=True,
            hide_index=True
        )

# ============================================================
# PAGE 4: MAINTENANCE COMMAND
# ============================================================

elif page == "Maintenance Command":

    page_header(
        "MAINTENANCE OPERATIONS / PRIORITY REVIEW",
        "Maintenance Command Centre",
        "Review borough and infrastructure combinations using the "
        "project's weighted maintenance-priority framework."
    )

    if filtered_priority.empty:

        st.info("No priority combinations match the selected filters.")

    else:

        high_count = 0
        medium_count = 0
        monitor_count = 0

        if "priority_level" in filtered_priority.columns:

            levels = (
                filtered_priority["priority_level"]
                .astype(str).str.lower().str.strip()
            )

            high_count = int(levels.eq("high").sum())
            medium_count = int(levels.eq("medium").sum())
            monitor_count = int(levels.eq("monitor").sum())

        a, b, c = st.columns(3)

        with a:
            kpi_card("High priority", str(high_count), "Review combinations")

        with b:
            kpi_card("Medium priority", str(medium_count), "Review combinations")

        with c:
            kpi_card("Monitor", str(monitor_count), "Review combinations")

        section(
            "Priority ranking",
            "Sorted by the calculated priority score"
        )

        ranked = filtered_priority.sort_values(
            "priority_score", ascending=False
        )

        plot_data = ranked.head(15).sort_values("priority_score")

        fig = px.bar(
            plot_data,
            x="priority_score",
            y="borough",
            color="priority_level",
            orientation="h",
            text="asset_group",
            color_discrete_map={
                "High": "#60A5FA",
                "Medium": "#3B82F6",
                "Monitor": "#38BDF8"
            }
        )

        fig.update_layout(
            xaxis_title="Priority score",
            yaxis_title="Borough",
            legend_title="Priority level"
        )

        st.plotly_chart(
            chart_style(fig, 470),
            use_container_width=True
        )

        section("Maintenance review queue")

        display_cols = [
            col for col in [
                "borough",
                "asset_group",
                "total_requests",
                "open_requests",
                "open_share",
                "median_resolution_hours",
                "priority_score",
                "priority_level"
            ]
            if col in ranked.columns
        ]

        st.dataframe(
            ranked[display_cols],
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download maintenance priority report",
            data=ranked.to_csv(index=False).encode("utf-8"),
            file_name="urbanpulse_maintenance_priority.csv",
            mime="text/csv"
        )

        st.markdown("""
        <div class="insight">
            <div class="insight-title">Priority score methodology</div>
            <div class="insight-text">
                Volume score: 40% &nbsp; | &nbsp;
                Open-request share: 30% &nbsp; | &nbsp;
                Median resolution delay: 30%.<br><br>
                Priority levels are provisional: High ≥ 70,
                Medium ≥ 40, Monitor below 40. Scores are relative
                to the analysed dataset and should support review,
                not replace engineering inspection.
            </div>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# PAGE 5: SERVICE PERFORMANCE
# ============================================================

elif page == "Service Performance":

    page_header(
        "SERVICE OPERATIONS / PERFORMANCE",
        "Service Performance",
        "Examine closure outcomes and recorded resolution times "
        "across infrastructure categories."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        kpi_card("Closed requests", fmt_num(total_closed), "Based on request status")

    with c2:
        kpi_card("Requests not closed", fmt_num(open_count), "Filtered records")

    with c3:
        kpi_card("Closure rate", fmt_pct(closure_rate), "Closed / total requests")

    section("Closure performance by asset")

    if "asset_group" in filtered.columns:

        perf_data = filtered.copy()
        perf_data["_closed"] = closed

        perf = (
            perf_data.groupby("asset_group")
            .agg(
                total_requests=("_closed", "size"),
                closed_requests=("_closed", "sum")
            )
            .reset_index()
        )

        perf["closure_rate"] = (
            perf["closed_requests"] / perf["total_requests"] * 100
        )

        perf_sorted = perf.sort_values("closure_rate")

        fig = px.bar(
            perf_sorted,
            x="asset_group",
            y="closure_rate",
            color="asset_group",
            color_discrete_map=ASSET_COLORS,
            text="closure_rate"
        )

        fig.update_traces(
            texttemplate="%{text:.1f}%",
            textposition="outside",
            cliponaxis=False
        )

        fig.update_layout(
            showlegend=False,
            yaxis_title="Closure rate (%)",
            xaxis_title="Asset category",
            yaxis_range=[0, 110]
        )

        st.plotly_chart(
            chart_style(fig, 370),
            use_container_width=True
        )

        st.dataframe(
            perf.sort_values("closure_rate", ascending=False),
            use_container_width=True,
            hide_index=True
        )

    section("Resolution time analysis")

    if {"asset_group", "resolution_hours"}.issubset(filtered.columns):

        resolution = filtered.dropna(
            subset=["resolution_hours"]
        ).copy()

        resolution = resolution[
            resolution["resolution_hours"] >= 0
        ]

        if not resolution.empty:

            fig = px.box(
                resolution,
                x="asset_group",
                y="resolution_hours",
                color="asset_group",
                color_discrete_map=ASSET_COLORS,
                points=False
            )

            fig.update_layout(
                showlegend=False,
                xaxis_title="Asset category",
                yaxis_title="Resolution hours"
            )

            st.plotly_chart(
                chart_style(fig, 430),
                use_container_width=True
            )

            resolution_summary = (
                resolution.groupby("asset_group")["resolution_hours"]
                .agg(
                    median_hours="median",
                    mean_hours="mean",
                    p90_hours=lambda x: x.quantile(0.90)
                )
                .reset_index()
                .round(2)
            )

            st.dataframe(
                resolution_summary,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No valid resolution-time records in this selection.")

    else:
        st.info("Resolution-time fields are unavailable.")

# ============================================================
# PAGE 6: REQUEST EXPLORER
# ============================================================

elif page == "Request Explorer":

    page_header(
        "RECORD INTELLIGENCE / EXPLORER",
        "Infrastructure Request Explorer",
        "Search and inspect the cleaned NYC infrastructure request records."
    )

    search = st.text_input(
        "Search records",
        placeholder="Search borough, asset, complaint, status or request ID..."
    )

    explorer = filtered.copy()

    if search.strip():

        searchable = [
            col for col in [
                "unique_key",
                "borough",
                "asset_group",
                "complaint_type",
                "descriptor",
                "status",
                "incident_zip"
            ]
            if col in explorer.columns
        ]

        mask = pd.Series(False, index=explorer.index)

        for col in searchable:

            mask |= explorer[col].astype(str).str.contains(
                search,
                case=False,
                na=False
            )

        explorer = explorer[mask]

    st.caption(f"{len(explorer):,} records found")

    visible_cols = [
        col for col in [
            "unique_key",
            "created_date",
            "borough",
            "asset_group",
            "complaint_type",
            "descriptor",
            "status",
            "incident_zip",
            "resolution_hours"
        ]
        if col in explorer.columns
    ]

    st.dataframe(
        explorer[visible_cols],
        use_container_width=True,
        hide_index=True,
        height=520
    )

    st.download_button(
        "Export filtered records",
        data=explorer.to_csv(index=False).encode("utf-8"),
        file_name="urbanpulse_filtered_requests.csv",
        mime="text/csv"
    )

# ============================================================
# PAGE 7: DATA QUALITY
# ============================================================

elif page == "Data Quality":

    page_header(
        "DATA GOVERNANCE / QUALITY CONTROL",
        "Data Quality & Audit",
        "Inspect missing values, coordinate availability and request-status "
        "consistency in the processed infrastructure dataset."
    )

    missing = filtered.isna().sum().reset_index()

    missing.columns = ["column", "missing_values"]

    missing["missing_percentage"] = (
        missing["missing_values"] / len(filtered) * 100
        if len(filtered) else 0
    )

    if {"latitude", "longitude"}.issubset(filtered.columns):

        coordinate_missing = int(
            filtered[["latitude", "longitude"]]
            .isna()
            .any(axis=1)
            .sum()
        )

    else:
        coordinate_missing = 0

    mismatch_count = 0

    if (
        "status" in filtered.columns
        and "closed_date" in filtered.columns
    ):

        status_closed = (
            filtered["status"].astype(str)
            .str.lower().str.strip()
            .eq("closed")
        )

        date_closed = filtered["closed_date"].notna()

        mismatch_count = int(
            (status_closed != date_closed).sum()
        )

    a, b, c = st.columns(3)

    with a:
        kpi_card("Records analysed", fmt_num(len(filtered)), "Current filtered dataset")

    with b:
        kpi_card("Missing coordinates", fmt_num(coordinate_missing), "Latitude or longitude missing")

    with c:
        kpi_card("Status inconsistencies", fmt_num(mismatch_count), "Status vs closure date")

    section("Missing value assessment")

    if not missing.empty:

        missing = missing.sort_values(
            "missing_percentage",
            ascending=False
        )

        fig = px.bar(
            missing,
            x="missing_percentage",
            y="column",
            orientation="h",
            text="missing_values",
            color="missing_percentage",
            color_continuous_scale=["#1D4ED8", "#38BDF8"]
        )

        fig.update_layout(
            xaxis_title="Missing values (%)",
            yaxis_title="Dataset column"
        )

        st.plotly_chart(
            chart_style(fig, 420),
            use_container_width=True
        )

        st.dataframe(
            missing,
            use_container_width=True,
            hide_index=True
        )

    section("Request status distribution")

    if "status" in filtered.columns:

        status_counts = (
            filtered["status"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        status_counts.columns = ["status", "requests"]

        fig = px.pie(
            status_counts,
            names="status",
            values="requests",
            hole=0.65,
            color_discrete_sequence=[
                "#38BDF8", "#3B82F6", "#60A5FA",
                "#818CF8", "#2563EB", "#A5B4FC"
            ]
        )

        fig.update_traces(
            textfont=dict(color="#FFFFFF", size=12)
        )

        st.plotly_chart(
            chart_style(fig, 360),
            use_container_width=True
        )

    st.markdown("""
    <div class="insight">
        <div class="insight-title">Data interpretation note</div>
        <div class="insight-text">
            Missing coordinates do not necessarily mean that a request
            is invalid. Resolution-time analysis is based only on records
            with valid recorded durations. Status and closure-date
            inconsistencies should be reviewed before operational use.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    URBANPULSE · URBAN INFRASTRUCTURE INTELLIGENCE
    <br><br>
    HISTORICAL NYC 311 DATA · JANUARY 2024
</div>
""", unsafe_allow_html=True)
