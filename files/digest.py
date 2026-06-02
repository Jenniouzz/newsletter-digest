#!/usr/bin/env python3
"""
Newsletter Digest — fetcher
---------------------------
Pulls recent items from RSS feeds in feeds.yaml and prints them to stdout
as a markdown listing. No LLM call, no email — Claude Code does the
ranking and summarization in-conversation (see SKILL.md).

Usage:
    python digest.py                  # last 24h, all feeds
    python digest.py --hours 48       # widen the window
    python digest.py --max-items 60   # cap output
"""

import argparse
import os
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import certifi

# macOS Python builds often have no default CA bundle, which breaks RSS over HTTPS.
os.environ.setdefault("SSL_CERT_FILE", certifi.where())
os.environ.setdefault("REQUESTS_CA_BUNDLE", certifi.where())

import feedparser  # noqa: E402  (import after SSL_CERT_FILE is set)
import yaml  # noqa: E402

ROOT = Path(__file__).parent


def fetch_feeds(feeds_config: list, hours: int) -> list[dict]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    items = []
    for feed in feeds_config:
        name = feed["name"]
        url = feed["url"]
        try:
            parsed = feedparser.parse(url)
            if parsed.bozo and not parsed.entries:
                print(f"  ! {name}: parse failed ({parsed.bozo_exception})", file=sys.stderr)
                continue
            count = 0
            for entry in parsed.entries:
                published = _entry_datetime(entry)
                if published and published < cutoff:
                    continue
                items.append({
                    "source": name,
                    "category": feed.get("category", "general"),
                    "title": entry.get("title", "").strip(),
                    "url": entry.get("link", ""),
                    "summary": _clean_summary(entry.get("summary", "")),
                    "published": published.isoformat() if published else "unknown",
                })
                count += 1
            print(f"  + {name}: {count}", file=sys.stderr)
        except Exception as e:
            print(f"  x {name}: {e}", file=sys.stderr)
    return items


def _entry_datetime(entry) -> datetime | None:
    for key in ("published_parsed", "updated_parsed"):
        t = entry.get(key)
        if t:
            try:
                return datetime(*t[:6], tzinfo=timezone.utc)
            except (TypeError, ValueError):
                continue
    return None


def _clean_summary(html: str, max_chars: int = 400) -> str:
    text = re.sub(r"<[^>]+>", " ", html)
    text = re.sub(r"\s+", " ", text).strip()
    return text[:max_chars]


def main():
    ap = argparse.ArgumentParser(description="Fetch RSS items for the newsletter digest.")
    ap.add_argument("--hours", type=int, default=24, help="Look-back window (default 24)")
    ap.add_argument("--max-items", type=int, default=120, help="Cap on items printed")
    args = ap.parse_args()

    with open(ROOT / "feeds.yaml") as f:
        config = yaml.safe_load(f)

    print(f"--> fetching last {args.hours}h from {len(config['feeds'])} feeds", file=sys.stderr)
    items = fetch_feeds(config["feeds"], args.hours)

    items.sort(key=lambda x: x["published"], reverse=True)
    if len(items) > args.max_items:
        items = items[: args.max_items]
        print(f"--> capped to {args.max_items} most recent", file=sys.stderr)

    print(f"--> {len(items)} items\n", file=sys.stderr)

    print(f"# Items from last {args.hours}h ({len(items)} total)\n")
    for it in items:
        print(f"- **[{it['source']}]** {it['title']}")
        print(f"  - {it['url']}")
        if it["summary"]:
            print(f"  - {it['summary']}")
        print()


if __name__ == "__main__":
    main()
