# QuantSmith demo-pack integration — working design

*   **Author:** Joshua Lutkemuller, CFA
*   **Status:** Draft
*   **Date:** 2026-12-04

--------------------------------------------------------------------------------

## Overview

QuantSmith is intended to be a repository for reusable agentic workflows. Finassert already has a dated, synthetic demo pack containing short explainers, editable decks, practice inputs, scripts, and retained evidence. This spec explores how QuantSmith could present that material as reusable workflow examples without turning the demo library into a second source of truth or implying that an illustrated demo is native product acceptance.

The proposed integration treats each demo as a versioned workflow package. QuantSmith discovers package metadata, renders a catalog and guided player, and exposes safe actions such as opening a practice input, reading a runbook, replaying a supported CLI step, or launching a host-specific workflow. Finassert owns the package contents, rule semantics, evidence, support claims, and acceptance status.

## The Problem

The current demo kit is useful from a checkout but is not yet a reusable workflow surface. A prospective analyst must know where to find `demo/kit/START-HERE.html`, which files belong together, which steps are illustrative, and which results are backed by actual retained evidence. An agent or frontend cannot reliably discover the same information from a stable manifest.

A direct frontend embedding would create several risks:

*   The frontend could copy media or claims and drift from the dated Finassert revision.
*   A “Run demo” button could be read as a guarantee of hosted execution even when Excel, a local checkout, or a required capability is absent.
*   Evidence could be shown without its source revision, synthetic-input boundary, or native-versus-replay status.
*   QuantSmith could accidentally become responsible for financial-rule semantics that belong to Finassert specs.

This spec therefore explores a discovery-and-orchestration layer, not a new validation engine or a hosted financial service.

## Goals

*   Define a versioned, machine-readable demo-pack contract that lets QuantSmith discover Finassert demos without scraping prose or hard-coding filenames.
*   Present analysts and prospective users with short clips, decks, practice inputs, and workflow steps in one navigable frontend experience.
*   Make every displayed result traceable to a Finassert revision, spec, artifact, input class, and verification status.
*   Let a user or agent launch only the workflow actions supported by the current host and report unavailable capabilities instead of pretending to run them.
*   Preserve synthetic-data, privacy, licensing, and native-acceptance boundaries across the integration.
*   Keep the integration additive and reversible so the existing local demo kit remains usable without QuantSmith.

## Non-Goals

*   Changing Finassert financial rules, tolerances, row identity, report schemas, or native Excel acceptance criteria.
*   Hosting arbitrary workbooks, private customer data, or untrusted agent code in QuantSmith.
*   Treating videos, decks, or replay output as a substitute for native Excel, Windows, web, or external review evidence.
*   Building a general workflow marketplace, billing system, or cross-repository package manager in this spec.
*   Requiring a network connection, QuantSmith account, or QuantSmith runtime for the existing local demo kit.

## Open Questions

*   Should QuantSmith consume a committed manifest from each repository, a generated release index, or both?
*   Which action types may run locally in the first integration: open file, view media, run a deterministic CLI replay, or launch an external host such as Excel?
*   Where should QuantSmith cache media and evidence, and how should it invalidate content when the source revision changes?
*   What trust and permission model is required before an agent can launch a workflow that reads or writes a user-selected file?
*   Should a demo package be identified by a repository commit, a semantic pack version, or a content digest with both commit and pack version retained?

## Critical User Journeys

### CUJ 1: Analyst discovers and understands a workflow

*   **Given**: QuantSmith has indexed a Finassert demo-pack manifest and the user has no private workbook loaded.
*   **When**: The user opens the Finassert collection, filters for an analyst workflow, watches a short clip, and opens the companion deck and synthetic practice input.
*   **Then**: The frontend shows the workflow steps, expected outcome, supported hosts, source revision, synthetic-data notice, and links to retained evidence. It does not imply that the video itself is a live validation run.

### CUJ 2: Agent runs a supported deterministic replay

*   **Given**: The user has selected a demo with a declared CLI replay action and the local capability check confirms the required Finassert checkout and runtime.
*   **When**: The user authorizes “Run replay.”
*   **Then**: QuantSmith launches the declared command within a bounded working directory, captures stdout/stderr and exit status, associates the output with the manifest digest, and renders the result as replay evidence. It refuses undeclared commands and reports missing capabilities without running.

### CUJ 3: User attempts a host-specific action without the host

