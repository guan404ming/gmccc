---
name: dev-reply
description: Address PR review comments, fix valid ones and draft replies for invalid ones.
---

# Dev Reply

## Usage
```
/dev-reply <PR_URL>
```

1. Get the comments with `gh pr view <URL> --json reviews` and `gh api --paginate repos/{owner}/{repo}/pulls/{number}/comments`.
2. For each comment, decide if it is correct and fits the project patterns.
3. Fix each valid comment in the source. Fix only what the reviewer asks. Do not commit.
4. For each invalid comment, draft a one-sentence reply that says why. Do not post it.
5. Be polite without more words. Open at most one reply with "Thanks," or "Good catch," and cut other words to fit.

Output:
```
## Fixed
- `src/Foo.ts:42` - <what changed>

## Reply drafts
- `src/Bar.ts:15` - "<reply>"
```
