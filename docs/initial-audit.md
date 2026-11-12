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

Prioritize brainstorming, writing-plans, and systematic-debugging. TDD overlaps the existing ECC React testing skill at a workflow level; verify whether ECC's full upstream TDD coverage makes it redundant. Verify repository license and all notices at the exact pinned revision before vendoring. Source: https://github.com/obra/superpowers

### Matt Pocock Skills

The upstream README identifies a composable library with user-invoked and model-invoked skills. Candidates:

- grill-with-docs
- to-spec
- codebase-design
- code-review
- improve-codebase-architecture
- diagnosing-bugs

Prioritize grill-with-docs and to-spec for requirements alignment and specification quality. codebase-design and code-review are secondary. improve-codebase-architecture overlaps ECC agent-architecture-audit; diagnosing-bugs overlaps Superpowers systematic-debugging. Do not install both overlapping workflows without a side-by-side comparison. Verify license and notices at the pinned revision before redistribution. Source: https://github.com/mattpocock/skills

### Security candidates

Trail of Bits and Semgrep remain candidates for a second-pass audit. Do not add security skills by name alone: inspect the exact SKILL.md, scripts, required binaries, network behavior, and overlap with ECC agent-security-hardening. Prefer a single well-scoped workflow per security task and keep static-analysis tools separate from prompt-only guidance.

## Initial direction

1. Preserve the existing ECC and UI/UX Pro Max installations.
2. Do not copy existing skill content into V4Skills.
3. Keep the registry entries as candidate/existing-local until exact source revisions, licenses, dependencies, and security checks are recorded.
4. Build the first usable pack from high-value non-duplicate skills only.
5. Support Codex and OpenCode first; validate global paths and project/global precedence before writing an installer.
6. No automated third-party script execution during installation.

## Evidence and limitations

This is an initial source/catalog review, not a complete source-code or security audit. Candidate skill bodies, scripts, dependencies, and immutable commit revisions still require inspection. The catalog deliberately does not mark any third-party candidate as install-approved.
