# Restaurant Lead Schema

Use one record per **business brand or restaurant group** and separate branch records when the same brand has multiple locations. Avoid duplicate records.

## Required fields
| Field | Description |
|---|---|
| lead_id | Stable internal ID; do not use a person's personal identifier |
| business_name | Publicly listed business / brand name |
| business_type | Restaurant, café/dessert, bakery, healthy food, food truck, other |
| business_scope | Independent, local group, national chain, unknown |
| governorate | Verified governorate |
| city_district | Verified city / district |
| branch_name_address | Publicly published branch name and address, if relevant |
| decision_maker_name | Name only when reliably and publicly sourced |
| decision_maker_role | E.g. owner, founder, operations director, business development, partnerships |
| public_business_contact | Official business email, contact form, or business phone; prefer official channels |
| source_urls | URLs supporting the business and contact claims |
| source_checked_at | Date checked (ISO 8601: YYYY-MM-DD) |
| confidence | High / Medium / Low, with a short reason |
| fit_score | Score from 1–5 using the criteria in the README |
| status | Researching / Needs Verification / Qualified / Draft Ready / Pending Approval / Approved / Sent / Replied / Interested / Not Interested / Do Not Contact |
| next_action | One clear next step |
| owner | Human responsible for reviewing or progressing the lead |
| notes | Relevant business context; no sensitive personal details |

## Evidence rules
- Attach a source URL to each material claim wherever possible.
- Do not invent names, job titles, email addresses, branch counts, or contact details.
- A guessed email address must never be presented as verified. Prefer official public channels.
- If sources conflict, record the conflict and lower confidence until resolved.
- Keep company/brand records distinct from individual branch records and individual contacts.
- Collect only professional information necessary for legitimate business outreach.
- Record opt-outs promptly and mark the lead `Do Not Contact`.

## Suggested qualification score (1–5)
1. Very weak fit or insufficient evidence
2. Limited fit; substantial verification needed
3. Plausible pilot candidate
4. Strong fit with a clear route to the decision-maker
5. Strong fit and a verified, practical pilot path

The score is a prioritization aid, not proof that the business wants to participate.
## Duplicate resolution
- A branch may appear only once as an active candidate for the same brand, branch label and area.
- When a confirmed duplicate is found, retain the original evidence record; do not delete history.
- Mark the later duplicate `Status: Hold — duplicate of LQ-YYYYMMDD-NNN` and add `Duplicate of: LQ-YYYYMMDD-NNN` pointing to the canonical record.
- A held duplicate is not a new lead, must not be promoted or contacted, and is accepted by the validator only when the reference matches the first canonical record.
