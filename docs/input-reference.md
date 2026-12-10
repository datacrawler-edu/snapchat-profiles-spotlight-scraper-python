# Input reference

All target fields are optional. Supply `usernames`, `spotlightUrlsOrIds`, or enable `bootstrapSpotlightFeed`. If all target fields are left empty in `all` or `spotlight` mode, the Actor automatically discovers public Snap IDs from the public `/spotlight` feed.

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `resultType` | `string` | `"all"` | Dataset row shape: `"all"`, `"profile"`, or `"spotlight"`. |
| `usernames` | `array<string>` | `[]` | Public Snapchat handles (`cookingasmr`, `@carworld1999`) or profile URLs (`https://www.snapchat.com/@username`, `/add/username`). |
| `spotlightUrlsOrIds` | `array<string>` | `[]` | Direct Spotlight video URLs or raw Snap IDs (applied in `all` and `spotlight` modes). |
| `maxItems` | `integer` | `50` | Maximum total dataset items returned (`0` = unlimited). |
| `bootstrapSpotlightFeed` | `boolean` | `false` | Discover fresh public Snap IDs from the public `/spotlight` feed (`all` and `spotlight` modes). |
| `maxBootstrapSpotlights` | `integer` | `10` | Maximum Snap IDs enqueued from `/spotlight` discovery (`1–100`). |
| `enrichProfileSpotlights` | `boolean` | `true` | Enrich Spotlight and story Snap IDs found on each scraped profile (`all` and `spotlight` modes). |
| `includeComments` | `boolean` | `true` | Collect paginated public comments per Spotlight video. |
| `includeUpNext` | `boolean` | `false` | Attach related up-next Spotlight recommendations to each Spotlight item. |
| `includeCommentAuthorNames` | `boolean` | `false` | Include commenters' first and last names (disabled by default for privacy). |
| `maxSpotlightsPerProfile` | `integer` | `5` | Maximum Snap IDs discovered per profile to enrich (`0–50`). |
| `maxCommentsPerSpotlight` | `integer` | `20` | Maximum unique public comments collected per Spotlight video (`0–500`). |

See [`data/sample-input.json`](../data/sample-input.json) for a complete, ready-to-run input payload.
