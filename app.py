# code for dashboard

from pathlib import Path
from io import BytesIO
import importlib.util
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# SPAIN TOP 50 MUSIC ANALYTICS DASHBOARD
# Uses df_daily.csv and phase5.csv (or life2.csv).
# =========================================================

BASE_DIR = Path(__file__).resolve().parent
HAS_STATSMODELS = importlib.util.find_spec("statsmodels") is not None

st.set_page_config(
    page_title="Spain Top 50 | Music Analytics",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🎵 Spain Top 50 – Music Analytics Dashboard")
st.caption(
    "Content maturity | Release lifecycle | Playlist rotation | "
    "Historical snapshot analysis"
)

# ----------------------------- HELPERS -----------------------------


def find_file(*filenames):
    """Find the first matching project CSV beside app.py."""
    for filename in filenames:
        path = BASE_DIR / filename
        if path.exists():
            return path
    raise FileNotFoundError(
        f"Missing required file. Expected one of {filenames} in {BASE_DIR}."
    )


def normalize_explicit(value):
    if pd.isna(value):
        return "Unknown"
    text = str(value).strip().lower()
    if text in {"true", "1", "yes", "explicit"}:
        return "Explicit"
    if text in {"false", "0", "no", "clean", "non-explicit", "non explicit"}:
        return "Clean"
    return "Unknown"


def normalize_album(value):
    if pd.isna(value):
        return "Unknown"
    text = str(value).strip().lower()
    if text == "single":
        return "Single"
    if text == "album":
        return "Album"
    return text.title()


def add_song_key(frame):
    frame = frame.copy()
    if "song_key" not in frame.columns:
        song_norm = (
            frame["song"].astype(str).str.strip().str.lower()
            .str.replace(r"\s+", " ", regex=True)
        )
        artist_norm = (
            frame["artist"].astype(str).str.strip().str.lower()
            .str.replace(r"\s+", " ", regex=True)
        )
        frame["song_key"] = song_norm + " | " + artist_norm
    return frame


def safe_mean(series, digits=2):
    value = pd.to_numeric(series, errors="coerce").mean()
    return f"{value:.{digits}f}" if pd.notna(value) else "N/A"


def safe_median(series, digits=1):
    value = pd.to_numeric(series, errors="coerce").median()
    return f"{value:.{digits}f}" if pd.notna(value) else "N/A"


@st.cache_data
def load_project_data():
    daily = pd.read_csv(find_file("df_daily.csv"))
    life = pd.read_csv(
        find_file("phase5.csv", "life2.csv", "phase5_analysis_dataset(1).csv")
    )

    # Drop auto-saved index columns if present
    daily = daily.loc[:, ~daily.columns.str.startswith("Unnamed:")].copy()
    life = life.loc[:, ~life.columns.str.startswith("Unnamed:")].copy()

    # Daily observation data
    daily = add_song_key(daily)
    daily["date"] = pd.to_datetime(daily["date"], errors="coerce")
    for col in ["position", "popularity", "duration_ms", "total_tracks", "duration_min"]:
        if col in daily.columns:
            daily[col] = pd.to_numeric(daily[col], errors="coerce")
    daily = daily.dropna(subset=["date", "position", "song", "artist"])
    daily = daily[daily["position"].between(1, 50)].copy()
    daily["album_type"] = daily["album_type"].apply(normalize_album)
    daily["is_explicit"] = daily["is_explicit"].apply(normalize_explicit)

    # Song-level lifecycle and Phase 5 result data
    life = add_song_key(life)
    for col in ["entry_date", "last_seen_date", "peak_date"]:
        if col in life.columns:
            life[col] = pd.to_datetime(life[col], errors="coerce")

    numeric_life = [
        "observed_days", "calendar_span_days_inclusive", "peak_position",
        "average_position", "median_position", "worst_position",
        "top10_share", "episode_count", "reentry_count", "days_to_peak",
        "popularity_first", "popularity_last", "popularity_peak",
        "duration_min", "total_tracks", "entry_position", "last_position"
    ]
    for col in numeric_life:
        if col in life.columns:
            life[col] = pd.to_numeric(life[col], errors="coerce")

    life["album_type"] = life["album_type"].apply(normalize_album)
    life["is_explicit"] = life["is_explicit"].apply(normalize_explicit)
    if "currently_on_playlist" in life.columns:
        life["currently_on_playlist"] = (
            life["currently_on_playlist"].astype(str).str.lower()
            .isin(["true", "1", "yes"])
        )

    # Create album_size_group if not already saved in phase5.csv
    if "album_size_group" not in life.columns and "total_tracks" in life.columns:
        life["album_size_group"] = pd.cut(
            life["total_tracks"],
            bins=[0, 5, 10, 20, float("inf")],
            labels=["1–5", "6–10", "11–20", "Above 20"]
        )

    # Daily rotation recalculated from consecutive available snapshots
    snapshots = {
        date: set(group["song_key"])
        for date, group in daily.groupby("date")
    }
    dates = sorted(snapshots)
    rotation_rows = []
    for i in range(1, len(dates)):
        previous = snapshots[dates[i - 1]]
        current = snapshots[dates[i]]
        retained = len(previous & current)
        entries = len(current - previous)
        exits = len(previous - current)
        rotation_rows.append({
            "date": dates[i],
            "new_entries": entries,
            "exits": exits,
            "retained": retained,
            "turnover_rate": entries / 50 * 100,
            "retention_rate": retained / 50 * 100,
            "gap_days": (dates[i] - dates[i - 1]).days
        })
    rotation = pd.DataFrame(rotation_rows)
    if not rotation.empty:
        rotation["month"] = rotation["date"].dt.to_period("M").astype(str)

    # Snapshot quality check
    snapshot_check = (
        daily.groupby("date")
        .agg(
            entries=("song_key", "size"),
            unique_songs=("song_key", "nunique")
        )
        .reset_index()
    )
    return daily, life, rotation, snapshot_check


try:
    daily, life, rotation, snapshot_check = load_project_data()
except Exception as exc:
    st.error(f"Unable to load the project data: {exc}")
    st.info("Required files beside app.py: df_daily.csv and phase5.csv.")
    st.stop()

if daily.empty or life.empty:
    st.error("The daily dataset or lifecycle dataset is empty.")
    st.stop()

# ----------------------------- SIDEBAR -----------------------------

st.sidebar.header("Dashboard filters")

min_date = daily["date"].min().date()
max_date = daily["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Snapshot date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)
if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
elif isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 1:
    start_date = end_date = selected_dates[0]
else:
    start_date = end_date = selected_dates

stage_values = sorted(life["lifecycle_stage"].dropna().astype(str).unique())
stage_filter = st.sidebar.selectbox("Lifecycle stage", ["All"] + stage_values)
explicit_filter = st.sidebar.selectbox(
    "Content maturity", ["All", "Explicit", "Clean", "Unknown"]
)
album_values = sorted(life["album_type"].dropna().astype(str).unique())
album_filter = st.sidebar.selectbox("Album type", ["All"] + album_values)

rank_filter = st.sidebar.selectbox(
    "Playlist rank", ["All positions", "Top 10", "Top 20", "Positions 21–50"]
)

daily_filtered = daily[
    daily["date"].dt.date.between(start_date, end_date)
].copy()

# Song-level date filter: include songs whose observed lifecycle overlaps
# the selected reporting window.
life_filtered = life[
    (life["entry_date"].dt.date <= end_date)
    & (life["last_seen_date"].dt.date >= start_date)
].copy()

if stage_filter != "All":
    life_filtered = life_filtered[
        life_filtered["lifecycle_stage"].astype(str) == stage_filter
    ]
if explicit_filter != "All":
    life_filtered = life_filtered[life_filtered["is_explicit"] == explicit_filter]
if album_filter != "All":
    life_filtered = life_filtered[life_filtered["album_type"] == album_filter]

# Drop overlapping metadata columns from daily_filtered before merging
# song-level attributes so pandas does not create _x / _y suffixes.
metadata_cols = [
    c for c in ["song_key", "lifecycle_stage", "is_explicit", "album_type"]
    if c in life.columns
]
daily_filtered = daily_filtered.drop(
    columns=["lifecycle_stage", "is_explicit", "album_type"],
    errors="ignore"
).merge(
    life[metadata_cols].drop_duplicates("song_key"),
    on="song_key",
    how="left"
)

if stage_filter != "All":
    daily_filtered = daily_filtered[daily_filtered["lifecycle_stage"] == stage_filter]
if explicit_filter != "All":
    daily_filtered = daily_filtered[daily_filtered["is_explicit"] == explicit_filter]
if album_filter != "All":
    daily_filtered = daily_filtered[daily_filtered["album_type"] == album_filter]

if rank_filter == "Top 10":
    daily_filtered = daily_filtered[daily_filtered["position"] <= 10]
elif rank_filter == "Top 20":
    daily_filtered = daily_filtered[daily_filtered["position"] <= 20]
elif rank_filter == "Positions 21–50":
    daily_filtered = daily_filtered[daily_filtered["position"] >= 21]

rotation_filtered = (
    rotation[rotation["date"].dt.date.between(start_date, end_date)].copy()
    if not rotation.empty
    else rotation.copy()
)

# Navigation
section = st.sidebar.radio(
    "Dashboard sections",
    [
        "Executive Overview",
        "Song Lifecycle",
        "Lifecycle Stage Analysis",
        "Playlist Rotation",
        "Content Maturity",
        "Popularity & Maturity",
        "Song & Artist Explorer",
        "Business Insights",
        "Data Management"
    ]
)

# ----------------------------- 1. OVERVIEW -----------------------------

if section == "Executive Overview":
    st.header("Executive Overview")
    st.caption("Summary KPIs reflect the selected date and metadata filters.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Song identities", f"{life_filtered['song_key'].nunique():,}")
    c2.metric("Snapshot dates", f"{daily_filtered['date'].nunique():,}")
    c3.metric("Average popularity", safe_mean(daily_filtered["popularity"]))
    c4.metric("Average playlist position", safe_mean(daily_filtered["position"]))

    c5, c6, c7, c8 = st.columns(4)
    c5.metric("Average observed tenure", f"{safe_mean(life_filtered['observed_days'], 1)} days")
    c6.metric("Median observed tenure", f"{safe_median(life_filtered['observed_days'])} days")
    c7.metric("Average time to best rank", f"{safe_mean(life_filtered['days_to_peak'], 1)} days")
    reentries = int((life_filtered["reentry_count"].fillna(0) > 0).sum())
    c8.metric("Songs with re-entry", f"{reentries:,}")

    left, right = st.columns(2)
    with left:
        st.subheader("Monthly average popularity")
        if not daily_filtered.empty:
            monthly_pop = (
                daily_filtered.assign(month=daily_filtered["date"].dt.to_period("M").astype(str))
                .groupby("month", as_index=False)["popularity"].mean()
            )
            fig = px.line(monthly_pop, x="month", y="popularity", markers=True)
            fig.update_layout(xaxis_title="Month", yaxis_title="Average popularity")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No observations for the selected filters.")
    with right:
        st.subheader("Playlist position distribution")
        if not daily_filtered.empty:
            fig = px.histogram(daily_filtered, x="position", nbins=50)
            fig.update_layout(xaxis_title="Playlist position", yaxis_title="Observations")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No observations for the selected filters.")

    st.subheader("Top songs by average popularity")
    if not daily_filtered.empty:
        top_songs = (
            daily_filtered.groupby(["song", "artist"], as_index=False)["popularity"]
            .mean().sort_values("popularity", ascending=False).head(10)
        )
        fig = px.bar(
            top_songs.sort_values("popularity"),
            x="popularity", y="song", color="popularity",
            orientation="h", hover_data=["artist"],
            title="Top 10 songs by average observed popularity"
        )
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(top_songs, use_container_width=True)

# ----------------------------- 2. SONG LIFECYCLE -----------------------------

elif section == "Song Lifecycle":
    st.header("Song Lifecycle Analysis")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Average observed days", f"{safe_mean(life_filtered['observed_days'], 1)}")
    c2.metric("Median observed days", f"{safe_median(life_filtered['observed_days'])}")
    c3.metric("Average peak rank", safe_mean(life_filtered["peak_position"], 1))
    c4.metric("Songs with re-entry", f"{int((life_filtered['reentry_count'].fillna(0) > 0).sum()):,}")

    if not life_filtered.empty:
        st.subheader("Song lifecycle timeline")
        timeline = life_filtered.dropna(subset=["entry_date", "last_seen_date"]).nlargest(
            30, "observed_days"
        ).copy()
        timeline["song_label"] = timeline["song"].astype(str) + " — " + timeline["artist"].astype(str)
        fig = px.timeline(
            timeline, x_start="entry_date", x_end="last_seen_date",
            y="song_label", color="lifecycle_stage",
            hover_data=["observed_days", "peak_position", "days_to_peak", "reentry_count"]
        )
        fig.update_yaxes(autorange="reversed")
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Observed tenure distribution")
        fig = px.histogram(life_filtered, x="observed_days", nbins=40)
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Entry-to-best-rank time")
        fig = px.scatter(
            life_filtered, x="days_to_peak", y="peak_position",
            color="lifecycle_stage", hover_data=["song", "artist"]
        )
        fig.update_layout(
            xaxis_title="Days from first appearance to best playlist rank",
            yaxis_title="Best (lowest) playlist position"
        )
        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Lifecycle records")
        display_cols = [
            c for c in [
                "song", "artist", "entry_date", "last_seen_date",
                "observed_days", "peak_position", "days_to_peak",
                "reentry_count", "lifecycle_stage"
            ] if c in life_filtered.columns
        ]
        st.dataframe(
            life_filtered[display_cols].sort_values("observed_days", ascending=False),
            use_container_width=True
        )
    else:
        st.info("No lifecycle records match the selected filters.")

# ----------------------------- 3. LIFECYCLE STAGES -----------------------------

elif section == "Lifecycle Stage Analysis":
    st.header("Lifecycle Stage Analysis")
    st.caption(
        "Lifecycle labels are rule-based descriptive categories, not predictive model outputs."
    )
    if not life_filtered.empty:
        stage_summary = (
            life_filtered.groupby("lifecycle_stage", as_index=False)
            .agg(
                song_count=("song_key", "nunique"),
                avg_tenure=("observed_days", "mean"),
                median_tenure=("observed_days", "median"),
                avg_peak_position=("peak_position", "mean"),
                avg_days_to_peak=("days_to_peak", "mean")
            )
        )
        left, right = st.columns(2)
        with left:
            fig = px.pie(stage_summary, names="lifecycle_stage", values="song_count", hole=0.45)
            st.plotly_chart(fig, use_container_width=True)
        with right:
            fig = px.bar(
                stage_summary, x="lifecycle_stage", y="song_count",
                color="lifecycle_stage", title="Songs by lifecycle stage"
            )
            st.plotly_chart(fig, use_container_width=True)
        st.dataframe(stage_summary.round(2), use_container_width=True)
    else:
        st.info("No lifecycle records match the selected filters.")

# ----------------------------- 4. ROTATION -----------------------------

elif section == "Playlist Rotation":
    st.header("Playlist Rotation & Churn")
    st.caption(
        "Rotation is recalculated from consecutive available snapshots in df_daily.csv. "
        "A comparison may span more than one calendar day when dates are missing."
    )
    if not rotation_filtered.empty:
        a, b, c, d = st.columns(4)
        a.metric("Average new entries", safe_mean(rotation_filtered["new_entries"], 2))
        b.metric("Average exits", safe_mean(rotation_filtered["exits"], 2))
        c.metric("Average turnover", f"{safe_mean(rotation_filtered['turnover_rate'], 2)}%")
        d.metric("Average retention", f"{safe_mean(rotation_filtered['retention_rate'], 2)}%")

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=rotation_filtered["date"], y=rotation_filtered["new_entries"],
            mode="lines", name="New entries"
        ))
        fig.add_trace(go.Scatter(
            x=rotation_filtered["date"], y=rotation_filtered["exits"],
            mode="lines", name="Exits"
        ))
        fig.update_layout(title="Daily new entries vs exits", xaxis_title="Snapshot date", yaxis_title="Songs")
        st.plotly_chart(fig, use_container_width=True)

        fig = px.line(
            rotation_filtered, x="date", y="turnover_rate", markers=True,
            title="Daily playlist turnover rate"
        )
        st.plotly_chart(fig, use_container_width=True)

        monthly_rotation = (
            rotation_filtered.assign(month=rotation_filtered["date"].dt.to_period("M").astype(str))
            .groupby("month", as_index=False)
            .agg(
                avg_turnover=("turnover_rate", "mean"),
                avg_retention=("retention_rate", "mean"),
                avg_entries=("new_entries", "mean")
            )
        )
        fig = px.bar(
            monthly_rotation, x="month", y="avg_turnover",
            title="Monthly average turnover rate"
        )
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(rotation_filtered, use_container_width=True)
    else:
        st.info("No rotation comparisons are available for the selected dates.")