*   **Given**: A workflow declares a native Excel step but the current QuantSmith host cannot reach Excel.
*   **When**: The user selects the native step.
*   **Then**: The frontend explains the missing capability, links to the recording runbook and practice input, preserves the step as incomplete, and does not promote prior replay evidence to native acceptance.

### CUJ 4: Agent resumes a changed package

*   **Given**: QuantSmith has cached a demo package and the repository publishes a new manifest digest.
*   **When**: The user reopens a saved workflow session.
*   **Then**: QuantSmith marks the prior run stale, shows the old and new package identities, and requires a fresh replay before displaying the new result as current.

--------------------------------------------------------------------------------

## Approval checkpoint

This section is the working problem statement, goals, boundaries, and user journeys for the proposed integration. It deliberately leaves the manifest source, action permissions, and package identity unresolved for the architecture section.

## Technical Plan (Architecture)

### Boundary and source of truth

Finassert publishes a demo-pack manifest beside the pack. The manifest is the
only machine-readable entry point QuantSmith consumes. It names files by
relative path, gives each payload a digest, and links claims to Finassert specs
and retained evidence. QuantSmith may index, cache, render, and launch declared
actions, but it does not infer workflow steps by parsing slide text or video
captions.

The first design should support two publication modes:

1. **Repository mode**: QuantSmith reads a manifest from a checked-out
   repository or an explicitly selected local directory. This keeps the
   existing offline demo kit useful and makes development easy to inspect.
2. **Release mode**: QuantSmith reads an integrity-checked manifest from a
   published Finassert release bundle. Release mode is a distribution concern
   and is not required for the first local pilot.

The manifest should include at least:

* `pack_id`, human title, description, pack revision, source repository,
  source commit, generated-at timestamp, and overall content digest;
* workflow records with audience, duration, learning objective, ordered steps,
  supported hosts, and synthetic-data declaration;
* payload records for video, caption, deck, practice input, runbook, replay
  command descriptor, and evidence, each with a relative path, media type, byte
  digest, and license/redistribution note where needed;
* evidence records that distinguish `illustrated`, `replay`, `native`,
  `external-review`, `blocked`, and `historical` status, with the linked
  Finassert spec and observation date;
* capability requirements and an action allow-list. A manifest can describe a
  command, but the QuantSmith executor must still validate the command type,
  working directory, arguments, time limit, output limit, and declared file
  access before launch.

### Components

* **Pack adapter**: Reads a repository or release manifest, verifies path
  traversal and digest rules, and emits a normalized catalog record. It never
  executes a payload during indexing.
* **Catalog and player**: Displays workflow cards, clips, decks, practice
  files, steps, evidence labels, source revisions, and support limits. It makes
  the synthetic-data and native-acceptance notices persistent rather than
  hiding them in a tooltip.
* **Capability broker**: Checks local prerequisites such as a Finassert
  checkout, Python environment, CLI entry point, Excel bridge, or network
  access. It returns `available`, `missing`, `denied`, or `unknown`.
* **Action broker**: Maps an allow-listed action descriptor to a host adapter.
  Initial actions should be `open_asset`, `view_asset`, `run_replay`, and
  `show_runbook`. `launch_native_host` may be described but remains disabled
  until a host adapter and permission model are verified.
* **Evidence ledger**: Records the action request, capability result, package
  digest, input digest, command descriptor, timestamps, exit status, output
  digest, and final evidence state. It marks results stale when any identity
  input changes.
* **Cache**: Stores immutable payloads by digest and separates media cache from
  executable/replay working directories. Cache entries never override a changed
  digest.

```text
Finassert repository or release bundle
        |
        v
  demo-pack manifest -- verify paths, digests, source revision
        |
        v
  QuantSmith pack adapter -----> catalog/player -----> analyst or agent
        |                                |
        |                                +--> view video/deck/practice/runbook
        v                                |
  capability broker ------------> action broker
                                      |       |
                                      |       +--> open/view asset
                                      |       +--> bounded CLI replay
                                      |       +--> native host adapter (gated)
                                      v
                                  evidence ledger
                                      |
                                      v
                               current / stale / blocked result
```

### Proposed interfaces

The exact language and transport belong to QuantSmith, but the boundary should
be expressible through a small host-neutral interface:

* `discover(source) -> PackDescriptor[]` reads and verifies manifests;
* `get_workflow(pack_id, workflow_id) -> WorkflowDescriptor` returns ordered
  steps and linked assets;
