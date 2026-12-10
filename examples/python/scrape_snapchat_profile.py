"""Run the hosted Snapchat Profiles, Spotlight & Comments Actor and print dataset items."""

from __future__ import annotations

import json
import os
from datetime import timedelta
from pathlib import Path
from urllib.request import Request, urlopen

from apify_client import ApifyClient

ROOT = Path(__file__).resolve().parents[2]
INPUT_PATH = ROOT / "data" / "sample-input.json"
ACTOR_ID = "datascraperes/snapchat-public-profiles-spotlight"


def main() -> None:
    token = os.environ.get("APIFY_API_TOKEN")
    if not token:
        raise SystemExit("Set APIFY_API_TOKEN before running this example.")

    run_input = json.loads(INPUT_PATH.read_text(encoding="utf-8"))
    client = ApifyClient(token, max_retries=1)

    # Start the run once over HTTP so a lost acknowledgement cannot launch a duplicate run.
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
        raise RuntimeError(f"Inspect run {run_id} before starting another one.")

    for item in client.dataset(run.default_dataset_id).iterate_items():
        print(json.dumps(item, ensure_ascii=False))


if __name__ == "__main__":
    main()
