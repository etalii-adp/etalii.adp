# Contract: the order of Stage A

1. Merge this plan and tasks; write the principles files (T-phase 1).
2. Tell, through the coordinator, every thread and routine that writes to `etalii.adp.site`: the refresh workflow (hourly at :17), the nightly docs check, catalogue sync, upkeep, and any thread with an open PR there. Ask each to land or park.
3. List open PRs of `etalii.adp.site`; each merges before the cut-over or is carried to akmeon after it (FR, edge case). Disable `refresh.yml` and `catalogue-sync.yml` in `etalii.adp.site` (workflow disable), so no procedure writes there during the move.
4. Name the cut-over commit: `etalii.adp.site`'s `develop` head at that moment, recorded in `record.md`.
5. Merge the history into akmeon (R1); first PR green.
6. Re-root and rename (R2, R3); akmeon.site publishes (R4); Peter's domain steps; akmeon.net answers every address of contracts/site-layout.md.
7. Only then: the etalii.adp.site reduction PR (R5) merges, so etalii.net never redirects to an address akmeon.net does not answer yet.
8. Re-enable the procedures in akmeon once the App and secrets are there (R9); tell the threads and routines the new repository; update project memory.
