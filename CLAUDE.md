# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A personal tech-newsletter aggregator with a deliberate split of responsibilities:

- **`files/digest.py`** is a thin RSS fetcher. It has *no* LLM call, *no* email, *no* SMTP, and no API key. It only parses feeds, filters by a time window, cleans summaries, and prints a markdown listing to stdout (status lines go to stderr).
- **Claude Code itself is the summarizer.** The ranking, grouping, and prose are produced in-conversation by following the `newsletter-digest` skill at `.claude/skills/newsletter-digest/SKILL.md`. There is no API key to manage by design — this is the intended architecture, not a missing feature.

So the "pipeline" is: `digest.py` (data) → Claude Code reading stdout → ranked digest written per the skill's rules. When changing behavior, decide which half owns it: fetching/filtering logic lives in `digest.py`; ranking priorities, output format, and reader profile live in the skill's `SKILL.md`.

The fetcher and its config live under `files/`; the editorial skill lives under `.claude/skills/newsletter-digest/`.

## Commands

Run everything from `files/`:

```bash
cd "files"
source .venv/bin/activate

python digest.py                 # last 24h, all feeds (max 120 items)
python digest.py --hours 48      # widen window after a missed day
python digest.py --max-items 60  # tighter cap
```

First-time setup:

```bash
cd "files"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Headless / scheduled run (Claude Code does the summarizing non-interactively):

```bash
cd "files"
claude -p "run my newsletter digest"
```

There is no test suite, linter, or build step.

## Producing a digest

When the user says "run my digest" / "newsletter digest" / "today's tech roundup", the `newsletter-digest` skill (`.claude/skills/newsletter-digest/SKILL.md`) applies. The flow: run `python digest.py --hours 24`, read the stdout listing, then write the digest following the skill's reader profile, priority order, output format, and style rules. Treat the skill as the source of truth for all editorial decisions.

## Key implementation notes

- `digest.py` sets `SSL_CERT_FILE` / `REQUESTS_CA_BUNDLE` to `certifi.where()` **before** importing `feedparser`, because macOS Python builds often ship without a default CA bundle and HTTPS RSS fetches fail otherwise. Keep the `certifi` setup above the `feedparser`/`yaml` imports (the `# noqa: E402` comments mark this intentional ordering).
- Feeds are configured in `files/feeds.yaml`. Each entry is `name` / `url` / `category` (ai|engineering|product|strategy|daily|community). `category` is reference metadata only — ranking happens in the skill's `SKILL.md`, not from the category field.
- A feed that fails to parse is logged to stderr and skipped; one bad feed never aborts the run.
- Activating the venv is required because the deps (`feedparser`, `PyYAML`, `certifi`) are installed there, not globally.