# ----------------------------- 5. CONTENT MATURITY -----------------------------

elif section == "Content Maturity":
    st.header("Content Maturity & Release-Type Comparisons")
    st.caption("Comparisons are based on song-level lifecycle metrics.")

    if not life_filtered.empty:
        explicit_summary = (
            life_filtered.groupby("is_explicit", as_index=False)
            .agg(
                song_count=("song_key", "nunique"),
                avg_tenure=("observed_days", "mean"),
                median_tenure=("observed_days", "median"),
                avg_popularity=("popularity_peak", "mean"),
                avg_top10_share=("top10_share", "mean")
            )
        )
        album_summary = (
            life_filtered[life_filtered["album_type"].isin(["Single", "Album"])]
            .groupby("album_type", as_index=False)
            .agg(
                song_count=("song_key", "nunique"),
                avg_tenure=("observed_days", "mean"),
                median_tenure=("observed_days", "median"),
                avg_popularity=("popularity_peak", "mean")
            )
        )

        left, right = st.columns(2)
        with left:
            st.subheader("Explicit vs clean tenure")
            fig = px.box(
                life_filtered[life_filtered["is_explicit"].isin(["Explicit", "Clean"])],
                x="is_explicit", y="observed_days", points="outliers"
            )
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(explicit_summary.round(2), use_container_width=True)
        with right:
            st.subheader("Singles vs albums tenure")
            fig = px.box(
                life_filtered[life_filtered["album_type"].isin(["Single", "Album"])],
                x="album_type", y="observed_days", points="outliers"
            )
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(album_summary.round(2), use_container_width=True)

        st.subheader("Album size vs average tenure")
        if "album_size_group" in life_filtered.columns:
            size_summary = (
                life_filtered.groupby("album_size_group", observed=True, as_index=False)
                .agg(
                    song_count=("song_key", "nunique"),
                    avg_tenure=("observed_days", "mean"),
                    median_tenure=("observed_days", "median"),
                    avg_popularity=("popularity_peak", "mean")
                )
            )
            fig = px.bar(
                size_summary, x="album_size_group", y="avg_tenure",
                hover_data=["song_count", "median_tenure", "avg_popularity"],
                title="Average observed tenure by album size"
            )
            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(size_summary.round(2), use_container_width=True)
    else:
        st.info("No song-level records match the selected filters.")

