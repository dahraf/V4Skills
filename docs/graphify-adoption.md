# Graphify adoption — V4Hub pilot

Status: pilot; Graphify Cloud connector verified on 2026-11-13, local CLI installation in Codespaces **pending user-side execution**. This document does not claim that local Graphify was installed by GitHub repository changes.

## Verified connected state (2026-11-13)

- Authorized repositories: `dahraf/V4Hub`, `dahraf/V4Skills`.
- Cloud plan: Free (2/3 repositories indexed; 25,000 nodes per graph cap; README-only documentation indexing).
- V4Hub graph: 3,359 nodes; 10,339 edges, indexed at commit `8cc094aca04a5215788c69c05fd0e8b696d8bdd5`.
- Compared with Codespaces working checkout `ai/opencode-development` at `2a963bd` (reported by user): graph is **not an exact-source snapshot** of that working tree.
- Connected `recall` returned no existing memories. One pilot handoff was saved using `remember`, but publication requires workspace review; not yet verified as recallable.

## Local setup — run in the user's Codespace, not in ChatGPT's separate container

Prerequisites: Python >= 3.10; inspect official upstream `https://github.com/Graphify-Labs/graphify` and package identity `graphifyy`. Prefer isolated `uv`, do not change V4Hub app dependencies.

```sh
command -v uv && uv --version
uv tool install graphifyy
"$(uv tool dir --bin)/graphify" --version
"$(uv tool dir --bin)/graphify" install --platform agents
```

If `uv` is missing, install it through an approved official method or use an already-present `pipx`; do not `curl | sh` in an agent workflow. Use `graphify opencode install` only if shared `.agents/skills` discovery does not work. Codex Cloud does not inherit Codespaces filesystem installs; configure Codex in its own runtime.

## V4Hub graph — first build and subsequent refresh

Run commands in the intended checkout. Keep generated output untracked; the local exclude below modifies only this clone's `.git/info/exclude`, not versioned project files.

```sh
cd /workspaces/V4Hub || exit 1
grep -qxF '/graphify-out/' .git/info/exclude || printf '\n/graphify-out/\n' >> .git/info/exclude
graphify update .
graphify --version
git rev-parse HEAD
git status --short
```

Confirm that `graphify-out/graph.json` exists; use `graphify query` with a scoped engineering question. Exact command flags should be checked against the installed version's `--help`.

## Maintenance policy

- **Graph data:** refresh once after a significant checkout/pull/merge or a coherent development batch, before relying on it. If there are multiple worktrees, maintain separate generated graphs for each checkout and report the associated revision/dirty state.
- **CLI updates:** check upstream releases weekly, and upgrade only after reviewing the version: `uv tool upgrade graphifyy`; rerun `graphify install --platform agents`, then a basic query. Do not enable unattended executable upgrades by default.
- **No implicit hooks:** `graphify hook install` affects the Git repository and can override existing hooks. Inspect and explicitly approve before enabling. No Graphify jobs in GitHub Actions/CI by default.
- **Memory:** code graph != cross-session project memory. Update short project handoff after consequential work. Cloud `remember` requires review before reliably being retrieved.
- **Cost:** measure token/latency savings instead of assuming vendor performance claims. Prefer narrow graph queries and skeletons.

## Rollout verification

1. Check `graphify --version` and registered skill path.
2. Verify that OpenCode discovers `graphify` without duplicate/conflicting installations.
3. Run local `graphify update .` and inspect `graphify-out/graph.json` for V4Hub.
4. Perform one actual query about Settings/Payment Methods, cross-check with checkout sources.
5. Record source commit/branch, graph refresh time, outputs, package version and remaining limitations in the relevant V4Hub handoff.

Never call this pilot deployed, continuously synchronized, or Codex-integrated until each status is verified in that runtime.
