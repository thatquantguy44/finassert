# 0021 — Elephant-Goldfish Model handoff

## Current state

- **Status:** Codex CLI installation and contributor guidance implemented. Pilot acceptance pending.
- **Branch / PR:** Local branch `spec/0021-elephant-goldfish-model` from main
  `4a2dbcc`.
- **Open questions:** Confirm pilot, native verification hosts and retention
  approach in [the spec](spec.md#open-questions).
- **Next step:** Confirm the synthetic pilot scope and run the full EGM design workflow. See the
  [master handoff](../../docs/handoff.md#next-up) for overall project ordering.

## Entries

### 2026-12-01 — Install EGM and add contributor guidance

- Installed the pinned upstream revision `46933754e63c0424daa9c270d7e0734245d79560`
  from the sibling checkout, removed the initial temporary-source installation,
  and reinstalled from the stable path. Codex CLI 0.172.0-alpha.2 reports
  `egm@egm` 0.1.1 enabled. The app server listed all eight skills. The 62 cached
  skill, resource, persona, license and manifest files matched upstream.
- Added the [contributor guide](../../docs/agent-workflow.md) and linked it from
  root agent instructions, CONTRIBUTING and MkDocs. The guide covers isolation,
  all eight workflows, review records, resume, and removal.
- Upstream package and relative link tests passed (110 tests). Strict MkDocs
  and the staged checkpoint passed. The Finassert wheel and sdist built
  without an EGM runtime payload or dependency. The installed-wheel
  units/FX/workbook/treasury smoke assertion failed both here and on clean
  main `4a2dbcc`.
- Independent reviewer execution, alternate host acceptance, and maintainer
  approval of pilot results are pending.

### 2026-11-30 — Draft the EGM integration

- Reviewed the numbered workspace template, master handoff, and upstream EGM
  plugin metadata, guides and skill inventory at `4693375`.
- Drafted requirements, workflow mapping, ordered tasks and acceptance
  criteria for all eight upstream skills and the portable agent workflow.
- EGM installation and live review verification are implementation tasks.
