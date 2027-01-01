import tempfile
import unittest
from pathlib import Path

from scripts.validate_daily_leads import count_structured_records, validate_daily_lead_files


def record(lead_id="LQ-20261230-001", verification_date="2026-12-30", source_field="Official source", identity="Example Restaurant — Fifth Settlement Branch", area="Fifth Settlement, New Cairo", status="Needs verification", duplicate_of=""):
    return f"""### {lead_id} — {identity}
- Category: Restaurant / prepared food.
- Branch/area: {area}.
- {source_field}: https://example.com/branches
- Verification date: {verification_date}.
- Status: {status}.
{f"- Duplicate of: {duplicate_of}." if duplicate_of else ""}
- Contacted?: No.
"""


class DailyLeadValidationTests(unittest.TestCase):
    def test_accepts_valid_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record(), encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([path]), [])

    def test_accepts_third_party_directory_source_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record(source_field="Source (third-party directory)"), encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([path]), [])

    def test_accepts_public_brand_location_source_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record(source_field="Public brand/location source"), encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([path]), [])

    def test_rejects_duplicate_ids_across_batch_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "2026-12-30.md"
            second = Path(tmp) / "2026-12-30-part2.md"
            first.write_text(record(), encoding="utf-8")
            second.write_text(record(), encoding="utf-8")
            errors = validate_daily_lead_files([first, second])
            self.assertTrue(any("duplicate ID" in error for error in errors))

    def test_rejects_duplicate_business_branch_with_different_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "2026-12-30.md"
            second = Path(tmp) / "2026-12-30-part2.md"
            first.write_text(record(lead_id="LQ-20261230-001"), encoding="utf-8")
            second.write_text(record(lead_id="LQ-20261230-002"), encoding="utf-8")
            errors = validate_daily_lead_files([first, second])
            self.assertTrue(any("duplicate business branch" in error for error in errors))

    def test_accepts_explicitly_held_duplicate_branch(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "2026-12-30.md"
            first.write_text(record(lead_id="LQ-20261230-001"), encoding="utf-8")
            second = Path(tmp) / "2026-12-30-part2.md"
            second.write_text(record(lead_id="LQ-20261230-002", status="Hold — duplicate of LQ-20261230-001", duplicate_of="LQ-20261230-001"), encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([first, second]), [])

    def test_accepts_distinct_branches_of_same_brand(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "2026-12-30.md"
            first.write_text("\\n".join([
                record(lead_id="LQ-20261230-001", identity="Example Restaurant — North 90", area="North 90, New Cairo"),
                record(lead_id="LQ-20261230-002", identity="Example Restaurant — Rehab", area="Rehab, New Cairo"),
            ]), encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([first]), [])

    def test_rejects_missing_required_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record().replace("- Branch/area: Fifth Settlement, New Cairo.\n", ""), encoding="utf-8")
            errors = validate_daily_lead_files([path])
            self.assertTrue(any("Branch/area" in error for error in errors))

    def test_rejects_non_https_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record().replace("https://example.com", "http://example.com"), encoding="utf-8")
            self.assertTrue(any("Source URL" in error for error in validate_daily_lead_files([path])))

    def test_rejects_mismatched_verification_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record(verification_date="2026-12-29"), encoding="utf-8")
            self.assertTrue(any("Verification date" in error for error in validate_daily_lead_files([path])))

    def test_rejects_invalid_calendar_date_in_id(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-02-30.md"
            path.write_text(record(lead_id="LQ-20260230-001", verification_date="2026-02-30"), encoding="utf-8")
            self.assertTrue(any("invalid calendar date" in error for error in validate_daily_lead_files([path])))

    def test_rejects_contacted_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record().replace("Contacted?: No", "Contacted?: Yes"), encoding="utf-8")
            self.assertTrue(any("Contacted?" in error for error in validate_daily_lead_files([path])))

    def test_ignores_legacy_archive_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-10-14.md"
            path.write_text("1. **LQ-20261014-001 — Legacy record** | Category | area\n", encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([path]), [])
            self.assertEqual(count_structured_records([path]), 0)

    def test_counts_structured_records_without_counting_legacy_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            structured = Path(tmp) / "2026-12-30.md"
            legacy = Path(tmp) / "2026-10-14.md"
            structured.write_text(record(), encoding="utf-8")
            legacy.write_text("1. **LQ-20261014-001 — Legacy record** | Category | area\n", encoding="utf-8")
            self.assertEqual(count_structured_records([structured, legacy]), 1)


if __name__ == "__main__":
    unittest.main()
