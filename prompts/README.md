# Agent prompts

Copy-paste these into Claude Code, Cursor, or Claude Desktop after the [Apify MCP server](../mcp/README.md) is connected. Each prompt names the Actor, a small input, and the shape of the write-up you want back.

| Prompt | Actor(s) | Use |
| --- | --- | --- |
| [a-share-retail-sentiment.md](a-share-retail-sentiment.md) | `guba-scraper` | Daily 股吧 + filings digest for a watchlist |
| [app-ranking-change-alert.md](app-ranking-change-alert.md) | `china-app-rankings` | New entries and big rank moves across China app stores |
| [china-morning-trending-brief.md](china-morning-trending-brief.md) | `china-trending-topics` | Morning cross-platform hot-search briefing |
| [weibo-keyword-watch.md](weibo-keyword-watch.md) | `weibo-scraper` | Brand or topic watch with optional comments |

The numeric limits in the prompts are intentionally small so a first trial stays cheap. Raise them once you are happy with the format.
