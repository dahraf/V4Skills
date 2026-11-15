# Design skill candidates and non-overlap assessment — 2026-11-14

This is a **candidate inventory**, not an approved lockfile, license audit, installation record, or runtime availability claim. Before promotion, inspect exact immutable revisions, upstream scripts, dependency/network/credential behavior, licensing, attribution and compatibility in an isolated environment, then record registry and lockfile evidence. Do not copy third-party content here without review.

| Candidate | Upstream | Proposed responsibility | Overlap / decision |
| --- | --- | --- | --- |
| Everything Claude Code (ECC) | https://github.com/affaan-m/ECC | Engineering workflow, skill-stocktake, verification loops, agent review discipline | Candidate; selectively evaluate individual skills, do not import whole harness or its hooks/configuration |
| UI/UX Pro Max | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill | Searchable UX/design patterns, palette/typography suggestions, stack-specific heuristics | Candidate; use as *reference*, never replace existing approved brand tokens by auto-generated defaults |
| Impeccable | https://github.com/podo/design-agent-skills | Visual critique, hierarchy, layout, polish and hardening | Candidate; critique does not replace browser observation |
| Playwright/browser runner | https://playwright.dev/ | Actual navigation, screenshots, responsive/interaction tests | Existing project browser tooling preferred; tool, not an installable design skill by default |
| axe-core | https://github.com/dequelabs/axe-core | Automated accessibility findings | Complements manual inspection; does not certify UX |
| Google Stitch MCP | https://stitch.withgoogle.com/ | Draft/explore/edit designs, when connected with working edit/save operations | Capability must be verified in the target agent environment; drafts are not approved design revisions |

## Recommended original portable skill
`skills/visual-design-qa-loop/SKILL.md` provides the orchestration/quality contract. It is deliberately project-independent. V4Hub's own design and brand decisions remain in V4Hub. Do not vendor copies of ECC or UI/UX Pro Max into that project.

## Pilot and acceptance
1. Confirm the skill can be discovered in the **Codex runtime** (the repository alone does not auto-install it).
2. Evaluate one existing app surface with the same baseline and acceptance criteria, first with existing tools and then with the smallest beneficial reviewed add-on.
3. Assess actual screenshot coverage, severity-weighted defects identified/fixed, visual regressions, human escalations and token/time/tool overhead. No aesthetic claims without rendered evidence.
4. Promote individual candidates only if observed value warrants the review, pin and installation cost.

## Focused upstream README/license observations (2026-11-14)
- **ECC**: upstream documentation describes a broad agent harness (skills, commands, hooks, tests); README indicates MIT licensing. Prefer a *selective, hooks-disabled* evaluation of QA patterns. Repo-level MIT is not a substitute for per-file and script review, nor is a moving branch a reproducible version. Source: https://github.com/affaan-m/ecc/blob/main/README.md
- **UI/UX Pro Max**: upstream README documents a free basic edition with searchable UI styles/product types, BM25 search, stack-specific guidance and Codex CLI support. It lists Python 3 standard-library-only search scripts and a separate premium product. Its LICENSE is MIT. These are upstream claims, not a local installation or a measured performance benefit. Sources: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/README.md and https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/LICENSE
- **Open question before promotion**: resolve immutable source SHAs, inspect exact executed scripts/hooks and all dependency/network behaviors in isolation, map overlap with the V4Skills original loop, and perform a controlled real-browser V4Hub pilot. No global install or purchase is authorized by this assessment.

## Read-only source check — 2026-11-15

- [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/d643997c82e94742dd3bee43210b0198e8bbba3d) at `d643997c82e94742dd3bee43210b0198e8bbba3d` includes a searchable design skill and declares MIT in its current README and LICENSE. Its datasets include separate provenance and font-license records; those still require review before redistribution or promotion. In a disposable directory, a bounded `search.py 'SaaS admin dashboard navigation responsive accessibility' --domain ux -n 3` query succeeded without persistence. Static import/call inspection of its four search modules found no network or subprocess imports; this is not a full security audit, license audit, runtime integration or approval to install globally.
- [ECC](https://github.com/affaan-m/ECC/tree/d2ef2680594f9a17526a6e1a2e18b3d242c5d17b) at `d2ef2680594f9a17526a6e1a2e18b3d242c5d17b` declares MIT and contains an individual `security-review` skill. Its broader hooks and installer were not executed.
- [skills.sh](https://skills.sh/) is a discovery directory, not proof of review or installation. Verify each upstream revision, permissions, data and license directly.
- A separate Codex environment can read both V4Skills draft PRs and its own dashboard and security skills, but did not expose the previous Codespace's skill directories. GitHub returned zero accessible Codespaces; this does not establish that any prior installation was deleted. The original visual skill remains a draft candidate and has not been discovered by either runtime in this check.
