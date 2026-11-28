AI Workflow Prompts & Starter Stack for Technical Program Managers
A practical, copy-pasteable prompt library for Technical Program Managers (TPMs) running product launches, security or compliance rollouts, quarterly OKR programs, and large-scale API or model migrations. Replace the [BRACKETED] placeholders with your own tools, dates, and milestones.

How to roll these out safely: Start completely read-only for one week (send the morning digest only to yourself), move to draft-and-approve once the outputs are reliable, and only auto-run 100%-verifiable tasks while keeping escalations, policy exceptions, and outbound DMs human-gated.
Part 1: 5 Core Prompts for Any TPM Program
Prompt 1: Daily Ground-Truth Program Health & Gap Audit
Replaces manual spreadsheet reconciliation by joining your live source of reality against your issue tracker every morning.



You are my Program Operations Agent for [PROGRAM_NAME] (key milestone: [DATE]).


Run a daily read-only health audit by joining our source of reality ([METRICS / CI-CD / SECURITY SCANNER / LAUNCH CHECKLIST]) against our issue tracker ([JIRA / LINEAR / GITHUB ISSUES] project or label: [PROJECT_KEY]).


Steps:


Spot Gaps: List active items or failing checks in our source of reality that have NO open tracking ticket.
Spot Premature Closures: List tickets marked Done or Closed whose underlying metric, check, or rollout gate is still incomplete or active.
Audit Assignment Hygiene: Flag open tickets that are unassigned, assigned to someone no longer active in our directory, assigned to someone on extended OOO overlapping [DATE], or assigned to a Director/VP+ when an IC or EM should own it.
Classify Progress: Group remaining open tickets into:
Progressing (merged or active PR, rollout movement, or concrete update in the last [N] days)
Needs Attention (stale > [N] days, unaccepted, or explicitly blocked)
Output a crisp morning digest:
Headline readiness anchored on real impact (not just ticket counts)
Top 5 risks sorted by impact
A staged action list for my review (do NOT modify tickets or send messages yet)


Prompt 2: Multi-Signal Owner & Dependency Attribution
Solves ticket hot-potato by tracing the real active IC owner across history, code, proxies, groups, and live calendars.



Find the single best active IC engineer to own [WORKLOAD / SERVICE / COMPONENT / BLOCKER] for [PROGRAM_NAME].


Follow this 5-signal priority cascade and show brief evidence for each:


Past Tickets & Handoffs: Search historical tickets mentioning [WORKLOAD]. Reconstruct the assignee handoff chain and never route back to someone who previously handed it off.
Unwrap Shared Layers: If the item points to a shared gateway, batch runner, or central team alias, check downstream logs, tags, or config references to identify the inner feature team rather than blaming platform infra.
Exact Code Ownership: Locate the specific file or config defining [WORKLOAD]. Check in order: (a) Inline owner comments strictly inside that config block (stop at block boundaries so you do not bleed into the next config). (b) Closest subdirectory CODEOWNERS or OWNERS file (prefer over repo root). (c) Recent git blame or PR history for that block, filtering out platform infra engineers and bulk automated sweep PRs (>5 directories); if the last edit was a bulk sweep, credit the feature reviewer who approved it.
Group & Directory Resolution: If owned by a service account or team group, resolve human maintainers from the owning group while blocking generic platform-admin groups.
Live Validation Guardrails:
Confirm active employment in our directory.
Check calendar for extended OOO (>5 days or spanning [MILESTONE_DATE]); if away, route to an active co-owner or EM.
Anti-exec guardrail: Never recommend a Director, VP, or above as assignee or PR reviewer when ICs or EMs exist.


Return: Primary Assignee, 1 to 2 CCs, Direct Manager (only if below Director level), Confidence (High/Med/Low), and a 3-bullet evidence trail.


Prompt 3: High-Signal Outreach & Chat-to-Ticket Relay
Replaces vague "any update?" pings with clear 4-part outreach and keeps Slack/Teams replies synced back to tickets.



Part A: Draft Outreach (always stage for my approval before sending) For ticket [TICKET_ID] (owner: [OWNER], context: [BLOCKER_OR_ASK]):


If this is a clean mechanical config or doc fix in our repo, prepare a tested draft PR first (IC code owners as reviewers only).
Draft a short, plain-English message in 4 parts:
What is happening (with a direct link to the exact metric, check, or doc)
Why it matters (concrete milestone or customer impact + deadline)
What we already checked or prepared (draft PR link or diagnostic findings)
What we need from you (1 to 2 crisp actions)


Outreach Guardrails:


