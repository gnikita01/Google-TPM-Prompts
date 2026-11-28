import os
import imaplib
import email
from email.header import decode_header
from datetime import datetime, timedelta, timezone
from dataclasses import dataclass
from typing import List

import requests
from requests.auth import HTTPBasicAuth
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from google import genai
from google.genai import types


@dataclass
class UpdateItem:
    source: str
    title: str
    author: str
    timestamp: str
    summary: str


def fetch_jira_updates(hours: int = 168) -> List[UpdateItem]:
    """Fetch Jira issues updated in the last N hours using JQL."""
    base_url = os.environ["JIRA_BASE_URL"].rstrip("/")
    auth = HTTPBasicAuth(os.environ["JIRA_EMAIL"], os.environ["JIRA_API_TOKEN"])
    project = os.environ["JIRA_PROJECT_KEY"]

    jql = f'project = "{project}" AND updated >= "-{hours}h" ORDER BY updated DESC'
    url = f"{base_url}/rest/api/3/search/jql"
    params = {"jql": jql, "fields": "summary,status,assignee,updated", "maxResults": 50}

    resp = requests.get(url, auth=auth, params=params, timeout=15)
    resp.raise_for_status()

    updates = []
    for issue in resp.json().get("issues", []):
        fields = issue["fields"]
        assignee = (fields.get("assignee") or {}).get("displayName", "Unassigned")
        status = fields["status"]["name"]
        updates.append(
            UpdateItem(
                source="Jira",
                title=f"[{issue['key']}] {fields['summary']}",
                author=assignee,
                timestamp=fields["updated"],
                summary=f"Status: {status}",
            )
        )
    return updates


def fetch_slack_updates(hours: int = 168) -> List[UpdateItem]:
    """Fetch messages from specified Slack channels in the last N hours."""
    client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])
    channel_ids = [c.strip() for c in os.environ["SLACK_CHANNEL_IDS"].split(",") if c.strip()]
    oldest_ts = (datetime.now(timezone.utc) - timedelta(hours=hours)).timestamp()

    updates = []
    for channel_id in channel_ids:
        try:
            resp = client.conversations_history(
                channel=channel_id, oldest=str(oldest_ts), limit=50
            )
            for msg in resp.get("messages", []):
                if msg.get("subtype"):  # Skip join/leave system messages
                    continue
                ts = datetime.fromtimestamp(float(msg["ts"]), tz=timezone.utc).isoformat()
                updates.append(
                    UpdateItem(
                        source="Slack",
                        title=f"Channel {channel_id}",
                        author=msg.get("user", "bot"),
                        timestamp=ts,
                        summary=msg.get("text", "")[:200],
                    )
                )
        except SlackApiError as e:
            print(f"Slack error for {channel_id}: {e.response['error']}")
    return updates


def fetch_email_updates(hours: int = 168) -> List[UpdateItem]:
    """Fetch recent emails via IMAP."""
    host = os.environ["IMAP_HOST"]
    user = os.environ["EMAIL_USER"]
    password = os.environ["EMAIL_PASS"]

    since_date = (datetime.now(timezone.utc) - timedelta(hours=hours)).strftime("%d-%b-%Y")
    updates = []

    with imaplib.IMAP4_SSL(host) as mail:
        mail.login(user, password)
        mail.select("INBOX")
        _, data = mail.search(None, f'(SINCE "{since_date}")')

        for msg_id in data[0].split()[-30:]:  # Cap to latest 30 for speed
            _, msg_data = mail.fetch(msg_id, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])

            raw_subj, enc = decode_header(msg["Subject"] or "")[0]
            subject = (
                raw_subj.decode(enc or "utf-8", errors="replace")
                if isinstance(raw_subj, bytes)
                else raw_subj
            )

            updates.append(
                UpdateItem(
                    source="Email",
                    title=subject,
                    author=msg.get("From", "Unknown"),
                    timestamp=msg.get("Date", ""),
                    summary="New email received",
                )
            )
    return updates


def summarize_to_rag(updates: List[UpdateItem]) -> str:
    """Format normalized updates into an executive RAG status report using Gemini."""
    if not updates:
        return "🟢 **GREEN** — No new updates recorded in the last 7 days."

    formatted_items = "\n".join(
        f"- [{item.source}] {item.title} (By: {item.author} | {item.timestamp}): {item.summary}"
        for item in updates
    )

    system_instruction = (
        "You are a Staff Technical Program Manager. Analyze the raw updates from Jira, "
        "Slack, and Email and produce a concise executive RAG status report.\n\n"
        "Output format:\n"
        "1. **Overall Status**: 🟢 GREEN, 🟡 AMBER, or 🔴 RED with a 1-sentence rationale.\n"
        "2. **Key Highlights**: Max 3 bullets of meaningful progress.\n"
        "3. **Blockers & Risks**: Bullet list with owner (or flag 'Owner Missing').\n"
        "4. **Decisions Needed**: Exact asks for leadership, or 'None'."
    )

    client = genai.Client()  # Reads GEMINI_API_KEY from environment
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Here are the updates from the last 7 days:\n\n{formatted_items}",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.2,
        ),
    )
    return response.text


def main():
    all_updates = []
    all_updates.extend(fetch_jira_updates(hours=168))
    all_updates.extend(fetch_slack_updates(hours=168))
    all_updates.extend(fetch_email_updates(hours=168))

    print(f"## Weekly RAG Status ({len(all_updates)} updates)\n")
