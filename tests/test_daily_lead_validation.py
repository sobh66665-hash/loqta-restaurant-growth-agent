import tempfile
import unittest
from pathlib import Path

from scripts.validate_daily_leads import validate_daily_lead_files


def record(lead_id="LQ-20261230-001", verification_date="2026-12-30"):
    return f"""### {lead_id} — Example Restaurant
- Category: Restaurant / prepared food.
- Branch/area: Fifth Settlement, New Cairo.
- Official source: https://example.com/branches
- Verification date: {verification_date}.
- Status: Needs verification.
- Contacted?: No.
"""


class DailyLeadValidationTests(unittest.TestCase):
    def test_accepts_valid_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record(), encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([path]), [])

    def test_rejects_duplicate_ids_across_batch_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "2026-12-30.md"
            second = Path(tmp) / "2026-12-30-part2.md"
            first.write_text(record(), encoding="utf-8")
            second.write_text(record(), encoding="utf-8")
            errors = validate_daily_lead_files([first, second])
            self.assertTrue(any("duplicate ID" in error for error in errors))

    def test_rejects_missing_required_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record().replace("- Branch/area: Fifth Settlement, New Cairo.\\n", ""), encoding="utf-8")
            errors = validate_daily_lead_files([path])
            self.assertTrue(any("Branch/area" in error for error in errors))

    def test_rejects_non_https_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record().replace("https://example.com", "http://example.com"), encoding="utf-8")
            self.assertTrue(any("Official source" in error for error in validate_daily_lead_files([path])))

    def test_rejects_mismatched_verification_date(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record(verification_date="2026-12-29"), encoding="utf-8")
            self.assertTrue(any("Verification date" in error for error in validate_daily_lead_files([path])))

    def test_rejects_contacted_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-12-30.md"
            path.write_text(record().replace("Contacted?: No", "Contacted?: Yes"), encoding="utf-8")
            self.assertTrue(any("Contacted?" in error for error in validate_daily_lead_files([path])))

    def test_ignores_legacy_archive_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2026-10-14.md"
            path.write_text("1. **LQ-20261014-001 — Legacy record** | Category | area\\n", encoding="utf-8")
            self.assertEqual(validate_daily_lead_files([path]), [])


if __name__ == "__main__":
    unittest.main()
