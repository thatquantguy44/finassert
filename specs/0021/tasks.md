# 0021 — Elephant-Goldfish Model tasks

| Task | Depends on | Requirements / evidence |
|---|---|---|
| T-01 | — | REQ-01, NFR-02 / AC-01 |
| T-02 | T-01 | REQ-01, REQ-05, NFR-02 / AC-01, AC-04 |
| T-03 | T-01 | REQ-02, REQ-04, REQ-06 / AC-02, AC-04 |
| T-04 | T-03 | REQ-03, NFR-03 / AC-03, AC-04 |
| T-05 | T-02, T-03 | REQ-02, REQ-04, REQ-05, REQ-06, NFR-03 / AC-02, AC-04 |
| T-06 | T-04, T-05 | REQ-03 / AC-03 |
| T-07 | T-06 | NFR-01, NFR-02 / AC-01, AC-05 |

- [ ] **T-01** Record the maintainer's decision on the spec and pilot. Pin the
  approved upstream revision and inventory all skills, personas, resources and
  host adapters against it. Document attribution and test clean pin resolution.
  Codex CLI pin resolution and payload verification are recorded in the
  [handoff](handoff.md). Pilot selection and other host verification remain open.
- [x] **T-02** Add root and contributor links plus a MkDocs guide with verified
  host installation, discovery, uninstall and portable operating instructions.
  [Codex CLI evidence](handoff.md#2026-12-01--install-egm-and-add-contributor-guidance).
- [ ] **T-03** Document the full flow and review record format. Define the
  reviewer input allowlist, capability checks, human disposition and approval,
  resumable checkpoints, and revision invalidation. Check all example links.
- [ ] **T-04** Document and prepare synthetic fixtures for Lite, custom review
  loop, bootstrap and drift. Include an explicit review cap and seeded drift.
- [ ] **T-05** Pilot the full flow on the agreed hosts. Exercise missing
  isolation, partial results, resume and stale input. Retain the reviewed
  revisions, sanitized input envelope and human decision.
- [ ] **T-06** Run all four auxiliary workflows on the fixtures. Retain workflow
  evidence and compare the working tree before and after bootstrap.
- [ ] **T-07** Run the plan's docs, distribution and checkpoint checks. Rehearse
  rollback, link evidence in the handoff and record support by host/version.

## Definition of done

Every AC has recorded evidence. The maintainer approves the workflow at the
reviewed revision. The implementation handoff names the verified hosts,
outstanding limitations and the update owner.
