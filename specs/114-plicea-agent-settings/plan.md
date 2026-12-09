# Implementation Plan: Agent Settings in Plicea, Layered and Without Defaults

**Branch**: `claude/project-thread-o2vm4a` (the cloud session's harness names it; in place of `features/114-plicea-agent-settings`) | **Date**: 2026-12-09 | **Spec**: [plicea-agent-settings.spec.md](plicea-agent-settings.spec.md)

**Input**: the specification; Peter asked for work to start at once (2026-12-09, 13:50 Berlin).

## Summary

The agent's settings join the settings the Settings dialog already sets at four levels (`layered.ts`, store `Layers`), on a page of their own, "Agent". One table in `src/core/storage/rules.ts`, which pages and the program both import, says for each agent setting the levels it may be set at, whether it is a secret, and how a value is checked (FR-026). Non-secret values are kept where every other setting of their level is kept. Secrets get two calls of their own on the `Layers` contract and are kept by the program in its settings folder, per account for the user level and once for the host instance; a page learns their names only (FR-016 to FR-020).

## Technical Context

- **Language**: TypeScript, as Plicea; Protocol Buffers for the contract (`npm run generate`).
- **Dependencies**: none new.
- **What changes in etalii.adp.ide.plicea**:
  - `src/core/storage/rules.ts`: `AGENT_SETTINGS` (key, levels, secret, check), `agentLevelsOf(key)`, `agentValueRefused(key, value)` (research R1, R3).
  - `src/core/storage/contract/adp/storage/v1/layers.proto`: `LAYER_USER`; `LayersSnapshot.host_secrets`, `user_secrets`, `secrets_locked`; `rpc SetSecret(SetSecretRequest) returns (Done)` (R2).
  - `src/core/storage/stores/layers.ts`: the secret names of each level, and `setSecret`.
  - `src/core/service/workspace/stores/secrets.ts` (new): the secret files, read and written for one account or the host instance; `agentSettingsFor(workspace, account, project)`, the reading of FR-021.
  - `src/core/service/workspace/stores/layers.ts`: refuses an agent value at a level it may not be set at and a value its check refuses; answers the secret names; serves `SetSecret` (user level in the user portal, host level at the administration portal).
  - `src/core/client/common/ide/layered.ts`: the Agent page's settings; `Setting.levels`, `Setting.secret`, `Setting.when` (the connection a row belongs to); no fallback for them (`fallback: ''`, shown "Not set"); a value at a level a setting may not be set at is not read (FR-024).
  - `src/core/client/common/ide/settings.ts`, `src/core/client/common/settings/dialog.tsx`: rows with `locked` and `note`, the kinds `secret` and `lines`, "Not set" for a row nothing sets, a staged secret kept with `setSecret` on OK.
  - `src/core/client/admin/main.ts` (or where the portal's dialog is named): the Agent page in the administration portal's dialog.
  - Tests: `test/unit/agent-settings.test.ts` (the rule, resolution, refusals), `test/unit/agent-secrets.test.ts` (the program's files, per account, no secret in an answer).
- **What does not change**: the agent tool window, the runtime, any other host.

## Research

- **R1, where the rule lives**: pages may import `storage/rules.ts`, and the program already imports it; a table there is the one rule both sides follow (FR-026). Alternative: a rule per side, refused by FR-026.
- **R2, secrets on the Layers contract**: the dialog already reads `Layers` for every level but the user's, and the user level of the other settings is kept with the identity's settings, which are written into the person's `.adp` in the data folder, a git repository (spec 101). Secrets cannot go there (FR-017), so they get a store of their own in the program's settings folder, reached through two additions to `Layers` rather than a new service, so that the dialog keeps one source per level. A storage in the page answers no secrets and says why (`secrets_locked`, FR-022).
- **R3, no defaults**: every agent setting has `fallback: ''`; a choice offers "Not set" as its first entry, which takes the setting away at the chosen level rather than setting an empty value; text fields have no placeholder (FR-028).
- **R4, levels a setting may not be set at**: the page does not read such a value, the dialog disables the field at that level with the reason, and the program refuses to write one and does not read one from a hand-edited file (FR-024, FR-025).

## Constitution check

Plicea's principles (etalii.adp `.specify/memory/repositories/etalii.adp.ide.plicea.md`): pages reach data only through the storage boundary (kept: `rules.ts` and the `Layers` store); the program runs no code it was not asked to (kept: nothing of option B runs, FR-008); what is secret stays out of everything git tracks (kept, FR-016, FR-017).
