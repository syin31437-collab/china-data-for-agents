#!/usr/bin/env python3
"""Fetch a few Eastmoney Guba posts and official announcements for two A-share tickers."""

from common import print_items, run_actor

ACTOR = "alexsyin/guba-scraper"

# Typical cost: 2 stocks * (3 posts * $0.003 + 3 announcements * $0.001) + start ≈ $0.024
INPUT = {
    "stockCodes": ["600519", "000001"],
    "mode": "both",
    "maxItems": 3,
    "includeFullText": True,
    "onlyNew": False,
}


def main() -> None:
    items = run_actor(ACTOR, INPUT)
    print_items(items)


if __name__ == "__main__":
    main()
