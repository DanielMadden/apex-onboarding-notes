# Onboarding knowledge index

This dashboard tracks four different facts independently:

1. **Discovered** — direct video URLs were identified.
2. **Processed** — captions or authorized audio were analyzed.
3. **Reviewed** — the notes or video were personally reviewed.
4. **Source completion** — the originating course reports completion.

Processing must never be treated as personal review or source completion.

## Source pages

| Source | Discovery | Processing | Personal review | Source completion |
| --- | --- | --- | --- | --- |
| [Apex Legacy Bootcamp](https://apexlegacy.ai/bootcamp) | Pending | Not ready | Not reviewed | Unknown |
| [AO Videos](https://www.planetaltig.com/ao-videos) | Pending | Not ready | Not reviewed | Unknown |
| [AO Globe Life Vimeo Showcase](https://vimeo.com/showcase/8172764?video=1223835744) | Pending | Not ready | Not reviewed | Unknown |
| [Path to Partnership](https://aoglobelife.com/path-to-partnership/) | Pending | Not ready | Not reviewed | Unknown |

## Sections and parts

The live course inventory was observed on 2026-11-27. Welcome and Sections 1–3
were accessible. Sections 4–9 were locked; no attempt was made to bypass those
gates. See [`data/course-inventory.json`](../data/course-inventory.json) for the
ordered lesson catalog.

## Videos

Nineteen accessible lesson entries were queued locally: 10 Vimeo, 8 YouTube,
and 1 Loom. Two Section 3 lesson labels currently resolve to the same Vimeo
source; that duplicate is preserved for later human verification rather than
silently guessing which mapping is wrong. Direct access-controlled URLs live in
the ignored `.video-notes/queue.json`, not in the public repository.

| Lesson | Processing | Personal review | Notes |
| --- | --- | --- | --- |
| Why AO? | Processed from provider captions | Not reviewed | [Summary and bookmarks](../notes/why-ao-welcome-why-ao.md) |

## Open tasks

- [x] Inventory every currently visible Apex Bootcamp section and part.
- [x] Record locked/unavailable parts without attempting to bypass access.
- [x] Collect the direct provider URL for each currently accessible video.
- [ ] Revisit Sections 4–9 after the course unlocks them.
- [ ] Process queued videos with the companion tool.
- [ ] Review generated summaries before promoting them to `notes/`.
- [ ] Personally review bookmarks and add personal notes.
