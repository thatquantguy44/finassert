# 0020 — Performance and backtest integrity roadmap

## Current milestone

Proposed. The first milestone is a monthly performance workbook and audit for
one strategy and benchmark. It delivers reference calculations, audit findings,
and a reproducible Excel-to-CLI example under [R-01 through R-05](spec.md#goals).
P-02 design and fixtures are complete; see the [decisions](decisions.md) and
[independent expected values](artifacts/fixtures/expected.json). The P-03
calculator and preflight pass AC-01/AC-02 fixture acceptance. P-04 implements
the confirmed composite audit rule, fixture-backed starter policy and full
configured/effective parameter export in JSON, HTML and XLSX. P-05 now supplies
the portable workbook, visible reference formulas, source mapping, seeded June
correction walkthrough, and matching Python/CLI replay. Specifications 0005 and
0007 own the additive artifact contract. Full AC-04 add-in navigation and
retained AC-05 Excel/CLI parity evidence remain open for P-06.
The [disposable native setup](plan.md#disposable-p-06-setup) now preserves source
and formula-cache parts while supplying a matching saved policy and explicit
pane seed. Six setup controls pass; no native acceptance follows from preparation.

## Next milestone

Proposed. Add point-in-time decision-log and historical-universe checks, with
a worked walk-forward example that records the evidence it uses.

## Later milestones

Proposed. Validate minimum-variance inputs and submitted weights, then provide
a reference Python implementation that computes and independently audits a
candidate. Follow with richer constraints and cost modeling as use cases justify
them. See [implementation milestones](spec.md#implementation-milestones).

## Deferred scope

See [explicit deferred work](spec.md#explicit-deferred-work). The
[master handoff](../../docs/handoff.md#next-up) owns project-wide sequencing.
