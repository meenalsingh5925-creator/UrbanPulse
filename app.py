import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# 1. CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="UrbanPulse | Smart City Intelligence",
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

BG = "#080D1B"
PANEL = "#111B30"
BORDER = "#293957"
TEXT = "#F4F7FF"
MUTED = "#9EACCA"
PURPLE = "#8B5CF6"
CYAN = "#22D3EE"

# =========================================================
# 2. PREMIUM DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #080D1B;
    --panel: #111B30;
    --panel2: #17243B;
    --border: #293957;
    --text: #F4F7FF;
    --muted: #9EACCA;
    --purple: #8B5CF6;
    --cyan: #22D3EE;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, rgba(99,102,241,.16), transparent 35%),
        radial-gradient(ellipse at 95% 10%, rgba(34,211,238,.08), transparent 30%),
        #080D1B !important;
    color: var(--text) !important;
    font-family: 'DM Sans', sans-serif !important;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif !important;
}

.block-container {
    max-width: 1600px !important;
    padding-top: 1.7rem !important;
    padding-bottom: 3rem !important;
}

/* GLOBAL TEXT */

.stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp p, .stApp label,
.stApp li, .stApp strong {
    color: var(--text);
}

[data-testid="stCaptionContainer"] {
    color: var(--muted) !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#101A30,#0C1426) !important;
    border-right: 1px solid #263653 !important;
}

[data-testid="stSidebar"] * {
    color: #E8EEFF !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #AAB8D2 !important;
}

[data-testid="stSidebar"] hr {
    border-color: #293957 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 10px;
    border-radius: 9px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(139,92,246,.14);
}

/* BRAND */

.brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 8px 2px 18px 2px;
}

