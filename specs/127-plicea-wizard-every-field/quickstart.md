# Quickstart: checking the wizard for every field

In etalii.adp.ide.plicea, with etalii.adp cloned beside it.

## Build and open

```text
npm ci
npm run generate
npm run build
node test/e2e/serve.mjs dist/pages 8080
```

Open `http://localhost:8080/projects/index.html?backend=browser` and choose New Project.

## By hand

1. The first step asks what the project is for; software is one field among the others ([spec](plicea-wizard-every-field.spec.md), story 1).
2. Choose a field that is not software, type a name, Create Project: the project opens with that field's usual tools as items.
3. Choose software: the six kinds show, and a kind with a name makes the project of spec 125.
4. Type "write the score for a string quartet": the tool for sheet music is proposed, with "score" as its reason. Type "xyzzy": the wizard says nothing fits.
5. Choose "Help me choose", answer or pass: tools are proposed.
6. Point at a tool: its sentence, its picture and what the project starts with.
7. Next: the step Tools; with no software chosen, no step asks about languages or hosting.

## By test

```text
node test/unit/run.mjs wizard-guide
node test/unit/run.mjs wizard
node test/unit/run.mjs tool-discovery
node test/e2e/run.mjs "wizard"
```

What each holds is in [contracts/wizard-catalogue.md](contracts/wizard-catalogue.md) and [contracts/proposals.md](contracts/proposals.md). The full run is the pull request's checks.

## Measurements for the record

SC-001, SC-002, SC-004 to SC-006 and SC-009 by the tests above; SC-003 by the count the unit test prints; SC-008 against a build of the commit before part A, on the same computer; SC-007 with a person and a clock.
