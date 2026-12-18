---
name: dev-pr-summarize
description: Generate a concise PR changelog summary from the current branch diff.
---

# PR Summarize

Read the last 10 commits on the default branch for the title convention. Read the commits and the diff of this branch against it. Output only this:

```
## <Short imperative title in the repo convention>

## Why

- <1-2 bullets a non-expert can read: what was broken or missing. No file paths or internals.>

## How

- <At most 3 bullets. Each starts with a verb and says what changed, not how.>
```

Keep each bullet at 15 words or fewer.
