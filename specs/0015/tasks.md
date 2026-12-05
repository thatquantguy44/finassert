# 0015 — Verified upstream release bundles: tasks

## Release bundle

- [x] Define producer/consumer identity and integrity contracts.
- [x] Implement deterministic sidecars and offline verification.
- [x] Test tampering, metadata, source parity and unsafe input cases.
- [x] Integrate existing verified release workflow and document commands.
- [x] Verify a real clean-source bundle and record evidence in handoff.md.

## Ordered six-slice delivery

- [x] 1. Verified release bundle (0015).
- [x] 2. Bounded property generators and financial identities (0009).
- [x] 3. Excel input hardening (0013).
- [x] 4. Minimum cash buffer (0012 U-05).
- [x] 5. Facility capacity, continuity and maturity (0012 U-06).
- [x] 6. Treasury policy pack and interface parity (0012 U-07).

Check only with acceptance evidence; the owning specs define each later contract.

## Installed-smoke maintenance

- [x] Align the XLSX installed-smoke inventory with the `Policy` sheet required
  by [0013](../0013/spec.md#data-contracts), including reports without policy
  context. Isolated distribution verification and 56 release/XLSX tests pass;
  see the [handoff](handoff.md). Financial/report-writer behavior is unchanged.
