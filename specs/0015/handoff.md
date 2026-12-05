# 0015 — Handoff

## Current state

Original six-slice delivery is complete and merged. Current maintenance on
`work/excel-treasury-spec0020-next-slices` / PR #35 corrects the existing installed
smoke's obsolete sheet inventory to include spec 0013's required `Policy` sheet.
Isolated CLI/FX/workbook/treasury verification and 56 release/XLSX tests pass.
No financial runtime, publication, tag or downstream change was made. The
[master handoff](../../docs/handoff.md#next-up) owns project order; E-06's remaining
native cases are the current pickup.

## Entries

### 2026-12-04 — Align the installed smoke with the Policy-sheet contract

Slice 2 regression verification reproduced the previously disclosed installed
smoke failure: the feature probe expected Summary/Results/Diagnostics, while
spec 0013 requires Policy as well, even without supplied policy context. Updated
only that expected inventory in scripts/verify_dist.py. The report writer and
financial semantics are unchanged. Isolated installed CLI/FX/workbook/treasury
checks now pass, with 56 focused release/XLSX tests. No release/tag or downstream
operation was performed. PR #35 and the master handoff retain E-06 native cases
as the current priority; native capture interruptions remain separate.

### 2026-11-13 — Six-slice local acceptance complete

All six slices were implemented in order on feature/six-slice-upstream-delivery.
Full suite: 3,624 passed. Ruff, format (281 files), mypy (62 modules), strict
MkDocs, browser and Excel builds passed. Built clean source f0b9667 and verified
wheel/sdist, capability/pack sidecars, approved manifest hash and isolated
installed CLI/FX/workbook/treasury workflows. See [the exact bundle receipt](artifacts/README.md).
Draft PR #21 remains for review; no release, tag or downstream change occurred.
Next engineering scope is 0012 U-08, then U-09.

### 2026-11-13 — Slice 1 verified producer bundle

Implementation commit eaa880e: deterministic manifest/checksums, packaged code and
metadata parity, offline verifier, clean Git identity and capability snapshot.
25 release tests, Ruff and mypy passed. Built a clean wheel/sdist under
`/tmp/finassert-six-slices-dist`; build and verify both passed with source
`eaa880e718e082dcbb0855fe5251f5e7c714ab09`. The approved-manifest hash and tampering
paths are covered by tests. Installed-distribution smoke checks also passed. Draft PR #21 remains open; no release was published.

### 2026-11-13 — Six-slice branch started

Created the numbered release workspace and ordered checklist. No runtime work is
claimed complete. Existing specs remain canonical for the other five slices.
