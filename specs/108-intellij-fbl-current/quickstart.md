# Quickstart: checking IntelliJ's FBL library at the current FBL

How to see that the feature works. Steps for Fractal in PowerShell, with the clones under `C:\git\adp`. The same steps run on the Mac mini under `/Volumes/Data/Git` with `./gradlew`.

## Prerequisites

- Clones side by side: `C:\git\adp\etalii.adp`, `C:\git\adp\etalii.adp.ide.intellij`, `C:\git\adp\etalii.adp.ide.standalone`, each fetched.
- The JDK that `gradle.properties` names (`javaVersion`).

## 1. The copies are what their records say

```powershell
Set-Location C:\git\adp\etalii.adp.ide.intellij
.\scripts\sync-fbl-corpus.ps1 -Check
```

Expected: exit code 0. `fbl\testdata\conformance\README.md` names one etalii.adp commit, and `fbl\testdata\conformance-0.8` no longer exists (SC-005).

## 2. The whole corpus passes

```powershell
.\gradlew.bat :fbl:test --tests "etalii.adp.fbl.conformance.*"
Get-Content fbl\testdata\pending.json
```

Expected: the tests pass and `pending.json` is `{}` (SC-001). During the feature, the file lists what is left. The tests still pass, because the ratchet holds them ([contracts/pending-ratchet.md](contracts/pending-ratchet.md)).

## 3. The definitions' bindings load and their examples round-trip

```powershell
.\gradlew.bat :fbl:test --tests "etalii.adp.fbl.definitions.*"
```

Expected: every binding in `fbl\testdata\definitions\README.md` loads without an error, and every example saves back byte for byte (SC-002, SC-003).

## 4. A newer FBL is a warning, not an error

The test `NewerVersionTest` loads a corpus binding with its `fbl` raised to `0.99`. Expected: it loads, with one `fbl.newer-version` warning (SC-006).

## 5. Nothing regresses

```powershell
.\gradlew.bat build
```

Expected: exit code 0. This includes the FreeMind and draw.io tests and the baseline and real-file tests (SC-004). Run the real-IDE tests with `.\gradlew.bat integrationTest`. On a pull request, the `build` and `real-ide-tests` jobs of CI are the same check.

## 6. Spec 104's T029

After the close-out pull request merges, `specs/104-akmeon-website/tasks.md` in etalii.adp has T029 ticked, and its record names the IntelliJ pull request (SC-005).

## Taking a newer FBL later

```powershell
.\scripts\sync-fbl-corpus.ps1 -AdpRef origin/develop -StandaloneRef origin/develop
.\gradlew.bat :fbl:test
```

New failures appear as ratchet failures that name the tests. Add their lines to `pending.json` with the construct, or implement the construct, in that pull request.
