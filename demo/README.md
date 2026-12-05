# Finassert demo kit

Open [the demo library](kit/START-HERE.html) from a local checkout. It contains
four captioned, narrated explainers for analysts and prospective users, each
2–4 minutes long, plus two editable PowerPoint decks with presenter notes.

| Video | Duration |
| --- | --- |
| [Holdings correction](kit/videos/01-holdings-correction.mp4) | 2:29 |
| [Filtered rows and freshness](kit/videos/02-filtered-rows-and-freshness.mp4) | 2:23 |
| [Monthly performance audit](kit/videos/03-monthly-performance-audit.mp4) | 2:49 |
| [Policies and evidence](kit/videos/04-policies-and-reproducible-evidence.mp4) | 2:43.5 |

Use the [user demo deck](kit/decks/01-user-demo.pptx) for an analyst conversation
and the [explanation deck](kit/decks/02-how-it-works.pptx) for calculation and
policy questions. The [recording runbook](kit/scripts/RECORDING-RUNBOOK.txt)
includes exact source setup, expected results and replay commands. Captions,
per-clip narration, practice files and actual evidence are included in `kit/`.

All financial inputs are synthetic. The videos are illustrated explanations
grounded in retained native evidence and actual Python/CLI replays. They contain
no newly recorded native Excel footage. Narration uses the synthetic Samantha
voice, and the cover is an AI-generated editorial illustration.

The media is dated December 4, 2026 and cites source commit `2baffd1`. The
[media verification](kit/evidence/media-verification.json) and
[replay verification](kit/evidence/verification.json) record what was checked.
`kit/SHA256SUMS.txt` covers the 62 payload files; the checksum file is the 63rd
file. Retain these dated artifacts unchanged and create a new revision after
product changes. Private build intermediates and the duplicate local delivery
ZIP remain under ignored `output/`.

Full native Excel acceptance and native monthly-performance parity remain open.
Point-in-time and optimization capabilities remain proposed. Follow the
[master handoff](../docs/handoff.md) for current engineering status and the
[local media handoff](handoff.md) for recording follow-up.
