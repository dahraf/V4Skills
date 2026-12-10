# Agent compatibility: Codex, OpenCode and Claude Code

This document records the first verified runtime targets. Paths are based on current official documentation and must be rechecked when agent versions change.

## Shared global location

Use `~/.agents/skills/<skill-id>/SKILL.md` as the canonical user-level installation target for portable skills.

- Codex recognizes `$HOME/.agents/skills` as its user-level skills directory.
- OpenCode also discovers global `~/.agents/skills` as an Agent Skills compatibility location.
- OpenCode additionally supports `~/.config/opencode/skills`.

This lets one copy serve both current agents without maintaining two copies of the same portable skill.

## Existing OpenCode ECC installation

The user's ECC 2.2.3 installation currently lives in:

`~/.config/opencode/skills/<skill-id>/SKILL.md`

Do not move, overwrite, or reinstall it during V4Skills bootstrap. Existing project-local UI/UX Pro Max skills in V4Hub also remain untouched.

## OpenCode discovery and precedence

Current OpenCode documentation lists sources in increasing precedence:

1. Built-in skills
2. Claude-compatible global/project sources
3. Agent-compatible global/project sources such as `~/.agents/skills`
4. `~/.config/opencode/skills`
5. Project `.opencode/skills`
6. Explicit `skills` configuration entries

A later source with the same skill ID can override an earlier one. Avoid duplicate IDs; V4Skills should use canonical upstream IDs unless a documented adapter requires a namespaced ID.

## Codex discovery

Codex reads user-level skills from `$HOME/.agents/skills` and repository-level skills from `.agents/skills` in the working directory and its repository ancestry. Keep personal reusable skills in the user-level directory; keep project-specific skills in the repository.

## Claude Code discovery

Claude Code reads user-level skills from `~/.claude/skills/<skill-id>/SKILL.md`
and project skills from `.claude/skills` in the repository. It does not read
`~/.agents/skills`, so it needs its own copy (`--agent claude-code`). V4Hub
already keeps its project skill `v4-design` in `.claude/skills`. Runtime
discovery of a V4Skills-installed skill in Claude Code is not yet recorded.

The machine-readable paths for all three agents are in `adapters/`.

## Installer requirements

- Default target: shared `~/.agents/skills` for portable skills.
- Optional target: agent-specific directory only when required by an adapter.
- Before install: detect existing IDs and show source/path/precedence conflicts.
- Never overwrite an existing skill silently.
- Preserve ECC's existing OpenCode installation.
- Verify discovery in both Codex and OpenCode after install.
- Do not assume identical behavior across all agents merely because they support `SKILL.md`.
