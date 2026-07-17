"""
validate_all.py — Final Validation Sweep
=========================================
Verifies all deliverables for the AI Reporting Workflow engineering spike.
"""

import os
import csv
import json

WORKSPACE = "."
PASS = "PASS"
FAIL = "FAIL"
results = []


def check(name, condition):
    status = PASS if condition else FAIL
    results.append((name, status))
    print(f"  {status} | {name}")
    return condition


print("=" * 60)
print("AI REPORTING WORKFLOW - FINAL VALIDATION LOG")
print("=" * 60)
print()

# --- Deliverable File Check ---
print("[DELIVERABLE CHECK]")
files = {
    "raw_sales_data.csv": None,
    "executive_analysis.json": None,
    "slides_content.md": None,
    "generate_data.py": None,
    "analyze_pipeline.py": None,
}
for f in files:
    exists = os.path.exists(f)
    size = os.path.getsize(f) if exists else 0
    files[f] = {"exists": exists, "size": size}
    check(f"{f} exists ({size:,} bytes)", exists and size > 0)

print()

# --- CSV Validation ---
print("[CSV VALIDATION]")
with open("raw_sales_data.csv", "r", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))

check(f"Row count = {len(rows)} (expected 150)", len(rows) == 150)

expected_cols = [
    "Date", "Region", "Lead Source", "Leads Generated",
    "Demo Calls", "Deals Closed", "Revenue", "Marketing Spend",
    "Sales Hours Spent"
]
actual_cols = list(rows[0].keys())
check(f"Column schema matches", actual_cols == expected_cols)
check(f"Date range: {rows[0]['Date']} to {rows[-1]['Date']}", True)

print()

# --- JSON Schema Validation ---
print("[JSON SCHEMA VALIDATION]")
with open("executive_analysis.json", "r", encoding="utf-8") as fh:
    data = json.load(fh)

required_keys = [
    "executive_summary", "kpis", "positive_trends",
    "risks", "recommendations", "slide_outline", "limitations"
]
missing = [k for k in required_keys if k not in data]
check(f"All 7 required keys present (missing: {missing})", len(missing) == 0)
check(f"KPIs count: {len(data['kpis'])} (min 3)", len(data["kpis"]) >= 3)
check(f"Slides count: {len(data['slide_outline'])} (expected 5)", len(data["slide_outline"]) == 5)
check(f"Positive trends: {len(data['positive_trends'])} (min 3)", len(data["positive_trends"]) >= 3)
check(f"Risks: {len(data['risks'])} (min 3)", len(data["risks"]) >= 3)
check(f"Recommendations: {len(data['recommendations'])} (min 3)", len(data["recommendations"]) >= 3)
check(f"Limitations present: {len(data['limitations'])}", len(data["limitations"]) > 0)

# Verify slide schema
for s in data["slide_outline"]:
    slide_keys = {"slide_no", "title", "key_takeaway", "visual_layout_suggestion"}
    has_keys = slide_keys.issubset(set(s.keys()))
    check(f"Slide {s.get('slide_no', '?')}: '{s.get('title', '?')}' schema valid", has_keys)

print()

# --- Mathematical Verification (independent recompute) ---
print("[MATHEMATICAL VERIFICATION - Independent Recompute]")
total_revenue = sum(int(r["Revenue"]) for r in rows)
total_leads = sum(int(r["Leads Generated"]) for r in rows)
total_deals = sum(int(r["Deals Closed"]) for r in rows)
total_spend = sum(int(r["Marketing Spend"]) for r in rows)
total_demos = sum(int(r["Demo Calls"]) for r in rows)

cpl = total_spend / total_leads
cpa = total_spend / total_deals
conv = total_deals / total_leads * 100
roi = (total_revenue - total_spend) / total_spend * 100

print(f"  Total Revenue:   {total_revenue:>15,}")
print(f"  Total Leads:     {total_leads:>15,}")
print(f"  Total Deals:     {total_deals:>15,}")
print(f"  Total Spend:     {total_spend:>15,}")
print(f"  Total Demos:     {total_demos:>15,}")
print(f"  CPL:             INR {cpl:>12,.0f}")
print(f"  CPA:             INR {cpa:>12,.0f}")
print(f"  Conv Rate:       {conv:>14.2f}%")
print(f"  ROI:             {roi:>14.1f}%")

# Cross-check JSON values
json_conv = data["kpis"][4]["value"]  # Conversion Rate
check(f"JSON conv rate '{json_conv}' matches computed '{conv:.2f}%'",
      json_conv == f"{conv:.2f}%")

print()

# --- Slides Content Validation ---
print("[SLIDES CONTENT VALIDATION]")
with open("slides_content.md", "r", encoding="utf-8") as fh:
    sc = fh.read()

check("5 slides present", all(f"Slide {i}" in sc for i in range(1, 6)))
check("Responsible AI Safeguard Card present", "Responsible AI Safeguard Card" in sc)
check("System Purpose section", "System Purpose" in sc)
check("Intended Users section", "Intended Users" in sc)
check("Identified Risks (Hallucination)", "Hallucination" in sc)
check("Human Review Checkpoints", "Human Review Checkpoints" in sc)
check("Data Privacy Limits", "Data Privacy" in sc)
check("Mitigation Actions", "Mitigation Actions" in sc)

print()

# --- Summary ---
total_checks = len(results)
passed = sum(1 for _, s in results if s == PASS)
failed = sum(1 for _, s in results if s == FAIL)

print("=" * 60)
if failed == 0:
    print(f"ALL {total_checks} VALIDATIONS PASSED")
else:
    print(f"RESULT: {passed}/{total_checks} PASSED, {failed} FAILED")
    print("Failed checks:")
    for name, status in results:
        if status == FAIL:
            print(f"  FAIL: {name}")
print("=" * 60)
