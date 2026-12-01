# Daily A-share retail sentiment digest

Use this after the Apify MCP server is connected (see `mcp/README.md`). Swap the stock codes for your own watchlist.

---

Run the Apify Actor `alexsyin/guba-scraper` with this input:

```json
{
  "stockCodes": ["600519", "000001"],
  "mode": "both",
  "maxItems": 15,
  "includeFullText": true,
  "onlyNew": false
}
```

Then write a concise daily digest, one section per ticker, using only the dataset you just fetched:

1. **Retail sentiment (股吧)** — overall tone (bullish / mixed / bearish), the two or three themes that come up most, notable outliers, and whether engagement (reads / replies) is concentrated on a few posts.
2. **Official announcements (公告)** — a bullet list of new filings with date, title, category, and the PDF link when present. Flag anything that looks like earnings, dividends, board resolutions, or risk disclosures.
3. **Watch items** — at most three follow-ups for tomorrow (a claim to verify, a filing to read in full, or a sudden shift in tone).

Use Beijing dates from `published_at`. Quote short phrases rather than long excerpts. If a ticker returns no posts or no announcements, say so clearly instead of inventing content. Do not fetch more items unless a specific row is truncated and you need the title only.
