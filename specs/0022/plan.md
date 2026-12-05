# 0022 — Plan

1. Inspect the actual QuantSmith repository, workflow model, frontend,
   execution and permissions at a recorded revision.
2. Compare the three [alternatives](design_draft.md#alternatives-considered)
   with holdings and monthly-performance examples; document a decision and
   ownership before designing implementation.
3. Define the chosen contract and exact affected files in both repositories.
4. Design a read-only pilot, then separately evaluate an authorized synthetic
   replay. Native host automation requires its own verified adapter.
5. Review and record evidence against [acceptance criteria](spec.md#acceptance-criteria).

The [working implementation plan](design_draft.md#detailed-implementation-plan)
contains suggested checks. Follow `CONTRIBUTING.md` for documentation
verification; run each repository's relevant runtime tests when code changes.