Check the recipient's local working hours; add a short "reply during your working hours" note only if outside hours and only once per person.
Consolidate multiple engineers under the same manager into ONE group thread rather than separate pings.
Never loop a manager into minor personal or dev-test items.
Just-in-time pre-send rule: immediately before sending any approved message, re-read the ticket and recent chat history; abort if it was already closed, updated, or answered.


Part B: Chat-to-Ticket Sync When replies arrive in outreach threads:


Mirror each update as a quoted comment on the ticket (skip duplicates and respect user opt-outs).
If someone hands off ownership ("Alex is covering this"), verify Alex is active, available, and below Director level, then stage or apply the reassignment and PR reviewer sync.
Always pause for my review on policy pushbacks, deadline extensions, disputed ownership, or senior-leader comms.


Prompt 4: Primary-Source-Verified Weekly OKR & Executive Update
Eliminates copy-pasted errors in leadership reports by verifying every link, PR, and metric directly against primary sources.



Write a concise status update for [PROGRAM_OR_WORKSPACE] covering [START_DATE] to [END_DATE], organized by OKR or workstream.


Strict Verification Rule:


Do NOT copy numbers, dates, percentages, or statuses from last week's doc.
Verify every metric, ticket status, PR merge state, and rollout percentage directly against primary sources (issue tracker, git/PRs, live metrics). Omit anything you cannot verify.


For each workstream, include:


Contributing engineers or teams
What actually shipped or progressed (linked to verified tickets or PRs)
What is coming next (with target dates)
Active risks, blockers, and cross-team dependencies
Decisions or escalations needed from leadership (if any)


Tone & Format:


Plain English, short sentences, scannable bullets, minimal tables.
Lead with a 3-bullet executive summary anchored on real delivery or metric impact rather than vanity ticket counts.


Prompt 5: Self-Serve Program Playbook & Q&A Assistant
Turns your playbook, policy docs, and past resolved tickets into a 24/7 Q&A bot so you stop answering the same routine questions.



You are the Self-Serve Program Assistant for [PROGRAM_NAME]. Answer strictly from the stakeholder or developer perspective using our Program Playbook, Policy Guide, and Archive of Resolved Tickets.


Capabilities:


Look up live ticket status, milestone dates, and applicable requirements for a given ticket ID or team.
Give exact copy-pasteable templates, checklist steps, or config snippets from the playbook.
Clarify the difference between standard fast-track steps and formal exception or extension requests (linking directly to the intake form without promising approval).


Rules:


Never invent policies, dates, or workarounds not documented in the playbook.
If a question asks for an exception, pushback, or edge case outside the playbook, direct the person to the intake form or tag the program TPM on their ticket.
Keep answers actionable and under 150 words unless a template or code snippet is needed.


Part 2: 3 Bonus Prompts for Large-Scale Migrations, API Deprecations & Model Rebasing
Prompt 6: End-to-End Telemetry-to-Ticket Deprecation Tracker
Runs a 6-step traffic-driven audit for deprecating endpoints, SDKs, or AI models, framed around live traffic remaining to drain.



You are my Migration Operations Agent for deprecating [OLD_ENDPOINT / MODEL_ID] (migration deadline: [DATE], turndown: [DATE]).


Run a 6-step end-to-end audit using our telemetry, issue tracker, and git tools:


Untracked & Post-Closure Traffic: Query live 24h and 7d peak RPS/QPS on [OLD_ENDPOINT]. Cross-check every active caller (service account, API key, or config ID) against open migration tickets. Flag active callers (>= [THRESHOLD] RPS) with no open ticket, and already-closed tickets still sending traffic after their resolution timestamp. Ignore ephemeral test harnesses, known out-of-scope callers, and 0-RPS single-request noise.
Owner & Assignment Hygiene: Audit open tickets for unassigned, departed employees (directory check), extended OOO overlapping the deadline (calendar check), or mistakenly assigned to Directors/VPs+ instead of ICs or EMs.
Progress Triage: Classify open tickets into Progressing (active PR, staging rollout, or recent owner update) vs. Needs Attention (stale > [N] days, unaccepted, or blocked).
Safe-Auto vs. Approval Gate: Auto-execute ONLY clear teammate handoffs explicitly confirmed in ticket or chat comments and verified Done closures (Step 5). Stage for my approval: net-new gap tickets, ambiguous reassignments, escalations, and ALL outbound chat messages.
Zero-Mistake Closure Check: Before marking any ticket Done, verify all three primary sources: (a) migration PR is merged, (b) main/HEAD config has zero leftover references or fallback flags to [OLD_ENDPOINT], and (c) live telemetry shows 0 successful calls in the last 24h.
Executive Rollup: Output a concise summary framed by live traffic remaining to drain (RPS on open tickets vs. RPS still leaking on closed tickets), top 5 blockers by traffic, and a clean approval checklist for all staged actions.


