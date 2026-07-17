"""
generate_data.py — Phase 1: Automated Data Generation
======================================================
Generates a realistic B2B sales dataset (150 rows) in CSV format.
Deterministic seed for reproducibility; all calculations follow the spec.
"""

import csv
import random
from datetime import datetime, timedelta

# Reproducibility
random.seed(42)

# Constants
NUM_ROWS = 150
START_DATE = datetime(2026, 1, 1)
REGIONS = ["North", "East", "West", "South"]
LEAD_SOURCES = [
    "LinkedIn Paid",
    "Google Search",
    "Cold Outreach",
    "Webinar",
    "Partner Referral",
]

OUTPUT_FILE = "raw_sales_data.csv"

COLUMNS = [
    "Date",
    "Region",
    "Lead Source",
    "Leads Generated",
    "Demo Calls",
    "Deals Closed",
    "Revenue",
    "Marketing Spend",
    "Sales Hours Spent",
]


def generate_row(index: int) -> dict:
    """Generate a single row of B2B sales data."""
    date = (START_DATE + timedelta(days=index)).strftime("%Y-%m-%d")
    region = random.choice(REGIONS)
    lead_source = random.choice(LEAD_SOURCES)

    leads_generated = random.randint(80, 250)

    # Demo Calls: 15-30% of Leads Generated
    demo_rate = random.uniform(0.15, 0.30)
    demo_calls = max(1, round(leads_generated * demo_rate))

    # Deals Closed: 10-25% of Demo Calls
    deal_rate = random.uniform(0.10, 0.25)
    deals_closed = max(1, round(demo_calls * deal_rate))

    # Revenue: Deals Closed * random variance between ₹35,000 and ₹50,000
    revenue_per_deal = random.randint(35000, 50000)
    revenue = deals_closed * revenue_per_deal

    marketing_spend = random.randint(40000, 95000)
    sales_hours_spent = random.randint(30, 80)

    return {
        "Date": date,
        "Region": region,
        "Lead Source": lead_source,
        "Leads Generated": leads_generated,
        "Demo Calls": demo_calls,
        "Deals Closed": deals_closed,
        "Revenue": revenue,
        "Marketing Spend": marketing_spend,
        "Sales Hours Spent": sales_hours_spent,
    }


def main():
    rows = [generate_row(i) for i in range(NUM_ROWS)]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    # Quick validation
    print(f"[OK] Generated {len(rows)} rows -> {OUTPUT_FILE}")
    print(f"   Columns: {COLUMNS}")
    print(f"   Date range: {rows[0]['Date']} -> {rows[-1]['Date']}")
    print(f"   Sample row: {rows[0]}")


if __name__ == "__main__":
    main()
