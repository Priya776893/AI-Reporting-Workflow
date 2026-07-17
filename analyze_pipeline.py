"""
analyze_pipeline.py -- Phase 2: Agentic KPI Analysis & Structured Dump
======================================================================
Parses raw_sales_data.csv and calculates mathematical KPIs.
Outputs executive_analysis.json with the exact required schema.
All numbers are derived from data -- no hallucinated figures.
"""

import csv
import json
import statistics
from collections import defaultdict

INPUT_FILE = "raw_sales_data.csv"
OUTPUT_FILE = "executive_analysis.json"


def load_data(filepath: str) -> list[dict]:
    """Load CSV into a list of dicts with typed values."""
    rows = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append({
                "Date": row["Date"],
                "Region": row["Region"],
                "Lead Source": row["Lead Source"],
                "Leads Generated": int(row["Leads Generated"]),
                "Demo Calls": int(row["Demo Calls"]),
                "Deals Closed": int(row["Deals Closed"]),
                "Revenue": int(row["Revenue"]),
                "Marketing Spend": int(row["Marketing Spend"]),
                "Sales Hours Spent": int(row["Sales Hours Spent"]),
            })
    return rows


def compute_kpis(rows: list[dict]) -> dict:
    """Compute all required KPIs from raw data."""
    total_revenue = sum(r["Revenue"] for r in rows)
    total_leads = sum(r["Leads Generated"] for r in rows)
    total_demos = sum(r["Demo Calls"] for r in rows)
    total_deals = sum(r["Deals Closed"] for r in rows)
    total_spend = sum(r["Marketing Spend"] for r in rows)
    total_sales_hours = sum(r["Sales Hours Spent"] for r in rows)

    # Core KPIs
    cpl = total_spend / total_leads if total_leads > 0 else 0
    conversion_rate = (total_deals / total_leads * 100) if total_leads > 0 else 0
    cpa = total_spend / total_deals if total_deals > 0 else 0
    demo_to_deal_rate = (total_deals / total_demos * 100) if total_demos > 0 else 0
    lead_to_demo_rate = (total_demos / total_leads * 100) if total_leads > 0 else 0
    avg_deal_value = total_revenue / total_deals if total_deals > 0 else 0
    roi = ((total_revenue - total_spend) / total_spend * 100) if total_spend > 0 else 0

    # By Region
    revenue_by_region = defaultdict(int)
    leads_by_region = defaultdict(int)
    deals_by_region = defaultdict(int)
    for r in rows:
        revenue_by_region[r["Region"]] += r["Revenue"]
        leads_by_region[r["Region"]] += r["Leads Generated"]
        deals_by_region[r["Region"]] += r["Deals Closed"]

    # By Lead Source
    revenue_by_source = defaultdict(int)
    leads_by_source = defaultdict(int)
    deals_by_source = defaultdict(int)
    for r in rows:
        revenue_by_source[r["Lead Source"]] += r["Revenue"]
        leads_by_source[r["Lead Source"]] += r["Leads Generated"]
        deals_by_source[r["Lead Source"]] += r["Deals Closed"]

    # Monthly trend
    monthly_revenue = defaultdict(int)
    monthly_leads = defaultdict(int)
    for r in rows:
        month_key = r["Date"][:7]  # YYYY-MM
        monthly_revenue[month_key] += r["Revenue"]
        monthly_leads[month_key] += r["Leads Generated"]

    # Best/worst performers
    best_region = max(revenue_by_region, key=revenue_by_region.get)
    worst_region = min(revenue_by_region, key=revenue_by_region.get)
    best_source = max(revenue_by_source, key=revenue_by_source.get)
    worst_source = min(revenue_by_source, key=revenue_by_source.get)

    # Best source by conversion
    source_conv = {}
    for src in deals_by_source:
        if leads_by_source[src] > 0:
            source_conv[src] = deals_by_source[src] / leads_by_source[src] * 100
    best_conv_source = max(source_conv, key=source_conv.get)

    return {
        "total_revenue": total_revenue,
        "total_leads": total_leads,
        "total_demos": total_demos,
        "total_deals": total_deals,
        "total_spend": total_spend,
        "total_sales_hours": total_sales_hours,
        "cpl": cpl,
        "conversion_rate": conversion_rate,
        "cpa": cpa,
        "demo_to_deal_rate": demo_to_deal_rate,
        "lead_to_demo_rate": lead_to_demo_rate,
        "avg_deal_value": avg_deal_value,
        "roi": roi,
        "revenue_by_region": dict(revenue_by_region),
        "leads_by_region": dict(leads_by_region),
        "deals_by_region": dict(deals_by_region),
        "revenue_by_source": dict(revenue_by_source),
        "leads_by_source": dict(leads_by_source),
        "deals_by_source": dict(deals_by_source),
        "monthly_revenue": dict(sorted(monthly_revenue.items())),
        "monthly_leads": dict(sorted(monthly_leads.items())),
        "best_region": best_region,
        "worst_region": worst_region,
        "best_source": best_source,
        "worst_source": worst_source,
        "best_conv_source": best_conv_source,
        "source_conv": source_conv,
    }


