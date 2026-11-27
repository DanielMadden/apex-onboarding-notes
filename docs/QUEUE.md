# Queue semantics

`data/queue.json` is intentionally simple JSON so shell tools, Python, and other
automation can consume it without an extra parser dependency.

## Required item fields

| Field | Meaning |
| --- | --- |
| `id` | Stable lowercase identifier containing letters, numbers, and hyphens |
| `kind` | `source_page` or `video` |
| `title` | Human-readable source title |
| `source_url` | HTTPS source URL |
| `provider` | `web`, `youtube`, or `vimeo` |
| `section` / `part` | Observed course position, or `null` |
| `discovery_status` | URL discovery state |
| `processing_status` | Caption/audio processing state |
| `personal_review_status` | Human review state |
| `source_completion_status` | Separately verified course state |
| `notes_path` | Public-safe reviewed note path, or `null` |
| `discovered_from` | Parent queue item ID, or `null` |

## Status values

- Discovery: `pending`, `in_progress`, `discovered`, `blocked`
- Processing: `not_ready`, `queued`, `processing`, `processed`, `failed`
- Personal review: `not_reviewed`, `in_review`, `reviewed`
- Source completion: `unknown`, `incomplete`, `complete`

`source_completion_status: complete` requires separate evidence from the source
course. It is not implied by any other field.

## Adding a direct video

```json
{
  "id": "example-section-example-video",
  "kind": "video",
  "title": "Observed title",
  "source_url": "https://www.youtube.com/watch?v=example",
  "provider": "youtube",
  "section": "Observed section",
  "part": "Observed part",
  "discovery_status": "discovered",
  "processing_status": "queued",
  "personal_review_status": "not_reviewed",
  "source_completion_status": "unknown",
  "notes_path": null,
  "discovered_from": "apex-bootcamp-root"
}
```

Do not add invented titles, inferred course ordering, cookies, signed media URLs,
or temporary CDN URLs. Prefer the stable YouTube or Vimeo page URL.
