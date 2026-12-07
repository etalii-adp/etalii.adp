# Contract: the relay to GitHub's git service

A Cloudflare Worker, `etalii.adp.ide.plicea/relay/`, named `plicea-git`, reached at `https://plicea-git.<account subdomain>.workers.dev`. Its logic is `relay/handler.ts`, which knows no platform (a `Request` and its configuration in, a `Response` out); `relay/worker.ts` binds it to the Worker and to the rate limiting binding. The tests run `handler.ts` in Node in front of a local `git http-backend` (research R10).

## Requests it passes on

| Method | Path | Passed to |
| --- | --- | --- |
| `GET` | `/etalii-adp/etalii.adp.ide.plicea.git/info/refs?service=git-upload-pack` | `https://github.com` + the same path and query |
| `POST` | `/etalii-adp/etalii.adp.ide.plicea.git/git-upload-pack` | `https://github.com` + the same path, the body unchanged |
| `OPTIONS` | either path above | answered by the relay itself (CORS preflight) |

The relay sends GitHub only `Content-Type`, `Accept`, `Git-Protocol` and a `User-Agent` of its own (`plicea-git-relay`), and passes back the status, `Content-Type` and body, adding `Access-Control-Allow-Origin` with the caller's origin and `Vary: Origin`. It sends no `Authorization` and no cookie, in either direction (FR-017).

## Requests it refuses

| Request | Answer |
| --- | --- |
| any other path (another repository, `git-receive-pack`, `info/refs?service=git-receive-pack`, anything else) | `404` `This relay reads etalii-adp/etalii.adp.ide.plicea only.` |
| any other method | `405` |
| an `Origin` not in the list below, or none | `403` `This relay answers Plicea's own pages only.` |
| a body over 1 MB | `413` |
| a caller over the limit | `429` `Too many requests to Plicea's repository from this address. Try again in a minute.` with `Retry-After: 60` |
| GitHub not reachable or answering 5xx | `502` `GitHub could not be reached. Try again later.` |

## Who it answers

`https://plicea.net`, `https://www.plicea.net`, the address that `etalii.adp.ide.plicea.site`'s Publish previews at, and `http://localhost:<any port>` / `http://127.0.0.1:<any port>` for development and tests. The list is the Worker's variable `ALLOWED_ORIGINS`, in `relay/wrangler.toml`.

## Limit

Rate limiting binding `LIMIT`, keyed by `CF-Connecting-IP`, 60 requests in 60 seconds. A first clone is two requests; each deepening of the log two more.

## What it keeps

Nothing. It writes no log of its own beyond Cloudflare's request counts.
