# Daily Restaurant Lead Research SOP

**Target:** 15–20 new, deduplicated restaurant/café/bakery leads per research day  
**Target geography:** East Cairo, Fifth Settlement, Rehab, Madinaty; expand into nearby New Cairo districts when needed  
**Mode:** Research and draft preparation only. Never contact businesses or send invitations.

## Daily research target
Produce 15–20 **new records** per day. A record counts only when it has a distinct business or distinct branch with enough evidence to avoid duplicates. Do not pad the count with weak or invented data. If fewer than 15 leads can be verified, report the actual verified count and explain the gap.

## Priority categories
- **P1 — Pilot fit:** independent operators or multi-branch brands with a public contact route and plausible same-day prepared-food/bakery/café inventory.
- **P2 — Worth qualifying:** relevant business and location confirmed, but decision-maker or operating model still unclear.
- **P3 — Research queue:** weak evidence, uncertain current status, or lower apparent pilot fit.

Priority is a research judgment, not a claim of interest in Loqta.

## Required fields
1. Lead_ID (stable, unique ID)
2. Brand/business name
3. Branch name or branch identifier (if available)
4. Business category
5. Governorate / district / area / mall or street
6. Official website or official public profile URL
7. Evidence URL for the branch/location
8. Public business phone or email (only if explicitly published for business use)
9. Decision-maker name (only when a reliable public source explicitly identifies the person)
10. Decision-maker role
11. Decision-maker evidence URL
12. Evidence confidence (High / Medium / Low)
13. Priority (P1 / P2 / P3)
14. Fit rationale (specific and evidence-based)
15. Verification date (YYYY-MM-DD)
16. Research status (New / Needs verification / Qualified / Hold / Do not contact)
17. Next research action
18. Contacted? (must remain No until founder separately approves and a human confirms contact)
19. Notes / uncertainty

## Source and data quality rules
- Prefer official websites, official branch locators, official social accounts, mall/venue tenant directories, and reliable public business directories.
- Link every key factual claim to a source URL. Record which claim each source supports.
- A name shown as a branch manager is not automatically a partnership decision-maker.
- Do not infer personal email addresses, scrape private profiles, or include sensitive personal information.
- Use only public professional contact information; honor opt-out/do-not-contact status.
- Deduplicate by normalized business name + branch/location + website/phone where available.
- Do not count multiple directory entries for the same branch as separate leads.
- Clearly label third-party directory evidence when an official source cannot be found.
- Never claim Loqta is live, has customers, or has proven results unless the founder has verified and approved that claim.

## Daily batch output
Save each daily batch under `data/daily-leads/YYYY-MM-DD.md` and include:
- Research date and search areas
- Number of new unique leads (goal 15–20)
- P1/P2/P3 counts
- Leads with verified official sources vs directory-only sources
- Named decision-makers verified vs unknown
- Duplicate/held records and reason
- 3–5 recommended leads for next qualification step
- Sources for all entries

Append qualified records to a cumulative master list only when a duplicate check is completed. Never overwrite prior daily batches.

## Outreach approval gate — mandatory
This process is research-only. **Do not send emails, WhatsApp messages, DMs, forms, invitations, or any other outreach.** Do not trigger an external contact workflow. Before any future contact, present the founder with the exact business, recipient, channel, message text, commercial terms, and planned timing; wait for explicit approval of that exact version. Approval of one message does not authorize other recipients or modified versions.

## Quality KPI
- Daily target: 15–20 new unique records.
- Source coverage: target 100% of records have at least one source URL.
- Official-source coverage: report separately; do not mislabel directory-only leads as official.
- Decision-maker accuracy: only count names with direct public evidence.
- Duplicate rate: target below 5%.
- Outreach sent without explicit approval: 0 (hard requirement).
