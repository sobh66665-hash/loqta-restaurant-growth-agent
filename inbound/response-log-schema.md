# Inbound Response Log Schema

Use one row per inbound message/thread event. Keep the original text only as long as operationally necessary and restrict access. Do not store passwords, tokens, payment details, or unnecessary personal information.

| Field | Requirement | Notes |
|---|---|---|
| Response_ID | Required, unique | Stable internal ID |
| Lead_ID | Required when matched | Foreign key to lead master |
| Business_Name | Required | Match to existing prospect |
| Branch_Area | If known | Do not guess |
| Received_At | Required | Timestamp with timezone if available |
| Channel | Required | Email / phone / WhatsApp / LinkedIn / other |
| Sender_Name | Optional | Store only as needed |
| Sender_Role | Optional | Only if verified or stated |
| Thread_Reference | Optional | Prefer provider thread ID; no credentials |
| Original_Message | Required for triage | Preserve exact meaning; restrict access |
| Language | Required | Arabic / English / other |
| Category | Required | Use playbook categories A–L |
| Classification_Confidence | Required | High / Medium / Low |
| Intent_Summary | Required | Neutral factual summary |
| Questions_Objections | Optional | Separate questions from assumptions |
| Risk_Flags | Required | None / Commercial / Legal / Safety / Privacy / Complaint / Other |
| Recommended_Next_Action | Required | One concrete action |
| Draft_Reply | Optional | Clearly marked not approved |
| Draft_Version | Optional | Version or timestamp |
| Founder_Decision | Required | Pending / Approved for manual reply / Rejected / Needs decision |
| Decision_Date | Optional | Only when a real decision is made |
| Actual_Replied_At | Optional | Must remain blank until actually sent |
| Actual_Outcome | Optional | Evidence-backed only |
| Follow_Up_Permission | Required | Unknown / Approved once / Not approved / Do not contact |
| DNC_Status | Required | No / Yes; opt-out overrides all other statuses |
| Source_or_Audit_Note | Optional | Brief provenance and changes |
| Owner_Next_Action | Required | Person responsible and next step |

## Allowed categories
Positive interest; Information request; Commercial terms; Operational question; Referral; Objection; Not interested; Opt-out; Invalid channel; Negotiation; Legal/safety/privacy escalation; Unclear.

## Data-quality rules
- Do not mark a message as sent when a draft is merely approved.
- Do not interpret silence as interest.
- Do not schedule a follow-up unless separately approved.
- Do not contact after an opt-out; DNC status takes precedence over all other statuses.
- Record the exact approved version and the actual action separately.
