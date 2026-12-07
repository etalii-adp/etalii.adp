# Creating a new repository in etalii-adp

The rules every repository in the `etalii-adp` GitHub organization follows. Work through the list when a repository is created, so none of them is forgotten.

## Name

- All lowercase, dot-separated, starting with `etalii.adp`: `etalii.adp` for the specifications, `etalii.adp.ide.<host>` for a host: the six IDE hosts (`standalone`, `desktop`, `intellij`, `vscode`, `eclipse`, `thinkrail`) and the two hosts that are not IDEs, Notion (`notion`) and Claude (`claude`), which keep the `ide` segment although they are not IDE hosts. The hosted experiment, Plicea, is `etalii.adp.ide.plicea` (since 2026-12-06, etalii.adp spec 103), and a repository that only publishes another's website takes that repository's name with `.site` (`etalii.adp.ide.plicea.site`). Akmeon, the website that documents the tools and languages, is `etalii.adp.ide.akmeon`, published by `etalii.adp.ide.akmeon.site` (since 2026-12-06, etalii.adp spec 104).
- Public, in the `etalii-adp` organization, not under a personal account (every repository was made public on 2026-09-27, so its build badge shows to every visitor and its workflows run on GitHub's hosted runners for free).
- Three repositories serve GitHub Pages. `etalii.adp.site` serves the `etalii.net` domain: the principles page of ADP at `/adp/`, redirects from the former documentation addresses to akmeon.net and the schemas at their former addresses, and redirects the root to `/adp/`. `etalii.adp.ide.akmeon.site` serves `akmeon.net`, Akmeon, built from `etalii.adp.ide.akmeon`'s `develop` (spec 104). `etalii.adp.ide.plicea.site` serves `plicea.net`, Plicea's website, built from `etalii.adp.ide.plicea`'s `develop` (spec 103). No other repository has a Pages site: `etalii.adp.ide.notion` has none of its own, and its Notion add-ons are published by the site's `deploy` under `/adp-notion`; `etalii.adp.ide.plicea` publishes nothing itself. A repository with a Pages site deploys it from an Actions workflow on `develop`, and its custom domain is set in its Pages settings and verified for the organization, with HTTPS enforced.

## Branches

- **Default branch: `develop`.** Create it as the first branch, or rename `main`/`master` to it straight away (Settings → General → Default branch).
- **Feature work on `features/<name>`**, one branch per feature, in its own worktree. The one exception is `claude/<name>`, which Claude's cloud sessions are handed by their harness.

## Delivery

- **Nothing reaches `develop` except through a pull request.** A feature branch is never merged locally into `develop`, by a person or an agent.
- **Merge with a merge commit**, never a squash or a rebase, so a worktree's branch can be recognised as landed afterwards.
- **After the pull request is merged or closed**, delete the branch locally and on `origin`, and remove the worktree.

## GitHub settings (Settings → General)

- **Pull Requests:** tick only "Allow merge commits"; untick "Allow squash merging" and "Allow rebase merging".
- **Tick "Automatically delete head branches".**
- **A ruleset on `develop`** (Settings → Rules → Rulesets), named `develop`, targeting the default branch: restrict deletions, block force pushes, require a pull request with merge commits as the only allowed method and no approvals, and require the status checks of every `Build` job that runs on a pull request (or one `complete` job that needs them all, as `etalii.adp.site` and `etalii.adp.ide.akmeon` have). Rulesets are free since the repositories were made public; with one, a pull request set to auto-merge merges by itself once its checks pass, and nothing reaches `develop` by a direct push. Every repository has one since 2026-12-07. A job added to `Build` is added to the ruleset in the same change, or covered by `complete`.
- **Tick "Allow auto-merge"**, so agents can set a pull request to merge when its checks pass.
- **Untick "Wikis"** under Features: the documentation lives at akmeon.net and in the repository.

## Files the repository starts with

- **`CLAUDE.md`** stating the branch and delivery rules above, so every agent reads them. `etalii.adp.ide.plicea.site/CLAUDE.md` is the smallest complete example to copy, including its section saying that the repository's specifications are written in `etalii.adp`.
- **No Spec Kit setup of its own.** Every repository's features are specified in `etalii.adp`'s `specs/`, with `etalii.adp`'s `.specify/` and skills (since 2026-10-05). If the new repository has principles of its own, they go in `etalii.adp/.specify/memory/repositories/<repository>.md`. Add a `.gitattributes` that keeps `*.sh` LF, and ignore `.claude/settings.local.json`. `etalii.adp.ide.standalone` keeps its own planning, with spec-workflow.
- **`LICENSE`** with the Apache License 2.0 text, copied from any other repository, with the appendix's copyright line filled in as `Copyright © Peter Vrenken 2026` rather than left as the template's `Copyright [yyyy] [name of copyright owner]`, so the site can record the copyright holder beside the licence.
- **`.github/workflows/build.yml`, named `Build`, in the first pull request**, following `specs/001-ci-and-badges/contracts/build-workflow.md` in `etalii.adp`: it runs on pull requests into `develop`, on `develop` and on manual dispatch, every job on `ubuntu-latest`, and checks whatever the repository holds, even before there is code to build. On pull requests it also runs a `terminology` job that checks the repository against the ADP glossary, fetching `.github/scripts/terminology-check.py` and `docs/terminology-check.json` from `etalii.adp`'s `develop` (spec 002); copy that job from any existing repository's `build.yml`.
- **`README.md`** with the repository's name, one line on what it is for, and its build badge on the line after the heading, exactly as `specs/001-ci-and-badges/contracts/badge.md` in `etalii.adp` gives it. The one exception is `etalii.adp.ide.vscode`, whose `README.md` is its page on the Visual Studio Marketplace and Open VSX and carries their badges instead.
- **A row in both build tables**: the organization profile (`.github`, `profile/README.md`) and the site (`etalii.adp.ide.akmeon`, `src/data/builds.ts`). Renaming the repository or its workflow, or making it private, updates the readme and both tables in the same change.

## Access for Claude

- **The Claude GitHub app** is installed on the organization; check the new repository is covered (all repositories, or add it to the selected list).
- **Add the repository to the Claude project's settings** (Project settings → Resources), so threads can clone it.
- **Name clash:** a cloud session checks every repository out at `<name>`, so two repositories with the same name under different owners cannot share a session.
