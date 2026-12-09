# Tasks: A Conversation With the Person's Own Agent in Plicea

Taken from this folder; code in `etalii.adp.ide.plicea`.

## Phase 1: Conversations

- [ ] T001 Take the keeping of conversations out of the example agent into `etalii.adp.ide.plicea/src/core/service/workspace/agent/conversations.ts`; the example agent answers through it (FR-001, FR-004, FR-005)
- [ ] T002 Serve the conversations in every program workspace, answered by the connected agent, the example agent, or refused (`etalii.adp.ide.plicea/src/core/service/workspace/stores/others.ts`, `agent/connected.ts`) (FR-002, FR-003, FR-006)

## Phase 2: Option A

- [ ] T003 The four APIs in `etalii.adp.ide.plicea/src/core/service/workspace/agent/model.ts` (FR-007 to FR-011, FR-017)

## Phase 3: Option B

- [ ] T004 ACP client in `etalii.adp.ide.plicea/src/core/service/workspace/agent/acp.ts` (FR-012 to FR-016, FR-018, FR-019)

## Phase 4: Tests and docs

- [ ] T005 `etalii.adp.ide.plicea/test/unit/agent-model.test.ts`: each API against a local server, the key only in the request (SC-001, SC-003)
- [ ] T006 `etalii.adp.ide.plicea/test/unit/agent-acp.test.ts`: a small ACP agent in Node answers two questions in one session, a permission is refused (SC-002)
- [ ] T007 `etalii.adp.ide.plicea/README.md`: the Agent tool window talks with the agent set in Settings › Agent
