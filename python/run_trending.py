#!/usr/bin/env python3
"""Fetch a small China hot-search snapshot (Weibo + Baidu, top 5 each)."""

from common import print_items, run_actor

ACTOR = "alexsyin/china-trending-topics"

# Typical cost: 10 topics * $0.001 + $0.00005 start ≈ $0.01
INPUT = {
    "platforms": ["weibo", "baidu"],
    "maxPerPlatform": 5,
    "onlyNew": False,
}


def main() -> None:
    items = run_actor(ACTOR, INPUT)
    print_items(items)


if __name__ == "__main__":
    main()
