# Source Review Findings — 2026-11-15

This document records **README / repository-metadata evidence**, not production testing or approval. GitHub repository API and selected upstream READMEs were inspected live. No external code executed.

## Reviewed source findings

| Source | Repo-level GitHub license signal | Confirmed scope | V4Skills action | Limits & validation gate |
| --- | --- | --- | --- | --- |
| GoogleChrome/modern-web-guidance-src | Apache-2.0 | Modern web guide corpus, CLI/search/retrieve, source evaluation framework | **P0 candidate**, use targeted retrieval via adapter | Distributed artifact separately versioned; browser support and context usage; license of individual third-party assets |
| ChromeDevTools/chrome-devtools-mcp | Apache-2.0 | MCP/CLI Chrome inspection, screenshots, network, tracing | **P0 isolated pilot** | README: usage statistics on by default; disable via `--no-usage-statistics` or `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS`; CrUX via `--no-performance-crux`; browser content exposed to MCP client; avoid secrets; use dedicated test profile |
| google-labs-code/stitch-skills | Apache-2.0 | Stitch design/build/utilities plugins; Codex plugin marketplace; OpenCode manual skill install | **P0 selective design pilot** | Skills rely on functioning Stitch MCP; some `stitch::` skill names require kebab-case adaptation for OpenCode; audit scripts and permissions |
| google/skills | Apache-2.0 | Google-product skills and finder; heavy cloud focus | **P1 select-by-need** | Do not assume Google Cloud is cost-free; keep cloud-dependent skills opt-in |
| google-gemini/gemini-cli | Apache-2.0 | Enterprise-oriented Gemini CLI agent | **Reference-only, not recommended as free agent runner** | Upstream README says free individual/Google AI plan access moved to Antigravity CLI on June 18, 2026; compare current alternatives before any runner recommendation |
| google/agents-cli | Apache-2.0 | Seven skills including `google-agents-cli-eval` and CLI for Google Cloud agents | **P1 extract evaluation ideas** | Python 3.11+, uv, Node; deployed agents may use paid Cloud services |
| github/awesome-copilot | MIT | Community agent, instruction, skill, hook, plugin, cookbook registry | **P1 discovery only** | Upstream says inspect third-party contributions individually; no bulk redistribution |
| openai/plugins | No repo-level SPDX indicated in GitHub API | Curated examples of Codex plugin manifests and optional skills/MCP/hooks | **P1 architecture reference** | Plugin-specific licensing, credentials and external providers; do not assume entire tree is installable or freely redistributable |
| cloudflare/skills | Apache-2.0 | Cloudflare platform guidance, optional MCP and agent plugins | **P1 opt-in domain pack** | Cloudflare platform costs and credentials; reuse existing Cloudflare integration where available |
| huggingface/skills | Apache-2.0 | HF Hub CLI bootstrap and on-demand AI/ML task skills | **P1 local AI / model evaluation** | Large weights and hosted operations can cost resources; model licenses independently apply |
| microsoft/skills | MIT | Azure/Foundry skills, agent and MCP configs | **P1 selectively** | Upstream explicitly warns against context rot and bulk loading; Azure service costs |
| anthropics/skills | No repo-level SPDX indicated in GitHub API | Skill spec/template and example, design and document skills | **P1 reference / selective** | Upstream README claims many skills Apache-2.0; review artifact-level licenses and THIRD_PARTY_NOTICES; Claude API/platform may be paid |

**Licensing note:** Repository API metadata is indicative only. For OpenAI and Anthropic, a missing repo-level SPDX is not proof of proprietary licensing. For all 12, actual vendored files/submodules and third-party notices need review and immutable version pinning prior to any distribution.

## Immediate decision suggestions

1. Keep current V4Skills visual QA skills as orchestrators; Chrome DevTools MCP only as a browser-evidence tool behind explicit browser permissions.
2. Evaluate Stitch design skills only in an already-authorized Stitch-capable session; test Codex and OpenCode separately.
3. Use Modern Web Guidance targeted search/retrieve only for tasks that need current browser APIs. Avoid broad mandatory context injection and `@latest` package installations.
4. Reclassify Gemini CLI as **not suitable as the default no-cost individual runner** per its README (dated change June 18, 2026). Antigravity CLI warrants separate assessment; no automatic adoption.
5. Evaluate Google Agents CLI's `google-agents-cli-eval` methods on a small local skill benchmark before considering any paid cloud evals.
6. Use the other repositories as reviewed discovery feeds or opt-in domain packs, not globally installed duplicates.

## Pending, unverified work
- Inspect each shortlisted specific skill/CLI package, postinstall behavior, third-party notices, security advisories, and pinned SHA.
- Verify settings, flags, credentials and browser capture in a *separate test environment*.
- Benchmark quality, correctness, context/tokens, resource cost, latency and fallback outcomes against existing V4Skills baselines.
- Run repository tests and YAML/catalog validation before marking the PR ready.

Nothing in this review constitutes approval, installation, execution, or a claim of benchmark success.
