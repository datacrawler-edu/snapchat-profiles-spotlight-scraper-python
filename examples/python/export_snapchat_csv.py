"""Export homogeneous public Snapchat profile rows (including account creation dates) to CSV."""

from __future__ import annotations

import csv
import json
import os
from datetime import timedelta
from pathlib import Path
from urllib.request import Request, urlopen

from apify_client import ApifyClient

ACTOR_ID = "datascraperes/snapchat-public-profiles-spotlight"
OUTPUT_CSV = Path("snapchat_profiles.csv")
COLUMNS = [
    "username",
    "title",
    "bio",
    "badge",
    "subscriberCount",
    "createdAt",
    "lastUpdatedAt",
    "hasStory",
    "hasSpotlight",
    "sourceUrl",
]


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN before running this example.")

    run_input = {
        "resultType": "profile",
        "usernames": ["cookingasmr", "carworld1999"],
        "maxItems": 20,
    }

    client = ApifyClient(token, max_retries=1)
    request = Request(
        f"https://api.apify.com/v2/acts/{ACTOR_ID.replace('/', '~')}/runs?timeout=180&maxTotalChargeUsd=0.05",
        data=json.dumps(run_input).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
        method="POST",
    )
    with urlopen(request, timeout=30) as response:
        run_id = json.load(response)["data"]["id"]

    run = client.run(run_id).wait_for_finish(wait_duration=timedelta(seconds=240))
    if run is None or run.status != "SUCCEEDED":
        raise RuntimeError(f"Inspect run {run_id} before retrying.")

    rows = list(client.dataset(run.default_dataset_id).iterate_items())
    with OUTPUT_CSV.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=COLUMNS)
        writer.writeheader()
        for row in rows:
            writer.writerow({col: row.get(col) for col in COLUMNS})

    print(f"Exported {len(rows)} profile row(s) to {OUTPUT_CSV}.")


if __name__ == "__main__":
    main()
