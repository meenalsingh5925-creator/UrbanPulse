
import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# 1. CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="UrbanPulse | Intelligence Platform",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE, "data", "processed", "infrastructure_requests.csv"
)

PRIORITY_PATH = os.path.join(
    BASE, "outputs", "maintenance_priority_scores.csv"
)

BG = "#080E1C"
PANEL = "#111D32"
BORDER = "#293B58"
TEXT = "#F1F5F9"
MUTED = "#AAB9D0"
ACCENT = "#818CF8"
CYAN = "#22D3EE"

# =========================================================
# 2. PREMIUM DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080E1C;
    --panel: #111D32;
    --panel2: #172640;
    --border: #293B58;
    --text: #F1F5F9;
    --muted: #AAB9D0;
    --accent: #818CF8;
    --cyan: #22D3EE;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #1B2850 0%, transparent 32%),
        radial-gradient(ellipse at 95% 30%, #102C3D 0%, transparent 30%),
        var(--bg) !important;
    color: var(--text) !important;
}

.block-container {
    max-width: 1600px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: rgba(8,14,28,0.96) !important;
}

.stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp p, .stApp label,
.stApp li, .stApp strong {
    color: var(--text);
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#101B30,#0B1425) !important;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--text) !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: var(--muted) !important;
}

[data-testid="stSidebar"] hr {
    border-color: var(--border);
}

/* BRAND */

.brand {
    padding: 14px 4px 20px;
}

.brand-name {
    font-size: 27px;
    font-weight: 800;
    color: white;
    letter-spacing: -1px;
}

.brand-sub {
    font-size: 10px;
    letter-spacing: 2px;
    color: #A5B4FC;
    font-weight: 700;
    margin-top: 6px;
}

/* PAGE HEADER */

