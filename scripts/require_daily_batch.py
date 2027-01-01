"""Fail visibly when the scheduled daily research batch is missing or incomplete."""
from __future__ import annotations
import argparse
import os
import re
from datetime import datetime, timezone
from pathlib import Path

RECORD = re.compile(r"^###\s+(LQ-\d{8}-\d{3})\s+—\s+.+$", re.MULTILINE)

def validate_batch(path: Path, expected_date: str, minimum: int = 15, maximum: int = 20) -> list[str]:
    if not path.is_file():
        return [f"INSUFFICIENT_VERIFIED_SOURCES: no dated batch at {path}."]
    content = path.read_text(encoding="utf-8")
    starts = list(RECORD.finditer(content))
    errors = []
    if not minimum <= len(starts) <= maximum:
        errors.append(f"INSUFFICIENT_VERIFIED_SOURCES: expected {minimum}-{maximum} records; found {len(starts)}.")
    seen = set()
    for index, match in enumerate(starts):
        lead_id = match.group(1)
        end = starts[index + 1].start() if index + 1 < len(starts) else len(content)
        block = content[match.start():end]
        if lead_id in seen:
            errors.append(f"{lead_id}: duplicate record ID.")
        seen.add(lead_id)
        if lead_id[3:11] != expected_date.replace("-", ""):
            errors.append(f"{lead_id}: ID date does not match {expected_date}.")
        if not re.search(r"^- Official source:\s*https://\S+", block, re.M):
            errors.append(f"{lead_id}: missing official HTTPS source.")
        if not re.search(r"^- Verification date:\s*" + re.escape(expected_date) + r"\.?\s*$", block, re.M):
            errors.append(f"{lead_id}: verification date does not match {expected_date}.")
        if not re.search(r"^- Status:\s*Needs verification\.?\s*$", block, re.M | re.I):
            errors.append(f"{lead_id}: status must remain Needs verification.")
        if not re.search(r"^- Contacted\?:\s*No\.?\s*$", block, re.M | re.I):
            errors.append(f"{lead_id}: Contacted? must be No.")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=datetime.now(timezone.utc).date().isoformat())
    args = parser.parse_args()
    path = Path("data/daily-leads") / f"{args.date}.md"
    errors = validate_batch(path, args.date)
    summary = "## Daily Loqta research intake gate\n"
    if errors:
        summary += "- Status: **INSUFFICIENT_VERIFIED_SOURCES / BLOCKED**\n"
        summary += "\n".join(f"- {error}" for error in errors) + "\n"
        with open(os.environ.get("GITHUB_STEP_SUMMARY", "/dev/null"), "a", encoding="utf-8") as handle:
            handle.write(summary)
        print("\n".join(errors))
        return 1
    count = len(RECORD.findall(path.read_text(encoding="utf-8")))
    summary += f"- Status: **PASS**\n- Date: {args.date}\n- Records: {count}\n- Outreach: none; all records remain Needs Verification.\n"
    with open(os.environ.get("GITHUB_STEP_SUMMARY", "/dev/null"), "a", encoding="utf-8") as handle:
        handle.write(summary)
    print(summary)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
