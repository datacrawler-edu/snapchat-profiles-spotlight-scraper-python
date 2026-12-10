# Output reference

Each Dataset item includes `itemType` (`"profile"` or `"spotlight"`), `sourceUrl`, and `scrapedAt`. See [`data/sample-output.json`](../data/sample-output.json) and [`data/sample-output.csv`](../data/sample-output.csv) for real examples.

## Profile fields (`itemType: "profile"`)

| Field | Type | Description |
| --- | --- | --- |
| `username` | `string` | Canonical public Snapchat handle. |
| `title` | `string \| null` | Public display name. |
| `bio` | `string \| null` | Public profile bio. |
| `badge` | `string \| int \| null` | Verification badge value. |
| `subscriberCount` | `integer \| null` | Public subscriber count when exposed. |
| `createdAt` / `lastUpdatedAt` | `string \| null` | Profile creation and last update timestamps (UTC ISO-8601). |
| `hasStory` / `hasSpotlight` | `boolean \| null` | Whether the profile has an active public story or Spotlight highlights. |
| `activeStory` | `object \| null` | Active story summary (`lastSnapId`, `thumbnailUrl`, `snapCount`, `postedAtMs`). |
| `highlights` | `array<object>` | Public Spotlight and curated highlights listed on the profile page. |

## Spotlight fields (`itemType: "spotlight"`)

| Field | Type | Description |
| --- | --- | --- |
| `snapId` | `string` | Unique Spotlight Snap/Video ID. |
| `source` | `string` | Discovery origin (`input`, `spotlight_feed`, `profile_highlight`, `profile_story`). |
| `creator` | `object \| null` | Creator display name, handle, URL, avatar, and badge flag. |
| `description` | `string \| null` | Spotlight video description. |
| `transcript` | `string \| null` | Spoken transcript when available. |
| `relatedTopics` | `array<string>` | Related public topics. |
| `contextCards` | `array<object>` | Attached sound, creator, or topic context cards. |
| `commentsCount` / `comments` | `integer` / `array` | Collected paginated public comments (`replyId`, `replyText`, `replyTimestampMs`, `reactCounts`). |
| `upNextItems` | `array<object>` | Related Spotlight recommendations when `includeUpNext` is enabled. |
