# Weibo keyword / brand watch

Use this after the Apify MCP server is connected (see `mcp/README.md`). Replace the keyword with a brand, product, or breaking topic. Keep `includeComments` off until you are ready to pay $0.002 per comment.

---

Run the Apify Actor `alexsyin/weibo-scraper` with this input:

```json
{
  "searchQueries": ["小米汽车"],
  "maxPosts": 30,
  "includeComments": false,
  "fetchFullText": true,
  "dateFrom": "24 hours",
  "onlyNew": false
}
```

Then summarize the last 24 hours of public posts:

1. **Volume and reach** — how many posts came back, and which authors have the largest follower counts or like counts.
2. **Themes** — three to five recurring topics, each with one short quoted phrase and a post URL.
3. **Sentiment** — overall tone and any sharp split (for example praise vs. complaint, rumor vs. official).
4. **Flags** — posts that look like official accounts, coordinated talking points, or potential crises (safety, refunds, regulatory).

If you need comment-level color, run the Actor once more only on the two or three most important post URLs with `includeComments: true` and `maxCommentsPerPost: 10`. Do not comment-scrape the whole set on the first pass.

For a scheduled watch, set `onlyNew` to true on later runs so you are not billed again for posts already returned.
