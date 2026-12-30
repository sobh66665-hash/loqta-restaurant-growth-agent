# Loqta — Email Marketing Operating System

**Status:** Design and draft workflow only. No campaign sender, mailbox sync, or scheduled automation is connected.
**Scope:** Loqta Main only — Egypt-first restaurant/seller acquisition and consent-based customer communications. Loqta Modah is excluded.
**Owner:** Founder; operational coordination may be delegated within the approved campaign scope.

## 1. Purpose and campaign lanes

| Lane | Audience | Objective | Allowed content |
|---|---|---|---|
| Seller acquisition | Verified restaurant/café/bakery business contacts | Invite a conversation about a possible Loqta pilot | Early-stage concept, discovery call request, verified operating facts |
| Seller onboarding nurture | Sellers who explicitly request details or agree to receive follow-up | Explain listing process and collect unanswered questions | Approved process information only; no invented readiness or promises |
| Customer newsletter | Customers who explicitly opt in | Share platform news, new participating sellers and offers when verified | Only real, current offers and available features |
| Service email | Existing opted-in/registered users where applicable | Account, order or service notices | Necessary factual service information; not promotional copy |

Do not merge the seller prospect list with customer subscribers. Keep audience purpose, consent/source, and opt-out state separate.

## 2. Functional modules

1. **Audience & consent registry:** audience type, business/contact identity, source URL, collection date, consent basis, preferred language, area, segment, status, unsubscribe timestamp, and do-not-contact flag.
2. **Segmentation:** seller type, district, branch/group, lead stage, customer interest/category, and language. Never segment on sensitive personal traits.
3. **Campaign builder:** campaign objective, audience, subject, preheader, body, CTA, sender identity, schedule proposal, offer validity, source-backed claims, and draft version.
4. **Template library:** seller invitation, requested-information follow-up, meeting recap, seller onboarding education, opted-in customer digest, new-seller announcement, and offer announcement.
5. **Approval queue:** exact audience, recipient count, subject/body version, CTA, claims, offer terms, schedule, sender, and exclusions presented together for founder approval.
6. **Delivery adapter (future):** provider abstraction; sender identity verification; rate limits; bounce and complaint handling; idempotency; suppression-list enforcement. Do not use the one-off Gmail connectivity-test workflow for campaigns.
7. **Response & suppression manager:** replies classified for human review; unsubscribe, complaint, invalid address, and do-not-contact immediately suppress future campaigns.
8. **Analytics:** eligible audience, delivered, bounced, unique clicks, replies, meetings, qualified seller conversations, opt-outs, complaints, and conversions, with denominators and campaign IDs.

## 3. Mandatory campaign flow

`Research → Verify → Segment → Draft → Compliance Check → Founder Approval → Test Send → Approved Batch → Monitor → Report`

- Default status is `DRAFT`; no message is sent from a draft or an approval record alone.
- Approval binds to an exact content hash/version, audience snapshot, sender, schedule, and offer terms.
- Any material edit or audience/offer/sender change invalidates approval.
- A small internal test send must be approved separately and must not include prospects.
- Campaign sends remain disabled until a dedicated provider, consent evidence, suppression handling, and delivery tests are verified.

## 4. Follow-up cadence

- Seller invitation: one initial message; at most one respectful follow-up after 5–7 business days only if the contact is eligible and has not opted out.
- No response after the follow-up: close the sequence; do not keep chasing.
- Customer newsletter: only at the cadence explicitly disclosed at opt-in; start conservatively (e.g. monthly) and monitor complaints.
- Offers: send only while the offer is current and the seller/availability is confirmed.

## 5. Content guardrails

- Loqta is early-stage unless the founder verifies a changed status. Do not imply live availability, active users, proven demand, guaranteed sales, or guaranteed waste reduction.
- Never invent participating restaurants, prices, discounts, stock, results, or launch dates.
- Seller commercial terms must come from the approved commercial decision register.
- Use official business channels and minimum necessary professional data.
- Include clear sender identity, business contact route, and a one-step unsubscribe for promotional mail.
- Respect applicable Egyptian law, recipient-country rules, and provider policies; obtain qualified legal review where needed.

## 6. Core KPIs

Report per campaign and segment: eligible audience, consent coverage, delivered rate, hard-bounce rate, complaint rate, unsubscribe rate, unique click rate, reply rate, qualified conversations, meetings, pilot discussions, and cost per qualified conversation. Never report opens as the sole success metric.

## 7. Initial campaign backlog

| Priority | Campaign | Trigger | State |
|---|---|---|---|
| P1 | Restaurant discovery invitation | Lead becomes source-verified and qualified | Draft-only |
| P1 | Requested details follow-up | Restaurant asks for more information | Draft-only |
| P2 | Seller onboarding explainer | Seller explicitly asks to receive it | Draft-only |
| P2 | Customer opt-in welcome | Verified opt-in event exists | Not implemented |
| P3 | New seller / offer digest | Verified listing and customer opt-in exist | Not implemented |

## 8. Acceptance checklist

- Audience purpose and consent source are recorded.
- DNC and unsubscribe suppression is checked before every send.
- Duplicate recipient prevention and idempotency are tested.
- Exact content and audience are approval-bound.
- Bounce, complaint, unsubscribe, and reply events are recorded.
- No secrets or personal data are committed to Git.
- Test mode cannot reach real prospect lists.
- Campaign delivery is not enabled by the connectivity-test workflow.

**Current implementation truth:** This document defines the module and controls. It does not connect an email provider, create a running agent, or send messages.