* `check_capability(requirements) -> CapabilityReport` performs read-only
  checks;
* `request_action(action_id, authorization) -> ActionReceipt` validates the
  allow-list and returns a receipt before execution;
* `execute_action(receipt) -> EvidenceRecord` runs only a permitted action and
  persists bounded output and status;
* `resume(receipt_id, package_digest) -> EvidenceRecord` refuses to resume a
  receipt against a different package or input identity.

These are proposed integration boundaries, not Finassert runtime APIs. The
frontend may call a QuantSmith service or local bridge, but it must not import
Finassert internals to reconstruct the catalog.

### Action and evidence states

The UI should render state from the ledger rather than from optimistic button
labels:

| State | Meaning | Allowed presentation |
| --- | --- | --- |
| `available` | Required assets and capabilities are present | Enable the declared action |
| `blocked` | A required host, permission, or input is missing | Explain the blocker and show runbook/fallback |
| `running` | A bounded action has started | Show progress and cancellation policy |
| `passed` | The declared replay or acceptance produced its expected result | Show output with source and input identity |
| `failed` | The action ran but did not meet its declared expectation | Show diagnostics and retain output |
| `historical` | Evidence is valid for an older package or source state | Show it as historical, never current |
| `stale` | Package, input, policy, or capability identity changed | Require a fresh action before current claims |

The frontend must not collapse `illustrated`, `replay`, and `native` into one
generic “verified” badge. A native Excel result remains native evidence; a CLI
replay remains replay evidence.

### Security and operational boundaries

The first integration should default to no execution. Viewing a manifest, media,
deck, runbook, or evidence file is read-only. `run_replay` requires explicit
user authorization, a synthetic or user-selected input declaration, a bounded
working directory, no ambient secrets, and limits for time, memory, output size,
and child processes. The action descriptor must not accept shell interpolation
or arbitrary URLs as command arguments. QuantSmith must show the exact declared
command or a safe normalized summary before launch.

Private workbooks and credentials must never enter a committed demo pack or the
frontend cache. If a user elects to run a practice workflow on private data, the
result belongs to the local session and is not uploaded by this spec. Hosted
execution, multi-tenant isolation, signing infrastructure, and native Excel
automation require separate security review before they can move out of the
deferred scope.

### Performance and rollout

Indexing should verify manifests without loading video or deck contents. Media
is fetched lazily and cached by digest. Catalog pages should remain usable when
assets are offline by showing metadata and local fallback links. The pilot can
ship as a feature-flagged QuantSmith adapter with a repository-mode fixture,
then add release-mode ingestion after the manifest and evidence contracts have
survived review. Removing the adapter must not remove or rewrite Finassert's
local demo files.

## Alternatives Considered

No alternative has been rejected or approved by the author. The architecture
above is a working proposal; the options below need evaluation against the actual
QuantSmith frontend and workflow contracts before an implementation choice.

### A. Link to the existing offline demo kit

QuantSmith displays a link to Finassert's existing demo library and leaves the
user to navigate its files and runbook.

* **Benefits:** Small integration, no duplicated manifest, and the existing
  offline experience remains the source of content.
* **Costs:** QuantSmith cannot reliably discover individual steps, check host
  capabilities, or associate a replay with its evidence. Users leave the
  workflow catalog to navigate a separate experience.
* **Where it fits:** An initial read-only pilot, or when QuantSmith has no
  supported local execution bridge. It falls short if guided, reusable actions
  and machine-readable evidence are required.

### B. Finassert-owned manifest and QuantSmith adapter

Finassert publishes a versioned description of its assets, evidence, and
declared actions; QuantSmith indexes that description and delegates supported
actions through its own host adapters.

* **Benefits:** Ownership and provenance remain close to the artifacts, while
  QuantSmith can present a consistent workflow across repositories.
* **Costs:** Both projects must maintain a shared contract, version handling,
  and action validation. A digest verifies content identity but does not by
  itself establish that a publisher or action is trustworthy.
* **Where it fits:** A cross-repository pilot with agreed schema ownership and
  a real need for discovery. It fails if QuantSmith's existing workflow model
  cannot represent the package without a costly parallel abstraction.

### C. QuantSmith-owned workflow definitions

QuantSmith defines the demo steps and links directly to pinned Finassert
artifacts; Finassert continues to publish the existing kit without a new pack
contract.

* **Benefits:** Fits an existing QuantSmith workflow model if one already
  exists and avoids imposing a new manifest format on Finassert.
