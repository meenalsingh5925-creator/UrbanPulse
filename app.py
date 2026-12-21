
import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# CONFIGURATION
# =====================================================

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
PANEL = "#111B2E"
BORDER = "#25344C"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
ACCENT = "#7C8CFF"

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
      radial-gradient(ellipse at 15% 0%, #17244a 0%, transparent 38%),
      #080E1C;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background: #0D1628;
    border-right: 1px solid #25344C;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1, h2, h3 {
    letter-spacing: -0.6px;
}

.hero {
    background: linear-gradient(115deg, #172B54, #17213B 60%, #241D4A);
    border: 1px solid #34466A;
    border-radius: 22px;
    padding: 32px;
    margin-bottom: 24px;
    position: relative;
}

.hero-tag {
    color: #A5B4FC;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero-title {
    font-size: 38px;
    font-weight: 800;
    color: white;
    margin-top: 10px;
    line-height: 1.2;
}

.hero-sub {
    color: #C0CCE0;
    font-size: 14px;
    margin-top: 12px;
    max-width: 700px;
}

.kpi {
    background: linear-gradient(145deg, #17243A, #101A2C);
    border: 1px solid #2B3C58;
    border-radius: 16px;
    padding: 20px;
    min-height: 132px;
}

.kpi-label {
    color: #A8B5CA;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: .4px;
}

.kpi-value {
    color: #F8FAFC;
    font-size: 30px;
    font-weight: 800;
    margin-top: 12px;
}

.kpi-caption {
    color: #8294B2;
    font-size: 11px;
    margin-top: 5px;
}

.section-heading {
    font-size: 21px;
    font-weight: 700;
    color: #F8FAFC;
    margin: 22px 0 5px 0;
}

.section-caption {
    color: #91A0B8;
    font-size: 12px;
    margin-bottom: 16px;
}

.insight {
    background: #131F33;
    border: 1px solid #2B3C58;
    border-radius: 14px;
    padding: 17px;
    margin-bottom: 10px;
}

.insight-title {
    color: #A5B4FC;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1px;
}

.insight-body {
    color: #E2E8F0;
    font-size: 14px;
    margin-top: 8px;
}

div[data-testid="stMetric"] {
    background: #111B2E;
    border: 1px solid #25344C;
    border-radius: 14px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #A8B5CA;
}

div[data-testid="stMetricValue"] {
    color: #F8FAFC;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: #111B2E;
    border-radius: 9px;
    padding: 10px 16px;
}

.stDownloadButton button {
    background: #6366F1;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 700;
}

hr {
    border-color: #25344C;
}

/* GLOBAL HIGH CONTRAST IMPROVEMENTS */

.stApp,
.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #F8FAFC !important;
}

[data-testid="stSidebar"] {
    background-color: #101B30 !important;
}

[data-testid="stSidebar"] * {
    color: #F1F5F9 !important;
}

.stCaption,
[data-testid="stCaptionContainer"] {
    color: #CBD5E1 !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #34445D;
    border-radius: 12px;
}

.stSelectbox label,
.stMultiSelect label {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# DATA LOADING
# =====================================================

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    priority = pd.read_csv(PRIORITY_PATH)

    for col in ["latitude", "longitude", "resolution_hours"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    if "created_date" in df.columns:
        df["created_date"] = pd.to_datetime(
            df["created_date"], errors="coerce"
        )

    if "closed_date" in df.columns:
        df["closed_date"] = pd.to_datetime(
            df["closed_date"], errors="coerce"
        )

    for col in [
        "total_requests", "open_requests",
        "open_share", "median_resolution_hours", "priority_score"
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
    st.info(
        "Check that the CSV files are located in "
        "data/processed/ and outputs/ in the GitHub repository."
    )
    st.stop()

# =====================================================
# HELPERS
# =====================================================

def closed_mask(data):
    if "is_closed" in data.columns:
        return data["is_closed"].astype(str).str.lower().isin(
            ["true", "1", "yes"]
        )
    if "closed_date" in data.columns:
        return data["closed_date"].notna()
    return pd.Series(False, index=data.index)


def kpi(label, value, caption):
    st.markdown(f"""
    <div class="kpi">
      <div class="kpi-label">{label}</div>
      <div class="kpi-value">{value}</div>
      <div class="kpi-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


def chart_layout(fig, height=380):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color="#CBD5E1"),
        margin=dict(l=15, r=15, t=55, b=15),
        height=height,
        legend_title_text="",
        hoverlabel=dict(
            bgcolor="#17243A",
            font_color="white"
        )
    )
    fig.update_xaxes(
        gridcolor="#243249",
        zerolinecolor="#243249"
    )
    fig.update_yaxes(
        gridcolor="#243249",
        zerolinecolor="#243249"
    )
    return fig


def heading(title, caption):
    st.markdown(
        f'<div class="section-heading">{title}</div>'
        f'<div class="section-caption">{caption}</div>',
        unsafe_allow_html=True
    )


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown(
    "<div style='font-size:25px;font-weight:800;'>🏙️ UrbanPulse</div>",
    unsafe_allow_html=True
)
st.sidebar.caption("URBAN INFRASTRUCTURE INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "PLATFORM NAVIGATION",
    [
        "Command Overview",
        "Infrastructure Analytics",
        "Geographic Intelligence",
        "Maintenance Command Centre",
        "Service Performance",
        "Data Quality Centre"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("### DATA CONTROLS")
st.sidebar.caption("January 2024 pilot dataset")

boroughs = sorted(df["borough"].dropna().unique())
assets = sorted(df["asset_group"].dropna().unique())

selected_boroughs = st.sidebar.multiselect(
    "Borough",
    boroughs,
    default=boroughs
)

selected_assets = st.sidebar.multiselect(
    "Infrastructure group",
    assets,
    default=assets
)

filtered = df[
    df["borough"].isin(selected_boroughs)
    & df["asset_group"].isin(selected_assets)
].copy()

filtered_priority = priority[
    priority["borough"].isin(selected_boroughs)
    & priority["asset_group"].isin(selected_assets)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# =====================================================
# GLOBAL HEADER
# =====================================================

st.markdown("""
<div class="hero">
  <div class="hero-tag">URBAN INFRASTRUCTURE INTELLIGENCE PLATFORM</div>
  <div class="hero-title">Understand the city.<br>Prioritise what matters.</div>
  <div class="hero-sub">
    Explore infrastructure service requests, identify areas for
    operational review and understand recorded service performance
    across New York City's five boroughs.
  </div>
</div>
""", unsafe_allow_html=True)

# =====================================================
# 1. COMMAND OVERVIEW
# =====================================================

if page == "Command Overview":

    st.markdown("## Executive Command Overview")
    st.caption("A consolidated view of the selected infrastructure records.")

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
        kpi("TOTAL SERVICE REQUESTS", f"{total:,}", "Selected records")

    with c2:
        kpi("CLOSED REQUESTS", f"{closed:,}", "Based on closure status")

    with c3:
        kpi("CLOSURE RATE", f"{closure_rate:.1f}%", "Share marked closed")

    with c4:
        kpi("REVIEW PRIORITY GROUPS", f"{medium_high}", "Medium + High combinations")

    heading(
        "Infrastructure footprint",
        "Where requests are concentrated across asset groups and boroughs."
    )

    left, right = st.columns(2)

    asset_summary = (
        filtered.groupby("asset_group")
        .size().reset_index(name="requests")
        .sort_values("requests", ascending=True)
    )

    borough_summary = (
        filtered.groupby("borough")
        .size().reset_index(name="requests")
        .sort_values("requests", ascending=True)
    )

    with left:
        fig = px.bar(
            asset_summary,
            x="requests",
            y="asset_group",
            orientation="h",
            color="requests",
            color_continuous_scale=["#334155", "#818CF8", "#22D3EE"],
            title="Requests by infrastructure group",
            text="requests"
        )
        fig.update_traces(textposition="outside")
        fig = chart_layout(fig, 390)
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    with right:
        fig = px.bar(
            borough_summary,
            x="requests",
            y="borough",
            orientation="h",
            color="requests",
            color_continuous_scale=["#164E63", "#06B6D4", "#67E8F9"],
            title="Requests by borough",
            text="requests"
        )
        fig.update_traces(textposition="outside")
        fig = chart_layout(fig, 390)
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    heading(
        "Operational signals",
        "Descriptive observations from the filtered pilot data."
    )

    top_asset = asset_summary.sort_values(
        "requests", ascending=False
    ).iloc[0]

    top_borough = borough_summary.sort_values(
        "requests", ascending=False
    ).iloc[0]

    a, b = st.columns(2)

    with a:
        st.markdown(f"""
        <div class="insight">
          <div class="insight-title">HIGHEST REQUEST VOLUME</div>
          <div class="insight-body">
            <b>{top_asset['asset_group']}</b> has
            {int(top_asset['requests']):,} requests in the selected data.
          </div>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown(f"""
        <div class="insight">
          <div class="insight-title">LEADING BOROUGH BY VOLUME</div>
          <div class="insight-body">
            <b>{top_borough['borough']}</b> has
            {int(top_borough['requests']):,} requests in the selected data.
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "January 2024 pilot. 311 requests are public reports, "
        "not independently verified infrastructure failures. "
        "Priority scores indicate review priority, not failure probability."
    )

# =====================================================
# 2. INFRASTRUCTURE ANALYTICS
# =====================================================

elif page == "Infrastructure Analytics":

    st.markdown("## Infrastructure Analytics")
    st.caption("Compare asset groups and explore request concentration.")

    summary = (
        filtered.groupby("asset_group")
        .agg(
            total_requests=("unique_key", "count"),
            boroughs=("borough", "nunique")
        )
        .reset_index()
        .sort_values("total_requests", ascending=False)
    )

    fig = px.pie(
        summary,
        names="asset_group",
        values="total_requests",
        hole=0.58,
        title="Infrastructure request composition",
        color_discrete_sequence=px.colors.qualitative.Bold
    )
    fig.update_traces(
        textposition="outside",
        textinfo="percent+label"
    )
    st.plotly_chart(chart_layout(fig, 440), use_container_width=True)

    heading(
        "Borough × asset comparison",
        "Compare the distribution of each infrastructure group across boroughs."
    )

    cross = (
        filtered.groupby(["borough", "asset_group"])
        .size().reset_index(name="requests")
    )

    fig = px.bar(
        cross,
        x="borough",
        y="requests",
        color="asset_group",
        barmode="group",
        title="Infrastructure requests by borough"
    )
    st.plotly_chart(chart_layout(fig, 460), use_container_width=True)

    heading("Detailed asset summary", "Request counts in the selected dataset.")
    st.dataframe(summary, use_container_width=True, hide_index=True)

# =====================================================
# 3. GEOGRAPHIC INTELLIGENCE
# =====================================================

elif page == "Geographic Intelligence":

    st.markdown("## Geographic Intelligence")
    st.caption("Explore the spatial distribution of recorded infrastructure requests.")

    geo = filtered.dropna(subset=["latitude", "longitude"]).copy()

    if not geo.empty:

        geo = geo[
            geo["latitude"].between(40, 42)
            & geo["longitude"].between(-75, -73)
        ]

        st.metric("Requests with valid NYC-area coordinates", f"{len(geo):,}")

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
            map_style="open-street-map",
            height=650,
            opacity=0.65,
            title="Infrastructure request locations"
        )

        fig.update_layout(
            map_style="open-street-map",
            map_center={"lat": 40.7128, "lon": -74.0060},
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#E2E8F0",
            margin=dict(l=0, r=0, t=50, b=0),
            legend_title_text="Infrastructure group"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption(
            "Map points represent reported request locations, "
            "not verified physical infrastructure defects."
        )

    else:
        st.warning("No valid coordinates are available under the current filters.")

    heading(
        "Borough request heatmap",
        "Compare request volume by borough and infrastructure group."
    )

    cross = (
        filtered.groupby(["borough", "asset_group"])
        .size().reset_index(name="requests")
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
        color_continuous_scale="Viridis",
        title="Request concentration heatmap"
    )
    st.plotly_chart(chart_layout(fig, 430), use_container_width=True)

# =====================================================
# 4. MAINTENANCE COMMAND CENTRE
# =====================================================

elif page == "Maintenance Command Centre":

    st.markdown("## Maintenance Command Centre")
    st.caption("Ranked borough and infrastructure combinations for further review.")

    if filtered_priority.empty:
        st.warning("No priority records match these filters.")
        st.stop()

    queue = filtered_priority.copy().sort_values(
        "priority_score", ascending=False
    )

    high = (queue["priority_level"] == "High").sum()
    medium = (queue["priority_level"] == "Medium").sum()
    monitor = (queue["priority_level"] == "Monitor").sum()

    a, b, c = st.columns(3)

    with a:
        kpi("HIGH PRIORITY", str(high), "Review category")
    with b:
        kpi("MEDIUM PRIORITY", str(medium), "Review category")
    with c:
        kpi("MONITOR", str(monitor), "Review category")

    fig = px.bar(
        queue.sort_values("priority_score"),
        x="priority_score",
        y="borough",
        color="priority_level",
        orientation="h",
        hover_data=["asset_group", "total_requests", "open_requests"],
        color_discrete_map={
            "High": "#F87171",
            "Medium": "#FBBF24",
            "Monitor": "#38BDF8"
        },
        title="Relative maintenance review priority"
    )

    st.plotly_chart(chart_layout(fig, 520), use_container_width=True)

    display_cols = [
        "borough", "asset_group", "total_requests",
        "open_requests", "open_share",
        "median_resolution_hours", "priority_score",
        "priority_level"
    ]

    display_cols = [c for c in display_cols if c in queue.columns]

    st.markdown("### Ranked review queue")
    st.dataframe(
        queue[display_cols],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇ Download maintenance review queue",
        queue[display_cols].to_csv(index=False).encode("utf-8"),
        "urbanpulse_maintenance_priority_queue.csv",
        "text/csv"
    )

    st.warning(
        "The scoring weights and thresholds are provisional. "
        "This is a relative review-priority framework, not a predictive "
        "maintenance model or a measure of confirmed physical damage."
    )

# =====================================================
# 5. SERVICE PERFORMANCE
# =====================================================

elif page == "Service Performance":

    st.markdown("## Service Performance")
    st.caption("Examine recorded request closure and resolution duration.")

    closed = int(closed_mask(filtered).sum())
    total = len(filtered)
    not_closed = total - closed

    a, b, c = st.columns(3)

    with a:
        kpi("TOTAL REQUESTS", f"{total:,}", "Selected records")
    with b:
        kpi("CLOSED", f"{closed:,}", "Marked closed")
    with c:
        kpi("NOT MARKED CLOSED", f"{not_closed:,}", "Other statuses")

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

        heading(
            "Median recorded resolution duration",
            "Calculated from records with valid resolution duration."
        )

        fig = px.bar(
            resolution,
            x="asset_group",
            y="median_hours",
            color="median_hours",
            color_continuous_scale="Turbo",
            text_auto=".1f",
            title="Median resolution hours by asset group"
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(chart_layout(fig, 420), use_container_width=True)

        heading(
            "Resolution duration distribution",
            "Box plots help reveal variation and unusually long durations."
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
        st.plotly_chart(chart_layout(fig, 460), use_container_width=True)

        st.markdown("### Resolution performance table")
        st.dataframe(
            resolution.round(2),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.warning("No valid resolution duration records in the current selection.")

    st.caption(
        "Resolution duration is based on available recorded timestamps. "
        "It should not be interpreted as the age of currently open requests."
    )

# =====================================================
# 6. DATA QUALITY CENTRE
# =====================================================

elif page == "Data Quality Centre":

    st.markdown("## Data Quality Centre")
    st.caption("Inspect completeness and reliability indicators for the selected data.")

    total = len(filtered)

    checks = {
        "Missing created date": int(filtered["created_date"].isna().sum())
        if "created_date" in filtered.columns else 0,

        "Missing closed date": int(filtered["closed_date"].isna().sum())
        if "closed_date" in filtered.columns else 0,

        "Missing coordinates": int(
            filtered[["latitude", "longitude"]].isna().any(axis=1).sum()
        ),

        "Invalid resolution duration": int(
            (filtered["resolution_hours"] < 0).sum()
        ),

        "Missing descriptor": int(filtered["descriptor"].isna().sum())
        if "descriptor" in filtered.columns else 0
    }

    st.markdown("### Dataset health indicators")

    a, b, c = st.columns(3)

    with a:
        kpi("FILTERED RECORDS", f"{total:,}", "Records under current filters")

    with b:
        kpi(
            "VALID COORDINATES",
            f"{total - checks['Missing coordinates']:,}",
            "Both coordinates present"
        )

    with c:
        kpi(
            "MISSING CLOSED DATES",
            f"{checks['Missing closed date']:,}",
            "Closure timestamp unavailable"
        )

    quality = pd.DataFrame([
        {
            "Quality check": name,
            "Affected records": count,
            "Share of selected records (%)":
                round(count / total * 100, 2) if total else 0
        }
        for name, count in checks.items()
    ])

    st.dataframe(quality, use_container_width=True, hide_index=True)

    heading(
        "Status distribution",
        "Request status values present in the selected records."
    )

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
        title="Request status distribution"
    )
    st.plotly_chart(chart_layout(fig, 400), use_container_width=True)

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
        "Quality indicators describe the selected records. "
        "Missing values do not automatically mean a request is invalid."
    )

# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:15px;color:#71829E;">
  <b style="color:#A5B4FC;">URBANPULSE</b><br>
  Urban Infrastructure Failure Analysis & Maintenance Priority Intelligence<br>
  <span style="font-size:11px;">JANUARY 2024 PILOT · DATA-DRIVEN REVIEW FRAMEWORK</span>
</div>
""", unsafe_allow_html=True)
