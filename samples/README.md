# Sample datasets

These files are **real items** from successful Apify cloud runs of each Actor (29–30 November 2026). They were trimmed so the repository stays small: a few representative rows per Actor, and a handful of long `text` / `description` / comment fields were cut with a trailing `…`.

| File | Actor | What is in the sample |
| --- | --- | --- |
| [china-trending-topics.json](china-trending-topics.json) | `alexsyin/china-trending-topics` | Weibo pinned item plus rank 1 from Weibo, Baidu, Douyin, Zhihu, Bilibili, and Toutiao |
| [weibo-scraper.json](weibo-scraper.json) | `alexsyin/weibo-scraper` | Three keyword-search posts, each with two comments |
| [china-app-rankings.json](china-app-rankings.json) | `alexsyin/china-app-rankings` | Rank 1 from each of the seven default charts (Apple free / paid / grossing, TapTap hot / new / reserve, Xiaomi top) |
| [guba-scraper.json](guba-scraper.json) | `alexsyin/guba-scraper` | One 股吧 post and one official announcement each for 600519 (贵州茅台) and 000001 (平安银行) |

No API token is required to read these files. To fetch a live snapshot, use the scripts in [`../python/`](../python/) or [`../node/`](../node/), or the MCP prompts in [`../prompts/`](../prompts/).

Timestamps are stored as returned by the Actors: `fetched_at` / `fetchedAt` / `scrapedAt` are UTC (`Z`); Weibo `createdAt` and Guba `published_at` use Beijing time (`+08:00`).
