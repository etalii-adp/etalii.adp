# Contract: the addresses plicea.net serves

All other sources are in `etalii.adp.ide.plicea`. Every address is a folder with an `index.html` in `dist/`, so a reload at it opens the same page. Links between pages are relative (the experiment's `roots` in `build.mjs`), so they stay on plicea.net.

| Address | Page | Source | Required by |
| --- | --- | --- | --- |
| `/` | splash page, name Plicea and tagline, ways on to sign-in and to `/docs/` | `src/index.html`, `src/splash/` | FR-010 |
| `/login/` | sign-in | `src/login/` | FR-011 |
| `/admin/` | administration portal, showcase (pre-signed-in, example data) | `src/admin/` | FR-012 |
| `/ide/` | IDE | `src/ide/` | FR-013 |
| `/projects/`, `/wizard/`, `/collaborate/`, `/offline/` | as built today | `src/...` | FR-013 |
| `/docs/` | documentation start page, links every page below | `etalii.adp.ide.plicea.site`: `docs/index.html` | FR-014 |
| `/docs/<topic>/` | getting started, tools, working in the IDE, the administration portal, about the example data | `etalii.adp.ide.plicea.site`: `docs/<topic>/index.html` | FR-015 |
| any other path | not-found page naming Plicea, link to `/` | `etalii.adp.ide.plicea.site`: `404.html` | Edge case |
| `/version.json` | the commits of both repositories this publication was built from | written by `assemble.mjs` | FR-005 |

Redirects GitHub Pages provides once the domain is set: `http://` to `https://`, `www.plicea.net` to `plicea.net` (FR-002).

The publish workflow refuses to deploy unless each of `index.html`, `login/index.html`, `docs/index.html`, `admin/index.html`, `ide/index.html` and `404.html` exists and is not empty in `dist/` (FR-008).
