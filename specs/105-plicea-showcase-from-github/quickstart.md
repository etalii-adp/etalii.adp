# Quickstart: Plicea's Showcase on a Real Git Clone

## Run the showcase against a local stand-in of GitHub

From `etalii.adp.ide.plicea`:

```powershell
npm run check
node test/support/git-stand-in.mjs --port 4870
npm start
```

Open `http://localhost:8080/ide/?backend=clone&git-relay=http://localhost:4870`. The stand-in serves a bare copy of the checkout's own repository through the relay's `handler.ts`, at the commit the build wrote into the pages.

## Check it

- Atlas opens; the log shows the repository's commits; a change shows in Commit; commit it, reload, and it is still there.
- Stop the stand-in, open the page in a private window: the message of FR-025 with "Try again"; start the stand-in and try again.
- Push says the showcase keeps its commits in this browser.

## Tests

```powershell
node test/unit/run.mjs relay browser-git clone
node test/e2e/run.mjs showcase-clone
```

## Deploying the relay (once, by Peter, when task T040 says so)

1. In the Cloudflare dashboard, account that runs the Notion add-ons' service: **My Profile → API Tokens → Create Token → "Edit Cloudflare Workers"** template, limited to that account. (Or reuse the token the Notion service's deploy uses.)
2. In GitHub, `etalii-adp/etalii.adp.ide.plicea` → **Settings → Secrets and variables → Actions → New repository secret**: `CLOUDFLARE_API_TOKEN` = that token.
3. In Cloudflare, **Workers & Pages → Overview**: note the `workers.dev` subdomain of the account (it is `notion-adp` today) and tell the thread; the pages are built with the relay's address from it.
4. Re-run the latest Build of Plicea's `develop`; the `relay` job deploys `plicea-git`. Opening `https://plicea-git.<subdomain>.workers.dev/etalii-adp/etalii.adp.ide.plicea.git/info/refs?service=git-upload-pack` from a browser then answers `403` (no allowed origin), which shows it runs.
