# 0020 — Performance and backtest integrity plan

## Approach

1. P-02 reviews the current policy/catalog/artifact behavior and records a
   proposed public shape, confirmed policy-parameter export contract, and numeric
   contract in [decisions](decisions.md). The policy version-1 schema hashes
   rule parameters, but its report description currently omits them.
2. P-02 provides an out-of-order leap-year fixture, a 12-month seeded cumulative
   error, independent expected values, hand-derived short-history and percent
   cases, zero tracking error, a 13-month annualization case, and coverage/numeric
   boundary mutations in [artifacts/fixtures](artifacts/fixtures/expected.json).
3. Implement shared date coverage and reference calculation. Wire the audit
   checks and starter policy to the same logic. Record accuracy tests, failure
   evidence, and mapping round-trip before integrating Excel.
4. Build the worked Excel workbook. Include an assumptions sheet with all
   declarations and mapping instructions, a reference sheet with visible
   formulas, and a single audit table that contains the source columns and
   supplied candidate figures. Document how to correct the seeded error and
   rerun the same policy. Add a Python/CLI example that replays the calculations
   and audit using the same fixture.
5. Qualify the workbook and exports, update the catalog-derived guide as needed,
   and retain actual host and CLI parity evidence.

## Authorized branch sequence (2026-12-04)

The user selected `work/excel-treasury-spec0020-next-slices`, based on main
`3dfd417`, for the following six reviewable slices. These are subdivisions of
existing tasks, not new requirement IDs. The [master handoff](../../docs/handoff.md#next-up)
owns project ordering and actual completion status.

| Slice | Owner | Delivery boundary |
| --- | --- | --- |
| 1 | 0016 E-06 | Clean native table opening, hidden/filtered inclusion and totals exclusion |
| 2 | 0016 E-06 | Remaining native failure/race/keyboard cases, regressions and separately recorded external review |
| 3 | 0020 P-06 | Native monthly-performance failure, source navigation, correction and rerun |
| 4 | 0020 P-06 | Retained native exports, normalized CLI parity, guide and package evidence |
| 5 | 0012 U-08 | Paired forecast accuracy with explicit matching/vintage/cutoff and limit behavior |
| 6 | 0012 U-09 / 0002 | Final debt/issuance conventions, owner-spec amendment, implementation and independent fixtures |

After those slices, continue this spec with P-07 point-in-time inputs and
walkthrough acceptance, followed by P-08 minimum-variance inputs, independent
checks and the reference solver example. These remain proposed design tasks;
no solver choice, new public API or implemented optimization is implied.

## Dependencies and affected areas

The date/return logic and rule registration plug into core Python and the
policy catalog. Keep the first milestone dependency-free in core. Use the
existing workbook source, add-in policy and report paths where supported. The
portable workbook is an example artifact and uses the same terms as the add-in.
See [related specifications](spec.md#dependencies-on-other-specifications)
for the cross-spec contracts.

## Verification

- For this proposal run the strict docs build, link and anchor checks, and
  `git diff --check`. Follow the [checkpoint workflow](../../CONTRIBUTING.md#master-handoff-checkpoints)
  for the spec commit.
- P-04 implements the additive 0005/0007 report contract: expose explicitly
  configured and fully resolved rule parameters, preserving exact decimals and
  mapping/window/unit/tolerance declarations when a rule skips or errors.
- During implementation run `uv run pytest`, `uv run ruff check .`,
  `uv run ruff format --check .`, and `uv run mypy src/finassert`. Execute the
  declared fixtures with Python and CLI. Compare normalized findings and
  tolerances against the independent expectations.
- Run the bundled Excel browser suite and a native workbook correction/rerun
  with the existing [acceptance runbook](../0016/acceptance.md). Record the host,
  source scope, actual report outputs, and parity comparison. Run the strict
  docs build and package checks in [CONTRIBUTING.md](../../CONTRIBUTING.md).

### Disposable P-06 setup

The [preparation helper](artifacts/prepare_p06_fixture.py) adds the matching
legacy policy sheet to a disposable copy without rewriting the worked workbook's
original worksheets, tables, styles, shared strings or formula caches. An
explicit sideload seed can supply its existing task-pane parts. The tool never
registers an add-in or establishes native acceptance. It refuses to overwrite
its inputs, an existing output or conflicting policy/pane parts.

```bash
PYTHONPATH=src .venv/bin/python specs/0020/artifacts/prepare_p06_fixture.py \
  /tmp/finassert-p06-native.xlsx \
  --source examples/monthly-performance/monthly-performance-audit.xlsx \
  --policy examples/monthly-performance/policy.yml \
  --sideload-seed specs/0016/artifacts/e06-filtered-1904-input.xlsx
```

Open that disposable file in native Excel, choose 1900, bind
`MonthlyPerformanceAuditInput` (`'Audit input'!A5:K17`), refresh saved policies
and load `finassert policy`. The seeded discrepancy is `Audit input!E15`.
Native opening, navigation, correction, actual exports, CLI parity and source
integrity must still be observed and retained. Six setup controls verify
byte-preserved source parts, policy round-trip, the same one-issue/24-comparison
audit, pane preservation and overwrite/collision guards. Run them with
`PYTHONPATH=src .venv/bin/python -m pytest -q tests/unit/test_performance_acceptance_tools.py`.
