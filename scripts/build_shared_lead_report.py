import csv
import re
from datetime import date
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
INPUTS = {
    "restaurant": ROOT / "data" / "leads" / "restaurant.csv",
    "fashion": ROOT / "data" / "leads" / "fashion.csv",
}
OUT = ROOT / "reports"
COMMON_FIELDS = [
    "sector", "business_name", "branch_name", "category", "city", "area",
    "phone", "email", "website", "instagram_url", "whatsapp_url",
    "source_url", "source_checked_at", "verification_status", "notes",
]

def clean(value):
    return (value or "").strip()

def norm(value):
    value = clean(value).casefold()
    value = re.sub(r"\\s+", " ", value)
    return value.strip(" ,-/")

def map_row(sector, row):
    if sector == "fashion":
        return {
            "sector": "fashion",
            "business_name": clean(row.get("store_name")),
            "branch_name": clean(row.get("store_name")),
            "category": clean(row.get("category")),
            "city": clean(row.get("city")),
            "area": clean(row.get("area")),
            "phone": clean(row.get("phone")),
            "email": clean(row.get("email")),
            "website": clean(row.get("website")),
            "instagram_url": clean(row.get("instagram_url")),
            "whatsapp_url": clean(row.get("whatsapp_url")),
            "source_url": clean(row.get("source_url")),
            "source_checked_at": clean(row.get("source_checked_at")),
            "verification_status": clean(row.get("verification_status")),
            "notes": clean(row.get("notes")),
        }
    return {field: clean(row.get(field)) for field in COMMON_FIELDS}

def load_sector(sector, path):
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        raw = list(csv.DictReader(handle))
    rows = [map_row(sector, row) for row in raw]
    seen, unique = set(), []
    for row in rows:
        if not row["business_name"] and not row["branch_name"]:
            continue
        # Dedupe only within a sector; shared chain contacts never collapse branches.
        key = (
            sector,
            norm(row["business_name"] or row["branch_name"]),
            norm(row["branch_name"]),
            norm(row["city"]),
            norm(row["area"]),
        )
        if key in seen:
            continue
        seen.add(key)
        if row["source_url"] and row["source_checked_at"]:
            unique.append(row)
        else:
            row["verification_status"] = row["verification_status"] or "needs_source_verification"
            unique.append(row)
    return unique

def style(ws):
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="243B53")
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    for column in ws.columns:
        letter = get_column_letter(column[0].column)
        longest = max((len(str(cell.value or "")) for cell in column[:50]), default=12)
        ws.column_dimensions[letter].width = min(max(longest + 2, 14), 42)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")

def main():
    rows = []
    counts = {}
    for sector, path in INPUTS.items():
        sector_rows = load_sector(sector, path)
        counts[sector] = len(sector_rows)
        rows.extend(sector_rows)
    OUT.mkdir(parents=True, exist_ok=True)
    output = OUT / f"loqta_shared_leads_{date.today().isoformat()}.xlsx"
    wb = Workbook()
    summary = wb.active
    summary.title = "Summary"
    summary.append(["Metric", "Value"])
    summary.append(["Report date", date.today().isoformat()])
    summary.append(["Restaurant records", counts.get("restaurant", 0)])
    summary.append(["Fashion records", counts.get("fashion", 0)])
    summary.append(["Total unique records", len(rows)])
    summary.append(["Discovery status", "INPUT DATA ONLY — no autonomous web discovery"])
    summary.append(["Outreach status", "DRAFTS ONLY — no messages sent"])
    sheet = wb.create_sheet("All Leads")
    sheet.append(COMMON_FIELDS)
    for row in rows:
        sheet.append([row.get(field, "") for field in COMMON_FIELDS])
    for sector in ("restaurant", "fashion"):
        sector_sheet = wb.create_sheet(sector.title())
        sector_sheet.append(COMMON_FIELDS)
        for row in rows:
            if row["sector"] == sector:
                sector_sheet.append([row.get(field, "") for field in COMMON_FIELDS])
        style(sector_sheet)
    style(summary)
    style(sheet)
    wb.save(output)
    print(f"Created {output}")
    print(f"Restaurant: {counts.get('restaurant', 0)} | Fashion: {counts.get('fashion', 0)} | Total: {len(rows)}")
    print("No web discovery, verification, outreach, or external upload was performed.")

if __name__ == "__main__":
    main()
