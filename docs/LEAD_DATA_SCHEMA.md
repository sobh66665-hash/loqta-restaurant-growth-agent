# Restaurant Lead Data Schema

This is a proposed data model for research and review. It does not imply that a database or automated sync is already deployed.

## Entities

### Brand / business group
| Field | Rule |
|---|---|
| `brand_id` | Stable unique identifier |
| `brand_name` | Verified public trading name |
| `official_url` | Official site, or `UNKNOWN` |
| `business_category` | Restaurant / coffee & dessert / other verified category |
| `operating_status` | Active / inactive / unknown, with evidence |
| `source_url`, `checked_at` | Required for material claims |
| `evidence_note`, `confidence` | Short rationale and confidence |

### Branch / location
| Field | Rule |
|---|---|
| `branch_id` | Stable unique identifier |
| `brand_id` | Link to parent brand when verified |
| `branch_name` | Public branch label, if any |
| `address_or_area` | Public business location; target area must be explicit |
| `location_source_url`, `checked_at` | Evidence for location and currency |
| `branch_status` | Active / inactive / unknown |

### Professional contact route
| Field | Rule |
|---|---|
| `contact_route_id` | Stable identifier |
| `brand_id` / `branch_id` | Link to the relevant business entity |
| `role_or_department` | Public business role/department where known |
| `public_channel` | Official business email, form, or public business number |
| `source_url`, `checked_at` | Required; do not guess contact details |
| `do_not_contact` | Respect opt-outs and restrictions |

## Qualification and workflow fields

- `lead_status`: `discovered`, `source_verified`, `deduplicated`, `needs_review`, `qualified`, `rejected`, `stale`.
- `qualification_reason`: evidence-based rationale, including any hold/rejection reason.
- `target_area_fit`: target district supported by location evidence.
- `surplus_offer_fit`: fact or explicitly labeled inference; never assume a business has surplus food without evidence.
- `loqta_readiness_dependency`: unresolved operational/payment/delivery requirement, if applicable.
- `draft_status`: draft / ready_for_review / approved_for_specific_action / rejected / expired / revoked / blocked.
- `outreach_status`: not_contacted / contacted_and_verified / replied / opted_out / unknown. Update only with evidence.
- `outcome_evidence`: source or audit note supporting any claimed reply, meeting, pilot, or commercial outcome.

## Evidence rules

- Label claims `FACT`, `INFERENCE`, or `UNKNOWN`.
- Store source URL, check date, evidence note, and confidence for material facts.
- Prefer official sources; use secondary directories as leads to verify, not as unquestioned truth.
- Deduplicate at brand, branch, and contact-route level separately.
- Do not guess missing values or convert missing data to zero.
- Avoid sensitive personal data; prefer public business information and professional roles.
- No record status permits contact by itself. Outreach needs separate explicit approval for the exact recipient, channel, content version, offer, and timing.
