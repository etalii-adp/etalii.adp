# Contract: what the two domains answer

## akmeon.net (etalii.adp.ide.akmeon.site)

| Address | Answers |
| --- | --- |
| `/` | the start page (former `/adp/about/`), titled Akmeon |
| `/about/` | redirect to `/` |
| `/docs/...`, `/tools/...`, `/<language>/...` | the pages published today under `/adp/` at the same path |
| `/<language>/schema/<version>/<file>` | the schema itself, `application/json` |
| `/version.json` | `{ "akmeon": "<sha>", "site": "<sha>", "published": "<time>" }` |
| anything else | the site's not-found page |
| `http://`, `www.` | `https://akmeon.net/...` (GitHub Pages) |

Required before deploy: `index.html`, `docs/index.html`, `tools/index.html`, `<language>/index.html` for every language in `languages.json`, `404.html`.

## etalii.net (etalii.adp.site)

| Address | Answers |
| --- | --- |
| `/` | redirect to `/adp/` (as today) |
| `/adp/` | the principles page |
| `/adp/<path>` of a page of akmeon.net | redirect page to `https://akmeon.net/<path>`, query and fragment kept |
| `/adp/<language>/schema/<version>/<file>` | the schema itself, same bytes as akmeon.net |
| `/adp/experiment/hosting/...` | a forward to the same page at `https://plicea.net/` (Peter, 2026-12-06 22:38 UTC) |
| `/adp-notion/...` | the Notion add-ons (as today) |
| any other `/adp/...` | `404.html` that sends the browser to `https://akmeon.net/<rest>` |
| `/adp/version.json` | the commits of every repository the publication was built from |
