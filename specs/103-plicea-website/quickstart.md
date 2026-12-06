# Quickstart: checking spec 103

Prerequisites: the move, removal and website PRs merged; Peter's domain steps done (research R6).

1. **History** (SC-006): clone `etalii-adp/etalii.adp.ide.plicea`; `git log --follow --oneline src/splash/splash.ts | wc -l` shows commits older than the cut-over date.
2. **Checks** (SC-006, FR-019): the first PR's Build shows every `hosted-experiment` part and `hosted-large` green.
3. **etalii.adp** (FR-020): `hosts/_experiments/hosted/` holds only `README.md`; `grep -rn "_experiments/hosted" .github docs` finds nothing that expects the source.
4. **Publication** (FR-005, FR-007, FR-008): the `publish` run on `develop` is green; a test run on a branch with `src/docs/index.html` removed (manual dispatch) stops before deployment.
5. **Addresses** (SC-001, SC-002): in a fresh browser, open `http://plicea.net/`, `https://www.plicea.net/`, then `/login/`, `/docs/`, `/admin/`, `/ide/`, `/nothing`; each shows its page from contracts/site-layout.md over HTTPS; no link on them goes to `etalii.net/adp/experiment/hosting`.
6. **Freshness** (SC-003): merge a visible text change; plicea.net shows it within 30 minutes with nothing started by hand.
7. **etalii.net** (FR-022): start etalii.adp.site's deploy; `https://etalii.net/adp/experiment/hosting/` and `https://etalii.net/adp/` load.
8. **Onboarding** (SC-005): a person new to Plicea gets from `/` into the example project in the IDE in under a minute, and finds how in `/docs` in under two.
