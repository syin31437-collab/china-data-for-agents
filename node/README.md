# Node.js examples

These scripts use the official [`apify-client`](https://docs.apify.com/api/client/js) package (ESM). The token is read from the `APIFY_TOKEN` environment variable and is never printed.

```bash
cd node
npm install
export APIFY_TOKEN="your_token"

npm run trending
npm run weibo
npm run app-rankings
npm run guba
```

Each script uses a tiny input so a first run stays inexpensive. Edit the `INPUT` object to change keywords, tickers, or chart lists. See [`../samples/`](../samples/) for the output shape without running anything.
