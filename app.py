
import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# URBANPULSE | URBAN INFRASTRUCTURE INTELLIGENCE PLATFORM
# =========================================================

st.set_page_config(
    page_title="UrbanPulse | Intelligence Platform",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------- CONFIG -------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR, "data", "processed", "infrastructure_requests.csv"
)

PRIORITY_PATH = os.path.join(
    BASE_DIR, "outputs", "maintenance_priority_scores.csv"
)

BG = "#080F1B"
PANEL = "#101C2C"
CYAN = "#21D4FD"
BLUE = "#4776E6"
MUTED = "#8495AA"
TEXT = "#EAF3FC"

ASSET_COLORS = {
    "Roads & Pavements": "#21D4FD",
    "Traffic Signals": "#4776E6",
    "Water Systems": "#20C997",
    "Streetlights": "#A78BFA",
    "Sewer Systems": "#F59E0B",
    "Road Signage": "#F472B6"
}

# --------------------------- CSS --------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 80% 0%, rgba(31, 111, 180, 0.13), transparent 35%),
        #080F1B;
    color: #EAF3FC;
}

header[data-testid="stHeader"] {
    background: rgba(8, 15, 27, 0.9);
}

.block-container {
    padding-top: 1.7rem;
    padding-bottom: 3rem;
    max-width: 1600px;
}

[data-testid="stSidebar"] {
    background: #0B1523;
    border-right: 1px solid #1C3046;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

.brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 700;
    letter-spacing: -1.2px;
    color: #F4FAFF;
}

.brand span {
    color: #21D4FD;
}

.brand-caption {
    color: #71869D;
    font-size: 10px;
    letter-spacing: 2.4px;
    text-transform: uppercase;
    margin-top: 3px;
}

.sidebar-label {
    color: #647B94;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 28px;
    margin-bottom: 10px;
}

.hero {
    background:
        linear-gradient(110deg, rgba(17, 43, 68, .98), rgba(11, 25, 42, .96)),
        #10243A;
    border: 1px solid #23415B;
    border-radius: 16px;
    padding: 28px 32px;
    position: relative;
    overflow: hidden;
    margin-bottom: 22px;
}

.hero:after {
    content: "";
    position: absolute;
    width: 300px;
    height: 300px;
    right: -100px;
    top: -170px;
    border-radius: 50%;
    border: 1px solid rgba(33, 212, 253, .16);
    box-shadow: 0 0 0 35px rgba(33,212,253,.025),
                0 0 0 70px rgba(33,212,253,.02);
}

.hero-kicker {
    color: #21D4FD;
    font-size: 10px;
    letter-spacing: 2.5px;
    font-weight: 700;
    text-transform: uppercase;
    margin-bottom: 9px;
}

.hero h1 {
    font-family: 'Space Grotesk', sans-serif;
    color: #F5FAFF;
    font-size: 31px;
    letter-spacing: -1px;
    margin: 0;
    font-weight: 700;
}

.hero p {
    color: #A6BBD0;
    font-size: 13px;
    margin: 9px 0 0 0;
    max-width: 700px;
}

.section-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 19px;
    color: #F1F7FD;
    font-weight: 600;
    margin: 20px 0 12px 0;
}

.section-subtitle {
    color: #8196AC;
    font-size: 12px;
    margin-top: -8px;
    margin-bottom: 15px;
}

.kpi-card {
    background: linear-gradient(145deg, #13253A, #0D1929);
    border: 1px solid #213B54;
    border-radius: 13px;
    padding: 17px 18px;
    min-height: 112px;
}

.kpi-label {
    color: #8FA5BA;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.2px;
    text-transform: uppercase;
}

.kpi-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    color: #F2F8FE;
    font-weight: 700;
    margin-top: 10px;
    line-height: 1.1;
}

.kpi-note {
    color: #21D4FD;
    font-size: 10px;
    margin-top: 8px;
}