# ----------------------------- 6. POPULARITY & MATURITY -----------------------------

elif section == "Popularity & Maturity":
    st.header("Popularity & Maturity")
    st.caption(
        "Popularity peak is distinct from best playlist rank. These are associations, "
        "not evidence that one measure causes the other."
    )
    if not life_filtered.empty:
        a, b, c = st.columns(3)
        a.metric("Mean popularity peak", safe_mean(life_filtered["popularity_peak"]))
        b.metric("Mean observed tenure", f"{safe_mean(life_filtered['observed_days'], 1)} days")
        corr = life_filtered[["popularity_peak", "observed_days"]].corr(method="spearman").iloc[0, 1]
        c.metric("Spearman: popularity peak vs tenure", f"{corr:.3f}" if pd.notna(corr) else "N/A")

        trendline_arg = "ols" if HAS_STATSMODELS else None

        fig = px.scatter(
            life_filtered, x="popularity_peak", y="observed_days",
            color="lifecycle_stage", hover_data=["song", "artist"],
            trendline=trendline_arg,
            title="Popularity peak vs observed playlist days"
        )
        st.plotly_chart(fig, use_container_width=True)

        if "duration_min" in life_filtered.columns:
            fig = px.scatter(
                life_filtered, x="duration_min", y="observed_days",
                color="album_type", hover_data=["song", "artist"],
                trendline=trendline_arg,
                title="Song duration vs observed playlist days"
            )
            st.plotly_chart(fig, use_container_width=True)
            duration_corr = life_filtered[["duration_min", "observed_days"]].corr(method="spearman").iloc[0, 1]
            st.metric("Spearman: duration vs tenure", f"{duration_corr:.3f}" if pd.notna(duration_corr) else "N/A")
    else:
        st.info("No song-level records match the selected filters.")

