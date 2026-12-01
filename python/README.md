# Python examples

These scripts use the official [`apify-client`](https://docs.apify.com/api/client/python) package. The token is read from the `APIFY_TOKEN` environment variable and is never printed.

```bash
# from the repository root
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r python/requirements.txt
export APIFY_TOKEN="your_token"

python python/run_trending.py
python python/run_weibo.py
python python/run_app_rankings.py
python python/run_guba.py
```

Each script uses a tiny input so a first run stays inexpensive. Edit the `INPUT` dict to change keywords, tickers, or chart lists. See [`../samples/`](../samples/) for the output shape without running anything.
