# Frequently asked questions

## Do I need a Snapchat account or cookies?

No. **Snapchat Profiles, Spotlight & Comments (No Login)** collects publicly visible Snapchat profile pages, Spotlight video metadata, transcripts, and public comments without requiring login credentials or cookies.

## How do I get a clean CSV table without mixing profiles and Spotlights?

Set `resultType` to `"profile"` for one homogeneous row per public account (see [`examples/python/export_snapchat_csv.py`](../examples/python/export_snapchat_csv.py)), or set `resultType` to `"spotlight"` for one homogeneous row per Spotlight video (see [`examples/python/batch_snapchat_spotlights.py`](../examples/python/batch_snapchat_spotlights.py)).

## Can I extract account creation dates and last activity timestamps?

Yes. Public profile rows include `creationTimestampMs`, `createdAt` (UTC ISO-8601), `lastUpdateTimestampMs`, and `lastUpdatedAt` when exposed by Snapchat.

## Why are comment author names omitted by default?

To minimize personal data collection, `includeCommentAuthorNames` defaults to `false`. Enable it only when you have a legitimate legal basis to process commenters' names.

## How does pricing work?

The hosted Actor uses **Pay-per-event (PPE)** billing on each saved dataset item (`apify-default-dataset-item`) with no start fee:

- **Free**: `$2.00` per 1,000 results (`$0.0020` / result)
- **Bronze**: `$1.80` per 1,000 results (`$0.0018` / result)
- **Silver**: `$1.60` per 1,000 results (`$0.0016` / result)
- **Gold**: `$1.40` per 1,000 results (`$0.0014` / result)

Check [Snapchat Profiles, Spotlight & Comments (No Login) on Apify](https://apify.com/datascraperes/snapchat-public-profiles-spotlight?fpr=edudata) for the current live pricing tab.
