# Common use cases

## 1. Export public Snapchat creator profiles and account age to CSV

Use [`examples/python/export_snapchat_csv.py`](../examples/python/export_snapchat_csv.py) with `resultType: "profile"` to collect homogeneous rows containing `username`, `title`, `badge`, `createdAt`, `lastUpdatedAt`, and `hasSpotlight`, then write them directly to `snapchat_profiles.csv` for influencer vetting or CRM enrichment.

## 2. Batch-collect Spotlight videos, transcripts, and paginated comments

Use [`examples/python/batch_snapchat_spotlights.py`](../examples/python/batch_snapchat_spotlights.py) with `resultType: "spotlight"`, `includeComments: true`, and `includeUpNext: true` to discover Spotlights across multiple creators and the public `/spotlight` feed, then feed the returned descriptions, transcripts, and comments into downstream sentiment or trend analysis.

## 3. Run a quick single-profile + Spotlight check from JSON input

Use [`examples/python/scrape_snapchat_profile.py`](../examples/python/scrape_snapchat_profile.py) or [`examples/javascript/request.mjs`](../examples/javascript/request.mjs) with [`data/sample-input.json`](../data/sample-input.json) to inspect both profile and enriched Spotlight records in one run.
