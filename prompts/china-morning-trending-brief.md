# China morning trending briefing

Use this after the Apify MCP server is connected (see `mcp/README.md`). Suitable for a weekday morning schedule.

---

Run the Apify Actor `alexsyin/china-trending-topics` with this input:

```json
{
  "platforms": ["weibo", "baidu", "douyin", "zhihu", "bilibili", "toutiao"],
  "maxPerPlatform": 20,
  "onlyNew": false
}
```

Write a short morning brief:

1. **Headlines that appear on more than one platform** — the overlapping stories, with each platform's rank.
2. **Platform notables** — for each of the six boards, the top three titles and any tagged 热 / 新 / 爆 items in the top 20 that are not already in the overlap list.
3. **Ignore list** — skip Weibo pinned (`is_pinned: true`, often rank 0) editorial items unless they are also trending organically.
4. **Open questions** — at most three topics that look like breaking news and may be worth a follow-up Weibo search with `alexsyin/weibo-scraper`.

Do not compare `heat_value` across platforms; those scales are different. Prefer titles and ranks. Keep the whole brief under 400 words.
