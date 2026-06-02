# Newsletter Digest

Daily tech newsletter aggregator. Fetches RSS, then Claude Code ranks and summarizes in the conversation.

No API key. No email. No SMTP. Just a thin fetcher and a `SKILL.md`.

## How it works

The repo is deliberately split in two halves:

- `files/digest.py` is a thin RSS fetcher: it parses feeds, filters by a time window, and prints a markdown listing to stdout. No LLM, no email, no API key.
- `.claude/skills/newsletter-digest/SKILL.md` is the editorial brain: Claude Code auto-discovers this skill, reads the fetcher's output, and produces the ranked digest in-conversation, following the reader profile, priority order, and output format defined there.

So the pipeline is: `digest.py` (data) → Claude Code reading stdout → ranked digest written per the skill's `SKILL.md`.

## Setup (one-time)

Clone the repo, then from the `files/` directory:

```bash
cd newsletter-digest/files
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The `.venv/` is gitignored, so each clone builds its own.

## Running

In Claude Code, opened anywhere inside the cloned repo, say "run my digest" (or "newsletter digest", "today's tech roundup"). The `newsletter-digest` skill is auto-discovered from `.claude/skills/` and will:

1. Run `python digest.py --hours 24`
2. Read the items from stdout
3. Produce a ranked digest in the conversation

To run the fetcher standalone:

```bash
source .venv/bin/activate
python digest.py --hours 24      # default
python digest.py --hours 48      # after a missed day
python digest.py --max-items 60  # tighter cap
```

## Make it yours

This started as one person's digest, so the defaults reflect that. To adapt it:

- **Reader profile, priorities, output format**: edit `.claude/skills/newsletter-digest/SKILL.md`. The "Reader profile" and "Priorities" sections decide what gets ranked highest and how the prose reads — rewrite them for yourself or your team.
- **Feeds**: edit `feeds.yaml`. Each entry is `name` / `url` / `category`. Add or remove sources freely; they're picked up on the next run.

## Headless / scheduled

```bash
cd newsletter-digest/files
claude -p "run my newsletter digest"
```

Wire that into launchd or cron if you want it daily.

## Files

```
newsletter-digest/
├── CLAUDE.md                 # guidance for Claude Code working in this repo
├── .claude/skills/newsletter-digest/
│   └── SKILL.md              # the auto-discovered skill: how to rank + write the digest
└── files/
    ├── digest.py             # RSS fetcher (no LLM, no email)
    ├── feeds.yaml            # RSS sources
    ├── requirements.txt      # feedparser + PyYAML + certifi
    └── README.md
```
