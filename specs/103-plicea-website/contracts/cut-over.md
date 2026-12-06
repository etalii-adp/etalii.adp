# Contract: the order of the move

| Step | Where | What | Done when |
| --- | --- | --- | --- |
| 1 | project | Tell every thread with work on `hosts/_experiments/hosted/` the cut-over time; ask each to merge or list its open PRs | Every such thread answered |
| 2 | etalii.adp | Wait until every listed PR merged, or record it as to be carried | List empty or recorded |
| 3 | etalii.adp | Name the cut-over commit: `develop`'s head at that moment | SHA written in the move PR |
| 4 | etalii.adp.ide.plicea | `git filter-repo --subdirectory-filter hosts/_experiments/hosted` of a clone at that SHA; merge into a branch of plicea with the standard files and Build; PR into `develop` | Build green (SC-006), merged |
| 5 | etalii.adp | Removal PR: folder becomes its README; `build.yml` jobs, `cld-grammar-check.py` path and doc links updated; it checks `git log <SHA>..develop -- hosts/_experiments/hosted` is empty | Merged |
| 6 | etalii.adp.site | `deploy.yml` reads plicea; run deploy; `etalii.net/adp/experiment/hosting/` loads | Live check passed |
| 7 | project | Tell the threads the new location; project memory and briefs name `etalii.adp.ide.plicea` | Done |
| 8 | etalii.adp.ide.plicea | Carry any recorded PR (diff with shortened paths) | None left |

The website repository `etalii.adp.ide.plicea.site` does not depend on the cut-over for its files, but its first publication needs step 4 merged, since it builds from `etalii.adp.ide.plicea`.

Steps 4 and 5 are done the same day, so etalii.adp holds the source only until the plicea PR merges.
