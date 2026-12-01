# Elephant-Goldfish Model for contributors

Use the Elephant-Goldfish Model (EGM) to develop a design with repository
context, then review it in fresh sessions. Start with the [master handoff](handoff.md)
and the [spec catalog](https://github.com/thatquantguy44/finassert/tree/main/specs).
The numbered spec owns requirements. A maintainer resolves design trade-offs
and approves the reviewed revision. Record decisions and verification in the
local handoff and follow the repository's
[checkpoint workflow](https://github.com/thatquantguy44/finassert/blob/main/CONTRIBUTING.md#master-handoff-checkpoints).

## Install the pinned plugin

The contributor baseline is EGM 0.1.1 at commit
`46933754e63c0424daa9c270d7e0734245d79560`. From a parent directory outside the
Finassert checkout, get the complete upstream release tree.

```sh
git clone https://github.com/google/elephant-goldfish-model.git
git -C elephant-goldfish-model switch --detach 46933754e63c0424daa9c270d7e0734245d79560
git -C elephant-goldfish-model rev-parse HEAD
```

### Codex CLI

From the same parent directory, register the pinned local marketplace and
install the plugin.

```sh
codex plugin marketplace add ./elephant-goldfish-model
codex plugin add egm@egm
codex plugin list
```

Start a new Codex session in Finassert and open the skill picker. The pinned
installation and cached payload were verified on Codex CLI 0.172.0-alpha.2.
The Codex app server listed all eight skills. End-to-end skill execution in an
interactive session remains pending. If an `egm` marketplace already exists, inspect its source before
changing it.

### Other agent hosts

Use the [pinned upstream harness guide](https://github.com/google/elephant-goldfish-model/blob/46933754e63c0424daa9c270d7e0734245d79560/docs/harnesses.md)
for supported install methods and host limitations. Finassert host acceptance
outside Codex CLI installation is pending. An agent without a plugin system
can read the skill, persona, and standard files from the pinned checkout and
follow the workflow below. Check isolation and delegation capabilities in
the current session, even when the host supports them in other sessions.

## Choose a workflow

| Skill | Use in Finassert |
| --- | --- |
| `egm-brainstorm` | Explore a proposal with the relevant specs, prior decisions, and code. Capture the agreed direction in a concept brief. |
| `egm-draft` | Draft interactively in scratch, then map decisions to the numbered spec, plan, and tasks. |
| `egm-review` | Run the full five-stage review or select the spec-only or plan-only preset and record which stages ran. |
| `egm-resolve` | Present findings and proposed dispositions. Apply approved edits and re-review the changed inputs. |
| `egm-lite` | Use the short workflow for a bounded fix or revision. Follow the relevant spec and checkpoint rules. |
| `egm-review-loop` | Review an existing artifact using named reviewers and standards. Agree on stopping criteria and an iteration cap before dispatch. |
| `egm-bootstrap` | Generate suggestions in scratch for a bounded code area. Compare them with existing docs before applying approved edits. |
| `egm-drift-report` | Compare named docs with a pinned source revision. Cite file and line evidence and let the maintainer choose whether docs or code should change. |

Keep generated drafts and reports in scratch. When the host lacks artifact
redirection, use a disposable working copy and carry approved edits back to
the numbered workspace.

## Run an independent review

1. **Prepare the draft.** The Elephant reads the current handoff, related
   specs, code, and tests. Fix the review scope and identify the draft by
   commit or file digest, plus the source commit and rubric revision.
2. **Start fresh reviewers.** Send each reviewer only the artifact or
   section, its persona and rubric, and the source files agreed for that
   stage. The comprehension stage receives the document alone as its
   review material. Exclude prior chat, author reasoning, earlier reviewer
   findings, and unrelated or confidential files. Use synthetic data for
   examples.
3. **Record results.** Capture findings with evidence and report partial or
   unavailable stages explicitly. If native isolation is unavailable, a
   human can open a fresh session where policy permits and paste only the
   agreed review material. When no isolated route is available, keep the
   review status unavailable.
4. **Resolve and verify.** Have the maintainer record a disposition for each
   finding and approve a specific revision. Carry accepted changes into the
   numbered files and verify implementation through the repository's
   deterministic tests.

## Record and resume a review

Keep sanitized evidence in or linked from the numbered spec workspace. Use this
checklist when starting or resuming a review.

- Record spec number, target file or section, draft commit or digest, source
  commit and selected references, and EGM pin.
- Record host/version, reviewer persona, rubric, preset/stage, and whether a
  fresh context was observed. Give each stage its actual status.
- For each finding, record the evidence, associated requirement if applicable,
  and human disposition. Record the approval date and approved revision, and
  link deterministic verification separately.
- On resume, compare the current draft, sources and rubric against the saved
  review inputs. Continue only for the same inputs. Mark affected findings
  stale and re-run their stages when the inputs changed.

## Update or remove

Keep the checkout at the documented revision. For an update, review the
upstream manifest and license, record the proposed SHA, and repeat the
applicable install and review checks before changing the baseline. To roll
back, restore the previously verified checkout and reinstall from it.

In Codex CLI, remove the local installation with `codex plugin remove egm@egm`.
If the marketplace was added solely for this plugin, remove it with
`codex plugin marketplace remove egm`. Retained review records continue to
identify the original pin.

The plugin is distributed by upstream under [Apache-2.0](https://github.com/google/elephant-goldfish-model/blob/46933754e63c0424daa9c270d7e0734245d79560/LICENSE).
Finassert's Python installation and release artifacts do not include the
plugin.
