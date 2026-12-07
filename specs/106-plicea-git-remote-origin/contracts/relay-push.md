# Contract: The Relay's Passage for a Visitor's Own Repository

Beside the passage of spec 105 (Plicea's repository, read-only, no credential), which is unchanged.

| Request | Passed on to |
| --- | --- |
| `GET /{host}/{path}.git/info/refs?service=git-upload-pack` or `git-receive-pack` | `https://{host}/{path}.git/info/refs?service=…` |
| `POST /{host}/{path}.git/git-upload-pack` or `git-receive-pack` | `https://{host}/{path}.git/…` |

Azure DevOps addresses have no `.git`; the passage takes `/{host}/{organization}/{project}/_git/{name}/…` for that host.

Rules:

- `host` MUST be in `HOSTS` (`github.com,dev.azure.com,gitlab.com,bitbucket.org`); any other is 404.
- The request's `Origin` MUST be one of Plicea's (`ALLOWED_ORIGINS`), else 403.
- Passed on: `Content-Type`, `Accept`, `Git-Protocol`, `Authorization`. Nothing else, and no cookie either way.
- Passed back: status, `Content-Type`, `WWW-Authenticate` (so a refusal reads as the service's), body.
- The relay MUST NOT log, keep or cache a header or a body of this passage; only the per-caller count of the limit is kept.
- The same per-caller limit as the read passage; a push body up to 50 MB (`MOST_PUSH`), refused with 413 beyond it.
- A request for Plicea's own repository on this passage is refused (it stays read-only, spec 105 FR-015).
