# V4Hub pilot handoff

Last reviewed: 2026-11-13

## Checkpoint — 2026-12-10

- The installer now has `list`, `verify`, `install` and `uninstall`, with
  adapters for Codex, OpenCode and Claude Code. Install/uninstall automation is
  done; runtime discovery in Codex and Claude Code is still unverified.
- The four original skills are registered in `registry/catalog.yaml` and
  cross-checked against the lockfile by `verify`.
- V4Hub is now also worked on with Claude Code. It keeps `find-skills` in
  `.agents/skills` and `v4-design` in `.claude/skills`, and does not yet consume
  a pinned V4Skills version.
- Still open: repository license (owner decision), a CI workflow (adds Actions
  minutes), and the conflicted draft PR #3 (free source intake research).

## Follow-up in a separate Codex environment — 2026-11-15

- GitHub access to `dahraf/V4Skills` and `dahraf/V4Hub` was verified, but the
  accessible Codespace list was empty. This does not prove the previous
  Codespace or its OpenCode installations were removed.
- The original pilot files and their lockfile were read and tested in a
  disposable local directory. GitHub access or a successful copy does not prove
  Codex or OpenCode runtime discovery.
- Current Codex session tools include separate dashboard-design, critique and
  security-review skills; those are not the same installation as ECC or UI/UX
  Pro Max from the previous Codespace.
- Both V4Skills PRs remained drafts at this checkpoint. Verify live PR heads
  and current repository state before continuing; no global install occurred.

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
- Installation/update/uninstall automation (done 2026-12-10; update = uninstall then install).

## Immediate next actions

1. Restore a working Codespace terminal without deleting or resetting any worktree.
2. Verify the V4Skills branch and working tree; do not force-push or modify `main`.
3. Run the OpenCode skill discovery check again after any configuration change.
4. Verify Codex discovery in a Codex-capable environment.
5. Review `writing-plans` and `web-design-guidelines` source files and license notices before changing their candidate status.
6. Inspect V4Hub's active branch, dirty status, open PRs and handoff before making any project-side edits.
7. Use the pilot on the next authorized V4Hub UI/engineering task; promote only evidence-backed reusable improvements.
