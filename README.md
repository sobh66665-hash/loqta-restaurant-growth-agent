# Loqta Restaurant Growth Agent

**Purpose:** Research restaurant prospects for Loqta in Egypt, organize leads by area, and prepare tailored invitations for a possible pilot — with mandatory founder approval before any outreach.

> **Safety default: NO AUTOMATED SENDING.** This project may research, verify, score, organize, and draft. It must not send messages, publish offers, change prices, or make commitments unless the founder explicitly approves the exact message, recipient/channel, offer terms, and scope. Until a sending workflow is separately configured and tested, approved drafts remain for manual use.

## Current operating reality
Loqta is an early-stage project. Do not claim that it is live, has active sellers or customers, has validated demand, or has proven results unless those facts are independently verified and explicitly approved for use.

## Initial focus
- East Cairo
- New Cairo / Fifth Settlement (التجمع الخامس)
- Rehab City (الرحاب)
- Madinaty (مدينتي)

These are initial targeting hypotheses, not validated market demand. See [target areas](config/target-areas.md).

## What the agent should do
1. Find relevant restaurant brands, cafés, bakeries, healthy-food businesses, and emerging food businesses from public sources.
2. Distinguish the brand/group from its individual branches.
3. Identify the most relevant professional decision-maker role (owner/founder, operations, partnerships, or business development) using reliable public evidence.
4. Capture official public business contact routes and source URLs.
5. Record the date checked, confidence, area, fit score, and next action.
6. Prioritize a shortlist for founder review.
7. Prepare a tailored draft invitation, clearly marked **NOT APPROVED TO SEND**.
8. Wait for approval tied to the exact draft and offer. A changed draft, recipient, channel, or offer requires fresh approval.
9. Record real outcomes accurately; never treat a draft or approval as a sent message.

## Lead qualification
Score fit from 1–5 using verifiable signals: fit for end-of-day discounted offers, branch footprint in the target area, a plausible professional contact route, and a practical single-branch pilot path. A score is a prioritization aid, not proof of interest.

See [lead schema and evidence rules](data/lead-schema.md).

## Founder approval gate
Every proposed outreach action must specify:
- Lead/business and intended recipient
- Channel
- Exact message text and version
- Exact offer/commercial terms, or “no offer”
- Timing, batch scope, and expiry if relevant
- Sources supporting material claims

Only the founder can approve the proposal. Approval of one version does not approve later edits or other recipients. See [approval policy](approval/approval-policy.md) and [draft templates](outreach/templates.md).

## Repository map
- `config/target-areas.md` — initial geographic focus
- `data/lead-schema.md` — lead fields, evidence standards, and qualification score
- `outreach/templates.md` — Arabic and English draft messages; not pre-approved
- `inbound/response-handling-playbook.md` — response classification, reply drafting, escalations, and approval gate
- `inbound/response-log-schema.md` — structured fields for tracking inbound replies and outcomes
- `approval/approval-policy.md` — mandatory human approval and contact safeguards
- `automation/roadmap.md` — staged implementation plan

## Success metrics
Prioritize verified, relevant leads rather than raw volume:
- Number of leads researched and source-verified
- Qualified leads by area and business type
- Drafts waiting for founder approval
- Founder approval / rejection rate
- Replies, positive-interest conversations, and pilot discussions
- Opt-outs and complaints
- Time required per qualified lead

## Data and contact standards
- Use public professional information and official business channels wherever possible.
- Never invent names, titles, contact details, branch counts, or business interest.
- Attach source URLs and verification dates to material claims.
- Respect opt-outs and mark them `Do Not Contact`.
- Avoid spam, repeated unwanted follow-ups, sensitive personal data, and unnecessary personal information.
- Do not commit API keys, credentials, access tokens, or private customer data.
- Follow applicable laws and platform rules.

## Current scope limitation
This repository defines the operating approach and documentation. It does **not**, by itself, create a running agent, perform continuous background research, or connect to an email/WhatsApp sending system. Any future automation must be configured, tested, monitored, and kept behind the founder approval gate.


---

# Shared Search Engine — Restaurant & Fashion

This repository now also contains the shared, **research-data processing layer** for Loqta restaurant and fashion prospects. The two sectors remain logically separated and retain their own qualification rules and source data.

## Shared engine
- `data/leads/restaurant.csv` — restaurant-sector input (schema only until verified records are migrated deliberately).
- `data/leads/fashion.csv` — preserved fashion input copied from the former fashion lead agent.
- `scripts/build_shared_lead_report.py` — validates, normalizes, and combines both sector inputs into one report while deduplicating only within each sector at branch level.
- `tests/test_shared_lead_report.py` — tests sector isolation and branch-level deduplication.
- `docs/SHARED_SEARCH_ENGINE.md` — operating boundaries and field mapping.

**Important:** This is a shared data-processing and reporting engine, not an autonomous web-discovery service. It does not verify that a business has surplus food, does not contact businesses, and does not send messages. Records retain their source and checked date; unknown fields remain blank. The fashion source repository remains unchanged as a rollback/reference copy.


## Email marketing module
- [Email Marketing Operating System](docs/email-marketing/EMAIL_MARKETING_OPERATING_SYSTEM.md) — seller acquisition, seller nurture, consent-based customer email, approval gates, suppression, and campaign KPIs. Draft-only; no campaign sender is connected.
