# Implementation Roadmap

## Stage 1 — Repository and operating rules
- [x] Create a private repository.
- [x] Define initial target areas, lead schema, draft templates, and founder approval policy.
- [ ] Confirm target-area order and qualification criteria with the founder.
- [ ] Decide how research results will be stored and reviewed.

## Stage 2 — Research workflow (no sending)
- [ ] Identify candidate restaurant brands from public, reliable sources.
- [ ] Separate brand/group records from branch records.
- [ ] Verify official website, location coverage, and public professional contact routes.
- [ ] Identify decision-maker roles; add names only when supported by reliable public evidence.
- [ ] Attach source URLs, verification date, and confidence to each record.
- [ ] Deduplicate brands, contacts, and branches.
- [ ] Produce a reviewable shortlist by district and fit score.

**Output:** a sourced lead list for founder review. No external messages sent.

## Stage 3 — Draft and approval queue
- [ ] Generate a draft tailored to the verified business context.
- [ ] Show exact message, channel, recipient, and offer terms together.
- [ ] Require an explicit approval decision tied to a version.
- [ ] Log approval/rejection and changes.
- [ ] Block sending if approval is missing, expired, or no longer matches the draft.

**Output:** approved or rejected drafts with an audit trail. Do not enable sending until separately reviewed and authorized.

## Stage 4 — Controlled pilot
- [ ] Choose a small, founder-approved batch.
- [ ] Confirm Loqta's actual operational readiness and accurate claims before outreach.
- [ ] Manually send only the exact approved messages through the selected official channel.
- [ ] Record delivery, reply, interest, opt-out, and next step truthfully.
- [ ] Review results before increasing the batch size.

## Stage 5 — Measurement and iteration
Track:
- Leads researched
- Leads with verified source coverage
- Qualified leads by district and business type
- Drafts awaiting approval
- Approval / rejection rate
- Replies and positive-interest conversations
- Meetings or pilot discussions booked
- Opt-outs and complaints
- Time spent per qualified lead

Do not optimize for message volume alone. Quality, relevance, truthful claims, and respectful contact matter.

## Technical boundary
This repository documents the workflow; it does not itself create a running AI agent or connect to a sending channel. Any later automation needs explicit tool access, testing, monitoring, and a separate approval gate.


## Data quality and qualification gates

Use a consistent lifecycle for each record: `discovered` → `source_verified` → `deduplicated` → `needs_review` or `qualified` / `rejected`. Keep brand, branch/location, and contact as distinct entities; do not create duplicate brand leads for every branch or treat a branch record as a separate company without evidence.

Every material business claim must carry a source URL, checked date, evidence note, and confidence. Prefer official restaurant websites and verified public business pages. Mark unknown fields `UNKNOWN`; missing data is not zero. Record rejection/hold reasons and stale-source status.

Qualification must assess target-area fit (East Cairo, Fifth Settlement, Rehab, and Madinaty), business/category fit, evidence of active operations, relevant end-of-day surplus-offer potential, public professional contact route, and any unresolved Loqta readiness dependency. A high score cannot override a hard blocker or weak source evidence.

## Reporting and automation claims

Reports must distinguish discovered records, source-verified records, qualified brands, branch records, duplicates removed, incomplete records, drafts awaiting review, and outcomes supported by evidence. State the reporting period and denominator for rates. Use `DATA GAP` / `UNKNOWN` when records or metrics are unavailable; do not present absent data as a measured zero.

The target of 15–20 researched leads per day is an operating target, not proof of achieved output. Claim automated discovery only after the actual workflow, source integration, deduplication, and output have been tested and a run artifact is available. CSV input processing alone is not automatic web discovery.

## Approval and external-action boundary

Research and internal report generation do not authorize outreach. Before any message, show the exact recipient, official channel, message version, offer terms, and timing, and obtain separate explicit approval. Do not send, publish, activate paid services, change production, or enable a sending integration under this roadmap alone.
