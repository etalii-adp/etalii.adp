# Quickstart: Remote Origin for New Projects

## In the program

1. `npm run workspace` in a clone of Plicea; sign in.
2. New Project, any template, "Repository": GitHub, owner `you`, name prefilled. Create.
3. `git -C <folder> remote -v` shows `origin https://github.com/you/<name>.git`.
4. Make a project with "Not now": the status bar warns "No remote: commits stay on this computer". `git remote add origin <address>` in a terminal: the warning goes within two seconds.
5. Git › Manage Remotes…: add `upstream`, rename it, change its address, remove it; compare with `git remote -v` after each.

## In the showcase

`node test/e2e/run.mjs "remotes:"` runs the showcase against a stand-in of a hosting service behind the relay's handler, which requires a token; it makes a project, sets its remote, commits and pushes, and checks what arrived. No test reaches a real service.

## The relay

After the amendment (T001) and the relay's change merge, the Build deploys it as before; `HOSTS` is in `relay/wrangler.toml`. Nothing for Peter to set.
