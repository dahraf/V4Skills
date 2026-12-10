# Static reviews

Each JSON file here records one static review of an upstream repository at an exact commit. `scripts/review.py` makes a shallow clone, reads the files as text and records facts: license, install-time hooks, scripts piped from the network, telemetry, writes to agent configuration, committed binaries, and agent entry points (SKILL.md, MCP server). Nothing from the repository is installed or run.

A person or an agent then reads the matches, separates real concerns from false positives (CI files, docs, lockfiles), and writes `verdict`, `summary` and `cautions`. The index build reads these files:

- `pass` and `pass-with-cautions` set the resource's status to `reviewed` and attach the review.
- `caution` keeps the status `discovered` and adds the flag `review-caution`.
- `fail` keeps it out of the reviewed set.

A static review is not a runtime test, a security audit or an endorsement. It holds only for the reviewed commit; re-run the script before relying on a newer version.

```bash
python3 scripts/review.py owner/repo --tag token-efficiency   # writes or refreshes registry/reviews/owner__repo.json
python3 scripts/catalog.py build                                 # applies reviews to the index
```

Re-running keeps `verdict`, `summary`, `cautions` and `reviewer`; read the new findings and update them if anything changed.

## Current reviews (2026-12-10)

### Token saving

| Resource | License | Verdict | Main caution |
| --- | --- | --- | --- |
| [headroomlabs-ai/headroom](headroomlabs-ai__headroom.json) | Apache-2.0 | pass-with-cautions | Telemetry is on by default; turn off with `HEADROOM_TELEMETRY=off` (and `HEADROOM_BEACON=off`). |
| [JuliusBrussee/caveman](juliusbrussee__caveman.json) | Apache-2.0 | pass-with-cautions | The CLI sends usage statistics by default (no prompts or code, per its README). Turn off with `caveman telemetry off` or `DO_NOT_TRACK=1`. |
| [mksglu/context-mode](mksglu__context-mode.json) | Elastic-2.0 (source-available) | caution | Elastic License 2.0 is source-available, not open source: it restricts offering the software as a service. |
| [rtk-ai/rtk](rtk-ai__rtk.json) | Apache-2.0 | pass-with-cautions | Setup adds a hook to agent config that rewrites shell commands. Review the hook it installs and keep a way to bypass it. |
| [yamadashy/repomix](yamadashy__repomix.json) | MIT | pass | Packed output can include secrets from the repository; keep its secret check on and review before sharing. |

### Memory and learning

| Resource | License | Verdict | Main caution |
| --- | --- | --- | --- |
| [DeusData/codebase-memory-mcp](deusdata__codebase-memory-mcp.json) | MIT | caution | The npm package runs `node install.js` on postinstall, and the main installer pipes a script to the shell. |
| [Graphify-Labs/graphify](graphify-labs__graphify.json) | Apache-2.0 | pass-with-cautions | Its installer writes agent configuration files; read what it changes. |
| [letta-ai/letta](letta-ai__letta.json) | Apache-2.0 | pass-with-cautions | It runs a server that stores agent state; protect its port and database. |
| [mem0ai/mem0](mem0ai__mem0.json) | Apache-2.0 | pass-with-cautions | Telemetry is on by default; set `MEM0_TELEMETRY=False`. |
| [thedotmack/claude-mem](thedotmack__claude-mem.json) | Apache-2.0 | pass-with-cautions | Anonymous usage analytics are on by default; turn off with `npx claude-mem telemetry disable`. |

### UI/UX design

| Resource | License | Verdict | Main caution |
| --- | --- | --- | --- |
| [anthropics/skills](anthropics__skills.json) | per-skill | pass-with-cautions | There is no single root license: each skill carries its own. Some document skills are source-available, not open source. |
| [Leonxlnx/taste-skill](leonxlnx__taste-skill.json) | MIT | pass | — |
| [nextlevelbuilder/ui-ux-pro-max-skill](nextlevelbuilder__ui-ux-pro-max-skill.json) | MIT | pass | — |
| [pbakaus/impeccable](pbakaus__impeccable.json) | Apache-2.0 | pass-with-cautions | The optional CLI and browser extension contain telemetry and consent code; check the consent prompt before enabling them. The skills alone do not need them. |
| [VoltAgent/awesome-design-md](voltagent__awesome-design-md.json) | MIT | pass | The DESIGN.md files describe other companies' brands; use them as references, not to copy a brand. |

### Browser automation

| Resource | License | Verdict | Main caution |
| --- | --- | --- | --- |
| [browser-use/browser-use](browser-use__browser-use.json) | MIT | pass-with-cautions | Anonymized telemetry is on by default; set `ANONYMIZED_TELEMETRY=false` or run `browser-use telemetry disable`. |
| [browserbase/stagehand](browserbase__stagehand.json) | MIT | pass-with-cautions | The hosted Browserbase backend is optional and paid; it runs locally too. |
| [ChromeDevTools/chrome-devtools-mcp](chromedevtools__chrome-devtools-mcp.json) | Apache-2.0 | pass-with-cautions | Usage statistics are sent to Google by default; opt out with `--no-usage-statistics`. |
| [microsoft/playwright-mcp](microsoft__playwright-mcp.json) | Apache-2.0 | pass | It gives the agent a real browser; use a separate profile and be careful with signed-in sites. |
| [unclecode/crawl4ai](unclecode__crawl4ai.json) | Apache-2.0 | pass-with-cautions | Setup downloads browser binaries through Playwright. |
