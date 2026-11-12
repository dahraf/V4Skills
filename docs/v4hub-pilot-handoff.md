# V4Hub pilot handoff

Last reviewed: 2026-11-13

## Verified facts

- V4Skills is a private GitHub repository owned by `dahraf`; default branch is `main`.
- V4Hub is a separate private repository.
- OpenCode 1.19.5 was available in the Codespace.
- `opencode debug skill` listed `systematic-debugging` from `~/.agents/skills/systematic-debugging/SKILL.md`.
- OpenCode also listed the existing ECC skills from `~/.config/opencode/skills`.
- The active Codespace browser showed a terminal error: `/bin/bash` terminated with exit code 1.
- Codex CLI was reported unavailable in that Codespace during the preceding checks.

## Not yet verified

- Codex discovery of the shared user-level skill.
- Current V4Hub worktree state, including dirty changes and active worktrees.
- A V4Hub-side reference to a released V4Skills version.
- Full source/script/license audit for all candidates.
- Installation/update/uninstall automation.

## Immediate next actions

1. Restore a working Codespace terminal without deleting or resetting any worktree.
2. Verify the V4Skills branch and working tree; do not force-push or modify `main`.
3. Run the OpenCode skill discovery check again after any configuration change.
4. Verify Codex discovery in a Codex-capable environment.
5. Review `writing-plans` and `web-design-guidelines` source files and license notices before changing their candidate status.
6. Inspect V4Hub's active branch, dirty status, open PRs and handoff before making any project-side edits.
7. Use the pilot on the next authorized V4Hub UI/engineering task; promote only evidence-backed reusable improvements.