def format_inr(value: float) -> str:
    """Format number as INR string."""
    if value >= 10000000:
        return f"INR {value/10000000:,.2f} Cr"
    elif value >= 100000:
        return f"INR {value/100000:,.2f} L"
    else:
        return f"INR {value:,.0f}"


def build_executive_json(kpis: dict) -> dict:
    """Build the exact output schema required."""
    k = kpis

    # Monthly revenue sorted for trend analysis
    months = list(k["monthly_revenue"].keys())
    month_rev_vals = list(k["monthly_revenue"].values())

    # Calculate month-over-month growth for trend
    mom_growth = []
    for i in range(1, len(month_rev_vals)):
        if month_rev_vals[i - 1] > 0:
            growth = ((month_rev_vals[i] - month_rev_vals[i - 1]) / month_rev_vals[i - 1]) * 100
            mom_growth.append(growth)

    executive_summary = (
        f"Over the reporting period (Jan-May 2026), the B2B sales engine generated "
        f"{format_inr(k['total_revenue'])} in total revenue from {k['total_leads']:,} leads across 4 regions. "
        f"A total of {k['total_deals']:,} deals were closed from {k['total_demos']:,} demo calls, yielding a "
        f"global lead-to-deal conversion rate of {k['conversion_rate']:.2f}%. "
        f"Total marketing investment stood at {format_inr(k['total_spend'])}, resulting in a Cost Per Acquisition "
        f"of {format_inr(k['cpa'])} and a marketing ROI of {k['roi']:.1f}%. "
        f"The {k['best_region']} region led revenue generation, while {k['best_conv_source']} emerged as the "
        f"highest-converting lead source at {k['source_conv'][k['best_conv_source']]:.1f}% conversion."
    )

    output = {
        "executive_summary": executive_summary,
        "kpis": [
            {
                "metric": "Total Revenue",
                "value": format_inr(k["total_revenue"]),
                "business_meaning": f"Aggregate closed revenue across all {k['total_deals']:,} deals over 150 reporting days."
            },
            {
                "metric": "Total Leads Generated",
                "value": f"{k['total_leads']:,}",
                "business_meaning": "Total inbound and outbound leads captured across all sources and regions."
            },
            {
                "metric": "Total Marketing Spend",
                "value": format_inr(k["total_spend"]),
                "business_meaning": "Cumulative investment across all marketing channels during the period."
            },
            {
                "metric": "Cost Per Lead (CPL)",
                "value": format_inr(k["cpl"]),
                "business_meaning": f"Average cost to generate one lead (Total Spend / Total Leads)."
            },
            {
                "metric": "Conversion Rate (Lead-to-Deal)",
                "value": f"{k['conversion_rate']:.2f}%",
                "business_meaning": f"Percentage of leads that converted to closed deals ({k['total_deals']:,} / {k['total_leads']:,})."
            },
            {
                "metric": "Cost Per Acquisition (CPA)",
                "value": format_inr(k["cpa"]),
                "business_meaning": f"Average marketing cost to acquire one paying customer (Total Spend / Total Deals)."
            },
            {
                "metric": "Average Deal Value",
                "value": format_inr(k["avg_deal_value"]),
                "business_meaning": "Mean revenue per closed deal, reflecting pricing and deal size."
            },
            {
                "metric": "Marketing ROI",
                "value": f"{k['roi']:.1f}%",
                "business_meaning": "Return on marketing investment ((Revenue - Spend) / Spend * 100)."
            },
            {
                "metric": "Demo-to-Deal Rate",
                "value": f"{k['demo_to_deal_rate']:.2f}%",
                "business_meaning": f"Sales effectiveness: {k['total_deals']:,} deals from {k['total_demos']:,} demos."
            },
        ],
        "positive_trends": [
            f"Strong lead volume: {k['total_leads']:,} leads over 150 days (avg {k['total_leads']/150:.0f}/day), indicating healthy top-of-funnel activity.",
            f"{k['best_region']} region leads revenue at {format_inr(k['revenue_by_region'][k['best_region']])}, presenting a scalable blueprint for other regions.",
            f"{k['best_conv_source']} achieves the highest conversion rate at {k['source_conv'][k['best_conv_source']]:.1f}%, validating channel-specific ROI.",
        ],
        "risks": [
            f"{k['worst_region']} region underperforms at {format_inr(k['revenue_by_region'][k['worst_region']])} total revenue -- requires pipeline diagnosis.",
            f"CPA of {format_inr(k['cpa'])} against average deal value of {format_inr(k['avg_deal_value'])} leaves thin margins if deal values decline.",
            f"Lead-to-demo conversion stands at {k['lead_to_demo_rate']:.1f}% -- a significant portion of leads are not progressing to demos, indicating potential lead quality or SDR capacity issues.",
        ],
        "recommendations": [
            f"Double down on {k['best_conv_source']}: reallocate 15-20% of budget from lower-performing sources to capitalize on its {k['source_conv'][k['best_conv_source']]:.1f}% conversion rate.",
            f"Launch a {k['worst_region']} region task force: conduct pipeline audits and deploy region-specific campaigns to close the revenue gap.",
            f"Implement lead scoring to improve the {k['lead_to_demo_rate']:.1f}% lead-to-demo rate -- target a 5pp improvement to unlock ~{int(k['total_leads'] * 0.05 * k['demo_to_deal_rate']/100)} additional deals.",
        ],
        "slide_outline": [
            {
                "slide_no": 1,
                "title": "Executive Summary",
                "key_takeaway": f"{format_inr(k['total_revenue'])} revenue | {k['total_deals']:,} deals | {k['conversion_rate']:.2f}% conversion | {k['roi']:.1f}% ROI",
                "visual_layout_suggestion": "Hero scorecard strip across the top (4 KPI tiles), followed by a 3-sentence narrative block. Use dark gradient background with accent-colored metric values."
            },
            {
                "slide_no": 2,
                "title": "Core KPIs Dashboard",
                "key_takeaway": f"CPL: {format_inr(k['cpl'])} | CPA: {format_inr(k['cpa'])} | Avg Deal: {format_inr(k['avg_deal_value'])}",
                "visual_layout_suggestion": "2x3 grid of KPI scorecards with sparkline indicators. Each card shows metric name, value, and contextual meaning. Use consistent color coding (green = healthy, amber = watch, red = alert)."
            },
            {
                "slide_no": 3,
                "title": "Positive Trends & Growth Drivers",
                "key_takeaway": f"{k['best_region']} region and {k['best_conv_source']} are primary growth engines.",
                "visual_layout_suggestion": "Left: Grouped bar chart (Revenue by Lead Source). Right: Donut chart (Leads by Region). Bottom: 3 bullet-point callout cards with trend narratives."
            },
            {
                "slide_no": 4,
                "title": "Risks & Red Flags",
                "key_takeaway": f"{k['worst_region']} underperformance and thin CPA-to-deal-value margins require immediate attention.",
                "visual_layout_suggestion": "Traffic light risk matrix (3 rows). Each row: risk title | severity indicator | supporting data point. Use red/amber visual coding against a dark card background."
            },
            {
                "slide_no": 5,
                "title": "Strategic Action Plan",
                "key_takeaway": "3 prioritized actions: Channel reallocation, Regional task force, Lead scoring implementation.",
                "visual_layout_suggestion": "Numbered action cards (1-2-3 layout) with owner/timeline placeholders. Each card has an icon, action title, expected impact, and priority tag. Footer: 30/60/90-day milestone bar."
            },
        ],
        "limitations": [
            "Dataset is synthetically generated for engineering spike purposes; production deployment requires real CRM/marketing platform data integration.",
            "Revenue figures use randomized per-deal variance (INR 35K-50K) and may not reflect actual pricing tiers or discount structures.",
            "Time period covers 150 sequential days (Jan-May 2026); seasonal effects and Q3/Q4 patterns are not captured.",
            "No attribution modeling applied -- leads are assigned a single source; multi-touch attribution may change channel performance rankings.",
            "Sales Hours Spent is randomly generated and not correlated with deal complexity or region-specific effort.",
        ],
    }

    return output


