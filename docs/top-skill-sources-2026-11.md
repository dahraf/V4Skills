# V4Skills — external source discovery shortlist (2026-11-13)

Status: **research candidates only**. No installation, promotion, approval, or production change is authorized by this document.

## Objective
Identify authoritative and maintained Agent Skills and skill-producing repositories beyond the already-known ECC, UI/UX Pro Max, Superpowers and Vercel Web Design Guidelines. Optimize for V4Hub now and reusable V4Skills packs later.

## Initial shortlist (priority = research order, not a proven quality ranking)

| Priority | Source | Focus / proposed candidate | V4Hub relevance | Due diligence before Top/approved |
|---|---|---|---|---|
| P0 | [Google Stitch skills](https://github.com/google-labs-code/stitch-skills) | design-to-code, React components, design synchronization | High: existing Stitch design context; requires working Stitch MCP | Verify actual MCP access, license, scripts, exact skill path and commit |
| P0 | [Vercel agent-browser](https://github.com/vercel-labs/agent-browser) | real browser inspection and screenshots | High: current Admin visual QA gap | Confirm allowed runtime/browser capability, capture baseline, review scripts and license |
| P0 | [Trail of Bits skills](https://github.com/trailofbits/skills) | differential-review, audit-context-building, agentic-actions-auditor | High: payment changes, GitHub Actions and agent security | Pin each skill; validate language fit and safety; no automatic script execution |
| P0 | [Sentry skills](https://github.com/getsentry/skills) | security-review, secret-serialization, security-model, pr-screenshots | High: secrets/security and visible PR evidence | Separate broadly reusable skills from Sentry-specific internal procedures |
| P1 | [Matt Pocock skills](https://github.com/mattpocock/skills) | improve-codebase-architecture, tdd, diagnosing-bugs | High: architecture quality, testing and maintainability | Check overlap with ECC/Superpowers, note Claude-specific agent exploration in architecture skill |
| P1 | [Anthropic skills](https://github.com/anthropics/skills) | frontend-design and specialist authoring | High for design; avoid overlapping UI/UX Pro Max without explicit comparison | Check component licenses and proprietary/Claude-specific assumptions |
| P1 | [Vercel agent-skills](https://github.com/vercel-labs/agent-skills) | React/Next and web performance guidance | Conditional: use only on matching V4Hub stack | Compare with ECC and existing project rules; check updates |
| P2 | [Expo skills](https://github.com/expo/skills) | Expo/React Native official skills | Future native mobile projects; not a V4Hub web Mini App baseline | Adopt only when an Expo use case exists |

## Discovery feeds — not trust/approval authorities
- [skills.sh](https://skills.sh/): useful popularity and discovery index, but the service explicitly says it cannot guarantee skill quality or security.
- [Linkly best-skills](https://github.com/LinklyAI/best-skills): changing daily aggregated ranking; its worth-installing score is not a substitute for code review.
- [Agent Skills specification](https://agentskills.io/): use for portability and format validation.

## Known caution
- The historic [openai/skills](https://github.com/openai/skills) repository currently describes itself as deprecated and points to OpenAI Plugins; do not treat it as a current recommended source without verifying the replacement.
- Google Stitch workflows require operational Stitch MCP; a repository entry does not imply our connected environment has that access.
- An 'official' publisher, large star count or recent commit is **not** proof a specific skill is safe or suitable.

## Promotion gates
1. Canonical upstream path, immutable SHA/tag, skill-specific license and required notices confirmed.
2. Last meaningful commits, open maintenance issues and update history reviewed for **each** specific skill (not inferred from repository popularity).
3. Source and all scripts/tool permissions examined for prompt injection, secrets exposure, downloads and destructive actions.
4. Overlap/conflict analysis against ECC, UI/UX Pro Max, existing V4Skills and V4Hub AGENTS.md.
5. Read-only discovery test in OpenCode and Codex independently; task-scoped functional test using non-production data.
6. A benchmark artifact shows usefulness (e.g. Admin before/after screenshots, verified accessibility/RTL check, actionable architecture defects) and records extra time/token costs.
7. Only then change state: candidate -> reviewed -> tested -> approved/top; use exact version pinning and rollback path.

## Ongoing freshness policy (proposed, not yet automated)
- Weekly inventory of upstream releases/commits/security advisories, without auto-installation.
- Monthly re-evaluation of Top entries against actual project outcomes, security, maintenance and overlap.
- Flag abandoned/broken/deprecated sources for review, and maintain previous approved pin until replacement passes tests.
- Record review provenance in V4Skills registry; distinguish discovery from adoption.

## Immediate pilot
Run Google Stitch and agent-browser source/licensing/runtime review first to close the Admin visual gap; assess Trail of Bits and Sentry security skills for PR #152 independently. Preserve PR draft status and all production data. No mass installs.