.brand-icon {
    width: 45px;
    height: 45px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
    background: linear-gradient(135deg,#7C3AED,#2563EB);
    box-shadow: 0 0 25px rgba(124,58,237,.35);
}

.brand-name {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 23px;
    font-weight: 700;
    color: white;
    letter-spacing: -.8px;
}

.brand-sub {
    color: #8EA0C1;
    font-size: 9px;
    letter-spacing: 1.5px;
    font-weight: 700;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    padding: 35px 38px;
    border-radius: 23px;
    border: 1px solid #34466C;
    background:
        radial-gradient(circle at 85% 25%,rgba(34,211,238,.17),transparent 27%),
        radial-gradient(circle at 70% 100%,rgba(139,92,246,.28),transparent 40%),
        linear-gradient(115deg,#17264B,#121B35 58%,#201B47);
    margin-bottom: 25px;
    box-shadow: 0 18px 50px rgba(0,0,0,.20);
}

.hero:after {
    content: "◈";
    position: absolute;
    right: 55px;
    top: 5px;
    font-size: 150px;
    font-weight: 700;
    color: rgba(255,255,255,.045);
}

.hero-tag {
    display: inline-block;
    color: #A5F3FC !important;
    background: rgba(34,211,238,.10);
    border: 1px solid rgba(34,211,238,.25);
    border-radius: 30px;
    padding: 7px 13px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.8px;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    color: white !important;
    font-size: clamp(30px,4vw,47px);
    font-weight: 700;
    line-height: 1.12;
    letter-spacing: -1.7px;
    margin-top: 18px;
}

.hero-title span {
    background: linear-gradient(90deg,#A78BFA,#67E8F9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero-sub {
    color: #B9C7E2 !important;
    font-size: 14px;
    line-height: 1.8;
    max-width: 720px;
    margin-top: 14px;
}

.hero-footer {
    margin-top: 20px;
    color: #9EACCA;
    font-size: 11px;
    letter-spacing: .5px;
}

/* PAGE HEADER */

.page-kicker {
    color: #A78BFA;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 7px;
}

.page-title {
    color: #FFFFFF;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 30px;
    font-weight: 700;
    letter-spacing: -.8px;
    margin-bottom: 5px;
}

.page-description {
    color: #9EACCA;
    font-size: 13px;
    margin-bottom: 23px;
}

/* KPI CARDS */

.kpi {
    position: relative;
    overflow: hidden;
    background: linear-gradient(145deg,#172540,#101A2D);
    border: 1px solid #2C3E60;
    border-radius: 17px;
    padding: 19px 20px;
    min-height: 143px;
    box-shadow: 0 8px 25px rgba(0,0,0,.13);
    transition: all .25s ease;
}

.kpi:hover {
    transform: translateY(-4px);
    border-color: #8B5CF6;
    box-shadow: 0 10px 30px rgba(139,92,246,.13);
}

.kpi:after {
    content: "";
    position: absolute;
    width: 95px;
    height: 95px;
    right: -35px;
    top: -40px;
    background: rgba(139,92,246,.12);
    border-radius: 50%;
    filter: blur(2px);
}

.kpi-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.kpi-icon {
    width: 34px;
    height: 34px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 10px;
    background: rgba(139,92,246,.17);
    font-size: 16px;
}

.kpi-label {
    color: #A9B8D3 !important;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-top: 15px;
}

.kpi-value {
    color: #FFFFFF !important;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 30px;
    font-weight: 700;
    margin-top: 4px;
}

.kpi-caption {
    color: #8193B2 !important;
    font-size: 10px;
    margin-top: 3px;
}

/* SECTION HEADINGS */

.section-wrap {
    margin-top: 28px;
    margin-bottom: 15px;
}

.section-heading {
    color: #F8FAFF !important;
    font-family: 'Space Grotesk',sans-serif;
    font-size: 20px;
    font-weight: 700;
    letter-spacing: -.4px;
}

.section-caption {
    color: #8FA0BE !important;
    font-size: 12px;
    margin-top: 5px;
}

/* INSIGHT PANELS */

.insight {
    background: linear-gradient(145deg,#15233C,#101A2D);
    border: 1px solid #2B3E60;
    border-radius: 15px;
    padding: 19px;
    min-height: 110px;
}

.insight-title {
    color: #A78BFA !important;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.2px;
}

.insight-body {
    color: #E5ECFA !important;
    font-size: 13px;
    line-height: 1.7;
    margin-top: 10px;
}

/* CHART CONTAINERS */

[data-testid="stPlotlyChart"] {
    background: linear-gradient(145deg,rgba(20,32,55,.72),rgba(12,21,38,.72));
    border: 1px solid #263957;
    border-radius: 17px;
    padding: 9px 9px 2px 9px;
    margin-bottom: 12px;
}

/* METRICS */

[data-testid="stMetric"] {
    background: #14213A !important;
    border: 1px solid #304363 !important;
    padding: 16px !important;
    border-radius: 14px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricValue"] {
    color: white !important;
}

/* TABLES */

[data-testid="stDataFrame"] {
    border: 1px solid #304363 !important;
    border-radius: 13px !important;
    overflow: hidden;
}

/* FILTERS */

[data-baseweb="select"] > div {
    background: #17243B !important;
    border-color: #35496A !important;
    color: white !important;
}

[data-baseweb="select"] * {
    color: white !important;
}

[data-testid="stWidgetLabel"] p {
    color: #C9D5EB !important;
    font-weight: 600;
    font-size: 12px;
}

.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background: #17243B !important;
    color: white !important;
    border: 1px solid #35496A !important;
}

/* BUTTONS */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(110deg,#7C3AED,#4F46E5) !important;
    color: white !important;
    border: 1px solid #9575F5 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 9px 16px !important;
    transition: all .2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    box-shadow: 0 0 22px rgba(139,92,246,.3);
    transform: translateY(-2px);
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 9px;
}

.stTabs [data-baseweb="tab"] {
    background: #17243B !important;
    border-radius: 9px !important;
}

.stTabs [aria-selected="true"] {
    background: #49318C !important;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px !important;
}

/* DIVIDER */

hr {
    border-color: #293957 !important;
}

/* SCROLLBAR */

::-webkit-scrollbar {
    width: 7px;
    height: 7px;
}

::-webkit-scrollbar-track {
    background: #080D1B;
}

::-webkit-scrollbar-thumb {
    background: #405477;
    border-radius: 20px;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 25px 10px;
    margin-top: 35px;
    border-top: 1px solid #253650;
    color: #8193B2;
    font-size: 11px;
    line-height: 2;
}

.footer strong {
    color: #A78BFA !important;
    letter-spacing: 2px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. DATA LOADING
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

    for col in [
        "total_requests", "open_requests", "open_share",
        "median_resolution_hours", "priority_score"
    ]:
        if col in priority.columns:
            priority[col] = pd.to_numeric(
                priority[col], errors="coerce"
            )

    return df, priority


try:
    df, priority = load_data()
except Exception as e:
    st.error("UrbanPulse could not load its data files.")
    st.code(str(e))
    st.stop()

# =========================================================
# 4. HELPER FUNCTIONS
# =========================================================

def closed_mask(data):
    if "is_closed" in data.columns:
        return data["is_closed"].astype(str).str.lower().isin(
            ["true", "1", "yes"]
        )

    if "closed_date" in data.columns:
        return data["closed_date"].notna()

    return pd.Series(False, index=data.index)


def kpi(label, value, caption, icon="✦"):
    st.markdown(f"""
    <div class="kpi">
        <div class="kpi-top">
            <div class="kpi-icon">{icon}</div>
        </div>
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def heading(title, caption):
    st.markdown(f"""
    <div class="section-wrap">
        <div class="section-heading">{title}</div>
        <div class="section-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def page_header(kicker, title, description):
    st.markdown(f"""
    <div class="page-kicker">{kicker}</div>
    <div class="page-title">{title}</div>
    <div class="page-description">{description}</div>
    """, unsafe_allow_html=True)


def chart_layout(fig, height=390):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans",
            color="#DCE6FA",
            size=12
        ),
        title=dict(
            font=dict(
                family="Space Grotesk",
                size=17,
                color="#FFFFFF"
            ),
            x=0.03,
            xanchor="left"
        ),
        margin=dict(l=20, r=25, t=65, b=25),
        height=height,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#CBD5E1", size=10)
        ),
        hoverlabel=dict(
            bgcolor="#17243B",
            bordercolor="#6479A1",
            font=dict(color="white", family="DM Sans")
        )
    )

    fig.update_xaxes(
        gridcolor="#24344F",
        zerolinecolor="#344766",
        tickfont=dict(color="#B9C7E2"),
        title_font=dict(color="#DCE6FA")
    )

    fig.update_yaxes(
        gridcolor="#24344F",
        zerolinecolor="#344766",
        tickfont=dict(color="#B9C7E2"),
        title_font=dict(color="#DCE6FA")
    )

    return fig


def insight_card(title, body):
    st.markdown(f"""
    <div class="insight">
        <div class="insight-title">{title}</div>
        <div class="insight-body">{body}</div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# 5. SIDEBAR NAVIGATION AND FILTERS
# =========================================================

with st.sidebar:

    st.markdown("""
    <div class="brand">
        <div class="brand-icon">🏙️</div>
        <div>
            <div class="brand-name">UrbanPulse</div>
            <div class="brand-sub">CITY INTELLIGENCE SYSTEM</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("##### PLATFORM NAVIGATION")

    page = st.radio(
        "Navigation",
        [
            "Command Overview",
            "Infrastructure Analytics",
            "Geographic Intelligence",
            "Maintenance Command Centre",
            "Service Performance",
            "Data Quality Centre"
        ],
        format_func=lambda x: {
            "Command Overview": "◈  Command Overview",
            "Infrastructure Analytics": "▦  Infrastructure Analytics",
            "Geographic Intelligence": "◎  Geographic Intelligence",
            "Maintenance Command Centre": "⚡  Maintenance Command Centre",
            "Service Performance": "◷  Service Performance",
            "Data Quality Centre": "◉  Data Quality Centre"
        }[x],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("##### DATA EXPLORER")
    st.caption("Refine the intelligence displayed across the platform.")

    boroughs = sorted(df["borough"].dropna().unique())
    assets = sorted(df["asset_group"].dropna().unique())

    selected_boroughs = st.multiselect(
        "Select boroughs",
        boroughs,
        default=boroughs
    )

    selected_assets = st.multiselect(
        "Infrastructure groups",
        assets,
        default=assets
    )

    st.divider()

    st.markdown("##### DATASET INFORMATION")

    st.markdown("""
    <div style="
        background:#15233B;
        border:1px solid #304363;
        border-radius:12px;
        padding:13px;
        font-size:11px;
        line-height:2;
        color:#AFC0DC;">
        <b style="color:#A78BFA;">DATA SOURCE</b><br>
        NYC 311 Open Data<br>
        <b style="color:#A78BFA;">REPORTING PERIOD</b><br>
        January 2024<br>
        <b style="color:#A78BFA;">PLATFORM MODE</b><br>
        Infrastructure review
    </div>
    """, unsafe_allow_html=True)


filtered = df[
    df["borough"].isin(selected_boroughs)
    & df["asset_group"].isin(selected_assets)
].copy()

filtered_priority = priority[
    priority["borough"].isin(selected_boroughs)
    & priority["asset_group"].isin(selected_assets)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters. Select at least one borough and infrastructure group.")
    st.stop()

# =========================================================
# 6. GLOBAL HERO
# =========================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">✦ URBAN INFRASTRUCTURE INTELLIGENCE</div>
    <div class="hero-title">
        Understand the city.<br>
        <span>Prioritise what matters.</span>
    </div>
    <div class="hero-sub">
        A data-driven command platform to explore infrastructure
        service requests, uncover geographic patterns and identify
        maintenance review priorities across New York City.
    </div>
    <div class="hero-footer">
        ● LIVE FILTERED ANALYSIS &nbsp;&nbsp; / &nbsp;&nbsp;
        NYC 311 PILOT DATA &nbsp;&nbsp; / &nbsp;&nbsp;
        JANUARY 2024
    </div>
</div>
""", unsafe_allow_html=True)

# =========================================================
# 7. COMMAND OVERVIEW
# =========================================================

if page == "Command Overview":

    page_header(
        "01 / EXECUTIVE INTELLIGENCE",
        "Command Overview",
        "A consolidated operational snapshot of the selected infrastructure records."
    )

    total = len(filtered)
    closed = int(closed_mask(filtered).sum())
    open_count = total - closed
    closure_rate = closed / total * 100 if total else 0

    medium_high = (
        filtered_priority["priority_level"]
        .isin(["Medium", "High"]).sum()
        if "priority_level" in filtered_priority.columns else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi("TOTAL REQUESTS", f"{total:,}", "Selected service records", "▦")

    with c2:
        kpi("CLOSED REQUESTS", f"{closed:,}", "Marked as closed", "✓")

    with c3:
        kpi("CLOSURE RATE", f"{closure_rate:.1f}%", "Share marked closed", "◉")

    with c4:
        kpi("REVIEW GROUPS", f"{medium_high}", "Medium and High priority", "⚡")

    heading(
        "Infrastructure landscape",
        "Understand the distribution of reported service requests."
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
            color_continuous_scale=["#312E81", "#8B5CF6", "#22D3EE"],
            text="requests",
            title="Infrastructure demand"
        )
        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig, 410), use_container_width=True)

    with right:
        fig = px.bar(
            borough_summary,
            x="requests",
            y="borough",
            orientation="h",
            color="requests",
            color_continuous_scale=["#164E63", "#0891B2", "#67E8F9"],
            text="requests",
            title="Geographic demand"
        )
        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig, 410), use_container_width=True)

    heading(
        "Executive intelligence signals",
        "Key observations generated from the current filter selection."
    )

    top_asset = asset_summary.sort_values(
        "requests", ascending=False
    ).iloc[0]

    top_borough = borough_summary.sort_values(
        "requests", ascending=False
    ).iloc[0]

    a, b, c = st.columns(3)

    with a:
        insight_card(
            "HIGHEST REQUEST VOLUME",
            f"{top_asset['asset_group']} leads the selected infrastructure groups with <b>{int(top_asset['requests']):,}</b> requests."
        )

    with b:
        insight_card(
            "LEADING BOROUGH",
            f"{top_borough['borough']} records the highest selected request volume with <b>{int(top_borough['requests']):,}</b> requests."
        )

    with c:
        insight_card(
            "REVIEW LANDSCAPE",
            f"<b>{int(medium_high)}</b> borough and asset combinations currently fall into Medium or High review categories."
        )

    heading(
        "Request closure snapshot",
        "Comparison of recorded closure and remaining requests."
    )

    fig = go.Figure(
        data=[
            go.Pie(
                labels=["Closed", "Not marked closed"],
                values=[closed, open_count],
                hole=.72,
                marker=dict(
                    colors=["#22D3EE", "#8B5CF6"],
                    line=dict(color="#101A2D", width=4)
                ),
                textinfo="percent",
                hovertemplate="%{label}: %{value:,}<extra></extra>"
            )
        ]
    )

    fig.update_layout(
        annotations=[
            dict(
                text=f"<b>{closure_rate:.1f}%</b>",
                x=.5,
                y=.5,
                font=dict(size=25, color="white"),
                showarrow=False
            )
        ],
        showlegend=True
    )

    st.plotly_chart(
        chart_layout(fig, 340),
        use_container_width=True
    )

    st.info(
        "This dashboard analyses public service requests. Reports are not independently verified infrastructure failures. Priority scores represent relative review priority, not predicted failure probability."
    )

# =========================================================
# 8. INFRASTRUCTURE ANALYTICS
# =========================================================

elif page == "Infrastructure Analytics":

    page_header(
        "02 / ASSET INTELLIGENCE",
        "Infrastructure Analytics",
        "Explore asset-level demand, composition and borough distribution."
    )

    summary = (
        filtered.groupby("asset_group")
        .agg(
            total_requests=("unique_key", "count"),
            boroughs=("borough", "nunique")
        )
        .reset_index()
        .sort_values("total_requests", ascending=False)
    )

    total = len(filtered)
    groups = summary["asset_group"].nunique()

    a, b, c = st.columns(3)

    with a:
        kpi("REQUESTS ANALYSED", f"{total:,}", "Current filter selection", "▦")

    with b:
        kpi("ASSET GROUPS", str(groups), "Infrastructure categories", "◈")

    with c:
        kpi("BOROUGHS COVERED", str(filtered["borough"].nunique()), "Geographic coverage", "◎")

    heading(
        "Asset composition",
        "Share of reported infrastructure requests by asset category."
    )

    fig = px.pie(
        summary,
        names="asset_group",
        values="total_requests",
        hole=.62,
        color_discrete_sequence=[
            "#8B5CF6", "#22D3EE", "#3B82F6",
            "#F59E0B", "#10B981", "#EC4899"
        ]
    )

    fig.update_traces(
        textposition="outside",
        textinfo="percent+label",
        marker=dict(line=dict(color="#101A2D", width=3))
    )

    st.plotly_chart(
        chart_layout(fig, 470),
        use_container_width=True
    )

    heading(
        "Borough comparison",
        "Compare infrastructure request volume across asset groups."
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
        barmode="group",
        color_discrete_sequence=[
            "#8B5CF6", "#22D3EE", "#3B82F6",
            "#F59E0B", "#10B981", "#EC4899"
        ]
    )

    st.plotly_chart(
        chart_layout(fig, 470),
        use_container_width=True
    )

    heading(
        "Asset-level performance",
        "Detailed infrastructure request summary."
    )

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )

# =========================================================
# 9. GEOGRAPHIC INTELLIGENCE
# =========================================================

elif page == "Geographic Intelligence":

    page_header(
        "03 / GEOSPATIAL INTELLIGENCE",
        "Geographic Intelligence",
        "Explore the geographic distribution of reported infrastructure requests."
    )

    geo = filtered.dropna(
        subset=["latitude", "longitude"]
    ).copy()

    geo = geo[
        geo["latitude"].between(40, 42)
        & geo["longitude"].between(-75, -73)
    ]

    total_geo = len(geo)

    a, b, c = st.columns(3)

    with a:
        kpi("VALID MAP POINTS", f"{total_geo:,}", "NYC-area coordinates", "◎")

    with b:
        kpi("BOROUGHS", str(geo["borough"].nunique()), "Represented on map", "⌖")

    with c:
        kpi("ASSET GROUPS", str(geo["asset_group"].nunique()), "Mapped categories", "◈")

    heading(
        "Infrastructure location intelligence",
        "Geographic distribution of recorded service request locations."
    )

    if not geo.empty:

        if len(geo) > 12000:
            geo = geo.sample(12000, random_state=42)

        fig = px.scatter_map(
            geo,
            lat="latitude",
            lon="longitude",
            color="asset_group",
            hover_name="borough",
            hover_data=["complaint_type", "status"],
            zoom=9,
            map_style="carto-darkmatter",
            height=680,
            opacity=.72,
            color_discrete_sequence=[
                "#A78BFA", "#22D3EE", "#60A5FA",
                "#FBBF24", "#34D399", "#F472B6"
            ]
        )

        fig.update_layout(
            map_style="carto-darkmatter",
            map_center={"lat": 40.7128, "lon": -74.0060},
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            margin=dict(l=0, r=0, t=10, b=0),
            legend_title_text="Asset group"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.warning("No valid coordinates are available under the current filters.")

    heading(
        "Geographic demand matrix",
        "Compare request concentrations across boroughs and asset groups."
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
        color_continuous_scale=[
            "#101A2D", "#3730A3", "#8B5CF6", "#22D3EE"
        ]
    )

    st.plotly_chart(
        chart_layout(fig, 430),
        use_container_width=True
    )

    st.caption(
        "Map points represent public service request locations, not verified physical infrastructure defects."
    )

# =========================================================
# 10. MAINTENANCE COMMAND CENTRE
# =========================================================

elif page == "Maintenance Command Centre":

    page_header(
        "04 / MAINTENANCE INTELLIGENCE",
        "Maintenance Command Centre",
        "Ranked borough and infrastructure combinations for further operational review."
    )

    if filtered_priority.empty:
        st.warning("No priority records match the current filters.")
        st.stop()

    queue = filtered_priority.sort_values(
        "priority_score",
        ascending=False
    ).copy()

    high = int((queue["priority_level"] == "High").sum())
    medium = int((queue["priority_level"] == "Medium").sum())
    monitor = int((queue["priority_level"] == "Monitor").sum())

    a, b, c = st.columns(3)

    with a:
        kpi("HIGH PRIORITY", str(high), "Requires review", "🔴")

    with b:
        kpi("MEDIUM PRIORITY", str(medium), "Review recommended", "🟠")

    with c:
        kpi("MONITOR", str(monitor), "Continue monitoring", "🔵")

    heading(
        "Priority distribution",
        "Relative review-priority scores across borough and infrastructure combinations."
    )

    chart_data = queue.sort_values("priority_score")

    fig = px.bar(
        chart_data,
        x="priority_score",
        y="asset_group",
        color="priority_level",
        orientation="h",
        facet_row="borough",
        color_discrete_map={
            "High": "#F87171",
            "Medium": "#FBBF24",
            "Monitor": "#22D3EE"
        },
        hover_data=[
            "total_requests",
            "open_requests",
            "median_resolution_hours"
        ]
    )

    fig.update_layout(
        height=max(520, len(queue) * 26),
        showlegend=True
    )

    st.plotly_chart(
        chart_layout(fig, max(520, len(queue) * 26)),
        use_container_width=True
    )

    heading(
        "Ranked maintenance review queue",
        "Explore the highest scoring borough and asset combinations."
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
        col for col in display_cols
        if col in queue.columns
    ]

    st.dataframe(
        queue[display_cols].round(2),
        use_container_width=True,
        hide_index=True,
        height=470
    )

    st.download_button(
        "↓  EXPORT MAINTENANCE REVIEW QUEUE",
        queue[display_cols].to_csv(index=False).encode("utf-8"),
        "urbanpulse_maintenance_priority_queue.csv",
        "text/csv",
        use_container_width=True
    )

    heading(
        "Scoring methodology",
        "How the current relative review-priority framework is constructed."
    )

    x, y, z = st.columns(3)

    with x:
        insight_card(
            "40% · REQUEST VOLUME",
            "Measures the relative concentration of recorded service requests."
        )

    with y:
        insight_card(
            "30% · OPEN SHARE",
            "Represents the relative share of requests not marked as closed."
        )

    with z:
        insight_card(
            "30% · MEDIAN DELAY",
            "Uses recorded median resolution duration as one review signal."
        )

    st.warning(
        "The scoring weights and thresholds are provisional and data-dependent. The score is a relative review-priority indicator, not a predictive maintenance model or confirmed measure of physical infrastructure damage."
    )

# =========================================================
# 11. SERVICE PERFORMANCE
# =========================================================

elif page == "Service Performance":

    page_header(
        "05 / SERVICE INTELLIGENCE",
        "Service Performance",
        "Explore closure patterns and recorded resolution duration."
    )

    total = len(filtered)
    closed = int(closed_mask(filtered).sum())
    not_closed = total - closed

    closure_rate = closed / total * 100 if total else 0

    a, b, c = st.columns(3)

    with a:
        kpi("TOTAL REQUESTS", f"{total:,}", "Selected records", "▦")

    with b:
        kpi("CLOSED REQUESTS", f"{closed:,}", "Marked as closed", "✓")

    with c:
        kpi("CLOSURE RATE", f"{closure_rate:.1f}%", "Recorded closure share", "◉")

    heading(
        "Resolution performance",
        "Compare recorded resolution durations across infrastructure groups."
    )

    valid = filtered[
        filtered["resolution_hours"].notna()
        & (filtered["resolution_hours"] >= 0)
    ].copy()

    if not valid.empty:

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

        fig = px.bar(
            resolution,
            x="asset_group",
            y="median_hours",
            color="median_hours",
            color_continuous_scale=[
                "#312E81", "#8B5CF6", "#22D3EE"
            ],
            text_auto=".1f"
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            chart_layout(fig, 430),
            use_container_width=True
        )

        heading(
            "Resolution duration distribution",
            "Explore the variation in recorded resolution durations."
        )

        fig = px.box(
            valid,
            x="asset_group",
            y="resolution_hours",
            color="asset_group",
            points=False,
            color_discrete_sequence=[
                "#8B5CF6", "#22D3EE", "#3B82F6",
                "#F59E0B", "#10B981", "#EC4899"
            ]
        )

        fig.update_yaxes(type="log")

        st.plotly_chart(
            chart_layout(fig, 470),
            use_container_width=True
        )

        heading(
            "Performance summary",
            "Statistics calculated from valid recorded resolution durations."
        )

        st.dataframe(
            resolution.round(2),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.warning("No valid resolution duration records in this selection.")

    st.info(
        "Resolution duration is based on available recorded timestamps. It should not be interpreted as the age of currently open requests."
    )

# =========================================================
# 12. DATA QUALITY CENTRE
# =========================================================

elif page == "Data Quality Centre":

    page_header(
        "06 / DATA GOVERNANCE",
        "Data Quality Centre",
        "Monitor completeness, missing values and selected dataset quality indicators."
    )

    total = len(filtered)

    def missing_count(column):
        if column in filtered.columns:
            return int(filtered[column].isna().sum())
        return 0

    checks = {
        "Missing created date": missing_count("created_date"),
        "Missing closed date": missing_count("closed_date"),
        "Missing coordinates": int(
            filtered[["latitude", "longitude"]].isna().any(axis=1).sum()
        ),
        "Invalid resolution duration": int(
            (filtered["resolution_hours"] < 0).sum()
        ),
        "Missing descriptor": missing_count("descriptor")
    }

    heading(
        "Dataset health indicators",
        "A snapshot of the quality of the currently selected records."
    )

    valid_coordinates = total - checks["Missing coordinates"]

    a, b, c = st.columns(3)

    with a:
        kpi("RECORDS ANALYSED", f"{total:,}", "Selected data rows", "▦")

    with b:
        kpi("VALID COORDINATES", f"{valid_coordinates:,}", "Both coordinates present", "◎")

    with c:
        kpi("MISSING CLOSED DATES", f"{checks['Missing closed date']:,}", "Unavailable closure timestamp", "◷")

    quality = pd.DataFrame([
        {
            "Quality check": name,
            "Affected records": count,
            "Share of selected records (%)":
                round(count / total * 100, 2) if total else 0
        }
        for name, count in checks.items()
    ])

    heading(
        "Quality assessment",
        "Missing and invalid values identified in the filtered dataset."
    )

    st.dataframe(
        quality,
        use_container_width=True,
        hide_index=True
    )

    heading(
        "Request status monitoring",
        "Distribution of status values in the selected data."
    )

    if "status" in filtered.columns:

        status_data = (
            filtered["status"]
            .fillna("Missing")
            .value_counts()
            .reset_index()
        )

        status_data.columns = ["status", "requests"]

        fig = px.bar(
            status_data,
            x="status",
            y="requests",
            color="requests",
            color_continuous_scale=[
                "#312E81", "#8B5CF6", "#22D3EE"
            ],
            text="requests"
        )

        fig.update_traces(textposition="outside")
        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            chart_layout(fig, 420),
            use_container_width=True
        )

    if "closure_status_mismatch" in filtered.columns:

        mismatch = filtered[
            filtered["closure_status_mismatch"].astype(str).str.lower()
            .isin(["true", "1"])
        ]

        st.metric(
            "Closure-status mismatches",
            f"{len(mismatch):,}"
        )

    st.info(
        "Quality indicators describe the selected records. Missing values do not automatically mean a request is invalid."
    )

# =========================================================
# 13. FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    <strong>URBANPULSE</strong><br>
    URBAN INFRASTRUCTURE FAILURE ANALYSIS & MAINTENANCE PRIORITY INTELLIGENCE<br>
    <span>NYC 311 OPEN DATA · JANUARY 2024 PILOT · DATA-DRIVEN REVIEW FRAMEWORK</span><br>
    <span style="color:#586987;">Built for urban infrastructure intelligence and operational decision support.</span>
</div>
""", unsafe_allow_html=True)