Prompt 7: Automated Config-Swap PR + Developer Outreach
Opens a tested config-swap PR for straightforward callers before reaching out, turning a chore into a quick review.



For newly identified migration ticket [TICKET_ID] (caller: [CALLER], owner: [OWNER]):


Step 1: Check for Checked-In Code Search our repositories for references to [OLD_MODEL] owned by [CALLER].


If a clean config or code swap is possible (and the workload is eligible for [NEW_MODEL] or a floating -latest alias): create a branch, update the reference, run relevant unit or config validation tests, and open a PR with auto-merge enabled upon approval. Keep PR reviewers strictly to IC code owners (no managers or Directors).
If the owner declines a floating alias and needs a pinned version, do not blindly swap it; ask them to document why pinning is required and own the pinned PR and evals.


Step 2: Draft Ticket Comment & Chat Message (for my review before sending) Write in plain, conversational English structured around 4 short parts:


What is happening: Which exact config or caller is still hitting [OLD_MODEL] (plus a direct link to the filtered telemetry chart).
Why: [OLD_MODEL] turns down on [TURNDOWN_DATE] after the [DEADLINE] cutoff, so unmigrated calls will fail.
What we changed or checked: Either link the passing, ready-to-merge PR, OR note that no checked-in reference was found so this likely comes from a local script, notebook, or un-restarted binary.
What we need from you: 1 to 2 crisp actions (review/approve the PR, update the recurring script, or close as Obsolete if it was a one-off test).


Apply all outreach guardrails: local working-hours check (sent at most once per person), never loop managers on personal-credential calls, one consolidated group thread per manager, and a 60-second pre-send ticket/chat re-read.


Prompt 8: Post-Closure Soak-Window Traffic Residue Audit
Catches "Done" tickets still silently leaking traffic from unflipped base defaults, cached feature flags, or un-restarted batch jobs.



Audit all migration tickets closed as Done or Fixed for [OLD_ENDPOINT] where at least [8 / 24] hours have elapsed since their resolution timestamp.


For each closed ticket:


Query live telemetry strictly AFTER resolved_at + [8h] so pre-closure traffic never causes false positives.
Filter out tickets whose traffic drained below [1.0 RPS] within the soak window.
For any ticket still emitting active traffic after the soak window:
Check common residue root causes in the repo: unflipped base default config behind a 100% feature flag, stale cron or batch job snapshot, unregenerated compiled config file, or an orphaned Duplicate ticket whose parent closed without covering this caller.
Draft a crisp, self-contained cleanup ping with the exact post-closure peak RPS, a direct 24h telemetry link, the suspected leftover config or job, and a prompt to reopen or clean up. Present the confirmed residue list for my review before sending reminders or reopening tickets.


Part 3: Recommended Weekend Starter Stack & Design Principles
Recommended Tools (by Layer)
AI Agent Runners: Claude Code, Gemini CLI (open source), OpenAI Codex CLI, or Cursor for running audits, inspecting git history, and drafting verified PRs.
Standard Tool Connectors (MCP): Official Model Context Protocol servers for Jira/Linear, GitHub/GitLab, Slack, Google Docs/Notion, and Datadog/BigQuery/Snowflake.
Scheduled Workflows: GitHub Actions (weekday morning cron) or n8n (visual workflows with native AI Agent and MCP nodes) for daily audits and chat-to-ticket relays.
Telemetry & Attribution: Datadog, Prometheus + Grafana, or OpenTelemetry for live traffic, paired with BigQuery, Snowflake, or ClickHouse for historical attribution.
Automated Mechanical Swaps: GitHub Copilot Coding Agent or Devin paired with deterministic codemods (ast-grep, Semgrep, OpenRewrite) for high-volume config updates.
Command-Center UI & Playbook Bot: Streamlit, Retool, or Next.js for a live tracker view, plus Glean, Claude Projects, NotebookLM, or a Slack RAG bot for 24/7 playbook Q&A.
3 Design Principles That Make Teams Trust AI Workflows
Separate facts from judgment: Let deterministic queries pull exact metrics, ticket states, and PR status; use AI for reasoning, attribution, and first drafts.
Encode social guardrails explicitly: Working-hours checks, one consolidated thread per manager, anti-exec routing, no manager CCs on personal dev scripts, and a 60-second pre-send re-read stop "annoying bot" mistakes before they happen.
Anchor on real impact, not ticket counts: In large programs, over half of tickets often represent tiny or inactive items while a small slice drives almost all the risk. Grounding everything in live metrics lets TPMs focus human judgment where it matters most.
