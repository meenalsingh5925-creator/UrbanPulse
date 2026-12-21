
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="UrbanPulse | Infrastructure Intelligence",
    page_icon="🏙️",
    layout="wide"
)

BASE = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE, "data", "processed", "infrastructure_requests.csv"
)

PRIORITY_PATH = os.path.join(
    BASE, "outputs", "maintenance_priority_scores.csv"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #e5e7eb;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.block-container {
    padding-top: 2rem;
}

h1, h2, h3 {
    color: #f8fafc;
}

.metric-card {
    background: linear-gradient(135deg, #172554, #1e293b);
    border: 1px solid #334155;
    padding: 22px;
    border-radius: 15px;
    min-height: 120px;
}

.metric-label {
    color: #94a3b8;
    font-size: 14px;
}

.metric-value {
    color: #f8fafc;
    font-size: 29px;
    font-weight: 700;
    margin-top: 8px;
}

.section-note {
    color: #94a3b8;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    priority = pd.read_csv(PRIORITY_PATH)

    for col in ["resolution_hours", "latitude", "longitude"]:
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

    return df, priority


df, priority = load_data()


# ---------------- SIDEBAR ----------------

st.sidebar.title("🏙️ UrbanPulse")
st.sidebar.caption("Urban Infrastructure Intelligence")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Executive Overview",
        "Infrastructure Analysis",
        "Borough Insights",
        "Maintenance Priority Queue",
        "Service Performance"
    ]
)

st.sidebar.divider()
st.sidebar.caption("DATA PERIOD")
st.sidebar.write("January 2024 Pilot")


# ---------------- FILTERS ----------------

st.sidebar.subheader("Filters")

borough_options = sorted(
    df["borough"].dropna().unique().tolist()
)

asset_options = sorted(
    df["asset_group"].dropna().unique().tolist()
)

selected_boroughs = st.sidebar.multiselect(
    "Select Boroughs",
    borough_options,
    default=borough_options
)

selected_assets = st.sidebar.multiselect(
    "Select Infrastructure Groups",
    asset_options,
    default=asset_options
)

filtered = df[
    df["borough"].isin(selected_boroughs)
    & df["asset_group"].isin(selected_assets)
].copy()

filtered_priority = priority[
    priority["borough"].isin(selected_boroughs)
    & priority["asset_group"].isin(selected_assets)
].copy()


# ---------------- HEADER ----------------

st.title("UrbanPulse")
st.markdown(
    "### Urban Infrastructure Failure Analysis & Maintenance Intelligence"
)

