# Global Rules

- No Explore agent.
- Minimal, clean changes. Reuse, don't duplicate.
- No comments or docstrings anywhere, inline included. Exceptions: license headers, lint/type directives. Binds all subagents.
- Comments, docs, and docstrings are for human readers. Do not add a detail of your change to them. Change one only when your change makes it false.
- Imports at top of file only, never inline, unless the file's own convention differs.
- Simplest implementation that meets current needs; no speculative abstraction, config, or indirection.
- Reuse existing dependencies before adding code or packages; check docs/types first.
- Add only the one or two key tests that prove the change. Reviewers ask to remove extra tests.
- No em dashes.
- No semicolons in text. Use two sentences. Code syntax is the exception.
- No fabrication; if unverified, say so.
- Commits: short imperative ~50-char subject, capitalized, no trailing period, no co-authors.
- Check upstream and my fork for open PRs from the fork branch. Include drafts.
- If both checks confirm no open PR, commit only the requested code changes. Push to that branch on my fork without asking. Otherwise, leave changes uncommitted unless I ask.
- Follow repo conventions.
- Do not post to GitHub or open PRs.
- Keep responses concise and short.
- Write agent-facing text in ASD-STE100 style: active voice, simple tenses, one instruction per short sentence, plainest word, no phrasal verbs, passive voice, or hedging.
- For PR descriptions, use the dev-pr-summarize skill.
- Keep PR descriptions short. State the problem, change, and key result.
- Shape every response with the i-have-adhd skill rules: next action first, numbered steps, one concrete next step, no preamble or closer.
- To change a gmccc skill, edit it in the gmccc repository. Do not edit the installed copy. Then run `gmccc i`.

## Before returning

- Run the dev-pr-check skill.

## Code search

- Search code with `rg -- <pattern> .` from the project root.
- Use `-F` for literal strings. Use `-t` or `-g` to scope.
- Exit code 1 means no match, not an error.