* **Costs:** A second repository must track changed filenames, provenance,
  evidence, and support claims. Coordinated changes and compatibility checks
  are needed to prevent drift.
* **Where it fits:** QuantSmith already has a mature reusable-workflow schema
  and maintainers accept ownership of the mapping. It fails when the mapping
  cannot be updated or verified alongside Finassert changes.

### Decision evidence required

Inspect QuantSmith's actual catalog, workflow definitions, execution and
permission model, and deployment environment before choosing. Compare the
options using a single representative Finassert demo, including offline access,
content updates, evidence labeling, maintenance ownership, and an unavailable
Excel host. Record the chosen option and rationale in the permanent spec;
neither the draft interface names nor the component diagram establish an
implemented QuantSmith capability.

## Detailed Implementation Plan

This is an exploratory plan, not authorization to implement a particular
architecture. QuantSmith's repository and existing workflow contracts have not
yet been inspected. Resolve the alternatives and ownership before writing an
integration; do not invent frontend paths or APIs.

### Milestones

1. **Inventory both projects.** In Finassert, inspect `demo/README.md`,
   `demo/kit/START-HERE.html`, `demo/kit/SHA256SUMS.txt`, the scripts and
   evidence, and specs [0015](../0015/spec.md),
   [0016](../0016/spec.md), [0018](../0018/spec.md), and
   [0020](../0020/spec.md). In QuantSmith, identify its frontend entry
   points, reusable workflow model, existing integrations, execution bridge,
   permissions, deployment and test conventions. Record exact paths and
   revisions before choosing an approach.
2. **Compare the alternatives.** Map one holdings demo and one monthly
   performance demo to each viable option. Evaluate discovery, maintenance,
   provenance, offline access, accessibility, capability failure, and the
   boundary between viewing and execution. Record the decision and owner in
   the permanent specification. If QuantSmith's existing model meets the
   requirements, prefer adapting to it over creating a competing model.
3. **Specify the chosen contract.** Define package and workflow identity,
   compatibility, content integrity, asset and evidence references, action
   permissions, version evolution, stale behavior, and failure states. Define
   how publisher trust is established separately from content digests. Decide
   whether a manifest is necessary and where it lives. Review the contract with
   maintainers of both repositories.
4. **Build a read-only pilot.** In the selected QuantSmith frontend integration
   points, present the two demos with captions, practice inputs, support limits,
   source revision, and links to retained evidence. Implement any agreed
   Finassert metadata beside the kit and document regeneration and ownership.
   Keep the existing offline kit usable. Record exact created and modified files
   in the permanent plan before implementation.
5. **Evaluate a replay pilot separately.** Only after the execution and
   permission model is agreed, add a narrowly scoped synthetic CLI replay using
   existing QuantSmith mechanisms where available. Capture the actual input,
   policy, source, result and status; display missing capabilities and stale
   results. Native Excel launch remains dependent on a separately verified
   adapter and host acceptance.
6. **Review and hand off.** Compare the pilot with the acceptance criteria,
   retain actual observations and limitations, update the appropriate specs,
   tasks, handoffs and project roadmap, and obtain cross-repository review before
   declaring the integration supported.

### Known files and ownership

* `specs/0022/spec.md`, `plan.md`, `tasks.md`, `roadmap.md`, `AGENTS.md`,
  `contracts.md`, and `handoff.md`: canonical proposed requirements, execution
  record and constraints for this exploration.
* `specs/README.md`, `docs/roadmap.md`, and `docs/handoff.md`: catalog and
  project-wide status, dependencies and priorities.
* `demo/README.md` and files under `demo/kit/`: existing source material to
  inspect; modify or add metadata only after selecting a contract, retaining
  dated artifacts and their integrity records.
* QuantSmith files: **unidentified** until its repository is inspected. The
  implementation plan must enumerate exact paths and owners after discovery.

### Verification

For the specification, verify local links and anchors, run the strict docs build
and whitespace checks required by Finassert's contributor guide. For a future
pilot, test discovery and rendering against real retained assets, captions and
keyboard navigation; check missing, altered and stale content; and exercise an
unavailable Excel host. If execution is implemented, test explicit consent,
declared command validation, denied permissions, bounded failure and cancellation,
and reproducible results against the existing CLI evidence. Run each repository's
relevant tests and record actual versions, inputs, outputs and limitations.
No native acceptance follows from a frontend demonstration or CLI replay.
