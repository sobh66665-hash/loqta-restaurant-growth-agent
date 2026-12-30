import tempfile
import unittest
from pathlib import Path
from scripts.build_shared_lead_report import INPUTS, load_sector


class SharedLeadReportTests(unittest.TestCase):
    def test_report_inputs_are_loqta_main_restaurants_only(self):
        self.assertEqual(set(INPUTS), {"restaurant"})

    def test_deduplicates_same_branch_within_sector(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fashion.csv"
            path.write_text(
                "store_name,category,city,area,source_url,source_checked_at,verification_status\n"
                "Brand - Branch,Clothing,Cairo,New Cairo,https://example.com,2026-11-18,verified\n"
                "Brand - Branch,Clothing,Cairo,New Cairo,https://example.com,2026-11-18,verified\n",
                encoding="utf-8",
            )
            self.assertEqual(len(load_sector("fashion", path)), 1)

    def test_normalizes_repeated_whitespace_for_deduplication(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fashion.csv"
            path.write_text(
                "store_name,category,city,area,source_url,source_checked_at,verification_status\n"
                "Brand  - Branch,Clothing,Cairo,New Cairo,https://example.com,2026-11-18,verified\n"
                "Brand -  Branch,Clothing,Cairo,New Cairo,https://example.com,2026-11-18,verified\n",
                encoding="utf-8",
            )
            self.assertEqual(len(load_sector("fashion", path)), 1)

    def test_keeps_distinct_branches(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fashion.csv"
            path.write_text(
                "store_name,category,city,area,source_url,source_checked_at,verification_status\n"
                "Brand - Branch A,Clothing,Cairo,New Cairo,https://example.com,2026-11-18,verified\n"
                "Brand - Branch B,Clothing,Cairo,Rehab,https://example.com,2026-11-18,verified\n",
                encoding="utf-8",
            )
            self.assertEqual(len(load_sector("fashion", path)), 2)


if __name__ == "__main__":
    unittest.main()
