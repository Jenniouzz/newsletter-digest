# Newsletter Digest

Daily tech newsletter aggregator. Fetches RSS, then Claude Code ranks and summarizes in the conversation.

No API key. No email. No SMTP. Just a thin fetcher and a SKILL.md.

## Setup (one-time)

```bash
cd "~/Personal Projects/newsletter-digest/files"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running

In Claude Code, from this directory, say "run my digest" (or "newsletter digest", "today's tech roundup"). The skill will:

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

## Headless / scheduled

```bash
cd "~/Personal Projects/newsletter-digest/files"
claude -p "run my newsletter digest"
```

Wire that into launchd or cron if you want it daily.

## Adjusting

- **Add/remove feeds**: edit `feeds.yaml`
- **Change priorities or output format**: edit the rules in `SKILL.md`

## Files

```
newsletter-digest/files/
├── SKILL.md          # tells Claude Code how to produce the digest
├── digest.py         # RSS fetcher (no LLM, no email)
├── feeds.yaml        # RSS sources
├── requirements.txt  # feedparser + PyYAML
└── README.md
```