# ----------------------------- 7. EXPLORER -----------------------------

elif section == "Song & Artist Explorer":
    st.header("Song & Artist Explorer")
    query = st.text_input("Search by song title or artist")
    explorer = life_filtered.copy()
    if query.strip():
        mask = (
            explorer["song"].astype(str).str.contains(query, case=False, na=False)
            | explorer["artist"].astype(str).str.contains(query, case=False, na=False)
        )
        explorer = explorer[mask]

    if not explorer.empty:
        explorer = explorer.sort_values("observed_days", ascending=False)
        st.dataframe(explorer, use_container_width=True)
        selected_song = st.selectbox(
            "Select a song to inspect",
            explorer["song_key"].drop_duplicates().tolist()
        )
        record = explorer[explorer["song_key"] == selected_song].iloc[0]
        st.subheader(f"{record['song']} — {record['artist']}")
        x1, x2, x3, x4 = st.columns(4)
        x1.metric("Observed days", f"{record['observed_days']:.0f}")
        x2.metric("Best rank", f"{record['peak_position']:.0f}")
        x3.metric("Re-entries", f"{record['reentry_count']:.0f}")
        x4.metric("Lifecycle stage", str(record["lifecycle_stage"]))
    else:
        st.info("No matching songs found.")

# ----------------------------- 8. BUSINESS INSIGHTS -----------------------------

