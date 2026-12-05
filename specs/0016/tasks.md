# 0016 — Excel add-in validation workflow: tasks

**Status:** E-01/E-02 complete; E-03 implemented and verified with configurable
session controls. E-04 navigation and E-05 evidence/output implemented/verified;
full E-06 acceptance pending.

## Scoping delivery

- [x] Audit current snapshot reading, stored results, date payload and diagnostic output.
- [x] Define one-source Mac-first scope, compatibility boundaries and acceptance criteria.
- [x] Sequence implementation and identify meaningful automated/manual evidence.
- [x] Verify documentation links/anchors, workspace completeness, whitespace and strict build.

Historical scope evidence: 16 Markdown files and 80 local links/anchors checked;
all seven required files, six requirements/tasks and ten acceptance rows were present.
Strict MkDocs and git diff --check passed. R-07/AC-11 are later implementation work
with their own checks below; no earlier runtime capability is implied.

## Ordered implementation

Each E task is one intended reviewable commit; split a commit further when needed
without skipping its dependencies. Check completion only with recorded evidence.

- [x] **E-01 — Host baseline and contracts** (R-06, AC-08/09): open proposal issue;
  add a regression reproducing stale data/policy results; record real Mac version,
  install route, capability/requirement matrix, calculation behavior and date
  fallback. Attach baseline diagnostics; refine the estimate and host support floor.
  - [x] Open [implementation issue #23](https://github.com/thatquantguy44/finassert/issues/23).
  - [x] Reproduce stale Run, changed-source export and edited-policy export with
    strict expected-failure browser tests, plus passing financial controls.
  - [x] Audit stable APIs; correct the prototype floor to 1.7 and add a read-only
    diagnostic for the proposed 1.9 workflow. See [API matrix](api-matrix.md).
  - [x] Record installed Mac version, existing HTTPS/sideload route, baseline build
    identity and the disabled Developer Add-ins finding in [evidence](artifacts/README.md).
  - [x] Open the native pane, capture actual capabilities/calculation/timings and
    complete a synthetic read/run; refine the estimate from those measurements.
    Evidence: [native diagnostic](artifacts/e01-native-diagnostics.txt) and
    [structured baseline](artifacts/e01-native-baseline.json); 50,000 rows read in
    561 ms, template check/render 631 ms, engine ready 1,062 ms; all steps passed.
- [x] **E-02 — Source binding and dates** (R-01/04, AC-01/05): one table/range picker,
  exact geometry/identity, table totals exclusion, hidden/filtered inclusion,
  pre-read size guard, malformed/empty regions and explicit 1900/1904 choice.
  Verify offsets, date equality and selection changes that preserve binding.
  Evidence: 29 browser passes / one strict E-03 xfail; native Mac range/table,
  hidden-row, totals-sentinel, both date systems and selection-move checks in
  [E-02 evidence](artifacts/e02-native-verification.json). Requests are capped at
  5,000 rows / 50,000 cells; range merge detection requires stable ExcelApi 1.13.
  CDN/bundled Excel and shared browser/file smoke flows passed; full runtime suite
  3,624 passed. See [evidence notes](artifacts/README.md#e-02-source-and-date-evidence).
- [x] **E-03 — Freshness and stable capture** (R-02, AC-02/03/08): define canonical
  snapshot encoding/digest vectors; single operation/generations; rereads and
  calculation guards; edit/recalc/structure/policy invalidation; event disposal;
  delayed events, concurrent edits, failed runs and obsolete callbacks. Verify
  shared browser/file paths after changes to the common application.
  Evidence: [typed digest vectors](artifacts/e03-capture-vectors.json),
  [native observations and verification](artifacts/README.md#e-03-configurable-freshness-and-stable-capture),
  and tests/browser/test_excel_capture.py. Session controls cover events/on-demand,
  verified/snapshot-only, 2–4 captures, request sizes and timeout; obsolete jobs
  cannot publish and every current-result export rechecks. Existing output-name
  collisions are rejected unless the pane created the sheet; durable ownership,
  unique names and full source-provenance output remain E-05.
- [x] **E-04 — Diagnostic navigation** (R-03, AC-04/06): canonical sampled findings,
  complete totals/caps; physical row/cell targets; business-key ambiguity, group
  context and missing targets; source verification and keyboard navigation.
  Test malicious text, quoted sheet names, sort/delete and changed row mappings.
  Evidence: 13 identity tests and 19 browser cases, plus
  [native F8 selection/correction/rerun](artifacts/e04-native-navigation.json).
  Canonical counts/caps/samples and exported artifacts stay unchanged; ambiguous
  keys require unique mapping/rerun and missing series have no fabricated target.
- [x] **E-05 — Evidence and export** (R-05, AC-03/06/08): optional input.excel source
  contract, current-result preflight, JSON/HTML/results-sheet parity, collision and
  source-overlap guards, text safety, protected destinations and partial-write
  reporting. Preserve valid policy-only export/save independently of freshness.
  Evidence: 22 provenance/parity tests and 15 E-05 browser cases, existing browser
  regressions, and focused native unique-sheet/replacement/policy/ownership
  persistence evidence. See [E-05 evidence](artifacts/README.md#e-05-evidence-and-safe-output).
- [ ] **E-06 — Mac acceptance and regressions** (R-06/07, AC-07/09/10/11): execute
  acceptance.md, retain synthetic fixture/policy identities and actual results;
  run 50,000 rows, all repository checks and both runtime smoke modes; update user
  docs/support claims and the local/master handoffs. Record review status separately.
  Linux automated preflight and 50,000-row Office stand-in evidence are recorded
  in [acceptance.md](acceptance.md#2026-11-15-automated-preflight-linux). The remaining
  failure/race/keyboard workflow and external review remain pending. Native
  scale timings, exports and CLI tie-out are now verified below.
  - [x] Prepare synthetic 1900/1904 workbooks and policy identities; add a
    retained-export verifier using the actual CLI. Ten controls verify both
    epochs and reject changed source, report counts, worksheet output and epoch.
  - [x] Run current-main Mac automated regressions, smoke/scale and package checks.
    See [Mac preflight](acceptance.md#2026-11-15-mac-preflight-and-blocked-native-setup).
  - [x] Run actual native 50,000-row diagnostics and verified capture; retain
    JSON/HTML/results-sheet and strict CLI parity plus complete source/unrelated
    cell integrity. See [native verification](acceptance.md#2026-11-16-native-scale-and-export-verification).
  - [x] Start AC-07 on native 1900 source: dates, exact C7:H9 bounds, row-8
    negative failure, F8 click navigation, unchanged source and actual failed
    JSON/CLI equality. See [progress](acceptance.md#2026-11-17-ac-07-progress-correction-remains-open).
  - [x] Complete AC-07's native 1900 negative-value → navigate → correct → Stale →
    reread/pass/export workflow. Actual JSON/HTML/all 34 results-sheet rows and CLI
    match; source and existing-sheet integrity pass. Recovered local HTTPS on
    port 3002 and added a reproducible sideload-preserving fixture builder with
    three controls (13 harness checks total). See [completion](artifacts/ac07-native-completion.json).
  - [x] Add schema-valid Home-ribbon **Open validation** and **Settings** commands.
    The latter opens a distinct in-pane session-settings view with a return to
    validation; generated-manifest controls, a controlled browser-route check and
    Microsoft validation pass. Native Home visibility and both launch routes
    were observed on 2026-11-20; see the acceptance record below.
  - [x] Repeat the native 1904 small loop: exact C7:H9/date interpretation,
    negative F8 finding/navigation, correction/Stale/export guards, three fresh
    passes, actual JSON/HTML/34-row sheet and CLI equality, exact export input
    integrity. Native 50,000-row diagnostics pass again. All 3,724 runtime and
    110 browser regressions pass after test-navigation/fixture-seed repairs;
    see [demo validation](artifacts/e06-native-demo-validation.json).
  - [x] Repair the synthetic table totals definition and observe clean opening
    plus a native 1900 table run with hidden row 9 included and totals excluded.
    Sixteen harness controls pass; see the [partial native evidence](artifacts/e06-table-fixture-recovery.json).
  - [x] Complete slice 1 native filtered-row validation. The 1904 table includes
    filtered-out AAA at physical row 8, excludes totals and reaches Current with
    the expected one failure/two passes. Actual JSON/HTML and the CLI agree;
    [completion and retained inputs](artifacts/e06-filtered-rows-completion.json).
  - [ ] Complete slice 2's remaining native failure/race/keyboard cases and full
    E-06 regressions. Record external review separately.
    - [x] Native policy/date invalidation and keyboard activation of the retained
      row-8 diagnostic: preflight selects F8/-400 without changing source data.
    - [x] Automated runtime 3,789/browser 111 tests, 56 release/XLSX tests,
      lint/format/types, both Excel smoke modes, 50,000-row stand-in and shared
      browser smoke pass. The obsolete installed smoke sheet inventory is fixed;
      isolated distribution verification passes. Initial setup failures and
      recoveries are retained in [slice 2 progress](artifacts/e06-slice2-native-progress.json).
    - [x] Native on-demand JSON export preflight rejects a changed source,
      disables current-result actions and requires a rerun; live monitoring is
      restored. Native `=NA()` fails with a retained invalid-row finding,
      navigation selects B2, and correction to `=1+1` makes the result Stale
      before a fresh passing run. See [follow-up evidence](artifacts/e06-slice2-native-followup.json).
    - [ ] Finish the on-demand navigation counterpart, manual/pending and
      formula-only calculation cases, mid-read/race,
      structural/key/missing-series, protected/read-only output and pane-reopen
      native cases. Capture again timed out at Go To and after the user's
      foreground recovery and automation reset. Restart recovery is requested.
      Automated passes do not complete these host observations.

## Acceptance ledger

| Criterion | State | Evidence required |
| --- | --- | --- |
| AC-01 | verified for E-02 and E-06 slice 1 | Browser guards/geometry fixtures and native table/range capture; native hidden/filtered inclusion and totals exclusion in the [slice 1 completion](artifacts/e06-filtered-rows-completion.json) |
| AC-02 | verified for E-03 | Browser races/invalidation plus native edit → Stale → fresh Current run |
| AC-03 | verified for E-03–E-05 | Configured export/navigation preflight, immutable snapshot provenance, staged output and failed-write recovery |
| AC-04 | verified for E-04 | 13 identity tests, 19 browser cases and focused native F8 navigation/correction/rerun |
| AC-05 | verified for E-02 | Both explicit epochs produce 2026-01-01 in the browser and native Mac pane |
| AC-06 | verified for E-04/E-05 | Canonical JSON/HTML/sheet samples/counts/caps and unchanged source; full E-06 host/CLI acceptance remains |
| AC-07 | verified on native 1900 and 1904 fixtures | Failure/F8 navigation/correction/Stale/reread/three passes and actual JSON/HTML/results-sheet/CLI parity; source integrity retained. See the [1904 record](artifacts/e06-native-demo-validation.json). |
| AC-08 | verified for E-01–E-05 | Input/capability/race guards plus owned/source/collision checks and protected/partial/cancel recovery |
| AC-09 | verified for recorded build; browser retries disclosed | Runtime/browser, CDN-page/local-runtime and bundled smokes, quality/docs/distribution checks plus native resource/CSP diagnostic and startup-only server trace; no new core dependency |
| AC-10 | verified on native Mac | 50,000 rows × 5 columns; exact 3+3 failed financial groups, two passing data checks, diagnostic caps, native timings, verified capture and complete source/unrelated-cell integrity; native records linked above |
| AC-11 | verified for the recorded Mac build | Static manifest/browser-route checks plus native Home visibility, Settings' focused view and Open validation's normal workflow/engine Ready on 2026-11-20; see [native launch record](acceptance.md#2026-11-20-local-startup-and-native-home-ribbon-launches) |

No acceptance row is complete merely because the baseline tests passed previously.

## Pane identity and report wording follow-up

- [x] Give the ribbon-launched panes distinct manifest Titles and first visible
  headings; Microsoft validation and controlled route/session checks pass. Both
  names/headings observed in native Excel after the user's approved restart.
- [x] Render failure actions separately from outcomes and refresh the demo through
  guarded owned-output replacement; saved three-pass labels and expected C7:H9 /
  1904 source pass. Full 3,743 runtime/111 browser and required smoke/quality/docs/
  package checks pass. See [evidence](artifacts/pane-titles-and-failure-actions.json).
