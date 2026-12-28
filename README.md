# Newsletter Digest

A daily tech-news digest that runs inside [Claude Code](https://claude.com/claude-code). Instead of opening a dozen newsletters every morning, you say "run my digest" and get one short, ranked briefing of what was published in the last 24 hours, written for your interests.

## What it does

1. A small Python script pulls the latest items from a list of tech newsletters and Hacker News over RSS.
2. Claude Code reads that list, drops what is off-topic, and ranks the rest against a reader profile you define.
3. It writes the digest straight into the conversation: 3-5 top picks with a paragraph each on what the item says and why it matters to you, then 6-10 more grouped by theme (AI and agents, engineering, product and growth, strategy and industry).

There is no API key, no email, and no server. The script only fetches; Claude Code does the reading and writing.

## What it reads

16 feeds out of the box, all editable in `files/feeds.yaml`:

| Category | Sources |
| --- | --- |
| Daily news | TLDR Tech, TLDR AI, TLDR Web Dev, MIT Technology Review, VentureBeat |
| AI | Import AI, Ben's Bites, The Rundown AI |
| Engineering | The Pragmatic Engineer, Latent Space |
| Product and founders | Lenny's Newsletter, Newcomer |
| Strategy | Stratechery (free), Benedict Evans, Platformer |
| Community | Hacker News front page (200+ points) |

## How it works

The repo is deliberately split in two halves:

- `files/digest.py` is a thin RSS fetcher. It parses the feeds, keeps items inside a time window, and prints a markdown listing. It makes no LLM call.
- `.claude/skills/newsletter-digest/SKILL.md` is the editorial brain. Claude Code discovers this skill automatically, reads the fetcher's output, and writes the digest following the reader profile, priority order, and output format defined there.

So the pipeline is: `digest.py` (data) → Claude Code reads the output → ranked digest written per `SKILL.md`.

## Setup (one-time)

You need Python 3.10+ and Claude Code. Clone the repo, then:

```bash
cd newsletter-digest/files
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

The `.venv/` folder is gitignored, so each clone builds its own.

## Running

Open Claude Code anywhere inside the repo and say "run my digest" (or "newsletter digest", "today's tech roundup"). The skill will:

1. Run `python digest.py --hours 24`
2. Read the items it prints
3. Write the ranked digest in the conversation

To run the fetcher on its own:

```bash
cd newsletter-digest/files
source .venv/bin/activate
python digest.py                 # last 24 hours, up to 120 items
python digest.py --hours 48      # after a missed day
python digest.py --max-items 60  # tighter cap
```

## Make it yours

This started as one person's digest, so the defaults reflect that. To adapt it:

- **Reader profile, priorities, output format**: edit `.claude/skills/newsletter-digest/SKILL.md`. The "Reader profile" and "Priorities" sections decide what ranks highest and how the prose reads.
- **Feeds**: edit `files/feeds.yaml`. Each entry is `name` / `url` / `category`. Add or remove sources freely; they are picked up on the next run.

## Scheduled runs

Claude Code can produce the digest without an interactive session:

```bash
cd newsletter-digest/files
claude -p "run my newsletter digest"
```

Wire that into launchd or cron if you want it daily.

## Files

```
newsletter-digest/
├── README.md
├── CLAUDE.md                 # guidance for Claude Code working in this repo
├── .claude/skills/newsletter-digest/
│   └── SKILL.md              # the skill: how to rank and write the digest
└── files/
    ├── digest.py             # RSS fetcher (no LLM, no email)
    ├── feeds.yaml            # RSS sources
    └── requirements.txt      # feedparser, PyYAML, certifi
```
