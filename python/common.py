"""Shared Apify client helper. Token comes only from the environment."""

from __future__ import annotations

import json
import os
import sys
from typing import Any

from apify_client import ApifyClient


def require_token() -> str:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        sys.exit(
            "APIFY_TOKEN is not set. Create a token at "
            "https://console.apify.com/settings/integrations and export it "
            "(for example: export APIFY_TOKEN=...)."
        )
    return token


def client() -> ApifyClient:
    return ApifyClient(require_token())


def run_actor(actor_id: str, run_input: dict[str, Any]) -> list[dict[str, Any]]:
    """Start an Actor, wait for it to finish, and return dataset items."""
    run = client().actor(actor_id).call(run_input=run_input)
    dataset_id = run.get("defaultDatasetId")
    if not dataset_id:
        sys.exit(f"{actor_id} finished without a default dataset.")
    return list(client().dataset(dataset_id).iterate_items())


def print_items(items: list[dict[str, Any]], *, limit: int | None = None) -> None:
    shown = items if limit is None else items[:limit]
    print(json.dumps(shown, ensure_ascii=False, indent=2))
    if limit is not None and len(items) > limit:
        print(f"... {len(items) - limit} more items ({len(items)} total)", file=sys.stderr)
