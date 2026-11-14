---
name: visual-design-qa-loop
description: "Audit, improve, and verify existing product UI using real browser evidence, brand-aware design critique, focused implementation, and re-rendered visual QA. Use for dashboard, Mini App, page, and component UI/UX changes."
---

# Visual Design QA Loop

A portable, original V4Skills process for Codex/OpenCode and other agents with browser and edit access. This skill does not install tools, grant browser access, or approve a design. Project policy and approved design references take precedence.

## Trigger
Use when improving or implementing an existing user-facing interface, especially when the owner should not have to provide repeated screenshots or identify elementary issues.

## 0. Resolve real capability
- Identify the checked-out commit, affected route(s), app start command, available browser runner, existing tests, active design/brand contracts, and reference approval state.
- Check whether browser and design MCP tools can actually open/render/edit/save. A connected MCP name is not proof of usable actions.
- Reuse existing screen exports, tests, tokens, fixtures and screenshots when they match the current revision. Never invent a screenshot or visual approval.
- If browser access is blocked, report **VISUAL_NOT_VERIFIED** and a specific blocker; code review or a successful build cannot substitute for visual inspection.

## 1. Audit the rendered product
- Open the actual local/staging app using safe synthetic data; inspect navigation, key journeys, interactions, content density, hierarchy, typography, alignment, spacing, contrast, visual rhythm, states and domain-appropriate icons.
- Inspect representative desktop/mobile sizes, RTL/LTR and themes that apply to the changed scope; add extreme text, empty/loading/error, keyboard/focus and reduced-motion states when relevant.
- Record each finding with route, state, viewport, observed symptom, user impact, severity (P0-P3), screenshot/evidence reference and a reproducible step. Distinguish observed defects from subjective hypotheses.
- Audit accessibility with relevant automatic checks and manual keyboard/focus review; automated checks do not prove WCAG conformance.
- Preserve information architecture and business behavior unless explicitly authorized to change them.

## 2. Design before coding
- Extract the product's approved design identity, reusable semantic tokens and component conventions, including brand-specific character; avoid default AI gradients, generic card grids and visual novelty for its own sake.
- For the affected surface, articulate its task hierarchy and propose a small set of *testable* visual/interaction changes. Contrast alternatives when the design decision is consequential; preserve working parts.
- Use design tools (e.g. Stitch) only if a concrete task benefits from them. Distinguish editable drafts from approved references; verify the actual edit/save/export capability and retain revision traceability.
- Consult external skill candidates such as UI/UX Pro Max for searchable design patterns and ECC for engineering/QA practices **only if locally reviewed and available**. Do not silently download, execute or promote third-party skills. Use a critique skill (e.g. Impeccable) when available; no skill alone provides visual evidence.

## 3. Implement and inspect
- Make the smallest coherent code change in existing architecture/tokens/components; do not create an alternative shell, design system or duplicate page.
- Render the edited route and inspect actual screenshots. Compare to the baseline and any exact *approved* reference; record both improvements and regressions.
- Fix remaining material issues, then re-render; a review of source CSS/JSX or a green test alone is not visual validation.
- Run targeted interaction, RTL/LTR, responsive, accessibility and regression checks proportional to scope. Respect project CI/cost policy.

## 4. Independent critique and stop rule
- Separate implementation from critique: examine output as a first-time user, challenging obvious usability problems and generic-looking composition.
- Repeat only for actionable observed deficiencies, not endless cosmetic churn. Escalate truly consequential IA/brand/payment/security decisions to the owner.
- P0/P1 visual/interaction defects block a verified handoff. P2 issues require fixes or explicit documented disposition. Do not claim absolute or flawless UX.
- If the browser is unavailable, tests were not run, or significant defects remain, label the delivery **NOT_VERIFIED** / **BLOCKED** / **PARTIAL** accurately; do not call it polished or complete.

## Deliverable (short and inspectable)
- Exact source revision and affected routes/files.
- Baseline versus final screenshot references (no real user secrets), viewport/locale/theme/state coverage.
- Findings resolved; outstanding severity and impact; tests executed and results.
- Design source/revision (approved versus proposed); tool capability evidence; explicit visual-verification status.
- Owner decision requested *only* for consequential choices.

## Avoid
- Requiring the owner to take screenshots when the agent's own browser is usable.
- Claiming a tool/skill was used because it was mentioned or installed.
- Replacing an approved screen with an AI proposal, inflating visual QA into an expensive full CI run, or masking uncertainty with a numerical aesthetic score.
