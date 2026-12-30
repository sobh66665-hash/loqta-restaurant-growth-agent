# Loqta agent email connectivity test

This is a **one-time, fixed-recipient connectivity test**, not a general outreach
sender. It can only be started manually with GitHub Actions `workflow_dispatch`.
It sends one test message to `Sobh66665@yahoo.com`; it does not read lead records,
send to restaurants, or accept arbitrary recipients or message text.

## One-time repository setup

Add these GitHub Actions repository secrets under **Settings → Secrets and variables
→ Actions → New repository secret**:

- `GMAIL_USERNAME`: the authorized Gmail sender address.
- `GMAIL_APP_PASSWORD`: a Google App Password for that Gmail account. Do not use
  the normal account password. Google requires 2-Step Verification for App Passwords.

The sender account must permit SMTP access. Never put either value in source code,
workflow YAML, issues, or logs.

## Run the test

After this change is merged and both secrets are configured:

1. Open **Actions → Loqta Agent Email Connectivity Test**.
2. Select **Run workflow** on the `main` branch.

A successful run prints only the fixed recipient and subject. GitHub Actions run
status is the execution evidence; inbox arrival must be confirmed separately.

## Scope and safeguards

- Fixed recipient: `Sobh66665@yahoo.com`.
- Fixed subject and test-only body.
- Manual trigger only; no push, pull-request, schedule, or lead-data trigger.
- No restaurant outreach, bulk email, follow-ups, or arbitrary recipient inputs.
- Credentials are read from GitHub Actions secrets and never printed.
