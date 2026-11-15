# Graphify adoption — V4Hub pilot

Status: pilot. Graphify Cloud connector verified on 2026-11-13. User-provided Codespaces terminal evidence confirms local CLI version 0.9.108 installed with pipx, shared agent skill discovered by OpenCode, and initial code-only graph created. This does not imply Codex Cloud has Graphify installed.

## Verified connected state (2026-11-13)

- Authorized repositories: `dahraf/V4Hub`, `dahraf/V4Skills`.
- Cloud plan: Free (2/3 repositories indexed; 25,000 nodes per graph cap; README-only documentation indexing).
- V4Hub graph: 3,359 nodes; 10,339 edges, indexed at commit `8cc094aca04a5215788c69c05fd0e8b696d8bdd5`.
- Compared with Codespaces working checkout `ai/opencode-development` at `2a963bd` (reported by user): graph is **not an exact-source snapshot** of that working tree.
- Connected `recall` returned no existing memories. One pilot handoff was saved using `remember`, but publication requires workspace review; not yet verified as recallable.

## Local setup — verified in the user's Codespace (2026-11-13)

Verified installed environment: Python 3.14.2; `pipx` preinstalled at `/usr/local/py-utils/bin/pipx`; `uv` unavailable. Versioned, isolated `pipx install graphifyy` installed `graphify` and `graphify-mcp` 0.9.108; the executable is `/usr/local/py-utils/bin/graphify`. Shared `graphify install --platform agents` placed the official upstream skill in `~/.agents/skills/graphify/SKILL.md`, and `opencode debug skill` confirmed its discovery. No project-specific `opencode install` or `codex install` hook was enabled.

For this Codespace, future version reviews/upgrades use `pipx list` and, after checking the release and obtaining approval for changes, `pipx upgrade graphifyy`. Do not suggest `uv tool upgrade` unless `uv` is installed in that runtime.

## V4Hub graph — first build and subsequent refresh

Initial build was performed with `graphify extract . --code-only --max-workers 2 --no-cluster` from `/workspaces/V4Hub`. It scanned 440 code files, excluded 888 non-code files, and created `graphify-out/graph.json` with **5,279 nodes and 16,268 edges**. It did not call an LLM. Six files yielded no modeled symbols; `pyproject.toml` yielded zero nodes. One apparent high-degree `yg()` symbol (480 edges) warrants inspection for generated/minified source contamination.

```sh
cd /workspaces/V4Hub
grep -qxF '/graphify-out/' .git/info/exclude || printf '\\n/graphify-out/\\n' >> .git/info/exclude
# Initial build only if graph missing:
graphify extract . --code-only --max-workers 2 --no-cluster
# Subsequent scoped refresh:
graphify update .
# Small, relevant, bounded question:
graphify query 'Settings payment method configuration and admin UI' --budget 1200 --depth 2
git status --short --branch
```

Note: `--no-cluster` prioritizes fast extraction rather than community analysis; don't claim community clustering is ready. Build is associated with checkout `ai/opencode-development`, reported at `2a963bd`; still confirm current revision and any working-tree changes before future reliance. Do not confuse generated graphs across worktrees.

## Maintenance policy

- **Graph data:** refresh once after a significant checkout/pull/merge or a coherent development batch, before relying on it. If there are multiple worktrees, maintain separate generated graphs for each checkout and report the associated revision/dirty state.
- **CLI updates:** check upstream releases weekly, and upgrade only after reviewing the version: `uv tool upgrade graphifyy`; rerun `graphify install --platform agents`, then a basic query. Do not enable unattended executable upgrades by default.
- **No implicit hooks:** `graphify hook install` affects the Git repository and can override existing hooks. Inspect and explicitly approve before enabling. No Graphify jobs in GitHub Actions/CI by default.
- **Memory:** code graph != cross-session project memory. Update short project handoff after consequential work. Cloud `remember` requires review before reliably being retrieved.
- **Cost:** measure token/latency savings instead of assuming vendor performance claims. Prefer narrow graph queries and skeletons.

## Rollout verification

1. **Verified:** `graphify --version` = 0.9.108; official skill registered in shared `~/.agents/skills`.
2. **Verified:** OpenCode discovers `graphify`.
3. **Verified:** Initial code-only extraction completed; local graph has 5,279 nodes / 16,268 edges.
4. **Pending:** Query local graph about Settings/Payment Methods and cross-check with actual checkout sources; use bounded context.
5. **Pending:** Validate future incremental refresh and update policy; inspect high-degree generated symbols and record observed results.
6. **Not verified:** Codex Cloud installation or automatic, always-on sync; require runtime-specific setup.

Never call this pilot deployed, continuously synchronized, or Codex-integrated until each status is verified in that runtime.
