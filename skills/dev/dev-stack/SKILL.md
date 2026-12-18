---
name: dev-stack
description: Open, update, and rebase stacked PRs with GitHub's official stack (gh stack). Use when a change splits into PRs that build on each other.
---

# Dev Stack

A GitHub stack needs all of its branches in one repository. Fork branches do not work. Do not make a manual stack of fork PRs.

## Usage
```
/dev-stack open <branch>...    # bottom to top: push, open the PRs, link the stack
/dev-stack move <pr>...        # bottom to top: move open fork PRs into a stack
/dev-stack sync                # rebase the stack on the default branch and push
```

## Setup

1. Run `gh stack --version`. If it fails, run `gh extension install github/gh-stack`.
2. Find your login with `gh api user --jq .login`.
3. The upstream is the remote whose URL does not contain `github.com/<login>/`.
4. Read the default branch with `git remote show <upstream> | sed -n 's/.*HEAD branch: //p'`.
5. Run `gh api repos/<owner>/<repo> --jq .permissions.push`. If it is not `true`, stop. Tell the user that a stack needs push access to the upstream.

## Open

1. Ask the user before you push branches to the upstream. Say that CI can run only on the bottom PR.
2. Make one branch for each layer, from bottom to top, each on the tip of the branch below.
3. Name each branch `<login>/<topic>`. Copy the prefix style in `git ls-remote --heads <upstream>`.
4. Push the branches: `git push <upstream> <b1> <b2> ...`.
5. Open one PR for each branch: `gh pr create -R <owner>/<repo> --base <below> --head <branch> --title <title> --body-file <file>`.
   - The base of the bottom PR is the default branch. The base of each other PR is the branch below it.
   - Write the body with the dev-pr-summarize skill and the repo PR template. Do not write "Stacked on #...".
6. Link the PRs: `gh stack link --base <default> <pr1> <pr2> ...`. The output names the stack number. On exit code 9 the repository has no stacks: stop and report it.
7. Track the stack in the worktree: `gh stack init --base <default> <b1> <b2> ...`.
8. Check each PR: `gh pr view <n> -R <owner>/<repo> --json baseRefName,commits`. Each PR holds only its own commits.
   - Green checks on an upper PR can come from an older PR with the same SHA. Check the run branch with `gh api repos/<owner>/<repo>/actions/runs/<id> --jq .head_branch`.
   - If the upper PRs get no CI, run their checks locally before you report.
9. Report the stack URL, `https://github.com/<owner>/<repo>/stack/<number>`, and one line for each PR.

## Move

Use this for open fork PRs that build on each other.

1. Do Setup. Ask the user before you push branches to the upstream. Tell the user that the PR numbers change.
2. Rename each local branch to `<login>/<topic>`: `git branch -m <old> <new>`.
3. Do Open steps 4 to 8. For each new PR, use the title and body of the old PR: `gh pr view <old> --json title,body`. Remove the "Stacked on #..." line.
4. Close each old PR: `gh pr close <old> -R <owner>/<repo> --comment "Moved to #<new>, part of the GitHub stack #<number>."`.
5. Report a table: old PR, new PR, content.

## Update a layer

1. Run `gh stack switch` or `git switch <branch>`. Commit the change on that layer.
2. Run `gh stack rebase --upstack`. On a conflict, fix the files, `git add` them, and run `gh stack rebase --continue`.
3. Run `gh stack push --remote <upstream>`. It fails without `--remote` when the worktree has more than one remote.

## Sync

1. Run `gh stack sync --remote <upstream>` in the stack worktree.
2. If sync stops because the local and remote stacks diverge, run `gh stack view` and report the difference.
3. On a conflict, run `gh stack rebase`, fix the files, `git add` them, and run `gh stack rebase --continue`. Then run `gh stack push --remote <upstream>`.
4. Run the tests of the package that had a conflict.

## Rules

- Never push a stack branch with plain `--force`.
- Never rebase a stack branch with /dev-rb. It rebases on the default branch and pushes to the fork.
