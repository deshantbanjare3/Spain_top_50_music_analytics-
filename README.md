# 🎵 Content Maturity, Release Lifecycle & Playlist Rotation Analysis of Spain Top 50 Songs

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive_Charts-3F4F75?logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?logo=pandas&logoColor=white)
[![Live App](https://img.shields.io/badge/Live_Demo-Open_Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://qxuwvx8fzgr3jycqpvausk.streamlit.app/)

**Client / Organization:** Atlantic Recording Corporation  
**Program:** Unified Mentor — Data Analytics Internship Project  
**Live Dashboard:** [Launch Streamlit Web App](https://qxuwvx8fzgr3jycqpvausk.streamlit.app/) • **Full Notebook:** [View `Atlantic_Rec_EDA.ipynb`](./Atlantic_Rec_EDA.ipynb)

---

# Part 1: Project Charter, Background & Problem Statement

Detailed guide and project requirements for the **Content Maturity, Release Lifecycle & Playlist Rotation Analysis of Spain Top 50 Songs** analysis.

## 📌 Background and Context

The Spanish music market shows unique traits:
* Strong influence of Latin & regional genres
* High sensitivity to release freshness
* Faster playlist rotation compared to UK/US
* Distinct listener behavior around explicit vs clean content maturity

For **Atlantic Recording Corporation**, understanding content lifecycle behavior in Spain is crucial for:
* Release timing optimization
* Marketing intensity planning
* Catalog vs fresh release balance
* Playlist rotation strategy

## 🎯 Problem Statement

Despite having daily Top 50 playlist data, Atlantic lacks insights into:
* How long songs typically survive on Spain’s Top 50
* Whether Spanish playlists favor fresh releases or mature tracks
* How song attributes affect entry speed and exit rate
* Whether explicit content matures differently than clean content
* How album vs single tracks behave across their lifecycle

Without lifecycle intelligence, release strategies risk being copied from other regions, reducing effectiveness in Spain.

## 🗂️ Dataset Fields Description

| Column | Description |
| :--- | :--- |
| `date` | Date of playlist snapshot |
| `position` | Playlist rank (1–50) |
| `song` | Song title |
| `artist` | Artist(s) |
| `popularity` | Popularity score from Atlantic API |
| `duration_ms` | Song duration (milliseconds) |
| `album_type` | Single / Album |
| `total_tracks` | Number of tracks in album |
| `is_explicit` | Explicit content flag |
| `album_cover_url` | Album artwork URL |

## 🔬 Analytical Methodology (Step-by-Step)

1. **Data Validation & Normalization:** Ensure exactly 50 entries per day, normalize song and artist naming, and identify the first appearance date per song.
2. **Song Lifecycle Construction:** Compute Entry Date (first appearance), Exit Date (last appearance), Total Days on Playlist, Peak Position, and Time to Peak.
3. **Lifecycle Stage Classification:** Classify songs into stages — **New Entry** (less than or equal to 7 days), **Growth Phase** (rank improving), **Peak Phase** (Top 10 stability), **Mature Phase** (stable mid-rank), and **Decline Phase** (rank deterioration).
4. **Playlist Rotation & Churn Analysis:** Measure daily entry and exit counts, average churn rate, stability vs. volatility, and monthly rotation shifts.
5. **Content Attribute vs Lifecycle Analysis:** Compare explicit vs. non-explicit lifecycles, single vs. album track longevity, song duration vs. retention, and album size vs. lifecycle stability.
6. **Popularity vs Lifecycle Maturity:** Evaluate popularity growth across lifecycle stages, popularity decay patterns, and peak popularity timing.

## 📈 Key Performance Indicators (KPIs)

| KPI Name | Description |
| :--- | :--- |
| **Average Days on Playlist** | Lifecycle length |
| **Entry-to-Peak Time** | Maturity speed |
| **Playlist Churn Rate** | Rotation intensity |
| **Retention Stability Index** | Content durability |
| **Explicit Content Lifecycle Score** | Maturity behavior |
| **Single vs Album Longevity Ratio** | Release strategy insight |

## 📦 Deliverables & Conclusion

* **Deliverables:** Research Notebook (EDA, insights, recommendations), Live Streamlit Analytics Dashboard, and Executive Summary.
* **Conclusion:** This project provides lifecycle-centric intelligence for Spain’s music market. By focusing on content maturity, retention, and playlist rotation behavior, it delivers insights that are structurally different from US popularity analytics and UK market structure studies—enabling **Atlantic Recording Corporation** to design Spain-optimized release and promotion strategies grounded in real playlist dynamics.

---

# Part 2: Exploratory Data Analysis & Lifecycle Research (`Atlantic_Rec_EDA.ipynb`)

📓 **Full Analysis & Code:** [Open `Atlantic_Rec_EDA.ipynb`](./Atlantic_Rec_EDA.ipynb) *(includes complete Python pipelines, statistical tests, and visualizations)*

## 🔍 Data Engineering & Validation Summary

* **Raw Dataset:** `27,800` records across `555` snapshot dates (`2024-05-18` to `2025-11-27`).
* **Anomaly Resolution:** Identified and excluded 1 corrupted snapshot date (`2025-03-01`, which contained `100` duplicate-position rows) and removed exact duplicates, yielding **`27,700` validated daily observations** across **`554` clean snapshots** (50 tracks/day).
* **Entity Normalization:** Standardized track and artist strings into unique `song | artist` keys, uncovering **`575` unique songs** and **`1,003` distinct chart episodes** (capturing chart exits and re-entries).

## 📊 Key Analytical Highlights

| Metric / Dimension | Key Finding |
| :--- | :--- |
| **Dataset Coverage** | **27,700** daily observations across **554** valid playlist snapshots (**575** unique song identities) |
| **Playlist Longevity** | **~64%** of tracks stay on the chart for **≤ 30 days**, while **~20.3%** survive **> 90 days** |
| **Daily Rotation & Churn** | **96.55%** average snapshot retention and **3.45%** average daily turnover |
| **Singles vs. Albums** | Singles average **58.01 days** (median **25 days**) vs. **39.15 days** (median **7 days**) for album tracks (`57.7%` vs. `42.3%` of daily observations) |
| **Explicit vs. Clean** | Clean tracks make up **58.1%** of observations and show slightly higher median tenure (**13 days** vs. **11 days**), while explicit tracks (**41.9%**) hold slightly higher mean popularity (**82.44** vs. **80.16**) |
| **Popularity & Duration** | Peak popularity correlates strongly with tenure (**Spearman $\rho \approx +0.660$**); track duration (mean **3.29 min**, median **3.19 min**) shows negligible impact (**$\rho \approx +0.090$**) |

---

# Part 3: Interactive Streamlit Music Analytics Dashboard

🌐 **Live Web Application:** [https://qxuwvx8fzgr3jycqpvausk.streamlit.app/](https://qxuwvx8fzgr3jycqpvausk.streamlit.app/)

An interactive **Streamlit analytics dashboard** built to translate the EDA and lifecycle findings into self-service executive intelligence for **Spain's Top 50 Songs**.

## 🚀 Dashboard Modules & Interactive Features

### 9 Analytical Views
1. **Executive Overview:** Real-time KPIs, monthly average popularity trend, playlist position distribution, and Top 10 songs by popularity.
2. **Song Lifecycle:** Interactive Gantt timeline (`px.timeline`) tracking entry-to-exit spans, observed tenure distribution, and time-to-peak scatter analysis.
3. **Lifecycle Stage Analysis:** Breakdown across rule-based lifecycle stages (*New Entry, Growth Phase, Peak Phase, Mature Phase, Decline Phase, Exited*).
4. **Playlist Rotation:** Daily new entries vs. exits, turnover/retention rates, and monthly churn patterns.
5. **Content Maturity:** Box-plot and summary comparisons for **Explicit vs. Clean**, **Singles vs. Albums**, and **Album Size brackets** (`1–5`, `6–10`, `11–20`, `Above 20` tracks).
6. **Popularity & Maturity:** Spearman rank correlations and OLS trendlines examining peak popularity and track duration against playlist longevity.
7. **Song & Artist Explorer:** Instant search by track or artist with individual song performance cards.
8. **Business Insights:** Actionable release-timing and catalog recommendations alongside documented methodological limitations.
9. **Data Management:** Snapshot integrity checks (50 songs/day validation) and a safe CSV upload & merge workflow.

### Interactive Sidebar Filters
* **Snapshot Date Range Selector** (`2024-05-18` to `2025-11-27`)
* **Lifecycle Stage Filter** (`All`, `Exited`, `Mature Phase`, `Peak Phase`, `Decline Phase`, `Growth Phase`, `New Entry`)
* **Content Maturity Filter** (`All`, `Explicit`, `Clean`)
* **Album Type Filter** (`All`, `Single`, `Album`)
* **Playlist Rank Bracket Filter** (`All positions`, `Top 10`, `Top 20`, `Positions 21–50`)

## 🗂️ Repository Structure

```text
Spain_top_50_music_analytics-/
├── Atlantic_Rec_EDA.ipynb   # Complete Colab/Jupyter EDA, lifecycle engineering & statistical analysis
├── app.py                   # Main Streamlit dashboard application
├── df_daily.csv             # Cleaned daily Top 50 snapshot observations (27,700 rows)
├── phase5.csv               # Song-level lifecycle & attribute dataset (575 unique songs)
├── requirements.txt         # Python dependencies for Streamlit Community Cloud
└── README.md                # Unified project documentation