.panel {
    background: #101C2C;
    border: 1px solid #20364C;
    border-radius: 13px;
    padding: 18px;
}

.insight {
    background: linear-gradient(110deg, #112A40, #102033);
    border-left: 3px solid #21D4FD;
    border-radius: 8px;
    padding: 15px 17px;
    margin: 10px 0;
}

.insight-title {
    color: #21D4FD;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 6px;
}

.insight-text {
    color: #C6D5E4;
    font-size: 13px;
    line-height: 1.6;
}

div[data-testid="stMetric"] {
    background: #101C2C;
    border: 1px solid #20364C;
    padding: 15px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #91A6BA;
}

div[data-testid="stMetricValue"] {
    color: #F4FAFF;
    font-family: 'Space Grotesk', sans-serif;
}

.stSelectbox label, .stMultiSelect label,
.stTextInput label, .stSlider label {
    color: #AFC2D5 !important;
    font-size: 12px !important;
}

.stButton button {
    background: linear-gradient(100deg, #126A92, #2459A8);
    color: white;
    border: 1px solid #287DA5;
    border-radius: 8px;
    font-weight: 600;
}

.stButton button:hover {
    border-color: #21D4FD;
    color: #21D4FD;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #20364C;
    border-radius: 10px;
    overflow: hidden;
}

hr {
    border-color: #20364C;
}

.footer {
    text-align: center;
    color: #536A80;
    font-size: 10px;
    letter-spacing: 1px;
    padding: 30px 0 5px 0;
}

.status-pill {
    color: #21D4FD;
    background: rgba(33,212,253,.09);
    border: 1px solid rgba(33,212,253,.25);
    border-radius: 20px;
    padding: 5px 10px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADING
# =========================================================

@st.cache_data
def load_data():
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError(f"Missing dataset: {DATA_PATH}")

    if not os.path.exists(PRIORITY_PATH):
        raise FileNotFoundError(f"Missing priority file: {PRIORITY_PATH}")

    df = pd.read_csv(DATA_PATH)
    priority = pd.read_csv(PRIORITY_PATH)

    for col in ["created_date", "closed_date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    for col in ["latitude", "longitude", "resolution_hours"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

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
    st.error(f"Unable to load UrbanPulse data: {e}")
    st.info(
        "Check that both CSV files exist in the repository's "
        "data/processed and outputs folders."
    )
    st.stop()


# =========================================================
# HELPERS
# =========================================================

def closed_mask(data):
    if "status" in data.columns:
        return data["status"].astype(str).str.lower().str.strip().eq("closed")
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
    <div class="hero">
        <div class="hero-kicker">{kicker}</div>
        <h1>{title}</h1>
        <p>{description}</p>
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
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans",
            color="#B8C9D9",
            size=11
        ),
        margin=dict(l=10, r=10, t=30, b=10),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#AFC2D5", size=10)
        ),
        hoverlabel=dict(
            bgcolor="#13283D",
            font_color="#FFFFFF"
        )
    )
    fig.update_xaxes(
        gridcolor="#203449",
        zerolinecolor="#203449"
    )
    fig.update_yaxes(
        gridcolor="#203449",
        zerolinecolor="#203449"
    )
    return fig


def empty_message(message):
    st.info(message)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:
    st.markdown("""
    <div style="padding: 4px 0 18px 0;">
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

    borough_options = sorted(
        df["borough"].dropna().astype(str).unique()
    ) if "borough" in df.columns else []

    asset_options = sorted(
        df["asset_group"].dropna().astype(str).unique()
    ) if "asset_group" in df.columns else []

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
    <div style="font-size:10px;color:#71869D;line-height:1.8;">
        <b style="color:#21D4FD;">DATA SOURCE</b><br>
        NYC 311 Service Requests<br>
        Dataset: erm2-nwe9<br>
        Historical period: January 2024
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# FILTERED DATA
# =========================================================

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
open_count = int((~closed).sum())
total = len(filtered)
closure_rate = (closed.sum() / total * 100) if total else 0

filtered_priority = priority.copy()

if "borough" in filtered_priority.columns:
    filtered_priority = filtered_priority[
        filtered_priority["borough"].astype(str).isin(selected_boroughs)
    ]

if "asset_group" in filtered_priority.columns:
    filtered_priority = filtered_priority[
        filtered_priority["asset_group"].astype(str).isin(selected_assets)
    ]


# =========================================================
# PAGE 1 — CITY COMMAND
# =========================================================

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
        kpi_card(
            "Asset categories",
            str(filtered["asset_group"].nunique())
            if "asset_group" in filtered.columns else "—",
            "Infrastructure groups"
        )

    section("Operational overview", "Infrastructure distribution and service demand")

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
                    "#21D4FD", "#4776E6", "#20C997",
                    "#A78BFA", "#F59E0B", "#F472B6"
                ]
            )

            fig.update_traces(
                textposition="outside",
                textinfo="percent"
            )

            fig.update_layout(
                showlegend=True,
                legend=dict(orientation="h", y=-0.15)
            )

            st.plotly_chart(
                chart_style(fig, 380),
                use_container_width=True
            )

    section("Priority intelligence", "Highest-ranked borough and asset combinations")

    if not filtered_priority.empty:
        top_priority = filtered_priority.sort_values(
            "priority_score", ascending=False
        ).head(5)

        st.dataframe(
            top_priority,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("""
    <div class="insight">
        <div class="insight-title">Operational interpretation</div>
        <div class="insight-text">
        Maintenance priority scores combine request volume, open-request
        share and median recorded resolution time. They are relative
        review priorities, not predictions of physical infrastructure failure.
        </div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# PAGE 2 — GEOSPATIAL INTELLIGENCE
# =========================================================

elif page == "Geospatial Intelligence":

    page_header(
        "SPATIAL ANALYTICS / CITY MAP",
        "Geospatial Intelligence",
        "Explore the geographic distribution of reported infrastructure "
        "issues and identify areas with concentrated service demand."
    )

    map_data = filtered.copy()

    required = {"latitude", "longitude"}

    if required.issubset(map_data.columns):
        map_data = map_data.dropna(
            subset=["latitude", "longitude"]
        )

        map_data = map_data[
            map_data["latitude"].between(40.4, 41.0)
            & map_data["longitude"].between(-74.3, -73.6)
        ]

    m1, m2, m3 = st.columns(3)

    with m1:
        kpi_card("Mapped requests", fmt_num(len(map_data)), "Valid NYC coordinates")

    with m2:
        kpi_card(
            "Boroughs represented",
            str(map_data["borough"].nunique())
            if "borough" in map_data.columns else "—",
            "Within current filters"
        )

    with m3:
        coverage = (len(map_data) / len(filtered) * 100) if len(filtered) else 0
        kpi_card("Coordinate coverage", fmt_pct(coverage), "Of filtered records")

    section("Infrastructure location map", "Each point represents a reported service request")

    if not map_data.empty:
        color_field = (
            "asset_group" if "asset_group" in map_data.columns
            else None
        )

        hover_fields = [
            c for c in [
                "borough", "asset_group", "complaint_type",
                "status", "created_date", "incident_zip"
            ]
            if c in map_data.columns
        ]

        fig = px.scatter_map(
            map_data,
            lat="latitude",
            lon="longitude",
            color=color_field,
            hover_name="complaint_type"
            if "complaint_type" in map_data.columns else None,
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
                bgcolor="rgba(10,20,35,.8)",
                font=dict(color="#EAF3FC")
            )
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        empty_message("No valid coordinates available for the selected filters.")

    section("Geographic demand profile")

    if "borough" in filtered.columns:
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


# =========================================================
# PAGE 3 — INFRASTRUCTURE ANALYTICS
# =========================================================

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
            .agg(
                total_requests=("asset_group", "size")
            )
            .reset_index()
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

        fig.update_traces(textposition="outside")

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
                "#102033", "#126A92", "#21D4FD"
            ],
            labels=dict(
                x="Infrastructure category",
                y="Borough",
                color="Requests"
            )
        )

        fig.update_layout(height=390)

        st.plotly_chart(
            chart_style(fig, 390),
            use_container_width=True
        )

        st.dataframe(
            matrix,
            use_container_width=True
        )

    section("Infrastructure summary")

    if "asset_group" in filtered.columns:
        summary = (
            filtered.groupby("asset_group")
            .agg(total_requests=("asset_group", "size"))
            .reset_index()
        )

        if "status" in filtered.columns:
            closed_by_asset = (
                filtered.assign(_closed=closed)
                .groupby("asset_group")["_closed"]
                .sum()
                .reset_index(name="closed_requests")
            )
            summary = summary.merge(
                closed_by_asset, on="asset_group", how="left"
            )

        st.dataframe(
            summary.sort_values("total_requests", ascending=False),
            use_container_width=True,
            hide_index=True
        )


