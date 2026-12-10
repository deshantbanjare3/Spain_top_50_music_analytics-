# 🎵 Spain Top 50 – Music Analytics Dashboard

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Interactive_Charts-3F4F75?logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?logo=pandas&logoColor=white)
[![Live App](https://img.shields.io/badge/Live_Demo-Open_Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://qxuwvx8fzgr3jycqpvausk.streamlit.app/)

An interactive **Streamlit analytics dashboard** built to analyze **content maturity, release lifecycle, playlist rotation, and historical snapshot trends** for **Spain's Top 50 Songs** (May 2024 – November 2025).

> **Project Context:** Developed an end-to-end music intelligence case study for **Atlantic Recording Corporation** (Unified Mentor Internship) to evaluate song survival, playlist churn, explicit vs. clean performance, and single vs. album release strategies in the Spanish music market.

---

## 📊 Key Analytical Highlights

| Metric / Dimension | Key Finding |
| :--- | :--- |
| **Dataset Coverage** | **27,700** daily observations across **554** valid playlist snapshots (**575** unique song identities) |
| **Playlist Longevity** | **~64%** of tracks stay on the chart for **≤ 30 days**, while **~20.3%** survive **> 90 days** |
| **Daily Rotation & Churn** | **96.55%** average snapshot retention and **3.45%** average daily turnover |
| **Singles vs. Albums** | Singles average **58.01 days** (median **25 days**) vs. **39.15 days** (median **7 days**) for album tracks |
| **Explicit vs. Clean** | Clean tracks show slightly higher median tenure (**13 days** vs. **11 days**), with comparable popularity |
| **Popularity & Duration** | Peak popularity correlates strongly with tenure (**Spearman $\rho \approx +0.660$**); duration shows negligible impact (**$\rho \approx +0.090$**) |

---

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

---

## 🗂️ Repository Structure

```text
Spain_top_50_music_analytics-/
├── app.py              # Main Streamlit dashboard application
├── df_daily.csv        # Cleaned daily Top 50 snapshot observations (27,700 rows)
├── phase5.csv          # Song-level lifecycle & attribute dataset (575 unique songs)
├── requirements.txt    # Python dependencies for Streamlit Community Cloud
└── README.md           # Project documentation
