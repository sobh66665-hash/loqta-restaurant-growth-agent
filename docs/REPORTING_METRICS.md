# Restaurant Lead Reporting Metrics

## Reporting principles
Every report must state the period covered, the data source, and whether figures are verified. Distinguish actual results from targets. Use `UNKNOWN` or `DATA GAP` when evidence is unavailable; do not interpret missing records as a measured zero.

## Core pipeline counts
- Brands discovered.
- Brands with verified identity and source.
- Branch/location records verified.
- Professional contact routes verified.
- Qualified brands, by target district and business category.
- Records marked `needs_review`, `rejected`, or `stale`, with reasons.
- Duplicate brand, branch, and contact records identified and resolved.
- Records missing a source, checked date, or essential qualification evidence.
- Drafts prepared, awaiting review, approved for a specific action, rejected, expired, revoked, or blocked.
- Contacts actually made, replies, opt-outs, meetings, and pilot discussions only when supported by an audit note or evidence.

## Rates and denominators
When data supports it, show formulas and denominators, for example:
- Source coverage = source-verified brand records / all discovered brand records.
- Qualification rate = qualified brands / brands assessed.
- Duplicate rate = duplicate records identified / records reviewed.
- Reply rate = verified replies / verified contacts made, for a defined period and channel.

Do not calculate a rate if its denominator is missing, zero, stale, or not comparable; explain the gap instead.

## Daily operating target
The 15–20 leads/day target is a target, not a result. Report both the count of researched records and the count meeting the source-verification and qualification standards. Never meet the target by lowering evidence standards or counting multiple branches as separate brands without a clear reason.

## Outcome integrity
A draft is not a contact. A contact is not a reply. A reply is not a meeting. A meeting is not a pilot or revenue. Each stage requires a verified event or explicit evidence note. No outreach should occur without separate, specific approval.

## Automation status
Report automation as `not tested`, `tested with evidence`, or `blocked`. Do not claim automatic web discovery unless source acquisition, normalization, deduplication, and artifact output have been tested end-to-end and the run evidence is available. Processing a provided CSV alone is not web discovery.
