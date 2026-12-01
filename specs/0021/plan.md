# 0021 — Elephant-Goldfish Model plan

**Status:** Codex CLI installation and contributor documentation started. See the
[handoff](handoff.md) for verification and open tasks.

## Approach

1. Use Google's upstream [EGM revision](https://github.com/google/elephant-goldfish-model/commit/46933754e63c0424daa9c270d7e0734245d79560)
   (plugin 0.1.1) as the reviewed baseline. Prefer an opt-in, commit-pinned
   checkout with an upstream-supported packaging/install path. Check manifests,
   support files, resources, tests and attribution before choosing exact adapter
   commands. Keep the upstream copy outside Finassert's install and release
   payloads. Review any upstream shell helpers before documenting execution.
2. Add a short route in root AGENTS.md and CONTRIBUTING.md to a guide in
   docs/ and expose the guide in MkDocs navigation. Document verified host/version
   pairs, partial support, clean uninstall and fallback. Keep the root entry
   point brief enough for agent context budgets.
3. Use EGM scratch artifacts for drafts and reviews. Move approved decisions
   into specs/NNNN/spec.md, plan.md and tasks.md and link retained review evidence
   from the local handoff. Direct upstream defaults such as docs/designs/
   and host-specific artifact directories to an explicit scratch target where
   supported. Where a host lacks redirection, run in an isolated working copy
   and carry approved changes back. Keep the repository's spec and checkpoint
   workflow authoritative.

   For a full review, run the initial architecture check, document-only
   comprehension test, critic review, intermediate architecture check, and
   implementation readiness review. Use an explicitly selected spec-only or
   plan-only preset when appropriate and record which stages ran.
4. Pilot on synthetic material and compare reviewed source revisions. Record
   findings and approval before implementation and record drift again at
   verification. Keep tools and hosts with incomplete evidence labeled as such.

## Workflow mapping

| Upstream skill | Finassert entry point and expected result | Requirements |
|---|---|---|
| egm-brainstorm | Read root instructions, master handoff and relevant specs. Challenge ideas and collect decisions in a concept brief. | REQ-01, REQ-02, REQ-04 |
| egm-draft | Draft interactively and map agreed sections to the seven-file numbered workspace. | REQ-01, REQ-02 |
| egm-review | Run applicable upstream review stages on the proposed spec and relevant plan or referenced implementation. Retain stage results and reviewer inputs by revision. | REQ-01, REQ-02, REQ-04, REQ-06 |
| egm-resolve | Present dispositions for human decision, apply approved edits, and re-review affected inputs. | REQ-01, REQ-02, REQ-06 |
| egm-lite | Use the short upstream workflow for a scoped fix or revision, with evidence and checkpoint obligations. Promote to the full workflow when scope expands. | REQ-01, REQ-03 |
| egm-review-loop | Specify artifact, reviewer lenses, standards, iteration cap and stopping criteria. Log partial results and unresolved findings. | REQ-01, REQ-03, REQ-04, NFR-03 |
| egm-bootstrap | Propose onboarding docs or missing context from a bounded code scope in scratch. Reconcile against the catalog and existing docs before human-selected edits. | REQ-01, REQ-03 |
| egm-drift-report | Compare selected numbered artifacts and docs with a pinned code revision and cite evidence for each discrepancy. Humans choose doc or code remediation. | REQ-01, REQ-03, REQ-06 |

## Dependencies and affected areas

- Upstream manifests, skills, personas, standards, packaging tools and Apache-2.0
  license. Document platform limits using the upstream harness guide at the pin.
- Repository instructions, contributor guide, MkDocs navigation, numbered
  workspaces and [0017 checkpoint verification](../../CONTRIBUTING.md#master-handoff-checkpoints).
- Host capability checks and the portable runbook implement REQ-05. The review
  evidence contract and same-revision resume implement REQ-06.
- Packaging isolation implements NFR-01. Recorded provenance, attribution and
  host evidence implement NFR-02. Synthetic fixtures and run limits implement NFR-03.

## Verification

| Criterion | Evidence |
|---|---|
| AC-01 | Clean installation and eight-skill discovery, resource manifest check, upstream package tests for the selected host adapters, and install/uninstall replay. |
| AC-02 | One synthetic full flow with draft revision, independent reviewer records, resolutions, human decision, and links to numbered artifacts. |
| AC-03 | One smoke record per auxiliary workflow. Show the seeded drift and check bootstrap leaves tracked files clean before approval. |
| AC-04 | Exercise blocked isolation, direct dispatch where supported, partial run, same-revision resume and changed-input invalidation. Test the input boundary with a synthetic prior-chat sentinel. Record host versions and capabilities. |
| AC-05 | Run `uv run mkdocs build --strict`, link and anchor checks, `uv build`, `uv run python scripts/verify_dist.py dist`, and the staged checkpoint verifier before commit. Inspect distributions for agent-only payload and dependency changes. |

## Update and rollback

Review the manifest, license, resources, skills, and harness behavior at each
new revision. Re-run the affected matrix before promoting a pin. Roll back by
restoring the previous pin and guide, uninstalling the local plugin through the
host, and retaining historical review records and their original revisions.
