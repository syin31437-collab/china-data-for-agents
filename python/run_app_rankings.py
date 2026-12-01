#!/usr/bin/env python3
"""Fetch a small Apple CN + TapTap + Xiaomi ranking snapshot."""

from common import print_items, run_actor

ACTOR = "alexsyin/china-app-rankings"

# Typical cost: 5 charts * 5 rows * $0.001 + $0.00005 start ≈ $0.025
INPUT = {
    "sources": ["apple", "taptap", "xiaomi"],
    "appleCharts": ["free", "grossing"],
    "taptapCharts": ["hot", "new"],
    "xiaomiCategories": ["overall"],
    "maxPerChart": 5,
    "enrichDetails": False,
    "trackRankChange": True,
    "memoryName": "examples-repo-demo",
    "useProxy": "never",
}


def main() -> None:
    items = run_actor(ACTOR, INPUT)
    print_items(items)


if __name__ == "__main__":
    main()
