# 🚀 AI Reporting Workflow — End-to-End B2B Sales Analytics Pipeline

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?style=for-the-badge&logo=chart.js&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**An autonomous pipeline that generates, analyzes, and visualizes B2B sales data — from raw CSV to interactive executive dashboard.**

[View Dashboard](#-dashboard-preview) · [Key Metrics](#-key-metrics) · [How It Works](#-how-it-works) · [Quick Start](#-quick-start)

</div>

---

## 📊 Dashboard Preview

<div align="center">

![B2B Sales Performance Dashboard](screenshots/dashboard_preview.png)

*Dark-themed executive dashboard with interactive charts, KPI scorecards, and data-driven insights*

![Charts and Insights Panel](screenshots/dashboard_charts.png)

*Revenue trends, lead source analysis, regional distribution, and strategic recommendations*

</div>

---

## 🎯 What This Project Does

This project automates the entire **reporting workflow** that business teams typically spend days doing manually:

```
Raw Sales Data → KPI Analysis → Interactive Dashboard → Executive Briefing
     (CSV)         (Python)         (HTML/Chart.js)        (Markdown)
```

### The 4-Phase Pipeline

| Phase | What It Does | Output |
|-------|-------------|--------|
| **1. Data Generation** | Creates realistic B2B sales data with business logic | `raw_sales_data.csv` (150 rows, 9 columns) |
| **2. KPI Analysis** | Computes 9 business metrics deterministically | `executive_analysis.json` |
| **3. Dashboard** | Interactive dark-themed visualization | `dashboard.html` |
| **4. Executive Report** | 5-slide briefing + Responsible AI Card | `slides_content.md` |

---

## 📈 Key Metrics

All numbers are **mathematically computed from data** — not AI-generated:

| Metric | Value |
|--------|-------|
| 💰 Total Revenue | ₹4.09 Cr |
| 👥 Total Leads | 24,068 |
| 🤝 Deals Closed | 958 |
| 📊 Conversion Rate | 3.98% |
| 💸 Cost Per Lead | ₹413 |
| 🎯 Cost Per Acquisition | ₹10,381 |
| 📦 Avg Deal Value | ₹42,715 |
| 🚀 Marketing ROI | 311.5% |

---

## 🔧 How It Works

### Phase 1: Data Generation (`generate_data.py`)

Generates a realistic 150-row B2B sales dataset with:
- **Date range**: Jan 1 – May 30, 2026 (sequential)
- **4 Regions**: North, East, West, South
- **5 Lead Sources**: LinkedIn Paid, Google Search, Cold Outreach, Webinar, Partner Referral
- **Calculated fields**: Demo Calls (15-30% of Leads), Deals (10-25% of Demos), Revenue (Deals × ₹35K-50K)
- **Reproducible**: Random seed `42` for consistent outputs

### Phase 2: KPI Analysis (`analyze_pipeline.py`)

Parses the CSV and computes:
- Global KPIs: CPL, CPA, Conversion Rate, ROI
- Regional breakdowns: Revenue and leads by region
- Channel performance: Revenue and conversion by lead source
- Monthly trends: Revenue, leads, and deals over time
- Output: Structured JSON matching an exact executive analysis schema

### Phase 3: Interactive Dashboard (`dashboard.html`)

A production-quality, dark-themed dashboard built with:
- **4 Hero Scorecards** with glow accents and hover animations
- **5 Mini KPI Cards** for secondary metrics
- **Line Chart**: Revenue vs Marketing Spend (weekly trend)
- **Bar Chart**: Revenue by Lead Source (horizontal)
- **Donut Chart**: Leads by Region (with center total)
- **Monthly Table**: Revenue, Leads, Deals, CPL by month
- **Insights Panel**: Trends, Risks, and Action items

### Phase 4: Executive Report (`slides_content.md`)

A 5-slide executive briefing with:
1. Executive Summary
2. Core KPIs Dashboard
3. Positive Trends & Growth Drivers
4. Risks & Red Flags
5. Strategic Action Plan (with 30/60/90-day milestones)

Plus a **Responsible AI Safeguard Card** covering:
- System purpose and intended users
- Hallucination risk mitigation
- 5 mandatory human review checkpoints
- Data privacy boundaries

---

## ⚡ Quick Start

### Prerequisites
- Python 3.10+
- A web browser (Chrome recommended)

### Run the Pipeline

```bash
# Clone the repo
git clone https://github.com/Priya776893/AI-Reporting-Workflow.git
cd AI-Reporting-Workflow

# Phase 1: Generate data
python generate_data.py

# Phase 2: Analyze and produce KPIs
python analyze_pipeline.py

# Phase 3: Open the dashboard
start dashboard.html          # Windows
open dashboard.html           # macOS
xdg-open dashboard.html       # Linux

# Validate everything (29 automated checks)
python validate_all.py
```

---

## 📁 Project Structure

```
AI-Reporting-Workflow/
├── README.md                  ← You are here
├── generate_data.py           ← Phase 1: Data generation engine
├── analyze_pipeline.py        ← Phase 2: KPI analysis pipeline
├── validate_all.py            ← 29-point validation suite
├── raw_sales_data.csv         ← Generated B2B sales dataset
├── executive_analysis.json    ← Structured KPI analysis output
├── dashboard.html             ← Interactive executive dashboard
├── slides_content.md          ← 5-slide briefing + AI Safeguard Card
└── screenshots/
    ├── dashboard_preview.png  ← Full dashboard screenshot
    └── dashboard_charts.png   ← Charts & insights screenshot
```

---

## 🛡️ Responsible AI

This project implements AI governance best practices:

- ✅ **No hallucinated numbers** — All KPIs computed via deterministic Python, not LLM inference
- ✅ **Fact-recommendation separation** — JSON has distinct `kpis` (facts) vs `recommendations` (advisory) sections
- ✅ **29-point validation suite** — Automated cross-checks for data integrity
- ✅ **5 human review checkpoints** — Defined reviewer roles at each pipeline stage
- ✅ **Data provenance** — Synthetic data clearly labeled; random seed documented
- ✅ **Privacy by design** — No PII processed; all computation is local

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Data Generation | Python (csv, random, datetime) |
| KPI Analysis | Python (json, statistics, collections) |
| Dashboard | HTML5, CSS3, JavaScript ES6 |
| Charts | Chart.js 4.4 |
| Typography | Google Fonts (Inter) |
| Validation | Python automated test suite |

---

## 📜 License

This project is open source under the [MIT License](LICENSE).

---

## 🤝 Connect

**Priya Prasad**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/YOUR-LINKEDIN-URL)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github)](https://github.com/Priya776893)

---

<div align="center">

*Built with ❤️ and Python — because data should tell stories, not just fill spreadsheets.*

</div>
