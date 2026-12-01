# China app ranking change alert

Use this after the Apify MCP server is connected (see `mcp/README.md`). Reuse the same `memoryName` every day so `rankDelta` and `isNewEntry` are meaningful after the first baseline run.

---

Run the Apify Actor `alexsyin/china-app-rankings` with this input:

```json
{
  "sources": ["apple", "taptap", "xiaomi"],
  "appleCharts": ["free", "paid", "grossing"],
  "taptapCharts": ["hot", "new", "reserve"],
  "xiaomiCategories": ["overall"],
  "maxPerChart": 20,
  "enrichDetails": false,
  "trackRankChange": true,
  "memoryName": "daily-china-app-watch",
  "useProxy": "never"
}
```

Then produce an alert, not a full dump:

1. **New entries** — every row with `isNewEntry: true` in the top 20, grouped by store and chart. Include rank, app name, and URL.
2. **Biggest movers** — the ten largest absolute `rankDelta` values (skip the first baseline run, where deltas are empty). Say whether each app moved up or down, and from which `previousRank`.
3. **Cross-store overlap** — apps that appear in the top 10 of more than one store, if any.
4. **One-line takeaway** — what changed that a product or ASO team should notice today.

If this was the first run for `daily-china-app-watch`, say that you only have a baseline and list the current number-one app on each chart instead of inventing deltas.
