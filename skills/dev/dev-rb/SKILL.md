---
name: dev-rb
description: Rebase open PRs onto the default branch, resolve conflicts, and force push.
---

# Dev Rebase

## Usage
```
/dev-rb            # all open PRs authored by me
/dev-rb <PR_URL>   # only that PR
```

## Remotes

- Find your login with `gh api user --jq .login`.
- The fork is the remote whose URL contains `github.com/<login>/`.
- The upstream is the other remote. Never push to it.
- Read the default branch with `git remote show <upstream> | sed -n 's/.*HEAD branch: //p'`.

## Steps

1. Run `git fetch <upstream> <default>`.
2. Pick PRs:
   - With a `<PR_URL>`, take that PR only.
   - Else run `gh pr list -R <upstream repo> --author @me --state open --json number,headRefName,headRefOid`.
   - Skip a PR whose head branch is in the upstream repository. For a GitHub stack, use /dev-stack sync.
3. For each PR:
   - Fetch its head: `git fetch <upstream> pull/<n>/head`. Rebase this head, not a local branch.
   - Rebase in a temporary detached worktree, since the branch can be checked out elsewhere.
   - Run `git rebase <upstream>/<default>`.
   - On a conflict, fix the source files, `git add` them, and run `git rebase --continue`.
   - Never run `git rebase --skip`.
   - If a conflict is not safe to fix, run `git rebase --abort` and report it.
   - Run the tests of the package that had a conflict.
   - Push: `git push <fork> <new>:refs/heads/<branch> --force-with-lease=refs/heads/<branch>:<headRefOid>`.
4. Move a local branch or clean worktree to the new head only if it matched the old head.
5. Remove the temporary worktree.
6. Report one line for each PR: clean, resolved conflicts, or skipped.

## Rules

- Always use `--force-with-lease` with the PR head. Never use plain `--force`.
- Do not change PR content. Only rebase.
