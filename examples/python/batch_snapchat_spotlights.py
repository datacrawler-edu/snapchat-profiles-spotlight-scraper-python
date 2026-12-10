"""Batch workflow: collect Spotlight videos, transcripts, and paginated comments from multiple profiles."""

from __future__ import annotations

import json
import os
from datetime import timedelta
from urllib.request import Request, urlopen

from apify_client import ApifyClient

ACTOR_ID = "datascraperes/snapchat-public-profiles-spotlight"


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN before running this example.")

    run_input = {
        "resultType": "spotlight",
        "usernames": ["cookingasmr", "carworld1999"],
        "spotlightUrlsOrIds": [],
        "maxItems": 10,
        "bootstrapSpotlightFeed": True,
        "maxBootstrapSpotlights": 5,
        "enrichProfileSpotlights": True,
        "includeComments": True,
        "includeUpNext": True,
        "includeCommentAuthorNames": False,
        "maxSpotlightsPerProfile": 3,
        "maxCommentsPerSpotlight": 15,
    }

    client = ApifyClient(token, max_retries=1)
    request = Request(
        f"https://api.apify.com/v2/acts/{ACTOR_ID.replace('/', '~')}/runs?timeout=300&maxTotalChargeUsd=0.10",
        data=json.dumps(run_input).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=30) as response:
        run_id = json.load(response)["data"]["id"]

    run = client.run(run_id).wait_for_finish(wait_duration=timedelta(seconds=360))
    if run is None or run.status != "SUCCEEDED":
        raise RuntimeError(f"Inspect run {run_id} before retrying.")

    spotlights = list(client.dataset(run.default_dataset_id).iterate_items())
    print(f"Collected {len(spotlights)} Spotlight item(s).")
    for row in spotlights:
        print(
            f"- {row.get('snapId')} | source={row.get('source')} | "
            f"comments={row.get('commentsCount', 0)} | related={len(row.get('upNextItems') or [])}"
        )


if __name__ == "__main__":
    main()
