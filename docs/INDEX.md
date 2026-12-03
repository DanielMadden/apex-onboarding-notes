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
| [Apex Legacy Bootcamp](https://apexlegacy.ai/bootcamp) | Welcome and Sections 1–8 collected | 42 of 47 processed | Not reviewed | 41/41 parts opened; homework not verified |
| [AO Videos](https://www.planetaltig.com/ao-videos) | Pending | Not ready | Not reviewed | Unknown |
| [AO Globe Life Vimeo Showcase](https://vimeo.com/showcase/8172764?video=1223835744) | Pending | Not ready | Not reviewed | Unknown |
| [Path to Partnership](https://aoglobelife.com/path-to-partnership/) | Pending | Not ready | Not reviewed | Unknown |

## Sections and parts

The live course inventory was observed on 2026-11-27. Welcome and Sections 1–8
were accessible and inventoried. Section 9 was not collected in this pass; no
attempt was made to bypass access controls. See
[`data/course-inventory.json`](../data/course-inventory.json) for the ordered
lesson catalog.

## Videos

Forty-seven accessible video entries were queued locally: 15 Vimeo, 31 YouTube,
and 1 Loom. Two Section 3 lesson labels currently resolve to the same Vimeo
source; that duplicate is preserved for later human verification rather than
silently guessing which mapping is wrong. Direct access-controlled URLs live in
the ignored `.video-notes/queue.json`, not in the public repository.

Forty-two entries have local transcripts: 17 from provider
captions and 25 from local Whisper. Every entry has a drafted public-safe
summary, tasks, questions, and timestamp bookmarks. Personal review remains
separate. The five new Section 8 sources were download-only and remain queued
for future processing. The ignored local offline library contains 41 unique
Section 1–8 MP4s; Welcome videos were not part of the offline-download request.

Section 8 contains five new downloads: Day 2–5 onboarding and the Miguel mock
call. Its Day 1 and Day 3 homework point back to Jake Veteran Training and VA
Life Insurance, which were already downloaded, and Day 4 homework has no video.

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

### Section 4: Your Market & Script

- [01 — Jake Veteran Training](../notes/04-your-market-and-script/01-jake-veteran-training.md)
- [02 — The PSTA Framework](../notes/04-your-market-and-script/02-psta-framework.md)
- [03 — The Value Equation](../notes/04-your-market-and-script/03-value-equation.md)
- [04 — Your Role on the Call](../notes/04-your-market-and-script/04-your-role-on-the-call.md)
- [05 — The Straight Line Sale](../notes/04-your-market-and-script/05-straight-line-sale.md)
- [06 — HP Pro 101](../notes/04-your-market-and-script/06-hp-pro-101.md)
- [07 — How to Get Referrals](../notes/04-your-market-and-script/07-how-to-get-referrals.md)
- [08 — The Three-Way Text](../notes/04-your-market-and-script/08-three-way-text.md)
- [09 — The 5 Major Concerns Every Client Has](../notes/04-your-market-and-script/09-five-major-concerns.md)
- [10 — How to Build Plans in HP Pro](../notes/04-your-market-and-script/10-build-plans-in-hp-pro.md)
- [11 — Objection Handling](../notes/04-your-market-and-script/11-objection-handling.md)
- [12 — Handling Objections with A-PSTA](../notes/04-your-market-and-script/12-handling-objections-apsta.md)
- [13 — Handling I Already Have Insurance](../notes/04-your-market-and-script/13-already-have-insurance.md)
- [14 — Assuming the Sale](../notes/04-your-market-and-script/14-assuming-the-sale.md)
- [15 — The Cooldown Process](../notes/04-your-market-and-script/15-cooldown-process.md)

### Section 5: Products, Quoting & EAPP

- [01 — Download Eapp](../notes/05-products-quoting-and-eapp/01-download-eapp.md)
- [02 — Eapp Walkthrough](../notes/05-products-quoting-and-eapp/02-eapp-walkthrough.md)
- [03 — Quoting](../notes/05-products-quoting-and-eapp/03-quoting.md)
- [04 — Slight Break: How to Go to Conference](../notes/05-products-quoting-and-eapp/04-conference-break.md)

### Section 6: Post-Sale

- [01 — Post Sale](../notes/06-post-sale/01-post-sale.md)
- [02 — Post Sale Brief](../notes/06-post-sale/02-post-sale-brief.md)
- [03 — How to Hit Your Goals](../notes/06-post-sale/03-hit-your-goals.md)

### Section 7: Role-play & Objections

- [01 — Sales Greetings and Objections](../notes/07-role-play-and-objections/01-sales-greetings-and-objections.md)

### Section 8: Group Training

- [Homework checklist](../notes/08-group-training/homework-checklist.md) — four
  homework blocks gathered; completion remains unverified

## Live training meetings

- [December 1, 2026 — Situation awareness and immediate rebuttals](../notes/meetings/2026-12-01-situation-awareness.md)
- [December 2, 2026 — Referral training](../notes/meetings/2026-12-02-referral-training.md)
- [December 3, 2026 — Problem awareness and HP Pro study notes](../notes/meetings/2026-12-03-problem-awareness.md)

## Open tasks

- [x] Inventory Welcome and Sections 1–8 in the Apex Bootcamp.
- [x] Record Section 9 as not yet inventoried without bypassing access.
- [x] Collect the direct provider URL for each currently accessible video.
- [ ] Revisit Section 9 in a separate pass.
- [x] Process queued videos with the companion tool.
- [x] Draft summaries, questions, tasks, and timestamp bookmarks for all 42.
- [x] Gather the four Section 8 homework blocks and resource links.
- [ ] Personally review bookmarks and add personal notes.
