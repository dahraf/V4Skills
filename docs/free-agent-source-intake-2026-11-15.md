# Free Agent Skill & Tool Sources — Discovery Intake (2026-11-15)

Status: **discovery-only / not approved for installation**. Source existence was checked using the GitHub connector on 2026-11-15. This is not a security, license, compatibility, or operational validation.

## Scope and guardrails
- Source availability is not the same as free runtime: hosted models, APIs, cloud environments and usage quotas may incur costs.
- Never download or execute third-party scripts silently; never install globally from this list.
- Review per-file licenses and bundled dependencies before copying, adapting or redistributing any content.
- Before promotion: inspect exact revision, pin immutable SHA, check overlapping skills, verify offline and privacy posture, test in a sandbox, and record outcome in registry/lockfile.
- Prefer existing V4Skills visual-design-qa-loop/v4-ui-audit and already inventoried ECC/UI-UX Pro Max skills; add complementary knowledge rather than duplicate their instructions.
- Keep V4Hub-specific design and payment policies in V4Hub, not in universal skills.

## Source candidates
| Upstream | Category | Intended value | Risks / next checks |
| --- | --- | --- | --- |
| https://github.com/GoogleChrome/modern-web-guidance-src | Web platform guidance | Native CSS/HTML APIs, compatibility, accessibility, performance, evaluated guide corpus | Check distributed skill separately; CLI network usage; browser fallback policy; token budget |
| https://github.com/ChromeDevTools/chrome-devtools-mcp | Browser tooling / MCP | Real DOM, console, network and performance inspection | Browser access, local resources, telemetry, permissions and sensitive page data |
| https://github.com/google-labs-code/stitch-skills | Design skills | Design-to-code, design workflows and potential Stitch interoperability | Validate actual usable Stitch access, model/API cost and asset licensing |
| https://github.com/google/skills | Agent skills | Google-focused engineering patterns | Per-skill licenses, service dependencies and overlap |
| https://github.com/google-gemini/gemini-cli | Agent framework | Extensions, skill discovery and lazy loading patterns | Not an installable skill pack; provider quotas |
| https://github.com/google/agents-cli | Agent tooling | Evaluation/orchestration workflow inspiration | Differentiate OSS tooling from paid hosting |
| https://github.com/github/awesome-copilot | Discovery catalog | Candidate prompts, agents and task skills | Community-sourced; audit each item individually |
| https://github.com/openai/plugins | Agent/plugin ecosystem | Reference architecture and skill/tool candidates | Review each plugin and connected service separately |
| https://github.com/cloudflare/skills | Cloud/edge agent skills | Workers, edge, agents and platform workflows | Cloud billing and credential requirements |
| https://github.com/huggingface/skills | AI/model skills | Open/local models, data/model evaluation | Hardware, downloads and hosted service costs |
| https://github.com/microsoft/skills | Engineering skills | Microsoft ecosystem, architecture and agent patterns | Overlap and Azure cost dependencies |
| https://github.com/anthropics/skills | General-purpose skills | Source for transferable, reviewed skill patterns | Per-skill license and paid-service dependencies |

## Evaluation queue
1. **P0 — browser evidence**: Chrome DevTools MCP versus existing Playwright workflows; prove additional value without full-suite CI.
2. **P0 — UI design**: Stitch skills alongside v4-ui-audit and visual-design-qa-loop; prevent replacing product design identity.
3. **P0 — modern web platform**: targeted Modern Web Guidance retrieval with pinned CLI/version and measured token use.
4. **P1 — skill discovery**: GitHub Awesome Copilot and OpenAI Plugins; deduplicate at rule/workflow level.
5. **P1 — evaluation**: Google Agents CLI and benchmark methodology for reproducible skill assessment.
6. **P1 — domain packs**: Cloudflare, Hugging Face, Microsoft and Google skills only as project-selectable opt-ins.

## Required candidate metadata for promotion
- Repository URL, exact subpath, immutable revision, upstream maintainer and update cadence
- Per-artifact license evidence and redistribution rights
- Tool type (skill / MCP / CLI / template / discovery-only), runtime dependencies and expected costs
- Required permissions, data egress, telemetry, install/postinstall activity and security review result
- Supported agents (Codex, OpenCode, others) with tested versions
- Existing V4Skills overlap, marginal value, context/token cost, baseline-vs-enabled test evidence
- Approved / rejected decision, reviewer, date and rollback/removal procedure

**No packages, MCP servers, or skills have been installed or enabled as part of this intake.**
