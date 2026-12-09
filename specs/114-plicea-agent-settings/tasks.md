# Tasks: Agent Settings in Plicea, Layered and Without Defaults

**Input**: [plicea-agent-settings.spec.md](plicea-agent-settings.spec.md), [plan.md](plan.md)

**Format**: `- [ ] [ID] [P?] [Story?] Description [requirements]`. `plicea` is `etalii.adp.ide.plicea`. A task is ticked only once the pull request it landed in has merged.

**Delivery**: phases 1 to 4 one pull request into `develop` of `etalii.adp.ide.plicea`, naming this folder and the etalii.adp commit its tasks were taken from; phase 5 the ticks here.

## Phase 1: The rule and the contract

- [ ] T001 `plicea/src/core/storage/rules.ts`: `AGENT_SETTINGS` with the keys `agent.connection`, `agent.model.api`, `agent.model.endpoint`, `agent.model.name`, `agent.model.key`, `agent.acp.command`, `agent.acp.arguments`, the levels each may be set at, which is secret, and each check; `agentLevelsOf`, `agentValueRefused` [FR-001 to FR-007, FR-024 to FR-026]
- [ ] T002 Test first: `plicea/test/unit/agent-settings.test.ts` for the rule: levels, address check, command check, no defaults [FR-004, FR-007, FR-024, FR-025, FR-027]
- [ ] T003 `plicea/src/core/storage/contract/adp/storage/v1/layers.proto`: `LAYER_USER`, the secret names of each level, `secrets_locked`, `SetSecret`; `npm run generate` [FR-016, FR-020, FR-022]

## Phase 2: The storage (US2, US4, US5)

- [ ] T004 `plicea/src/core/service/workspace/stores/secrets.ts`: the files of the host instance's secrets and of each account's, read and written only by the program, and `agentSettingsFor(workspace, account, project)` [FR-016, FR-018, FR-021, FR-029]
- [ ] T005 `plicea/src/core/service/workspace/stores/layers.ts`: refusals of FR-024 and FR-025 and of FR-004 and FR-007; secret names in every snapshot; `SetSecret` at the user level in the user portal and at the host level at the administration portal [FR-017 to FR-020, FR-024, FR-025]
- [ ] T006 `plicea/src/core/storage/stores/layers.ts`: the secret names and `setSecret` [FR-020]
- [ ] T007 Test: `plicea/test/unit/agent-secrets.test.ts`: a key kept is in one file of the settings folder, per account, in no snapshot; a hand-edited project file's address, command and key do not hold; nothing set reads as not set [FR-016 to FR-018, FR-021, FR-024, FR-029, SC-002 to SC-004]

## Phase 3: The page (US1, US2, US3)

- [ ] T008 `plicea/src/core/client/common/ide/layered.ts`: the Agent page and its settings, levels per setting, no fallbacks, values at a forbidden level not read [FR-009, FR-010, FR-024, FR-027]
- [ ] T009 `plicea/src/core/client/common/settings/dialog.tsx` and `settings.css`: rows with a reason they cannot be set at the chosen level and a note, the kinds `secret` and `lines`, "Not set" [FR-010 to FR-013, FR-028]
- [ ] T010 `plicea/src/core/client/common/ide/settings.ts`: rows of the Agent page, "Not set" taking a setting away, staged secrets kept with `setSecret` on OK [FR-012, FR-013]
- [ ] T011 The administration portal's dialog shows the Agent page at the Host instance level [FR-009, FR-019]

## Phase 4: Checks

- [ ] T012 `npm run check`, the unit tests of the settings and the e2e walk of the Settings dialog; the pull request's checks for the rest [SC-001]

## Phase 5: Record

- [ ] T013 Tick the tasks of the merged pull request here
