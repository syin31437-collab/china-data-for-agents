#!/usr/bin/env python3
"""Search public Weibo posts for one keyword. Comments stay off to keep the bill small."""

from common import print_items, run_actor

ACTOR = "alexsyin/weibo-scraper"

# Typical cost: up to 8 posts * $0.003 ≈ $0.02 (no comments)
INPUT = {
    "searchQueries": ["华为"],
    "maxPosts": 8,
    "includeComments": False,
    "fetchFullText": True,
    "onlyNew": False,
}


def main() -> None:
    items = run_actor(ACTOR, INPUT)
    print_items(items, limit=8)


if __name__ == "__main__":
    main()
