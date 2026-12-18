# Guan-Ming's Claude Code and Codex Skill CLI

[![PyPI](https://img.shields.io/pypi/v/gmccc)](https://pypi.org/project/gmccc/)
[![npm](https://img.shields.io/npm/v/gmccc)](https://www.npmjs.com/package/gmccc)

CLI to install skills for Claude Code and Codex.

## Install

```bash
npx gmccc i                # npm installer
uv tool install gmccc      # PyPI
gmccc i
```

One install places the same skills in `~/.claude/skills` for Claude Code and
`~/.agents/skills` for Codex. It preserves skills from other sources.

## Invoke a skill

```text
Claude Code: /dev-pr-review
Codex:      $dev-pr-review
```

## Commands

| Command | Alias | Description |
|---|---|---|
| `gmccc install` | `gmccc i` | Install skills for Claude Code and Codex |
| `gmccc uninstall` | `gmccc u` | Remove gmccc skills |
