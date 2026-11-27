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

- [01 — Why AO?](../notes/00-welcome/01-why-ao.md)
- [02 — Platinum Rule](../notes/00-welcome/02-platinum-rule.md)
- [03 — Culture](../notes/00-welcome/03-culture.md)
- [04 — What's Possible](../notes/00-welcome/04-whats-possible.md)
- [05 — Why We Do This](../notes/00-welcome/05-why-we-do-this.md)

### Section 1: Referrals

- [01 — Referral Culture](../notes/01-referrals/01-referral-culture.md)
- [02 — Why Referrals Are Important](../notes/01-referrals/02-why-referrals-are-important.md)
- [03 — Referrals and Free Benefits](../notes/01-referrals/03-referrals-free-benefits.md)

### Section 2: Business Structure

- [01 — Business Structure Overview](../notes/02-business-structure/01-business-structure-overview.md)
- [02 — 8 Commandments](../notes/02-business-structure/02-eight-commandments.md)
- [03 — Who Is Enzo?](../notes/02-business-structure/03-who-is-enzo.md)
- [04 — Pathway to Partnership](../notes/02-business-structure/04-pathway-to-partnership.md)
- [05 — Rolex](../notes/02-business-structure/05-rolex.md)

### Section 3: Intro to Vets

- [01 — Have You Gotten These Emails Yet?](../notes/03-intro-to-vets/01-have-you-gotten-these-emails-yet.md)
- [02 — What Happens When Someone Dies](../notes/03-intro-to-vets/02-what-happens-when-someone-dies.md)
- [03 — Military Ranks](../notes/03-intro-to-vets/03-military-ranks.md)
- [04 — VA Life Insurance](../notes/03-intro-to-vets/04-va-life-insurance.md)
- [05 — Welcome to Vets](../notes/03-intro-to-vets/05-welcome-to-vets.md)
- [06 — Vet Forum](../notes/03-intro-to-vets/06-vet-forum.md)

## Open tasks

- [x] Inventory every currently visible Apex Bootcamp section and part.
- [x] Record locked/unavailable parts without attempting to bypass access.
- [x] Collect the direct provider URL for each currently accessible video.
- [ ] Revisit Sections 4–9 after the course unlocks them.
- [x] Process queued videos with the companion tool.
- [x] Draft summaries, questions, tasks, and timestamp bookmarks for all 19.
- [ ] Personally review bookmarks and add personal notes.
