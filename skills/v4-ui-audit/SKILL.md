---
name: v4-ui-audit
description: Use for reviewing a rendered dashboard, web app, or mobile UI for usability, interaction, accessibility, RTL/LTR, responsive layout and light/dark parity before accepting visual changes.
---

# V4 UI Audit

Original V4Skills skill for evidence-based interface review. Complements existing design-system and accessibility skills; does not duplicate their token-generation or general standards reference content.

## Scope and prerequisites

Inspect the current implementation and the project's existing visual/design contract. Use an actual rendered interface when authorized and available. Never label source-only inspection as a visual pass. Inspect the state that will ship, not an invented mockup.

## Review sequence

1. **Task and audience:** Identify the user's job, primary action, critical decision points, expected information density and reference screens.
2. **Information architecture:** Verify route, navigation labels, active/disabled state, sub-navigation, breadcrumbs, back behavior and absence of duplicated navigation.
3. **Visual hierarchy:** Evaluate typography, spacing, contrast, density, scan patterns, component reuse, icons, feedback and content overflow; preserve the approved design system.
4. **Interaction:** Exercise mouse, keyboard, tab order, focus visibility, popovers, modals, forms, validation, confirmation, escape, feedback and recovery.
5. **Internationalization:** Inspect both RTL and LTR, logical CSS properties, icon directionality, localized number/currency formatting, truncation, translations and mirrored navigation where applicable.
6. **Responsive behavior:** Check relevant small/mobile and desktop viewports, toolbars, horizontal scrolling, overflow, persistent account access and touch targets.
7. **Themes and states:** Check light/dark and loading, empty, error, partial, success, offline/permission states when applicable. Ensure motion respects reduced-motion preference.
8. **Accessibility:** Check semantic controls, accessible names, heading hierarchy, focus return, contrast, zoom, screen readers and WCAG 2.2-relevant controls; use an accessibility checker where available but don't treat automated scans as complete.
9. **Evidence:** Capture observed state, viewport, locale, theme and interaction steps. Distinguish screenshot observation from automated checks and manual testing.

## Finding format

For each finding, record: severity (blocker/high/medium/low), reproduction, expected vs. observed, affected component or route, suggested minimal correction and validation method. Do not assign a score without evidence.

## Acceptance gate

Declare a visual/interaction change verified only when all applicable target states and viewports were actually rendered and inspected, with defects closed or explicitly documented. If no browser access, report source review as partial and request later rendered validation; never fabricate screenshots or test outcomes.

## Boundaries

No network fetch or installation is required. Do not duplicate project-specific design tokens or business requirements in V4Skills. In particular, payment, identity, and production behaviors remain governed by the consuming project's own rules.
