---
name: newsletter-digest
description: Fetches the last 24 hours of items from a curated list of tech newsletters and Hacker News, then writes a ranked digest in the conversation. No external API call, no email. Use when the user says "run my digest", "newsletter digest", "today's tech roundup", or "what's in my newsletters today".
---

# Newsletter Digest

Pulls last 24h of items from RSS feeds, ranks and summarizes them in the conversation. The fetcher (`files/digest.py`) only produces data; this skill is the editorial source of truth for ranking and prose.

## When to use

- User says "run my digest", "newsletter digest", "today's tech roundup"
- User asks "what's in my newsletters today"

## How to run

From the repo root, run the fetcher from the `files/` directory (the venv lives there):

```bash
cd files
source .venv/bin/activate
python digest.py --hours 24
```

First-time setup (each clone builds its own venv; `.venv/` is gitignored):

```bash
cd files
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The script prints a markdown listing of items to stdout. Read it, then write the digest in the conversation following the rules below.

## Reader profile

> Customize this section for yourself or your team — it decides what ranks highest and how the prose reads.

A growth lead at a B2B SaaS company who also builds open-source tooling and works on AI agent integrations.

Priorities, in order:
1. AI agents, MCP, agentic tooling, Claude Code, Cursor, Windsurf
2. Async work, team collaboration, Slack/Teams ecosystem
3. SaaS growth, customer success, PLG, retention
4. Dev tooling and engineering practices
5. General tech / business context

## Output format

```markdown
# Today's Digest — {Mon DD, YYYY}

## Top Picks
3-5 most relevant items. For each:
- **[Title](url)** — *Source*. One paragraph that opens with the gist of the item (what it says/announces), then flows into why it matters to her specifically. No TL;DR label, no sub-bullets.

## Worth a Skim
6-10 more items grouped by theme:

### AI & Agents
- **[Title](url)** — *Source*. One short paragraph: what the item says, then its relevance. No TL;DR label, no sub-bullets.

### Engineering
- ...

### Product & Growth
- ...

### Strategy & Industry
- ...

## Skipping
1 line: "X items skipped as off-topic (crypto/gaming/general consumer tech)."
```

## Style rules

- No filler. No "in summary" or "this article discusses". Lead with the substantive claim.
- Each item is one flowing paragraph after the hyperlinked title and source: lead with what the item says, then why it matters to her. No "TL;DR" label, no sub-bullets.
- Functional over fluffy, show the mechanic. No em dashes (use commas).
- If an item appears in multiple feeds, mention once and note the duplicates.
- If nothing is genuinely relevant, say so honestly. Don't pad.

## Adding a feed

Edit `files/feeds.yaml`:

```yaml
- name: Source Name
  url: https://example.com/feed
  category: ai|engineering|product|strategy|daily|community
```

Pick it up on next run.
