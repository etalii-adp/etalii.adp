# Record: what was built, measured and found

What the tasks of [tasks.md](tasks.md) ask to be noted. Every path is from `etalii.adp.ide.plicea/` unless it starts with `specs/`. Runs named here were made in December 2026 in a cloud container with Node.js 22 and git 2.43, and by the Build workflow on every pull request.

## 1. The pull requests

| Part | Pull request | What it brought |
| --- | --- | --- |
| 1 | Plicea 82 | The git port (`src/git/port.ts`): one question for each row of the program's table, each with a typed answer. `src/git/program/answers.ts` runs a row and reads what git wrote, the one place where that is read; every module of `src/git/program/` asks the port. `test/unit/git-answers.test.ts` asks both gits the same of one repository (T003 to T007) |
| 1 | Plicea 84 | The browser's git answers every question as what the port names for it. `src/git/browser/runner.ts` is removed, and the questions are answered in `reads.ts`, `changes.ts`, `branches.ts`, `merges.ts`, `remotes.ts` and `shelf.ts`, over `repository.ts`, `work.ts`, `index-file.ts` and `file-system.ts`. The three rules of `checks.mjs`, and the pages of the documentation (T008 to T017, T019) |

## 2. Measures

The baseline of T002 is not taken yet.

| Measure | Before | After | Asked |
| --- | --- | --- | --- |
| Lines that answer git in the browser | 1,830 in one file (`src/git/browser/runner.ts`) | 1,997 in ten files of `src/git/browser/`, the longest 386 | no file longer than 400 (SC-002 as amended) |
| Text formatted for a reader of git's output, in the browser (SC-002) | every reading row | none | none |

SC-002 first asked for 30% fewer lines. What printed git's text in the runner was under a hundred lines; the rest reads and writes a repository with isomorphic-git, which this feature leaves as it is (FR-005). The owner accepted that on 8 December 2026 (decision card in the project thread, "Accept, amend SC-002"), and SC-002 was amended to what was reached.

`test/golden/clone-refused.json` is unchanged by both pull requests.

## 3. Differences found (FR-015)

None yet: part 2 has not begun.

## 4. Where part 1 differs from the tasks

- **The four pull requests of part 1 became two.** T008 to T015 name a pull request for the reads and one for the actions. The runner was converted in place, every row at once, and split by subject afterwards, so the temporary state in which some questions are answered directly and others through the runner's text never existed.
- **What a question takes is checked beside the program's git, not in the browser's (T017).** The third rule lets `src/git/browser/` import only types and `GitRefused` of the program's git, so the browser's git cannot check a question's values against the table itself. `checked` in `src/git/program/answers.ts` does that around it, and counts each question as a start of git is counted; the showcase's worker registers `useGit(checked(browserGit(...)))`.
- **isomorphic-git is imported in the whole folder of the clone's worker**, not in its start alone: `src/client/clone-worker/published.ts` clones and fetches by a commit's id with it, as before. [contracts/git-questions.md](contracts/git-questions.md) says so now.
- **`useGitRunner` stays in `run.ts`** for the tests that stand in for a computer without git (`test/unit/no-git.ts`); the rule of `checks.mjs` refuses `runGit`, `Ran` and `parse*` outside `run.ts` and `answers.ts` in `src/`.
- **`conflictSide` of a file that is not in conflict** is the one reading question the two gits answer differently: git answers nothing, the browser refuses. It is asked apart in `git-answers.test.ts`, and nothing asks it of such a file.
- **The program's real-git tests with the browser's git** (`node test/unit/run.mjs --browser-git`): 25 of 33 pass, the same 8 failing as before this feature, for the reasons of spec 105's record.
