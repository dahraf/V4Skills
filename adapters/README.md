# Adapters

One JSON file per supported agent. Each records where the agent discovers
`SKILL.md` skills, so the installer can pick a target with `--agent` and warn
about the same skill ID already present in another discovery path.

| Adapter | User directory | Project directory | Runtime verified |
| --- | --- | --- | --- |
| `codex` | `~/.agents/skills` | `.agents/skills` | no |
| `opencode` | `~/.config/opencode/skills` (also reads `~/.agents/skills`) | `.opencode/skills` | yes (1.19.5) |
| `claude-code` | `~/.claude/skills` | `.claude/skills` | no |

`~/.agents/skills` is the shared default: one copy serves Codex and OpenCode.
Claude Code needs its own copy. Paths come from each agent's documentation;
`runtime_verified` turns true only after a real discovery check is recorded.
Recheck them when an agent's version changes.
