# Apify MCP configs for these four Actors

The hosted server is [`https://mcp.apify.com`](https://mcp.apify.com). Official docs: [Apify MCP server](https://docs.apify.com/mcp).

The `tools` query parameter **replaces** the default tool set. The URL below loads only these four Actors as tools. Each one is exposed as `{username}--{actor-name}`:

- `alexsyin--china-trending-topics`
- `alexsyin--weibo-scraper`
- `alexsyin--china-app-rankings`
- `alexsyin--guba-scraper`

```
https://mcp.apify.com?tools=alexsyin/china-trending-topics,alexsyin/weibo-scraper,alexsyin/china-app-rankings,alexsyin/guba-scraper
```

Prefer **OAuth** so you do not put `APIFY_TOKEN` in a config file. A Bearer token works too, as does local stdio. To also keep Store search and docs tools, add them explicitly, for example `?tools=actors,docs,alexsyin/weibo-scraper,...`.

You can generate a client-specific snippet with the [MCP configurator](https://apify.com/mcp) or `apify mcp install cursor`.

## Claude Code

```bash
claude mcp add apify-china-data --transport http \
  "https://mcp.apify.com?tools=alexsyin/china-trending-topics,alexsyin/weibo-scraper,alexsyin/china-app-rankings,alexsyin/guba-scraper"
```

On first use, complete the Apify OAuth flow in the browser. Then paste a prompt from [`../prompts/`](../prompts/).

Optional: install the [official Apify plugin](https://docs.apify.com/integrations/claude-code-cli) with `/plugin install apify` if you also want Store-wide Actor search and Apify skills. You can keep both, or use only the plugin and ask it to run `alexsyin/weibo-scraper` (and the others) by name.

Bearer token (only if you cannot use OAuth):

```bash
claude mcp add apify-china-data --transport http \
  "https://mcp.apify.com?tools=alexsyin/china-trending-topics,alexsyin/weibo-scraper,alexsyin/china-app-rankings,alexsyin/guba-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

## Cursor

Copy [`cursor.mcp.json`](cursor.mcp.json) into `.cursor/mcp.json` at the project root (or merge the `apify-china-data` block into your existing file). Restart Cursor, open **Settings → Tools & MCP**, and click **Connect** on the Apify server to finish OAuth.

Alternatively, run `/add-plugin apify` and connect it in **Tools & MCP**. That plugin talks to the same hosted server.

## Claude Desktop

Claude Desktop does not accept a remote MCP URL in `claude_desktop_config.json`. The recommended path, which also works on claude.ai, is to add `https://mcp.apify.com` as a **custom connector** (OAuth). You can optionally restrict tools in the [MCP configurator](https://apify.com/mcp) and paste the generated connector URL. Official steps: [Claude Desktop integration](https://docs.apify.com/integrations/claude-desktop).

If you need a local config file instead, use stdio with [`claude-desktop-stdio.json`](claude-desktop-stdio.json):

1. Copy the JSON into `claude_desktop_config.json` (macOS: `~/Library/Application Support/Claude/`, Windows: `%APPDATA%\Claude\`, Linux: `~/.config/Claude/`).
2. Set `APIFY_TOKEN` in the `env` block (do not commit it).
3. Restart Claude Desktop.

The stdio server is `@apify/actors-mcp-server`. The `--tools` flag uses the same Actor list as the hosted URL.

## Test prompt

> Using the Apify tools, run `alexsyin/china-trending-topics` with platforms `weibo` and `baidu` and `maxPerPlatform` 5. List the top three titles from each board.