# =========================================================
# PAGE 4 — MAINTENANCE COMMAND
# =========================================================

elif page == "Maintenance Command":

    page_header(
        "MAINTENANCE OPERATIONS / PRIORITY REVIEW",
        "Maintenance Command Centre",
        "Review borough and infrastructure combinations using the "
        "project's weighted maintenance-priority framework."
    )

    if filtered_priority.empty:
        empty_message("No priority combinations match the selected filters.")
    else:
        high_count = (
            filtered_priority["priority_level"].astype(str).str.lower()
            .eq("high").sum()
            if "priority_level" in filtered_priority.columns else 0
        )

        medium_count = (
            filtered_priority["priority_level"].astype(str).str.lower()
            .eq("medium").sum()
            if "priority_level" in filtered_priority.columns else 0
        )

        monitor_count = (
            filtered_priority["priority_level"].astype(str).str.lower()
            .eq("monitor").sum()
            if "priority_level" in filtered_priority.columns else 0
        )

        a, b, c = st.columns(3)

        with a:
            kpi_card("High priority", str(high_count), "Review combinations")

        with b:
            kpi_card("Medium priority", str(medium_count), "Review combinations")

        with c:
            kpi_card("Monitor", str(monitor_count), "Review combinations")

        section("Priority ranking", "Sorted by the calculated priority score")

        ranked = filtered_priority.sort_values(
            "priority_score", ascending=False
        )

        fig = px.bar(
            ranked.head(15).sort_values("priority_score"),
            x="priority_score",
            y="borough",
            color="priority_level",
            orientation="h",
            text="asset_group",
            color_discrete_map={
                "High": "#F87171",
                "Medium": "#F59E0B",
                "Monitor": "#21D4FD"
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
            c for c in [
                "borough", "asset_group", "total_requests",
                "open_requests", "open_share",
                "median_resolution_hours", "priority_score",
                "priority_level"
            ]
            if c in ranked.columns
        ]

        st.dataframe(
            ranked[display_cols],
            use_container_width=True,
            hide_index=True
        )

        csv = ranked.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download maintenance priority report",
            data=csv,
            file_name="urbanpulse_maintenance_priority.csv",
            mime="text/csv"
        )

        st.markdown("""
        <div class="insight">
            <div class="insight-title">How the priority score works</div>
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


# =========================================================
# PAGE 5 — SERVICE PERFORMANCE
# =========================================================

elif page == "Service Performance":

    page_header(
        "SERVICE OPERATIONS / PERFORMANCE",
        "Service Performance",
        "Examine closure outcomes and recorded resolution times "
        "across infrastructure categories."
    )

    total_closed = int(closed.sum())
    rate = (total_closed / total * 100) if total else 0

    c1, c2, c3 = st.columns(3)

    with c1:
        kpi_card("Closed requests", fmt_num(total_closed), "Based on status")

    with c2:
        kpi_card("Requests not closed", fmt_num(total - total_closed), "Filtered records")

    with c3:
        kpi_card("Closure rate", fmt_pct(rate), "Closed / total requests")

    section("Closure performance by asset")

    if "asset_group" in filtered.columns:
        perf = filtered.assign(_closed=closed).groupby(
            "asset_group"
        ).agg(
            total_requests=("_closed", "size"),
            closed_requests=("_closed", "sum")
        ).reset_index()

        perf["closure_rate"] = (
            perf["closed_requests"] / perf["total_requests"] * 100
        )

        fig = px.bar(
            perf.sort_values("closure_rate"),
            x="asset_group",
            y="closure_rate",
            color="asset_group",
            color_discrete_map=ASSET_COLORS,
            text=perf.sort_values("closure_rate")["closure_rate"].round(1)
        )

        fig.update_traces(
            texttemplate="%{text}%",
            textposition="outside"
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
            empty_message("No valid resolution-time records in this selection.")
    else:
        empty_message("Resolution-time fields are unavailable.")


# =========================================================
# PAGE 6 — REQUEST EXPLORER
# =========================================================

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
            c for c in [
                "unique_key", "borough", "asset_group",
                "complaint_type", "descriptor", "status",
                "incident_zip"
            ]
            if c in explorer.columns
        ]

        mask = pd.Series(False, index=explorer.index)

        for col in searchable:
            mask |= explorer[col].astype(str).str.contains(
                search, case=False, na=False
            )

        explorer = explorer[mask]

    st.caption(f"{len(explorer):,} records found")

    visible_cols = [
        c for c in [
            "unique_key", "created_date", "borough",
            "asset_group", "complaint_type", "descriptor",
            "status", "incident_zip", "resolution_hours"
        ]
        if c in explorer.columns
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


# =========================================================
# PAGE 7 — DATA QUALITY
# =========================================================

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

    coordinate_missing = (
        filtered[["latitude", "longitude"]].isna().any(axis=1).sum()
        if {"latitude", "longitude"}.issubset(filtered.columns)
        else 0
    )

    closed_status = closed_mask(filtered)

    mismatch_count = 0

    if "status" in filtered.columns and "closed_date" in filtered.columns:
        status_closed = (
            filtered["status"].astype(str).str.lower().str.strip()
            .eq("closed")
        )
        date_closed = filtered["closed_date"].notna()
        mismatch_count = int((status_closed != date_closed).sum())

    a, b, c = st.columns(3)

    with a:
        kpi_card(
            "Records analysed",
            fmt_num(len(filtered)),
            "Current filtered dataset"
        )

    with b:
        kpi_card(
            "Missing coordinates",
            fmt_num(coordinate_missing),
            "Latitude or longitude missing"
        )

    with c:
        kpi_card(
            "Status inconsistencies",
            fmt_num(mismatch_count),
            "Status vs closure date"
        )

    section("Missing value assessment")

    if not missing.empty:
        missing = missing.sort_values(
            "missing_percentage", ascending=False
        )

        fig = px.bar(
            missing,
            x="missing_percentage",
            y="column",
            orientation="h",
            text="missing_values",
            color="missing_percentage",
            color_continuous_scale=["#126A92", "#21D4FD"]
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
            filtered["status"].fillna("Unknown")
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
                "#21D4FD", "#4776E6", "#20C997",
                "#A78BFA", "#F59E0B", "#F472B6"
            ]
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


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    URBANPULSE &nbsp;·&nbsp; URBAN INFRASTRUCTURE INTELLIGENCE
    <br>
    HISTORICAL NYC 311 DATA · JANUARY 2024
</div>
""", unsafe_allow_html=True)
