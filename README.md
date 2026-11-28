# Weekly TPM RAG Status Tracker

Automated Python script and GitHub Actions workflow that aggregates updates from **Jira**, **Slack**, and **Email (IMAP)** over the past 7 days and uses **Gemini** (`gemini-2.5-flash`) to generate an executive **Red / Amber / Green (RAG)** status report every Friday morning.

## Features
- **Multi-Source Aggregation:** Pulls recent ticket updates (Jira), channel messages (Slack), and inbox threads (IMAP).
- **Executive RAG Summarization:** Formats raw updates into Overall Status, Key Highlights, Blockers & Risks (with owners), and Decisions Needed.
- **Automated Weekly Schedule:** Runs every Friday at **8:00 AM IST (02:30 UTC)** via GitHub Actions and posts the summary directly to the workflow run summary.

## Setup

### 1. Repository Secrets
Add the following secrets under **Settings → Secrets and variables → Actions**:

| Secret | Description |
|---|---|
| `JIRA_BASE_URL` | Your Atlassian base URL (e.g., `https://your-org.atlassian.net`) |
| `JIRA_EMAIL` | Atlassian account email |
| `JIRA_API_TOKEN` | Atlassian API token |
| `JIRA_PROJECT_KEY` | Target Jira project key (e.g., `SRCH`) |
| `SLACK_BOT_TOKEN` | Slack Bot User OAuth Token (`xoxb-...`) |
| `SLACK_CHANNEL_IDS` | Comma-separated Slack channel IDs |
| `IMAP_HOST` | IMAP server host (e.g., `imap.gmail.com`) |
| `EMAIL_USER` | Email address for IMAP login |
| `EMAIL_PASS` | App Password for IMAP login |
| `GEMINI_API_KEY` | Google AI / Gemini API key |

### 2. Local Testing
```bash
pip install requests slack_sdk google-genai
python track_updates.py
