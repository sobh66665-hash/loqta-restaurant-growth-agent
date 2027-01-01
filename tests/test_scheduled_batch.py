import tempfile
import unittest
from pathlib import Path

from scripts.require_daily_batch import validate_batch


def make_record(number, date="2027-01-01", status="Needs verification", contacted="No"):
    return f"""### LQ-{date.replace('-', '')}-{number:03d} — Sample Restaurant {number}
- Category: Restaurant.
- Branch/area: New Cairo.
- Official source: https://example.com/branch-{number}
- Verification date: {date}
- Status: {status}.
- Contacted?: {contacted}.
"""


class DailyBatchGateTests(unittest.TestCase):
    def test_accepts_fifteen_complete_uncontacted_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2027-01-01.md"
            path.write_text("\n".join(make_record(i) for i in range(1, 16)), encoding="utf-8")
            self.assertEqual(validate_batch(path, "2027-01-01"), [])

    def test_current_committed_batch_passes_the_gate(self):
        path = Path("data/daily-leads/2027-01-01.md")
        self.assertTrue(path.is_file())
        self.assertEqual(validate_batch(path, "2027-01-01"), [])

    def test_missing_batch_is_insufficient_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            errors = validate_batch(Path(tmp) / "missing.md", "2027-01-01")
            self.assertTrue(any("INSUFFICIENT_VERIFIED_SOURCES" in error for error in errors))

    def test_rejects_too_few_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2027-01-01.md"
            path.write_text("\n".join(make_record(i) for i in range(1, 4)), encoding="utf-8")
            self.assertTrue(any("expected 15-20" in error for error in validate_batch(path, "2027-01-01")))

    def test_rejects_wrong_date_and_contacted_leads(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "2027-01-01.md"
            path.write_text("\n".join(make_record(i, date="2026-12-31", contacted="Yes") for i in range(1, 16)), encoding="utf-8")
            errors = validate_batch(path, "2027-01-01")
            self.assertTrue(any("ID date does not match" in error for error in errors))
            self.assertTrue(any("Contacted? must be No" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