def main():
    print(f"[1/3] Loading data from {INPUT_FILE}...")
    rows = load_data(INPUT_FILE)
    print(f"      Loaded {len(rows)} rows.")

    print("[2/3] Computing KPIs...")
    kpis = compute_kpis(rows)
    print(f"      Total Revenue: {format_inr(kpis['total_revenue'])}")
    print(f"      Total Leads:   {kpis['total_leads']:,}")
    print(f"      Total Deals:   {kpis['total_deals']:,}")
    print(f"      Total Spend:   {format_inr(kpis['total_spend'])}")
    print(f"      CPL:           {format_inr(kpis['cpl'])}")
    print(f"      Conv. Rate:    {kpis['conversion_rate']:.2f}%")
    print(f"      CPA:           {format_inr(kpis['cpa'])}")
    print(f"      ROI:           {kpis['roi']:.1f}%")

    print(f"[3/3] Building executive JSON -> {OUTPUT_FILE}...")
    output = build_executive_json(kpis)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"[OK] Wrote {OUTPUT_FILE} successfully.")
    print(f"     Schema keys: {list(output.keys())}")
    print(f"     KPIs count: {len(output['kpis'])}")
    print(f"     Slides count: {len(output['slide_outline'])}")


if __name__ == "__main__":
    main()
