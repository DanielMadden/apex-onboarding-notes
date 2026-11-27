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

All 19 accessible lesson entries have local transcripts: 11 from provider
captions and 8 from local Whisper. Every entry has a drafted public-safe summary,
tasks, questions, and timestamp bookmarks. Personal review remains separate.

### Welcome

- [Why AO?](../notes/why-ao-welcome-why-ao.md)
- [Chairman's Month / Hype Promo](../notes/chairman-s-month-hype-promo-welcome-platinum-rule.md)
- [AO Culture Reel](../notes/joe-nelson-ao-culture-reel-welcome-culture.md)
- [Firat Ucar: #1 Producer 2025](../notes/firat-ucar-1-producer-2025-welcome-whats-possible.md)
- [Don's Story](../notes/our-policy-holders-don-s-story-long-version-welcome-why-we-do-this.md)

### Section 1: Referrals

- [2019 Referral Culture Speech](../notes/2019-referral-culture-speech-section-1-referral-culture.md)
- [Why Plus Leads Matter](../notes/why-plus-leads-matter-section-1-why-referrals.md)
- [Free Benefits for Clients](../notes/free-benefits-for-clients-section-1-free-benefits.md)

### Section 2: Business Structure

- [Organization and Team Structure](../notes/globe-life-organization-and-team-structure-overview-section-2-business-structure-overview.md)
- [8 Commandments of Insurance](../notes/8-commandments-of-insurance-section-2-eight-commandments.md)
- [Enzo Iftiu: Leader of the Year](../notes/enzo-iftiu-leader-of-the-year-section-2-who-is-enzo.md)
- [Apex Pathway to Partnership](../notes/apex-pathway-to-partnership-section-2-pathway-to-partnership.md)
- [Legend of the Blue Rolex](../notes/this-is-the-legend-of-the-blue-rolex-section-2-rolex.md)

### Section 3: Intro to Vets

- [Have You Gotten These Emails Yet?](../notes/this-is-the-veteran-market-section-3-emails.md)
- [What Happens When Someone Dies](../notes/what-happens-when-someone-dies-section-3-when-someone-dies.md)
- [Military Ranks](../notes/military-ranks-section-3-military-ranks.md)
- [VA Life Insurance](../notes/va-life-insurance-section-3-va-life-insurance.md)
- [Welcome to Vets](../notes/this-is-the-veteran-market-section-3-welcome-to-vets.md)
- [Monday Sales Forum](../notes/monday-sales-forum-08-03-2026-section-3-vet-forum.md)

## Open tasks

- [x] Inventory every currently visible Apex Bootcamp section and part.
- [x] Record locked/unavailable parts without attempting to bypass access.
- [x] Collect the direct provider URL for each currently accessible video.
- [ ] Revisit Sections 4–9 after the course unlocks them.
- [x] Process queued videos with the companion tool.
- [x] Draft summaries, questions, tasks, and timestamp bookmarks for all 19.
- [ ] Personally review bookmarks and add personal notes.
