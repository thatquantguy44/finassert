# 0022 — QuantSmith demo and workflow integration

**Status:** Proposed; exploration and architecture decision pending.

## Problem statement

Finassert's [demo kit](../../demo/README.md) contains short videos, decks,
synthetic practice inputs, runbooks and retained evidence. QuantSmith is
intended as a repository of reusable agentic workflows. This specification
explores how its frontend could help analysts discover, understand and use
Finassert demos without duplicating financial semantics or overstating evidence.
QuantSmith's current implementation has not been inspected for this proposal.

## Goals and use cases

An analyst can discover a demo, view its media and instructions, and identify
the relevant practice input and evidence. Where supported and explicitly
authorized, a user or agent can run a reproducible synthetic workflow. The
frontend communicates prerequisites, source identity, synthetic-data status,
and the distinction between illustrated, replay and native observations.

## Non-goals

Changing financial rules, providing hosted execution, accepting private data,
or claiming new native acceptance are outside this exploration. The local demo
kit must remain usable independently of QuantSmith.

## Proposed architecture and alternatives

Evaluate linking the existing kit, a Finassert-owned manifest consumed by
QuantSmith, and QuantSmith-owned workflow definitions. The working design
explores a catalog, capability checks, bounded actions and provenance records;
these are hypotheses, not existing capabilities or settled components. Inspect
QuantSmith's actual workflow and execution model before selecting an approach.
See the [design draft](design_draft.md#alternatives-considered).

## Public API and data contracts

No new API or schema is approved. The selected design must establish ownership,
version compatibility, artifact identity, evidence provenance and trust in the
publisher. Digests alone establish content identity, not publisher trust. Links
and displayed claims must identify their source revision and actual verification
status. Any execution contract must specify consent, permitted actions, file
access, output limits and failure behavior before implementation.

## Financial and numerical edge cases

Finassert's existing financial specs, policies and reports remain authoritative.
Demo inputs are synthetic; frontend presentation must preserve units, outcomes,
source identity and limitations without recalculating or altering results.

## Failure semantics

Missing assets, unsupported hosts, denied permissions, failed replay and stale
evidence must be distinguishable. A blocked or historical result must not be
presented as a current successful native run. A replay does not establish native
Excel acceptance.

## Acceptance criteria

- The viable options are compared against inspected QuantSmith source and a
  representative holdings and monthly-performance demo, with ownership and
  rationale recorded.
- The selected contract covers discovery, versioning, integrity, trust,
  permissions, accessibility, offline behavior, provenance and failures.
- A proposed pilot has reviewable frontend journeys and verification criteria,
  including unavailable Excel and changed source or input cases.
- Existing evidence and support boundaries remain accurate; no implementation
  or cross-repository approval is inferred from this specification.

## Testing requirements

Verify documentation links, anchors and strict build. A future pilot must test
discovery, accessibility, missing and altered assets, stale evidence and host
availability. Any execution pilot must also test consent, bounded failure and
reproducible results against retained CLI evidence.

## Dependencies and deferred work

The existing [release bundle](../0015/spec.md), [Excel workflow](../0016/spec.md),
[QuantSmith reference](../0018/spec.md) and [performance audit](../0020/spec.md)
retain their own contracts and acceptance gates. Hosted execution, arbitrary
workbooks, native automation and a general marketplace are deferred. See the
[plan](plan.md), [tasks](tasks.md) and [roadmap](roadmap.md).