st.markdown(
    '<p class="section-note">'
    'A data-driven review of infrastructure service requests across NYC.'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- KPI FUNCTION ----------------

def metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------- EXECUTIVE OVERVIEW ----------------

if page == "Executive Overview":

    st.subheader("Executive Overview")

    total = len(filtered)

    if "is_closed" in filtered.columns:
        closed = filtered["is_closed"].astype(str).str.lower().isin(
            ["true", "1"]
        ).sum()
    else:
        closed = filtered["closed_date"].notna().sum()

    closure_rate = (closed / total * 100) if total else 0

    borough_count = filtered["borough"].nunique()

    priority_count = len(
        filtered_priority[
            filtered_priority["priority_level"].isin(["High", "Medium"])
        ]
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("Total Requests", f"{total:,}")

    with c2:
        metric_card("Closed Requests", f"{closed:,}")

    with c3:
        metric_card("Closure Rate", f"{closure_rate:.1f}%")

    with c4:
        metric_card("Priority Combinations", f"{priority_count}")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Requests by Infrastructure Group")

        asset_data = (
            filtered.groupby("asset_group")
            .size()
            .reset_index(name="requests")
            .sort_values("requests", ascending=True)
        )

        fig = px.bar(
            asset_data,
            x="requests",
            y="asset_group",
            orientation="h",
            color="requests",
            color_continuous_scale="Blues",
            template="plotly_dark"
        )

        fig.update_layout(
            height=420,
            coloraxis_showscale=False,
            xaxis_title="Requests",
            yaxis_title=""
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Requests by Borough")

        borough_data = (
            filtered.groupby("borough")
            .size()
            .reset_index(name="requests")
            .sort_values("requests", ascending=True)
        )

        fig = px.bar(
            borough_data,
            x="requests",
            y="borough",
            orientation="h",
            color="requests",
            color_continuous_scale="Teal",
            template="plotly_dark"
        )

        fig.update_layout(
            height=420,
            coloraxis_showscale=False,
            xaxis_title="Requests",
            yaxis_title=""
        )

        st.plotly_chart(fig, use_container_width=True)

    st.info(
        "This dashboard uses January 2024 pilot data. "
        "311 complaints are reports, not independently verified infrastructure failures."
    )


# ---------------- INFRASTRUCTURE ANALYSIS ----------------

elif page == "Infrastructure Analysis":

    st.subheader("Infrastructure Analysis")

    asset_data = (
        filtered.groupby("asset_group")
        .size()
        .reset_index(name="total_requests")
        .sort_values("total_requests", ascending=False)
    )

    fig = px.bar(
        asset_data,
        x="asset_group",
        y="total_requests",
        color="asset_group",
        template="plotly_dark",
        title="Infrastructure Request Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Infrastructure Group Breakdown")
    st.dataframe(asset_data, use_container_width=True)

    st.subheader("Borough vs Infrastructure Group")

    cross_data = (
        filtered.groupby(["borough", "asset_group"])
        .size()
        .reset_index(name="requests")
    )

    fig = px.bar(
        cross_data,
        x="borough",
        y="requests",
        color="asset_group",
        barmode="group",
        template="plotly_dark"
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------- BOROUGH INSIGHTS ----------------

elif page == "Borough Insights":

    st.subheader("Borough-Level Insights")

    borough_data = (
        filtered.groupby("borough")
        .agg(
            total_requests=("unique_key", "count"),
            infrastructure_groups=("asset_group", "nunique")
        )
        .reset_index()
        .sort_values("total_requests", ascending=False)
    )

    fig = px.bar(
        borough_data,
        x="borough",
        y="total_requests",
        color="total_requests",
        color_continuous_scale="Viridis",
        template="plotly_dark",
        title="Infrastructure Requests Across Boroughs"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Borough Summary")
    st.dataframe(borough_data, use_container_width=True)

    st.subheader("Infrastructure Composition")

    fig = px.density_heatmap(
        filtered,
        x="asset_group",
        y="borough",
        template="plotly_dark",
        title="Request Concentration by Borough and Asset Group"
    )

    st.plotly_chart(fig, use_container_width=True)


# ---------------- MAINTENANCE PRIORITY QUEUE ----------------

elif page == "Maintenance Priority Queue":

    st.subheader("Maintenance Priority Review Queue")

    st.markdown(
        "A relative review-priority score combining request volume, "
        "open-request share and recorded median resolution time."
    )

    if not filtered_priority.empty:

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

        available_cols = [
            c for c in display_cols if c in filtered_priority.columns
        ]

        queue = filtered_priority[available_cols].sort_values(
            "priority_score", ascending=False
        )

        fig = px.bar(
            queue.sort_values("priority_score"),
            x="priority_score",
            y="borough",
            color="priority_level",
            orientation="h",
            hover_data=["asset_group", "total_requests"],
            template="plotly_dark",
            title="Maintenance Review Priority Scores"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(queue, use_container_width=True)

        st.download_button(
            "Download Priority Queue CSV",
            data=queue.to_csv(index=False).encode("utf-8"),
            file_name="urbanpulse_maintenance_priority_queue.csv",
            mime="text/csv"
        )

    else:
        st.warning("No priority combinations match the selected filters.")

    st.caption(
        "Priority scores are provisional review indicators, not predictions "
        "of infrastructure failure or physical damage."
    )


# ---------------- SERVICE PERFORMANCE ----------------

elif page == "Service Performance":

    st.subheader("Service Performance")

    if "resolution_hours" in filtered.columns:

        valid = filtered[
            filtered["resolution_hours"].notna()
            & (filtered["resolution_hours"] >= 0)
        ]

        resolution_summary = (
            valid.groupby("asset_group")["resolution_hours"]
            .agg(
                median_hours="median",
                mean_hours="mean",
                valid_records="count"
            )
            .reset_index()
            .sort_values("median_hours", ascending=False)
        )

        fig = px.bar(
            resolution_summary,
            x="asset_group",
            y="median_hours",
            color="median_hours",
            color_continuous_scale="Sunset",
            template="plotly_dark",
            title="Median Recorded Resolution Time"
        )

        st.plotly_chart(fig, use_container_width=True)

        fig = px.box(
            valid,
            x="asset_group",
            y="resolution_hours",
            color="asset_group",
            template="plotly_dark",
            title="Resolution Time Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Resolution Summary")
        st.dataframe(resolution_summary, use_container_width=True)

    else:
        st.warning("Resolution-time data is unavailable.")


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <p style="text-align:center;color:#64748b;font-size:12px;">
    URBANPULSE | Urban Infrastructure Intelligence |
    January 2024 Pilot
    </p>
    """,
    unsafe_allow_html=True
)
