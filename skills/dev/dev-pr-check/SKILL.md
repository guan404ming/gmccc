---
name: dev-pr-check
description: Check the current branch diff for minimality, correctness with sufficient tests, repo conventions, and duplicate upstream PRs.
---

# PR Check

Check the branch diff against the default branch, committed and uncommitted. Cite `file:line` for each finding. Fix violations only if the user asks.

## Criteria

1. **Minimal:** the smallest change for the requirement.
   - Flag speculative features, unused exports, dead flexibility, and duplicated code.
   - Flag comments that restate code or run past one line.
2. **Correct + tests:** each changed behavior has a test that fails without the change.
   - Flag missing tests, and tests of old logic, stdlib, or third-party code.
   - Say if you did not run the tests.
3. **Convention:** follow the repo, its `CLAUDE.md`, `AGENTS.md`, and contributing docs.
   - Check style, comments, names, and file placement.
   - Cite the existing code for each judgment, for example "matches `tests/foo/test_bar.py`".
   - Drop a claim without a citation.
4. **Not a duplicate:** no open upstream PR makes the same change.
   - Run `gh search prs --repo <repo> --state open -- <terms>` with several term sets.
   - Use name variants, for example `Gemma 4`, `gemma4`, and `Gemma-4`, and root-cause words.
   - Search for the problem the change solves, not only its name. Another PR can use other words.
   - Read the comments of the maintainer on the nearest merged PR. Search the terms they use.
   - Search open issues and RFCs with the same terms.
   - If an open PR or RFC covers the same change, report it first. Do not open another PR.

## Report

```
**1. Minimal** — <pass/fail>: <findings, or what you verified>
**2. Correct + tests** — <pass/fail>: <coverage map, and what is unverified>
**3. Convention** — <pass/fail>: <each judgment with its precedent>
**4. Not a duplicate** — <pass/fail>: <the terms you searched, and the open PR>
```

One line for each finding. Report known weaknesses. "No issues" is a valid result.
