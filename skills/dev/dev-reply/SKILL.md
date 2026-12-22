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
4. For each invalid comment, draft a reply that says why. Do not post it.
5. Write each reply in 20 words or fewer.
6. Write as a person talks to a colleague: plain, warm, and direct.
7. Do not repeat the point or the suggestion of the reviewer, the diff, or another reply. Say only what is new.
8. When the reviewer proposes an approach, agree in a few words first. Then say what changed.
9. Vary the sentence form. Do not flatter.
10. Start at most one reply with a short word and a comma, for example "Done," "Thanks," or "Good catch,".
11. Do not use a colon in a reply. Use two sentences.

Output:
```
## Fixed
- `src/Foo.ts:42` - <what changed>

## Reply drafts
- `src/Bar.ts:15` - "<reply>"
```
