---
name: dev-pr-review
description: Review code changes for consistency, best practices, and conventions, and pick which PRs from a list are worth a review.
---

# Dev Review

## Usage
```
/dev-pr-review              # local branch vs the default branch
/dev-pr-review <PR_URL>     # the PR
```

- Read the PR with `gh pr view` and `gh pr diff`.
- Review only the changed lines. Read the full files for context.
- Check reuse of helpers, duplication, consistency with nearby code, and comments.

Output:
1. One sentence: is the change valuable or unnecessary.
2. Real issues only, one line each: `` `src/Foo.ts:42` - Reuse the existing `handleError` ``.
   - Write each comment in 20 words or fewer.
   - Write as a person talks to a colleague: plain, warm, and direct.
3. Verdict: **Approved**, **Approved with comments**, or **Request changes**.

## Pick

When you choose from a list of PRs, review a PR only if both are true:

1. It has real value: a bug fix, a feature that users asked for, or a needed refactor.
2. A quick look shows that a person wrote it: a short, specific description, and a diff of a normal size for the change.

Skip these:
- An easter egg, a joke, or a novelty feature.
- A large diff with a long generated description and no linked issue.
- A draft, a backport, or a dependency bump.

Rank the PRs that pass by completeness: tests, passing CI, a linked issue, and a clear description. Pick the top `max`, or the top one when you run it by hand.

If nothing fits, report `no PR worth review`.
