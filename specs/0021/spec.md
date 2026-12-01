# 0021 — Elephant-Goldfish Model for repository agents

**Status:** Initial contributor integration in progress. Live workflow acceptance is pending.

## Problem statement

Finassert gives agents canonical requirements and a durable handoff, but its
entry points do not define how to independently challenge a spec, resolve
findings, or detect drift. Adopt the full Elephant-Goldfish Model (EGM) so
contributors can use the same review workflow across agent hosts.

## Motivation and use cases

An Elephant reads repository history and helps a contributor develop a new
financial rule or interface. Independently started Goldfish reviewers see the
draft, rubrics, and referenced evidence. A maintainer decides which findings to
address and approves the design before implementation. Small changes, existing
docs, and code/spec disagreements have their own entry points.

## Goals

All requirements are must-have for full adoption.

| ID | Requirement |
|---|---|
| REQ-01 | Make the complete upstream plugin available through a reproducible revision, with all eight skills, personas, document standards, execution guidance, and support files required by the declared hosts. Provide setup and discovery through root agent instructions and contributor docs. |
| REQ-02 | Support brainstorming, interactive drafting, independent design review, and human resolution, with decisions and evidence traceable to the permanent Finassert spec and its handoff. Keep the master handoff authoritative for priority and pickup. |
| REQ-03 | Support Lite for small changes, configurable review loops for existing artifacts, bootstrap for existing code, and drift reports against explicit source revisions. Protect canonical specs and existing documentation from automatic replacement. |
| REQ-04 | Require a fresh reviewer context for every independent review. Pass only the artifact or section, the rubric/persona, and the agreed source references. Exclude prior chat, Elephant reasoning, earlier reviews, credentials, private workbooks, and other unrelated material. |
| REQ-05 | Offer a host-neutral runbook to any agent or LLM. Detect capabilities at runtime. A host without isolation may prepare artifacts or use a genuinely fresh, human-operated session where policy permits. Record an unavailable or incomplete review when isolation or required evidence is missing. |
| REQ-06 | Record reviewer role, artifact and source revisions, findings, dispositions, human decisions, and verification evidence. Mark a review stale when its reviewed inputs change. Support checkpoint and resume using the same reviewed revisions. |
| NFR-01 | Preserve Finassert runtime, dependencies, packaged products, and existing required CI gates. Installation and agent review are contributor actions. |
| NFR-02 | Track upstream revision, attribution and redistribution obligations. Document update and rollback, and publish host support only to the extent backed by versioned evidence. |
| NFR-03 | Use synthetic inputs for examples. Keep review concurrency and iteration limits explicit and make failure or partial completion visible. |

## Non-goals

Financial rule changes, MCP server extensions, hosted review services, automated
approval or merge, and wholesale regeneration of existing specs are out of scope.

## Proposed architecture

The repository workflow has a context-rich author, isolated reviewers, and a
human decision owner. The eight upstream workflows map to Finassert's existing
spec workspace. Canonical requirements live in numbered specs and generated
review output supports decisions in those workspaces. See the [plan](plan.md).

## Public API design

Contributor entry points are agent instructions, a workflow guide, and host
skill commands. Finassert exposes no new product API.

## Data contracts

Review records carry the spec number, reviewed files or sections, source revision
or draft digest, role and rubric, host/version, review status, and per-finding
disposition. Retained evidence links to sources and task or requirement IDs where
applicable. Maintainer approval identifies the reviewed revision and date. Keep
transient chat and confidential inputs outside committed artifacts.

## Financial and numerical edge cases

Reviewers must check the affected spec's units, signs, grouping, null/empty
behavior, tolerance basis, and dates where applicable. Use synthetic fixtures and
existing deterministic tests as acceptance evidence for financial claims.

## Failure semantics

Partial or failed reviewer runs retain their actual status and any available
evidence. Missing isolation blocks the independent-review claim. Reviewers report
missing evidence rather than inferring correctness. Stale findings remain
historical until rechecked against the revised inputs.

## Implementation milestones

See the [plan](plan.md), [tasks](tasks.md), and [roadmap](roadmap.md).

## Dependencies on other specifications

[0017](../0017/spec.md) governs checkpoints. [0016](../0016/spec.md) and
[0020](../0020/spec.md) offer examples of host acceptance and financial evidence
whose existing gates remain authoritative.

## Testing requirements

Exercise each workflow, both supported and limited host paths, a seeded drift
case, a revise-and-resume case, and the repository documentation and packaging
boundaries. Retain actual evidence in the spec handoff.

## Explicit deferred work

Mandatory LLM runs in CI and additional first-party host adapters are deferred.

## Open Questions

- The maintainer should confirm Codex CLI and Claude Code as the initial native
  verification targets and choose a pilot spec or synthetic draft.
- The maintainer should confirm where to retain review records when findings
  reference material unsuitable for the public repository.

## Acceptance Criteria

| ID | Observable outcome | Requirements |
|---|---|---|
| AC-01 | A clean checkout resolves the pinned complete payload. All eight skills and their resource links resolve, setup is discoverable, and the license and rollback are documented. | REQ-01, NFR-02 |
| AC-02 | A synthetic proposal goes from brainstorm and draft through independent review, resolution and human approval, with decisions carried into numbered artifacts. | REQ-02, REQ-04, REQ-06 |
| AC-03 | Lite, a custom review loop, bootstrap and drift each have smoke evidence. A seeded disagreement is reported with file/line evidence and canonical files survive a bootstrap dry run. | REQ-03 |
| AC-04 | Capability checks, a blocked host, and a partial or stale review produce honest recorded states. Inspect the reviewer input envelope and verify that a prior-chat sentinel is absent. | REQ-04, REQ-05, REQ-06, NFR-03 |
| AC-05 | Strict docs and artifact checks pass. The default Python install and distributions have no EGM payload or dependency. Existing handoff enforcement passes. | NFR-01, NFR-02 |
