# Snapchat Profile & Spotlight Scraper (Python, JavaScript & cURL)

Run **Snapchat Profiles, Spotlight & Comments (No Login)** from Apify's web interface without writing code, or integrate it with Python, JavaScript, or cURL to collect structured **public Snapchat profiles, account creation dates, Spotlight videos, transcripts, paginated comments, and up-next recommendations**.

This repository contains working request examples, sample input, sample output, and CSV data so you can inspect the exact result contract before running a live request.

[Open Snapchat Profiles, Spotlight & Comments (No Login) on Apify](https://apify.com/datascraperes/snapchat-public-profiles-spotlight?fpr=edudata)

## What this repository helps you do

- Collect public Snapchat creator profiles including `createdAt` and `lastUpdatedAt` account timestamps without logging in.
- Extract Spotlight video descriptions, available transcripts, context cards, and paginated public comments.
- Discover fresh public Spotlight videos automatically from the `/spotlight` feed or from creator handles.
- Export or process clean JSON, CSV, or Excel datasets in your own Python or JavaScript workflow.

## Example result

The repository includes a sanitized example in [`data/sample-output.json`](data/sample-output.json) and a tabular version in [`data/sample-output.csv`](data/sample-output.csv).

```json
{
  "itemType": "spotlight",
  "sourceUrl": "https://www.snapchat.com/spotlight/W7_EDlXWTBiXAEEniNoMPwAAYYm9rZGJmaWN6AaJafkvaAaJafkuqAAAAAA",
  "snapId": "W7_EDlXWTBiXAEEniNoMPwAAYYm9rZGJmaWN6AaJafkvaAaJafkuqAAAAAA",
  "source": "profile_highlight",
  "profileUsername": "cookingasmr",
  "creator": {
    "displayName": "Cooking ASMR",
    "username": "cookingasmr",
    "url": "https://www.snapchat.com/@cookingasmr",
    "hasBadge": true
  },
  "description": "A man and woman enjoy a meal together, featuring spicy snacks and dumplings.",
  "transcript": null,
  "commentsCount": 0,
  "comments": []
}
```

## Run without code

You can run the hosted Actor directly from the Apify web interface. This is the simplest option if you do not need to write a program.

1. Open [Snapchat Profiles, Spotlight & Comments (No Login) on Apify](https://apify.com/datascraperes/snapchat-public-profiles-spotlight?fpr=edudata).
2. In the **Input** tab, enter one or more public Snapchat usernames/URLs, paste Spotlight video URLs/IDs, or enable automatic Spotlight feed discovery.
3. Review the optional settings (`resultType`, `maxItems`, `includeComments`) and click **Start**.
4. Open the **Dataset** tab to inspect the results in the Overview, Profiles, or Spotlights view.
5. Export the Dataset as JSON, CSV, or Excel when you need a file for a spreadsheet or another tool.

Use [`docs/no-code-guide.md`](docs/no-code-guide.md) for the field-by-field walkthrough and [`data/sample-input.json`](data/sample-input.json) for a first test input.

## Try it with Apify's free plan

Apify's Free plan includes **$5 in monthly prepaid usage** that can be spent in the Apify Store or on your own Actors. No credit card is required to start. This can cover a small first test of **Snapchat Profiles, Spotlight & Comments (No Login)** while you have credit available; it is not unlimited free usage.

Unused credits expire at the end of the billing cycle and do not roll over. Check the [current Apify pricing](https://apify.com/pricing?fpr=edudata) before running a larger batch.

## Quick start for developers

### Python

#### 1. Install the client

```bash
pip install -r examples/python/requirements.txt
```

#### 2. Set your Apify token

```bash
export APIFY_API_TOKEN="your-token"
```

On Windows PowerShell:

```powershell
$env:APIFY_API_TOKEN = "your-token"
```

#### 3. Run the example

```bash
python examples/python/scrape_snapchat_profile.py
```

The example reads [`data/sample-input.json`](data/sample-input.json), starts the hosted Actor once over HTTP, waits for completion, and prints the returned dataset items.

## Input example

```json
{
  "resultType": "all",
  "usernames": [
    "cookingasmr"
  ],
  "spotlightUrlsOrIds": [],
  "maxItems": 5,
  "bootstrapSpotlightFeed": false,
  "maxBootstrapSpotlights": 3,
  "enrichProfileSpotlights": true,
  "includeComments": true,
  "includeUpNext": false,
  "includeCommentAuthorNames": false,
  "maxSpotlightsPerProfile": 2,
  "maxCommentsPerSpotlight": 5
}
```

See the complete field guide in [`docs/input-reference.md`](docs/input-reference.md).

## Request examples

### cURL

See [`examples/curl-request.md`](examples/curl-request.md) for the synchronous API request.

### Python

- Single-run example: [`examples/python/scrape_snapchat_profile.py`](examples/python/scrape_snapchat_profile.py)
- Batch Spotlight & comments workflow: [`examples/python/batch_snapchat_spotlights.py`](examples/python/batch_snapchat_spotlights.py)
- Homogeneous profile CSV export: [`examples/python/export_snapchat_csv.py`](examples/python/export_snapchat_csv.py)

### JavaScript

See [`examples/javascript/request.mjs`](examples/javascript/request.mjs).

All examples use the hosted Apify Actor. They do not require the Actor source code locally or bypass access controls.

## Output fields

The most useful fields are:

| Field | Meaning |
| --- | --- |
| `itemType` | Record type: `"profile"` or `"spotlight"`. |
| `username` / `title` | Canonical public Snapchat handle and display name (profile rows). |
| `createdAt` / `lastUpdatedAt` | Public profile creation and last update timestamps (UTC ISO-8601). |
| `snapId` / `creator` | Unique Spotlight Snap ID and creator details (Spotlight rows). |
| `description` / `transcript` | Spotlight video description and available spoken transcript. |
| `comments` / `upNextItems` | Paginated public comments and optional related Spotlight recommendations. |

See [`docs/output-reference.md`](docs/output-reference.md) for the complete output contract.

## Common use cases

Read [`docs/use-cases.md`](docs/use-cases.md) for complete examples covering:

- Exporting public Snapchat creator profiles and account creation dates to CSV.
- Batch-collecting Spotlight videos, transcripts, and paginated comments across multiple accounts.
- Discovering trending public Spotlight videos without supplying usernames.

## How to extract public Snapchat profiles and account creation dates to CSV in Python

Set `resultType` to `"profile"` and pass your target handles in `usernames`. Every returned row shares the exact same profile schema (`username`, `title`, `badge`, `createdAt`, `lastUpdatedAt`, `hasStory`, `hasSpotlight`). Run [`examples/python/export_snapchat_csv.py`](examples/python/export_snapchat_csv.py) to write the dataset straight to `snapchat_profiles.csv`.

## How to collect Snapchat Spotlight transcripts and paginated comments via API

Set `resultType` to `"spotlight"`, keep `includeComments: true`, and adjust `maxCommentsPerSpotlight`. You can supply direct Spotlight URLs/IDs, creator `usernames` (with `enrichProfileSpotlights: true`), or enable `bootstrapSpotlightFeed: true`. Run [`examples/python/batch_snapchat_spotlights.py`](examples/python/batch_snapchat_spotlights.py) to run a complete batch workflow.

## FAQ

See [`docs/faq.md`](docs/faq.md) for questions derived from the actual Actor behavior.

## Limits and pricing

- Collects publicly visible Snapchat web data only; private accounts and direct messages are not accessible.
- Profile pages expose only the initial page of public highlights to anonymous visitors.
- Billed via **Pay-per-event (PPE)** per saved dataset item (`apify-default-dataset-item`) with no start fee: Free `$2.00`, Bronze `$1.80`, Silver `$1.60`, Gold `$1.40` per 1,000 results.

Snapchat Profiles, Spotlight & Comments (No Login) is billed according to the public pricing shown on [Apify](https://apify.com/datascraperes/snapchat-public-profiles-spotlight?fpr=edudata).

## Hosted version

Use the hosted version when you need repeatable execution, batching, scheduling, API access, or output storage without managing scraping infrastructure yourself. It can be run from the web interface or called programmatically:

[Open Snapchat Profiles, Spotlight & Comments (No Login) on Apify](https://apify.com/datascraperes/snapchat-public-profiles-spotlight?fpr=edudata)

## Responsible use

Use the returned data lawfully and respect the terms, access rules, and privacy obligations that apply to your use case. Never commit API tokens or other credentials to this repository.

## Support

For a problem with the examples, [open a GitHub issue](https://github.com/datacrawler-edu/snapchat-profiles-spotlight-scraper-python/issues) with the command, sanitized input, and error message. For an execution problem, include the Apify run ID but never include your token.

## License

This repository is released under the MIT License.