elif section == "Business Insights":
    st.header("Business Insights & Recommendations")
    st.caption("Findings below summarize the completed historical analysis.")

    findings = [
        (
            "Playlist longevity",
            "Approximately 64% of song identities were observed for 30 days or less, "
            "while around 20.3% were observed for more than 90 days.",
            "Monitor new releases closely during their first 7–30 days and identify "
            "songs showing signs of sustained audience interest."
        ),
        (
            "Playlist rotation",
            "Average retention was approximately 96.55% and average turnover was "
            "approximately 3.45% per comparison between available snapshots.",
            "Track unusually high-turnover dates and review which songs entered, exited "
            "or returned. Snapshot gaps should be considered during interpretation."
        ),
        (
            "Explicit vs clean content",
            "Non-explicit songs had slightly higher average and median observed tenure, "
            "but the typical-tenure difference was small and average popularity was similar.",
            "Do not use explicit classification alone to predict playlist longevity."
        ),
        (
            "Singles vs albums",
            "Singles recorded average observed tenure of 58.01 days versus 39.15 days "
            "for album tracks; median tenure was 25 versus 7 days.",
            "Evaluate standalone singles as a potentially promising release format, "
            "while accounting for artist, genre, marketing and release context."
        ),
        (
            "Duration and popularity",
            "Duration had a very weak positive Spearman relationship with observed tenure "
            "(approximately +0.090). Popularity peak and tenure were more strongly related "
            "(approximately +0.660).",
            "Monitor popularity development alongside playlist performance; do not treat "
            "song duration as a strong standalone retention indicator."
        ),
        (
            "Album size",
            "Songs from releases containing 1–5 tracks had the highest average observed "
            "tenure in the completed comparison (59.34 days).",
            "Compare performance across release sizes, but avoid assuming album size itself "
            "causes stronger playlist performance."
        )
    ]
    for title, finding, recommendation in findings:
        with st.expander(title, expanded=True):
            st.write("**Key finding:** " + finding)
            st.write("**Business recommendation:** " + recommendation)

    st.subheader("Analysis limitations")
    st.markdown("""
    - The dataset contains historical playlist snapshots, not complete streaming counts.
    - `observed_days` counts observed playlist appearances; it does not guarantee continuous presence.
    - Four comparisons span more than one calendar day because some snapshot dates are missing.
    - Disappearance from a snapshot does not prove permanent loss of popularity.
    - Lifecycle stages are rule-based descriptive labels, not predictive classifications.
    - Correlation and group differences do not establish causation.
    - Some song metadata contains conflicts across observations.
    - Songs at the dataset boundaries may have left- or right-censored lifecycles.
    """)