.page-header {
    background: linear-gradient(120deg,#182D52,#17213C 60%,#25204D);
    border: 1px solid #52658A;
    border-radius: 20px;
    padding: 29px 32px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.page-eyebrow {
    color: #A5B4FC;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.page-title {
    color: #FFFFFF;
    font-size: 34px;
    line-height: 1.2;
    font-weight: 800;
    letter-spacing: -1px;
}

.page-description {
    color: #D7E1F1;
    font-size: 13px;
    margin-top: 10px;
    max-width: 760px;
}

.page-meta {
    color: #A5B4FC;
    font-size: 10px;
    letter-spacing: 1px;
    margin-top: 17px;
    font-weight: 700;
}

/* KPI CARDS */

.kpi-card {
    background: linear-gradient(145deg,#192B47,#111B2E);
    border: 1px solid #405778;
    border-radius: 16px;
    padding: 20px;
    min-height: 142px;
    box-shadow: 0 8px 25px rgba(0,0,0,.16);
    transition: all .2s ease;
}

.kpi-card:hover {
    border-color: #818CF8;
    transform: translateY(-3px);
}

.kpi-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.kpi-label {
    color: #CBD5E1 !important;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.kpi-icon {
    font-size: 19px;
}

.kpi-value {
    color: #FFFFFF !important;
    font-size: 32px;
    font-weight: 800;
    margin-top: 17px;
    line-height: 1;
}

.kpi-caption {
    color: #B8C6DA !important;
    font-size: 11px;
    margin-top: 10px;
}

/* SECTION HEADINGS */

.section-title {
    font-size: 19px;
    color: #FFFFFF !important;
    font-weight: 800;
    margin-top: 24px;
    margin-bottom: 3px;
}

.section-description {
    color: var(--muted) !important;
    font-size: 12px;
    margin-bottom: 14px;
}

/* INSIGHTS */

.insight-card {
    background: linear-gradient(145deg,#162640,#111B2E);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px;
    min-height: 115px;
    margin-bottom: 12px;
}

.insight-tag {
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #A5B4FC !important;
}

.insight-text {
    color: #F1F5F9 !important;
    font-size: 13px;
    margin-top: 10px;
    line-height: 1.6;
}

/* METRICS */

[data-testid="stMetric"] {
    background: var(--panel) !important;
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    padding: 16px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] *,
[data-testid="stMetricDelta"] {
    color: #FFFFFF !important;
}

/* CHARTS */

.js-plotly-plot .plotly text {
    fill: #E2E8F0 !important;
}

.js-plotly-plot .gtitle {
    fill: #FFFFFF !important;
    font-weight: 700 !important;
}

.js-plotly-plot .xtitle,
.js-plotly-plot .ytitle {
    fill: #FFFFFF !important;
}

.js-plotly-plot .xtick text,
.js-plotly-plot .ytick text {
    fill: #CBD5E1 !important;
}

/* TABLES */

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
}

/* FILTERS */

[data-testid="stWidgetLabel"] p {
    color: #FFFFFF !important;
}

[data-baseweb="select"] {
    background: #172640 !important;
}

[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background: #172640 !important;
}

[data-baseweb="menu"] * {
    color: #FFFFFF !important;
}

.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background: #172640 !important;
    color: white !important;
    border: 1px solid var(--border) !important;
}

/* BUTTONS */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(135deg,#6366F1,#4F46E5) !important;
    color: white !important;
    border: 1px solid #818CF8 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 8px 15px !important;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #818CF8 !important;
}

/* TABS */

.stTabs [data-baseweb="tab"] {
    color: #E2E8F0 !important;
    background: #172640 !important;
    border-radius: 8px;
}

.stTabs [aria-selected="true"] {
    background: #3730A3 !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* FOOTER */

.footer {
    border-top: 1px solid var(--border);
    padding: 20px 0 5px;
    margin-top: 30px;
    text-align: center;
    color: #AAB9D0;
    font-size: 11px;
}

::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-thumb {
    background: #405474;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. LOAD DATA
# =========================================================

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    priority = pd.read_csv(PRIORITY_PATH)

    for col in ["latitude", "longitude", "resolution_hours"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    for col in ["created_date", "closed_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    numeric_priority = [
        "total_requests", "open_requests",
        "open_share", "median_resolution_hours",
        "priority_score"
    ]

    for col in numeric_priority:
        if col in priority.columns:
            priority[col] = pd.to_numeric(
                priority[col], errors="coerce"
            )

    return df, priority


try:
    df, priority = load_data()
except Exception as error:
    st.error("UrbanPulse could not load the required data files.")
    st.code(str(error))
    st.info(
        "Verify that data/processed/infrastructure_requests.csv "
        "and outputs/maintenance_priority_scores.csv exist."
    )
    st.stop()

required_columns = ["borough", "asset_group"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing required columns: {missing_columns}")
    st.stop()

# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def closed_mask(data):
    if "is_closed" in data.columns:
        return data["is_closed"].astype(str).str.lower().isin(
            ["true", "1", "yes"]
        )

    if "status" in data.columns:
        return data["status"].astype(str).str.lower().eq("closed")

    if "closed_date" in data.columns:
        return data["closed_date"].notna()

    return pd.Series(False, index=data.index)


def kpi(label, value, caption, icon="◈"):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">
            <div class="kpi-label">{label}</div>
            <div class="kpi-icon">{icon}</div>
        </div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def page_header(eyebrow, title, description, meta):
    st.markdown(f"""
    <div class="page-header">
        <div class="page-eyebrow">{eyebrow}</div>
        <div class="page-title">{title}</div>
        <div class="page-description">{description}</div>
        <div class="page-meta">{meta}</div>
    </div>
    """, unsafe_allow_html=True)


def heading(title, description=""):
    st.markdown(
        f'<div class="section-title">{title}</div>'
        f'<div class="section-description">{description}</div>',
        unsafe_allow_html=True
    )


def insight(tag, message):
    st.markdown(f"""
    <div class="insight-card">
        <div class="insight-tag">{tag}</div>
        <div class="insight-text">{message}</div>
    </div>
    """, unsafe_allow_html=True)


def style_chart(fig, height=400):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans",
            color="#E2E8F0",
            size=12
        ),
        title=dict(
            font=dict(size=17, color="#FFFFFF"),
            x=0.02,
            xanchor="left"
        ),
        margin=dict(l=20, r=25, t=65, b=25),
        height=height,
        hoverlabel=dict(
            bgcolor="#172640",
            font_color="#FFFFFF"
        ),
        legend=dict(
            font=dict(color="#E2E8F0"),
            bgcolor="rgba(0,0,0,0)"
        )
    )

    fig.update_xaxes(
        gridcolor="#293B58",
        linecolor="#405474",
        zerolinecolor="#293B58",
        tickfont=dict(color="#CBD5E1"),
        title_font=dict(color="#FFFFFF")
    )

    fig.update_yaxes(
        gridcolor="#293B58",
        linecolor="#405474",
        zerolinecolor="#293B58",
        tickfont=dict(color="#CBD5E1"),
        title_font=dict(color="#FFFFFF")
    )

    return fig


def export_csv(data, filename, label):
    st.download_button(
        label,
        data.to_csv(index=False).encode("utf-8"),
        filename,
        "text/csv",
        use_container_width=False
    )


# =========================================================
# 5. SIDEBAR NAVIGATION
# =========================================================

st.sidebar.markdown("""
<div class="brand">
    <div class="brand-name">🏙️ UrbanPulse</div>
    <div class="brand-sub">URBAN INTELLIGENCE PLATFORM</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

pages = {
    "◈  Command Overview": "Command Overview",
    "▥  Infrastructure Analytics": "Infrastructure Analytics",
    "⌖  Geographic Intelligence": "Geographic Intelligence",
    "⚙  Maintenance Command Centre": "Maintenance Command Centre",
    "◷  Service Performance": "Service Performance",
    "✓  Data Quality Centre": "Data Quality Centre"
}

selected = st.sidebar.radio(
    "PLATFORM NAVIGATION",
    list(pages.keys()),
    label_visibility="visible"
)

page = pages[selected]

st.sidebar.divider()

st.sidebar.markdown("### DATA CONTROLS")
st.sidebar.caption("January 2024 · NYC 311 pilot dataset")

boroughs = sorted(df["borough"].dropna().unique().tolist())
assets = sorted(df["asset_group"].dropna().unique().tolist())

selected_boroughs = st.sidebar.multiselect(
    "Select boroughs",
    boroughs,
    default=boroughs
)

selected_assets = st.sidebar.multiselect(
    "Select infrastructure groups",
    assets,
    default=assets
)

filtered = df[
    df["borough"].isin(selected_boroughs)
    & df["asset_group"].isin(selected_assets)
].copy()

if "borough" in priority.columns and "asset_group" in priority.columns:
    filtered_priority = priority[
        priority["borough"].isin(selected_boroughs)
        & priority["asset_group"].isin(selected_assets)
    ].copy()
else:
    filtered_priority = priority.copy()

st.sidebar.divider()
st.sidebar.caption("URBANPULSE · ANALYTICS BUILD 2.0")

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# =========================================================
# 6. COMMAND OVERVIEW
# =========================================================

if page == "Command Overview":

    page_header(
        "EXECUTIVE INTELLIGENCE / 01",
        "Understand the city. Prioritise what matters.",
        "A consolidated operational view of infrastructure requests, "
        "service activity and maintenance review priorities.",
        "NEW YORK CITY  ·  JANUARY 2024  ·  EXECUTIVE OVERVIEW"
    )

    total = len(filtered)
    closed = int(closed_mask(filtered).sum())
    open_count = total - closed
    closure_rate = closed / total * 100 if total else 0

    review_groups = (
        filtered_priority["priority_level"]
        .isin(["Medium", "High"]).sum()
        if "priority_level" in filtered_priority.columns else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi("SERVICE REQUESTS", f"{total:,}", "Selected records", "▤")

    with c2:
        kpi("CLOSED REQUESTS", f"{closed:,}", "Recorded as closed", "✓")

    with c3:
        kpi("CLOSURE RATE", f"{closure_rate:.1f}%", "Share marked closed", "◷")

    with c4:
        kpi("REVIEW GROUPS", str(review_groups), "Medium + High combinations", "⚑")

    heading(
        "Infrastructure footprint",
        "Understand the distribution of reported infrastructure requests."
    )

    left, right = st.columns(2)

    asset_summary = (
        filtered.groupby("asset_group")
        .size()
        .reset_index(name="requests")
        .sort_values("requests", ascending=True)
    )

    borough_summary = (
        filtered.groupby("borough")
        .size()
        .reset_index(name="requests")
        .sort_values("requests", ascending=True)
    )

    with left:
        fig = px.bar(
            asset_summary,
            x="requests",
            y="asset_group",
            orientation="h",
            color="requests",
            text="requests",
            color_continuous_scale=["#334155", "#818CF8", "#22D3EE"],
            title="Requests by infrastructure group"
        )
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(style_chart(fig, 390), use_container_width=True)

    with right:
        fig = px.bar(
            borough_summary,
            x="requests",
            y="borough",
            orientation="h",
            color="requests",
            text="requests",
            color_continuous_scale=["#164E63", "#06B6D4", "#67E8F9"],
            title="Requests by borough"
        )
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(style_chart(fig, 390), use_container_width=True)

    heading(
        "Operational intelligence",
        "Key observations based on the current filters."
    )

    top_asset = asset_summary.iloc[-1]
    top_borough = borough_summary.iloc[-1]

    a, b = st.columns(2)

    with a:
        insight(
            "HIGHEST REQUEST VOLUME",
            f"{top_asset['asset_group']} accounts for "
            f"{int(top_asset['requests']):,} selected requests."
        )

    with b:
        insight(
            "LEADING BOROUGH",
            f"{top_borough['borough']} records the highest request "
            f"volume with {int(top_borough['requests']):,} requests."
        )

    heading("Request status snapshot")

    if "status" in filtered.columns:
        status = (
            filtered["status"].fillna("Missing")
            .value_counts()
            .reset_index()
        )
        status.columns = ["status", "requests"]

        fig = px.pie(
            status,
            names="status",
            values="requests",
            hole=0.65,
            title="Current recorded status composition",
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig.update_traces(textposition="outside", textinfo="percent+label")
        st.plotly_chart(style_chart(fig, 400), use_container_width=True)

    st.info(
        "This is a January 2024 pilot analysis. Public service requests "
        "are reports, not independently verified infrastructure failures. "
        "Priority scores indicate review priority, not failure probability."
    )

# =========================================================
# 7. INFRASTRUCTURE ANALYTICS
# =========================================================

elif page == "Infrastructure Analytics":

    page_header(
        "ASSET INTELLIGENCE / 02",
        "Infrastructure Analytics",
        "Explore asset composition, borough-level concentration and "
        "comparative infrastructure demand.",
        "ASSET DISTRIBUTION  ·  COMPARATIVE ANALYSIS"
    )

    summary = (
        filtered.groupby("asset_group")
        .agg(
            total_requests=("unique_key", "count")
            if "unique_key" in filtered.columns
            else ("borough", "count"),
            boroughs=("borough", "nunique")
        )
        .reset_index()
        .sort_values("total_requests", ascending=False)
    )

    a, b = st.columns(2)

    with a:
        fig = px.pie(
            summary,
            names="asset_group",
            values="total_requests",
            hole=0.60,
            title="Infrastructure request composition",
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig.update_traces(textposition="inside", textinfo="percent")
        st.plotly_chart(style_chart(fig, 430), use_container_width=True)

    with b:
        fig = px.bar(
            summary.sort_values("total_requests"),
            x="total_requests",
            y="asset_group",
            orientation="h",
            color="total_requests",
            text="total_requests",
            color_continuous_scale=["#334155", "#6366F1", "#22D3EE"],
            title="Asset group volume comparison"
        )
        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(style_chart(fig, 430), use_container_width=True)

    heading(
        "Borough × infrastructure matrix",
        "Compare the volume of each infrastructure category across boroughs."
    )

    cross = (
        filtered.groupby(["borough", "asset_group"])
        .size()
        .reset_index(name="requests")
    )

    heat = cross.pivot(
        index="borough",
        columns="asset_group",
        values="requests"
    ).fillna(0)

    fig = px.imshow(
        heat,
        text_auto=True,
        aspect="auto",
        color_continuous_scale="Tealgrn",
        title="Infrastructure request concentration"
    )
    st.plotly_chart(style_chart(fig, 460), use_container_width=True)

    heading("Detailed infrastructure summary")

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

    export_csv(
        summary,
        "urbanpulse_infrastructure_summary.csv",
        "⬇ Download infrastructure summary"
    )

# =========================================================
# 8. GEOGRAPHIC INTELLIGENCE
# =========================================================

elif page == "Geographic Intelligence":

    page_header(
        "SPATIAL INTELLIGENCE / 03",
        "Geographic Intelligence",
        "Explore where infrastructure requests are reported and "
        "identify spatial concentrations across New York City.",
        "GEOGRAPHIC EXPLORATION  ·  LOCATION ANALYSIS"
    )

    geo = filtered.dropna(
        subset=["latitude", "longitude"]
    ).copy()

    geo = geo[
        geo["latitude"].between(40, 42)
        & geo["longitude"].between(-75, -73)
    ]

    a, b, c = st.columns(3)

    with a:
        kpi("VALID LOCATIONS", f"{len(geo):,}", "NYC-area coordinates", "⌖")

    with b:
        kpi("BOROUGHS", str(geo["borough"].nunique()), "Represented areas", "▦")

    with c:
        kpi("ASSET GROUPS", str(geo["asset_group"].nunique()), "Mapped categories", "◈")

    heading(
        "Infrastructure request map",
        "Each point represents a reported service request location."
    )

    if not geo.empty:

        if len(geo) > 12000:
            map_data = geo.sample(12000, random_state=42)
        else:
            map_data = geo

        fig = px.scatter_map(
            map_data,
            lat="latitude",
            lon="longitude",
            color="asset_group",
            hover_name="borough",
            hover_data=["complaint_type", "status"],
            zoom=9,
            map_style="open-street-map",
            height=650,
            opacity=0.65,
            title="NYC infrastructure request locations"
        )

        fig.update_layout(
            map_style="open-street-map",
            map_center={"lat": 40.7128, "lon": -74.0060},
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#FFFFFF",
            margin=dict(l=0, r=0, t=50, b=0),
            legend_title_text="Asset group"
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.warning("No valid map coordinates are available.")

    heading(
        "Geographic concentration",
        "Compare borough-level request volumes by infrastructure group."
    )

    cross = (
        filtered.groupby(["borough", "asset_group"])
        .size()
        .reset_index(name="requests")
    )

    fig = px.bar(
        cross,
        x="borough",
        y="requests",
        color="asset_group",
        barmode="stack",
        title="Borough-level infrastructure concentration"
    )

    st.plotly_chart(style_chart(fig, 460), use_container_width=True)

    st.caption(
        "Map locations represent public reports and are not verified "
        "physical infrastructure defects."
    )

# =========================================================
# 9. MAINTENANCE COMMAND CENTRE
# =========================================================

elif page == "Maintenance Command Centre":

    page_header(
        "OPERATIONAL INTELLIGENCE / 04",
        "Maintenance Command Centre",
        "Prioritise borough and infrastructure combinations for "
        "further operational review using the weighted scoring framework.",
        "PRIORITY SCORING  ·  REVIEW QUEUE"
    )

    if filtered_priority.empty:
        st.warning("No priority combinations match the selected filters.")
        st.stop()

    queue = filtered_priority.copy()

    queue = queue.sort_values(
        "priority_score",
        ascending=False
    )

    high = int((queue["priority_level"] == "High").sum())
    medium = int((queue["priority_level"] == "Medium").sum())
    monitor = int((queue["priority_level"] == "Monitor").sum())

    a, b, c = st.columns(3)

    with a:
        kpi("HIGH PRIORITY", str(high), "Requires review", "🔴")

    with b:
        kpi("MEDIUM PRIORITY", str(medium), "Further assessment", "🟡")

    with c:
        kpi("MONITOR", str(monitor), "Routine monitoring", "🔵")

    heading(
        "Maintenance priority ranking",
        "Relative priority scores for borough and infrastructure combinations."
    )

    fig = px.bar(
        queue.sort_values("priority_score"),
        x="priority_score",
        y="borough",
        color="priority_level",
        orientation="h",
        hover_data=[
            "asset_group",
            "total_requests",
            "open_requests",
            "median_resolution_hours"
        ],
        color_discrete_map={
            "High": "#F87171",
            "Medium": "#FBBF24",
            "Monitor": "#38BDF8"
        },
        title="Relative maintenance review priority"
    )

    st.plotly_chart(style_chart(fig, 540), use_container_width=True)

    heading(
        "Priority review queue",
        "Ranked list of infrastructure combinations for operational assessment."
    )

    display_cols = [
        "borough",
        "asset_group",
        "total_requests",
        "open_requests",
        "open_share",
        "median_resolution_hours",
        "priority_score",
        "priority_level"
    ]

    display_cols = [
        col for col in display_cols if col in queue.columns
    ]

    st.dataframe(
        queue[display_cols],
        use_container_width=True,
        hide_index=True
    )

    export_csv(
        queue[display_cols],
        "urbanpulse_maintenance_priority_queue.csv",
        "⬇ Export maintenance priority queue"
    )

    st.warning(
        "The weighted scoring system is a provisional relative review "
        "framework. It is not a predictive failure model or a measurement "
        "of confirmed physical damage."
    )

# =========================================================
# 10. SERVICE PERFORMANCE
# =========================================================

elif page == "Service Performance":

    page_header(
        "SERVICE INTELLIGENCE / 05",
        "Service Performance",
        "Examine recorded closure rates, resolution duration and "
        "differences in service performance across infrastructure groups.",
        "CLOSURE ANALYSIS  ·  RESOLUTION PERFORMANCE"
    )

    total = len(filtered)
    closed = int(closed_mask(filtered).sum())
    other = total - closed

    a, b, c = st.columns(3)

    with a:
        kpi("TOTAL REQUESTS", f"{total:,}", "Selected records", "▤")

    with b:
        kpi("CLOSED REQUESTS", f"{closed:,}", "Recorded closed", "✓")

    with c:
        kpi("OTHER STATUSES", f"{other:,}", "Not marked closed", "◷")

    valid = filtered[
        filtered["resolution_hours"].notna()
        & (filtered["resolution_hours"] >= 0)
    ].copy()

    if valid.empty:
        st.warning("No valid resolution duration records are available.")

    else:

        resolution = (
            valid.groupby("asset_group")
            .agg(
                median_hours=("resolution_hours", "median"),
                mean_hours=("resolution_hours", "mean"),
                valid_records=("resolution_hours", "count")
            )
            .reset_index()
            .sort_values("median_hours", ascending=False)
        )

        heading(
            "Median recorded resolution",
            "Median hours based on records with valid resolution durations."
        )

        fig = px.bar(
            resolution,
            x="asset_group",
            y="median_hours",
            color="median_hours",
            text_auto=".1f",
            color_continuous_scale="Turbo",
            title="Median resolution hours by infrastructure group"
        )

        fig.update_traces(textposition="outside", cliponaxis=False)
        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(style_chart(fig, 430), use_container_width=True)

        heading(
            "Resolution duration distribution",
            "Examine variation and long-duration observations."
        )

        fig = px.box(
            valid,
            x="asset_group",
            y="resolution_hours",
            color="asset_group",
            points=False,
            title="Recorded resolution duration distribution"
        )

        fig.update_yaxes(type="log")
        st.plotly_chart(style_chart(fig, 470), use_container_width=True)

        heading("Performance comparison")

        st.dataframe(
            resolution.round(2),
            use_container_width=True,
            hide_index=True
        )

        export_csv(
            resolution,
            "urbanpulse_service_performance.csv",
            "⬇ Download service performance report"
        )

    st.caption(
        "Recorded resolution duration is calculated from available "
        "timestamps and does not represent the age of currently open requests."
    )

# =========================================================
# 11. DATA QUALITY CENTRE
# =========================================================

elif page == "Data Quality Centre":

    page_header(
        "DATA GOVERNANCE / 06",
        "Data Quality Centre",
        "Monitor data completeness, missing values, coordinate validity "
        "and the reliability of the selected infrastructure records.",
        "DATA VALIDATION  ·  QUALITY MONITORING"
    )

    total = len(filtered)

    checks = {}

    for col, name in [
        ("created_date", "Missing created date"),
        ("closed_date", "Missing closed date"),
        ("descriptor", "Missing descriptor"),
        ("latitude", "Missing latitude"),
        ("longitude", "Missing longitude"),
        ("resolution_hours", "Missing resolution duration")
    ]:
        if col in filtered.columns:
            checks[name] = int(filtered[col].isna().sum())

    if "resolution_hours" in filtered.columns:
        checks["Negative resolution duration"] = int(
            (filtered["resolution_hours"] < 0).sum()
        )

    coordinate_missing = 0

    if {"latitude", "longitude"}.issubset(filtered.columns):
        coordinate_missing = int(
            filtered[["latitude", "longitude"]].isna().any(axis=1).sum()
        )

    valid_coordinates = total - coordinate_missing

    valid_coordinate_pct = (
        valid_coordinates / total * 100 if total else 0
    )

    a, b, c = st.columns(3)

    with a:
        kpi("SELECTED RECORDS", f"{total:,}", "Records examined", "▤")

    with b:
        kpi(
            "VALID COORDINATES",
            f"{valid_coordinates:,}",
            f"{valid_coordinate_pct:.1f}% coordinate completeness",
            "⌖"
        )

    with c:
        kpi(
            "QUALITY CHECKS",
            str(len(checks)),
            "Validation indicators",
            "✓"
        )

    heading(
        "Data quality assessment",
        "Number and percentage of affected records for each validation check."
    )

    quality = pd.DataFrame([
        {
            "Quality check": name,
            "Affected records": count,
            "Affected share (%)": round(
                count / total * 100, 2
            ) if total else 0
        }
        for name, count in checks.items()
    ])

    st.dataframe(
        quality,
        use_container_width=True,
        hide_index=True
    )

    if not quality.empty:
        fig = px.bar(
            quality.sort_values("Affected records"),
            x="Affected records",
            y="Quality check",
            orientation="h",
            text="Affected records",
            color="Affected share (%)",
            color_continuous_scale=["#22C55E", "#FBBF24", "#F87171"],
            title="Records affected by data quality checks"
        )

        fig.update_traces(textposition="outside", cliponaxis=False)
        st.plotly_chart(style_chart(fig, 430), use_container_width=True)

    heading(
        "Request status distribution",
        "Recorded status categories in the selected dataset."
    )

    if "status" in filtered.columns:

        status_data = (
            filtered["status"].fillna("Missing")
            .value_counts()
            .reset_index()
        )

        status_data.columns = ["status", "requests"]

        fig = px.bar(
            status_data,
            x="status",
            y="requests",
            color="status",
            title="Request status distribution",
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        st.plotly_chart(style_chart(fig, 420), use_container_width=True)

    if "closure_status_mismatch" in filtered.columns:
        mismatch = filtered[
            filtered["closure_status_mismatch"]
            .astype(str).str.lower().isin(["true", "1"])
        ]

        st.metric(
            "Closure-status mismatches",
            f"{len(mismatch):,}"
        )

    export_csv(
        quality,
        "urbanpulse_data_quality_report.csv",
        "⬇ Download data quality report"
    )

    st.info(
        "Missing information does not automatically make a request invalid. "
        "Quality indicators should be interpreted in the context of the "
        "original reporting process."
    )

# =========================================================
# 12. FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <div style="color:#A5B4FC;font-weight:800;letter-spacing:2px;">
        URBANPULSE
    </div>
    <div style="margin-top:7px;">
        Urban Infrastructure Failure Analysis & Maintenance Priority Intelligence
    </div>
    <div style="margin-top:7px;font-size:10px;">
        JANUARY 2024 PILOT · DATA-DRIVEN OPERATIONAL REVIEW FRAMEWORK
    </div>
</div>
""", unsafe_allow_html=True)
