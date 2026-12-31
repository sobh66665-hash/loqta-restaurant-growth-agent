"""Validate structured daily lead batches without changing their source records."""
from __future__ import annotations

import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

RECORD_START = re.compile(r"^###\\s+(LQ-\\d{8}-\\d{3})\\s+—\\s+.+$", re.MULTILINE)
FIELD_PATTERNS = {
    "Category": re.compile(r"^[-*]\\s*Category:\\s*(.+?)\\s*$", re.MULTILINE | re.IGNORECASE),
    "Branch/area": re.compile(r"^[-*]\\s*Branch/area:\\s*(.+?)\\s*$", re.MULTILINE | re.IGNORECASE),
    "Source URL": re.compile(
        r"^[-*]\\s*(?:Official source|Official/source URLs?|Official/public brand profile|"
        r"Official/public profile URLs?|Public profile URLs?|Public/source URLs?|"
        r"Public brand profile|Public brand/location source|Source(?:\\s*\\([^)]*\\))?|"
        r"Source URLs?|Sources?):\\s*(https://\\S+)(?:\\s+.*)?$",
        re.MULTILINE | re.IGNORECASE,
    ),
    "Verification date": re.compile(r"^[-*]\\s*Verification date:\\s*(\\d{4}-\\d{2}-\\d{2})\\.?\\s*$", re.MULTILINE | re.IGNORECASE),
    "Status": re.compile(r"^[-*]\\s*Status:\\s*(Needs verification|Hold — .+?)\\.?\\s*$", re.MULTILINE | re.IGNORECASE),
    "Contacted?": re.compile(r"^[-*]\\s*Contacted\\?:\\s*(No)\\.?\\s*$", re.MULTILINE | re.IGNORECASE),
}


def count_structured_records(paths: list[Path]) -> int:
    """Count records using the current structured schema; legacy archives are not counted."""
    return sum(len(RECORD_START.findall(path.read_text(encoding="utf-8"))) for path in paths)


def validate_daily_lead_files(paths: list[Path]) -> list[str]:
    """Return human-readable validation errors for structured LQ lead records."""
    errors: list[str] = []
    seen_ids: dict[str, Path] = {}

    for path in sorted(paths):
        content = path.read_text(encoding="utf-8")
        starts = list(RECORD_START.finditer(content))
        # Older archive batches use a different numbered/inline schema; leave them unchanged.
        if not starts:
            continue

        filename_match = re.match(r"(\\d{4}-\\d{2}-\\d{2})", path.name)
        filename_date = filename_match.group(1) if filename_match else None
        if filename_date:
            try:
                datetime.strptime(filename_date, "%Y-%m-%d")
            except ValueError:
                errors.append(f"{path}: invalid calendar date in batch filename")

        for index, match in enumerate(starts):
            lead_id = match.group(1)
            block_end = starts[index + 1].start() if index + 1 < len(starts) else len(content)
            block = content[match.start():block_end]
            location = f"{path}:{lead_id}"

            if lead_id in seen_ids:
                errors.append(f"{location}: duplicate ID (first seen in {seen_ids[lead_id]})")
            else:
                seen_ids[lead_id] = path

            id_date = f"{lead_id[3:7]}-{lead_id[7:9]}-{lead_id[9:11]}"
            try:
                datetime.strptime(id_date, "%Y-%m-%d")
            except ValueError:
                errors.append(f"{location}: ID contains an invalid calendar date")

            for field, pattern in FIELD_PATTERNS.items():
                value_match = pattern.search(block)
                if not value_match:
                    errors.append(f"{location}: missing or invalid {field}")
                    continue
                value = value_match.group(1).strip()
                if field == "Source URL":
                    parsed = urlparse(value)
                    if parsed.scheme != "https" or not parsed.netloc:
                        errors.append(f"{location}: {field} must be a valid HTTPS URL")
                elif field == "Verification date":
                    if value != id_date:
                        errors.append(f"{location}: Verification date must match the ID date")
                    if filename_date and value != filename_date:
                        errors.append(f"{location}: Verification date must match the batch filename date")

    return errors


def main() -> int:
    files = sorted(Path("data/daily-leads").glob("*.md"))
    record_count = count_structured_records(files)
    if record_count == 0:
        print("INCOMPLETE: no structured daily lead records found; legacy archives are not counted.")
        return 1

    errors = validate_daily_lead_files(files)
    if errors:
        print("\\n".join(errors))
        return 1
    print(f"Validated {record_count} structured daily lead records across {len(files)} markdown files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
