# Quickstart: checking the Claude Project Viewer by hand

Hand-run steps target Windows on Fractal (PowerShell), paths under `C:\git\adp`; full test runs go on the Mac mini.

## 1. Local Claude Code projects (the default)

```powershell
cd C:\git\adp\etalii.adp.ide.plicea
git fetch origin develop
git switch develop
git pull
npm ci
npm run application
```

1. Open a project, add a Claude Project Viewer item: it shows one line, "Choose a project in the Properties."
2. In the Properties, open the Project dropdown: it lists the folders Claude Code worked in. Choose this repository's folder. The file now holds `project:` and `name:`; Undo takes it back.
3. The list shows the sessions of that folder, newest first. Choose one: its messages show, tool calls folded.
4. Start `claude` in that folder in a terminal and ask something: within 10 s the session moves to the top as running, and its messages appear.
5. In the prompt panel of another, idle session, keep the model, type a question, Send: the answer appears. Sending to the running one is refused with a reason in Problems.
6. Settings, Tools, Claude Project Viewer: set the claude.ai sign-in token; the usage line shows the five-hour and weekly use.
7. Close and reopen the item: the list shows at once from kept data. Forget Kept Data empties `data\tools\ai-anthropic-project`.

## 2. Managed Agents sessions

Set Source to Managed Agents sessions and an API key with agents: agents are the projects, sessions the threads; a message sent from the panel arrives in the session and its answer streams in.

## 3. Claude Compliance API

Set Source to Claude Compliance API with an access key of an Enterprise organization: claude.ai's projects are listed, their chats and sessions read; the prompt panel says the source is read-only; changes show within *Check every* minutes.

## 4. The online version

At plicea.net, add the item: it says the tool needs the Plicea program to keep a key, and nothing else.

## 5. Tests

```powershell
node test/unit/run.mjs project-file.test.ts sources-local.test.ts sources-compliance.test.ts sources-managed.test.ts tool-calls.test.ts kept-watch.test.ts agent-claude-project.test.ts
node test/e2e/run.mjs 'claude project viewer'
```
