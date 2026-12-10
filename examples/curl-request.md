# cURL request example

Run **Snapchat Profiles, Spotlight & Comments (No Login)** synchronously and receive the dataset items as JSON:

```bash
curl "https://api.apify.com/v2/acts/datascraperes~snapchat-public-profiles-spotlight/run-sync-get-dataset-items?token=$APIFY_API_TOKEN&maxTotalChargeUsd=0.05" \
  -X POST \
  -H "Content-Type: application/json" \
  -d @data/sample-input.json
```

Replace `$APIFY_API_TOKEN` with your Apify API token stored in an environment variable. Never commit your token to Git.
