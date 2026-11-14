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