# ----------------------------- 9. DATA MANAGEMENT -----------------------------

elif section == "Data Management":
    st.header("Data Management & Dataset Refresh")
    st.write(
        "The current dashboard uses historical CSV snapshots. Uploading a new CSV "
        "allows you to validate and preview new records. This is a manual refresh workflow, "
        "not an automatic live Spotify feed."
    )

    a, b, c = st.columns(3)
    a.metric("Daily observations", f"{len(daily):,}")
    b.metric("Unique song identities", f"{daily['song_key'].nunique():,}")
    c.metric("Snapshot dates", f"{daily['date'].nunique():,}")
    st.write(f"Coverage: **{min_date}** to **{max_date}**")

    st.subheader("Snapshot validation")
    st.dataframe(snapshot_check, use_container_width=True)
    invalid = snapshot_check[
        (snapshot_check["entries"] != 50)
        | (snapshot_check["unique_songs"] != 50)
    ]
    if invalid.empty:
        st.success("Every available snapshot contains 50 rows and 50 unique song identities.")
    else:
        st.warning(f"{len(invalid)} snapshot dates do not contain exactly 50 unique songs.")

    st.subheader("Upload additional snapshot CSV")
    uploaded = st.file_uploader(
        "Choose a CSV with columns: date, position, song, artist, popularity, "
        "duration_ms, album_type, total_tracks, is_explicit",
        type=["csv"]
    )
    if uploaded is not None:
        try:
            new_df = pd.read_csv(BytesIO(uploaded.getvalue()))
            required_cols = [
                "date", "position", "song", "artist", "popularity",
                "duration_ms", "album_type", "total_tracks", "is_explicit"
            ]
            missing = [col for col in required_cols if col not in new_df.columns]
            if missing:
                st.error(f"Uploaded file is missing columns: {missing}")
            else:
                new_df["date"] = pd.to_datetime(new_df["date"], errors="coerce", dayfirst=True)
                new_df["position"] = pd.to_numeric(new_df["position"], errors="coerce")
                new_df = new_df.dropna(subset=["date", "position", "song", "artist"])
                new_df = new_df[new_df["position"].between(1, 50)].copy()
                new_df = add_song_key(new_df)
                upload_check = (
                    new_df.groupby("date")
                    .agg(rows=("song_key", "size"), unique_songs=("song_key", "nunique"))
                    .reset_index()
                )
                st.dataframe(upload_check, use_container_width=True)
                valid = (
                    not upload_check.empty
                    and (upload_check["rows"] == 50).all()
                    and (upload_check["unique_songs"] == 50).all()
                )
                if valid:
                    st.success("Uploaded snapshots pass the 50-song validation.")
                    base = daily.drop(columns=["lifecycle_stage"], errors="ignore")
                    merged = pd.concat([base, new_df], ignore_index=True)
                    merged = merged.drop_duplicates(
                        subset=["date", "position", "song", "artist"]
                    ).sort_values(["date", "position"])
                    st.download_button(
                        "Download merged historical CSV",
                        merged.to_csv(index=False).encode("utf-8"),
                        file_name="df_daily_updated.csv",
                        mime="text/csv"
                    )
                else:
                    st.error(
                        "Upload rejected: each uploaded date must contain exactly "
                        "50 rows and 50 unique songs."
                    )
        except Exception as exc:
            st.error(f"Could not process uploaded CSV: {exc}")

    st.subheader("Download current project datasets")
    d1, d2 = st.columns(2)
    with d1:
        st.download_button(
            "Download daily dataset",
            daily.to_csv(index=False).encode("utf-8"),
            file_name="df_daily.csv",
            mime="text/csv"
        )
    with d2:
        st.download_button(
            "Download lifecycle dataset",
            life.to_csv(index=False).encode("utf-8"),
            file_name="phase5.csv",
            mime="text/csv"
        )

# ----------------------------- FOOTER -----------------------------

st.divider()
st.caption(
    "Spain Top 50 | Historical playlist analytics | "
    "Results are descriptive and should be interpreted within the dataset limitations."
)
