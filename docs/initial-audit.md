# Initial skills audit

Date: 2026-11-13  
Scope: V4Skills bootstrap; Codex and OpenCode are the first target agents.

## Existing baseline

### ECC

The user's OpenCode global installation is ECC 2.2.3 with 13 selected skills:

- skill-react-patterns
- skill-react-performance
- skill-react-testing
- skill-python-patterns
- skill-design-system
- skill-accessibility
- skill-frontend-design-direction
- skill-agent-security-hardening
- skill-agent-architecture-audit
- skill-api-design
- skill-github-ops
- skill-context-budget
- skill-codebase-onboarding

ECC upstream currently describes a much larger catalog (314 skills in the reviewed README). The installed 13 are the current baseline, not the full ECC catalog. Future V4Skills selection must compare against both the installed baseline and the upstream catalog to avoid duplicate capability. Keep ECC content upstream-managed; do not copy or fork its files into V4Skills during bootstrap.

### UI/UX Pro Max

The V4Hub workspace already contains:

- ui-ux-pro-max
- ui-styling
- design-system
- design
- brand
- banner-design
- slides

A separate user-authored find-skills project skill is also present.

License warning: the inspected CLI package metadata reports MIT, while its README states CC-BY-NC-4.0; individual assets have separate license files (for example, ui-styling includes Apache-2.0). This is not sufficient evidence to redistribute the entire bundle under one license. Keep the existing workspace installation untouched. Do not vendor this bundle into V4Skills or include it in a public pack until per-component rights are verified.

## Candidate evaluation

### Vercel Agent Skills

Reviewed upstream catalog and README. High-value candidates:

- web-design-guidelines: high priority; adds a broad interface audit workflow. Partial overlap with ECC accessibility; keep only if rule-level comparison shows material coverage beyond the existing skill.
- react-best-practices: medium priority; detailed React/Next.js performance rules. Significant overlap with ECC react-performance; compare coverage before adoption.
- composition-patterns: medium priority; focused component API/composition guidance. Partial overlap with ECC react-patterns; compare before adoption.

The upstream repository is MIT-licensed. Source: https://github.com/vercel-labs/agent-skills

### Superpowers

Reviewed upstream skill catalog and selected candidate workflows:

- brainstorming
- writing-plans
- systematic-debugging
- executing-plans
- finishing-a-development-branch
- test-driven-development

Prioritize brainstorming, writing-plans, and systematic-debugging. TDD overlaps the existing ECC React testing skill at a workflow level; verify whether ECC's full upstream TDD coverage makes it redundant. Upstream LICENSE is MIT. Before vendoring, still inspect each selected skill's scripts and dependencies and pin an immutable revision. Source: https://github.com/obra/superpowers

### Matt Pocock Skills

The upstream README identifies a composable library with user-invoked and model-invoked skills. Candidates:

- grill-with-docs
- to-spec
- codebase-design
- code-review
- improve-codebase-architecture
- diagnosing-bugs

Prioritize grill-with-docs and to-spec for requirements alignment and specification quality. codebase-design and code-review are secondary. improve-codebase-architecture overlaps ECC agent-architecture-audit; diagnosing-bugs overlaps Superpowers systematic-debugging. Do not install both overlapping workflows without a side-by-side comparison. Upstream LICENSE is MIT. The `grill-with-docs` skill is explicitly user-invoked and calls `grilling` and `domain-modeling`; it is not a drop-in autonomous workflow. `to-spec` is also user-invoked and assumes issue-tracker/triage setup. For Codex/OpenCode, validate the invoked-skill mechanism and adapt the setup contract before adding to Core. Source: https://github.com/mattpocock/skills

### Security candidates

Trail of Bits' repository LICENSE is CC-BY-SA-4.0; attribution and ShareAlike conditions must be preserved for redistributed adaptations. Semgrep's repository LICENSE identifies a custom Semgrep Rules License v1.0, so its applicability must be reviewed before any redistribution. Both remain second-pass candidates. Do not add security skills by name alone: inspect exact SKILL.md files, scripts, required binaries, network behavior, and overlap with ECC agent-security-hardening. Keep static-analysis tools separate from prompt-only guidance.

## Initial direction

1. Preserve the existing ECC and UI/UX Pro Max installations.
2. Do not copy existing skill content into V4Skills.
3. Keep the registry entries as candidate/existing-local until exact source revisions, licenses, dependencies, and security checks are recorded.
4. Build the first usable pack from high-value non-duplicate skills only.
5. Support Codex and OpenCode first; validate global paths and project/global precedence before writing an installer.
6. No automated third-party script execution during installation.

## Evidence and limitations

This is an initial source/catalog review, not a complete source-code or security audit. Candidate skill bodies, scripts, dependencies, and immutable commit revisions still require inspection. The catalog deliberately does not mark any third-party candidate as install-approved.

## Second-pass discovery via skills.sh

The skills.sh index surfaced additional candidates worth tracking, but popularity or a catalog security badge is not a substitute for reviewing the upstream source.

### OpenAI Playwright Interactive

- Source: https://github.com/openai/skills
- Skill: `playwright-interactive`
- Value: persistent Playwright session for functional and visual browser QA.
- Compatibility constraint: the published instructions require Codex `js_repl`, a new session after enabling it, and currently recommend disabling sandboxing (`danger-full-access`).
- Decision: do not include in the default Core pack. The elevated execution requirement conflicts with V4Skills' least-privilege default. Revisit only if the sandbox requirement changes or a safe adapter is validated.

### Trail of Bits security catalog

The skills.sh index lists a broad catalog including `differential-review`, `property-based-testing`, `supply-chain-risk-auditor`, `audit-context-building`, `variant-analysis`, and `insecure-defaults`. These are candidates for a dedicated Security Pack, not automatic Core dependencies. Prioritize `differential-review` and `insecure-defaults` for source-level review, while checking exact tool dependencies and CC-BY-SA-4.0 obligations.

### Semgrep

The Semgrep-owned catalog includes a static-analysis skill with MCP and CLI workflows. The separate repository uses a custom Semgrep Rules License v1.0; keep it as an upstream reference until the precise redistribution and usage terms are reviewed. A skill does not replace the Semgrep scanner itself.

### Selection rule

Use skills.sh to discover candidates, then evaluate the canonical upstream repository. Do not install based on install counts, star counts, or third-party trust badges alone.
