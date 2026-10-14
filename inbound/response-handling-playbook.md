# Loqta Inbound Response Handling Playbook

**Status:** Drafting and triage only. No inbox is connected by this document. No reply is sent automatically.
**Purpose:** Classify restaurant responses, recommend the next action, and prepare a tailored reply for founder approval.

## Operating loop
1. Capture the inbound message exactly as received, including date, channel, business/branch, sender name and role if known, and thread reference.
2. Match it to the lead record; if uncertain, flag for manual matching.
3. Classify the response using the categories below.
4. Extract questions, stated needs, objections, requested information, and any commitments the restaurant appears to expect.
5. Check the approved Loqta facts and commercial decisions. Never invent pricing, commission, discount, pilot duration, launch status, capabilities, delivery, payment, food safety, or performance claims.
6. Draft a reply in the same language and a similar level of formality as the inbound message.
7. Mark the draft PENDING FOUNDER APPROVAL and show the original message, proposed reply, reason, unresolved decisions, and next action.
8. Send nothing. Only a human may send after explicit approval of the exact text, recipient, and channel.
9. Record the actual outcome only after a real human action or a new inbound message confirms it.

## Response categories and handling

### A. Positive interest / asks to discuss
**Signals:** “Interested”, “let's talk”, “send details”, meeting request.
**Action:** Thank them, confirm what details they want, propose a short exploratory conversation only if founder-approved scheduling language is available. Do not imply a pilot is agreed.
**Escalate:** Any request for a quote, terms, or launch date.

### B. Requests for more information
**Signals:** “What is Loqta?”, “How does it work?”, “send a presentation”.
**Action:** Draft a concise explanation using only verified facts: early-stage concept for listing eligible same-day food items at a discount. State clearly if the service is not yet live, unless the founder has since verified otherwise. If a deck or demo does not exist, do not claim one exists.

### C. Asks about price, commission, or who pays for discounts
**Action:** Do not choose or improvise terms. Mark FOUNDER DECISION REQUIRED and prepare a neutral holding reply that says the commercial model is being finalized and will be shared after confirmation, if appropriate.

### D. Operational questions
**Topics:** inventory updates, order confirmation, pickup windows, cancellations, refunds, payment/settlement, delivery, food safety, taxes/invoices, integrations.
**Action:** Answer only if the policy is documented and approved. Otherwise make a list of decisions needed and draft a holding response. Escalate safety, legal, tax, payment, and contractual commitments for expert/founder review.

### E. Not the right person / referral
**Action:** Thank the sender and ask for the appropriate professional contact only if suitable. Do not assume a named person has agreed to be contacted. Update the decision-maker route and evidence source.

### F. Objection / concern
Common themes: no surplus, discount harms brand, operational burden, commission, food quality/safety, customer traffic, payment risk.
**Action:** Identify the exact concern; acknowledge it without arguing; draft a response grounded in approved facts; propose a limited discovery conversation, not a guaranteed result. Record objection theme for product learning.

### G. Not interested / refusal
**Action:** Thank them briefly, close respectfully, set status Closed — Not Interested. No follow-up unless they explicitly invite future contact.

### H. Opt-out / do not contact
**Signals:** “Stop”, “don't contact us again”, equivalent.
**Action:** Mark DO NOT CONTACT immediately across the lead record and relevant lists. No reply is necessary unless a brief confirmation is appropriate and founder-approved. Never include in future outreach batches.

### I. Wrong recipient / wrong address / bounced message
**Action:** Mark the channel invalid, do not repeatedly retry. Verify a public official business channel before any new draft. No sending automatically.

### J. Negotiation / counteroffer / request for commitment
**Action:** Do not accept, reject, or promise anything. Summarize the proposed terms, commercial impact, risks, and decisions needed. Escalate to founder.

### K. Complaint, legal threat, food-safety issue, privacy concern, or press inquiry
**Action:** Stop ordinary sales flow. Preserve the message and metadata, do not speculate or admit liability, and escalate immediately to the founder and appropriate qualified adviser. Do not use a generic sales template.

### L. Unclear, sarcastic, or mixed response
**Action:** Mark Needs Human Review. Do not infer interest. Draft a clarifying question only after founder approval.

## Status model
- New Inbound
- Matched to Lead
- Classified
- Drafting
- Pending Founder Approval
- Approved for Manual Reply
- Replied (only after a human actually sends)
- Waiting for Their Reply
- Meeting Requested
- Commercial Decision Required
- Closed — Not Interested
- Do Not Contact
- Needs Human Review
- Escalated — Legal/Safety/Privacy

Approved for Manual Reply does not mean sent. Only use Replied after confirmation of a real send.

## Reply-draft format
For every inbound response, return:
1. Lead / branch
2. Original message (verbatim; protect personal data and limit access)
3. Category and confidence
4. What they are asking / key objection
5. Recommended next action
6. Draft reply (same language as sender)
7. Unresolved founder decisions
8. Risk flags
9. Approval status: Pending Founder Approval
10. Do-not-contact / opt-out check
11. Record update proposal

## Tone rules
- Respectful, concise, clear, and human; no pressure or false urgency.
- Never promise revenue, sales volume, waste reduction, demand, or launch dates.
- Never imply a pilot, meeting, price, discount, or partnership is confirmed before explicit agreement.
- Never fabricate social proof, active users, restaurant partners, or product capabilities.
- Do not argue with a refusal or continue after opt-out.
- Match Arabic/English based on the sender; use Egyptian Arabic only when appropriate to the relationship and channel.

## Learning loop
Track category, outcome, response time, recurring objections, requested information, meeting outcomes, and reasons for refusal. Summarize patterns weekly; do not treat a small sample as statistically representative.

## Automation boundary
This playbook does not connect or monitor email, WhatsApp, LinkedIn, or social inboxes. A live inbound automation requires an explicitly connected channel, permissioned access, secure handling, testing, and a hard rule that all outbound replies remain blocked until founder approval.
