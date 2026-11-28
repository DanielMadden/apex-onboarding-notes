# Apex Onboarding Notes

Public-safe source tracking, bookmarks, original notes, and action items for an
onboarding curriculum. This repository deliberately separates discovery from
review: a URL can be queued or processed without implying that its lesson was
watched, understood, or completed in the source system.

## Repository status

- Source-page discovery: Welcome and Sections 1–8 inventoried; Section 9 and
  other source pages pending
- Direct video discovery: 47 accessible video entries collected locally
- Transcript processing: 42 of 47 entries processed
- Analysis: 42 of 42 processed entries have notes and bookmarks
- Offline video library: 41 unique Section 1–8 sources downloaded locally
- Personal review: pending

See [docs/INDEX.md](docs/INDEX.md) for the human-readable dashboard and
[data/queue.json](data/queue.json) for the machine-readable queue.

## Public-repository boundaries

This repository may contain:

- source-page and video URLs that are safe to share;
- titles and factual metadata;
- short, original summaries and analysis;
- timestamp bookmarks that point back to the authorized source;
- personal notes, questions, and task lists.

It must not contain:

- downloaded video or audio;
- full or near-full transcripts of copyrighted material;
- cookies, tokens, passwords, session data, or browser profiles;
- screenshots or raw browser/application state;
- private contact details, customer data, or confidential company material;
- claims that a lesson is complete unless that state is separately verified.

If a source requires authentication, use an authorized local browser session
only for discovery. Never copy authentication material into this repository.
Respect the source platform's terms, copyright, and access controls; do not
bypass DRM or a paywall.

## Workflow

1. Add an authorized source page to `data/queue.json` with status `pending`.
2. Discover direct YouTube, Vimeo, or Loom URLs in the source page.
3. Add each direct video as a separate queue item; do not replace the source
   page entry.
4. Keep access-controlled direct URLs in the ignored local `.video-notes/`
   queue and process them with the companion `video-downloader-note-taker`
   project.
5. Store only an original summary, key points, tasks, and timestamp links here.
6. Mark `personal_review.status` as `reviewed` only after personally reviewing
   the video or notes.
7. Record source-system completion separately and only after verification.

Queue states are documented in [docs/QUEUE.md](docs/QUEUE.md).

## Note naming

Notes use `notes/<section-number>-<section-name>/<part-number>-<part-name>.md`.
Zero-padded numbers keep the folders and lesson files in course order on GitHub
and in local file browsers. Each note records the course section, course part,
and provider video name separately because the lesson label and video title can
differ.

## Validate

The validator uses only the Python standard library:

```bash
python3 scripts/validate_queue.py
python3 -m unittest discover -s tests -v
```

## Process the local queue

From this repository, use the companion project without copying the private
working queue into Git:

```bash
PYTHONPATH=../video-downloader-note-taker/src \
  python3 -m video_notes.cli --workspace . list

PYTHONPATH=../video-downloader-note-taker/src \
  python3 -m video_notes.cli --workspace . process

PYTHONPATH=../video-downloader-note-taker/src \
  python3 -m video_notes.cli --workspace . download --id QUEUE_ITEM_ID
```

The second command retrieves metadata and available captions. Add
`--model /absolute/path/to/ggml-large-v3-turbo.bin` to enable local Whisper
fallback when a source has no captions. Generated working transcripts remain
inside the ignored `.video-notes/` directory. Offline MP4s are stored in the
ignored `.video-notes/videos/` directory and are never committed. The local
library uses `NN - Section Name/NN - Part Name.mp4` so Finder and iPad transfers
preserve course order. The shared Section 3 source appears under both lesson
names as a hard link, without storing the video twice on this computer.

## Layout

```text
data/queue.json          Machine-readable discovery and processing queue
data/course-inventory.json Public-safe observed lesson catalog
docs/INDEX.md            Human dashboard
docs/QUEUE.md            Queue semantics
notes/00-welcome/        Welcome notes ordered by part
notes/01-referrals/      Section 1 notes ordered by part
notes/02-business-structure/ Section 2 notes ordered by part
notes/03-intro-to-vets/  Section 3 notes ordered by part
notes/04-your-market-and-script/ Section 4 notes ordered by part
notes/05-products-quoting-and-eapp/ Section 5 notes ordered by part
notes/06-post-sale/      Section 6 notes ordered by part
notes/07-role-play-and-objections/ Section 7 notes ordered by part
notes/08-group-training/ Section 8 homework checklist
templates/video-note.md  Per-video notes and bookmark template
templates/task-list.md   Cross-video task template
scripts/                 Validation utilities
tests/                   Validator tests
```

## License and attribution

Repository code and original prose may be licensed independently from linked
source material. A link does not grant permission to redistribute the linked
video, audio, slides, or transcript. Source creators retain their respective
rights.
