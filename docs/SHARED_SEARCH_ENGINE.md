# Loqta Shared Search Engine — Operating Specification

## Purpose
Provide one shared processing/reporting layer for Loqta's restaurant and fashion prospect research, while preserving separate sector datasets and qualification rules.

## Inputs
- Restaurant: `data/leads/restaurant.csv`
- Fashion: `data/leads/fashion.csv` (copied from the existing Loqta Fashion Lead Agent)

The restaurant file currently contains a header only. Existing restaurant research remains in its original Markdown files and is not silently transformed or discarded.

## Shared capabilities
- Normalize common business/branch fields.
- Validate required source and checked-date fields.
- Preserve verification status and unknown fields.
- Deduplicate at branch level using sector + business/branch name + area + city.
- Generate one combined report with a sector column and separate per-sector counts.
- Never collapse distinct branches because they share a chain hotline, website, or social account.

## Sector separation
- Restaurant qualification remains governed by `data/lead-schema.md`, restaurant approval policy, and Loqta food-sector requirements.
- Fashion qualification remains governed by the fashion source's `AGENT_RULES.md` and fashion-specific source fields.
- A restaurant lead is not a fashion lead and vice versa. Deduplication is sector-scoped.
- The shared engine does not apply food surplus assumptions to fashion businesses or infer food-sector fit from fashion data.

## Evidence and safety
- Every material claim should have a source URL and checked date.
- Unknown contact details stay blank.
- A public business listing is not proof of interest or willingness to participate.
- For restaurants, surplus-food availability must be separately confirmed with the business.
- No contact, message, campaign, publication, price change, or offer is sent by this engine.
- All outreach remains draft-only and requires separate founder approval for exact recipients, channel, wording, offer, and timing.

## Run
`python scripts/build_shared_lead_report.py`

The script creates a local Excel report under `reports/`. It does not upload data externally or send email.
