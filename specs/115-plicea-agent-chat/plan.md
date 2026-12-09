# Implementation Plan: A Conversation With the Person's Own Agent in Plicea

**Spec**: [plicea-agent-chat.spec.md](plicea-agent-chat.spec.md) | **Code**: `etalii.adp.ide.plicea`

## Approach

- `src/core/service/workspace/agent/conversations.ts`: what the example agent did to keep conversations (read, keep in `agent/<project>.json` of the data folder, tell changes, rename, delete, refuse a second question while answering), taken out of `example/agent.ts` so that both use it. It is given an `answer(project, call, conversation, question, about)` that gives the answer's text, items and steps.
- `src/core/service/workspace/agent/connected.ts`: the answer of the agent the settings name, read with `agentSettingsOf` (spec 114) for the account that asks. No connection: the example agent where the workspace has one, else refused `not-connected`.
- `src/core/service/workspace/agent/model.ts`: one request per question with `fetch`, the whole conversation as turns: Anthropic `POST {address}/v1/messages` (`x-api-key`, `anthropic-version`), OpenAI and OpenAI-compatible `POST {address}/chat/completions` (`Authorization: Bearer`), Gemini `POST {address}/v1beta/models/{model}:generateContent` (`x-goog-api-key`). An address that already ends in the path is taken as it is. Two minutes at most.
- `src/core/service/workspace/agent/acp.ts`: a child process per conversation, newline-delimited JSON-RPC 2.0: `initialize` (protocol version 1, no file system, no terminal), `session/new` in the project's folder with no MCP servers, `session/prompt` per question; `session/update` `agent_message_chunk` makes the text, `tool_call` titles the steps; `session/request_permission` is answered cancelled; any other request of the agent is refused. Ended on exit.
- `stores/others.ts` serves the conversations always; the worker keeps the example agent (the showcase never starts a program or reaches a model).

## Constitution check

Plicea's principles: storage boundary kept (pages unchanged, the program alone reaches a model or starts a program); nothing tool-specific in core; tests beside the code (`test/unit`).
