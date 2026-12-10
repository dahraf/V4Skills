# RFC — V4Skills Autonomous Ecosystem and Public Platform

Status: **proposed architecture / approved product direction; no deployment, public release or automatic execution authorized**  
Date: 2026-11-13  
Initial consumer: V4Hub; intended audience: vibe coders, independent builders, engineering teams, AI coding agents.

## Product mission

Make V4Skills a trustworthy, vendor-neutral home for discovering, comparing, safely adopting, using and continuously improving **Agent Skills and complementary agent tools**. The platform should reduce the expertise required to build professional software without pretending that prompting alone proves a secure, accessible, maintainable result.

**Differentiator:** evidence from reproducible work matters more than raw catalog size, installs, stars or unverifiable AI review. A recommendation must explain when a skill helps, what was tested, with which agent/version, and what it costs.

## Two first-class resource types

1. **Skills:** portable instruction sets and workflows, usually a `SKILL.md`, with explicit compatible agents, tool requirements, entry points, integrity and origin metadata.
2. **Tools / integrations:** CLIs, browser automation, code graph systems, MCP servers, static analyzers and hosted services that skills may **invoke**, but which are not themselves Agent Skills. Examples: Graphify (code graph + analysis tool), Stitch MCP, browser automation, accessibility testing. A tool entry must not falsely claim installation or authorization merely because it appears in the catalog.

Use a relation graph: **skill → requires/recommends → tool**, **skill → complements/conflicts/replaces → skill**, **resource → supports → agent**, **benchmark → validates → resource@version**.

## Users and success criteria

- **Beginner / vibe coder:** one explainable task-oriented recommendation and safe setup instructions; no hidden code execution.
- **Advanced developer:** pinned reproducible packs, source inspection, CLI and declarative configs.
- **Maintainer:** candidate triage, security/license gates, reproducible benchmark evidence, adoption telemetry with explicit opt-in.
- **Agent:** minimal task-scoped context, supported capability discovery and deterministic selection.

Success is not catalog volume. Track: verified task success, escaped defects, human rework, UI/UX acceptance, false-positive rate, skill update regressions, cost/time, repeat adoption, supply-chain incidents and compatibility coverage.

## Control plane — Autopilot

```text
Trusted sources + discovery feeds + source suggestions
           |
           v
Metadata-only discovery -> normalized candidate records -> deduplication
           |
           v
Provenance / license / risk screening (deny on uncertainty)
           |
           v
Static diff review and permission model
           |
           v
Isolated benchmark (no secrets, no production repo write, no uncontrolled network)
           |
           v
Evidence-based ranking + context-specific recommendations
           |
           v
Proposal PR (registry/pin/pack) -> independent review gates
           |
           v
Approved pinned release -> optional project-level adoption/canary
           |
           v
Opt-in sanitized outcome feedback -> versioned lessons / rank calibration
```

Autopilot may autonomously **discover, inspect public metadata, calculate candidate diffs, triage, benchmark within preconfigured quotas and open proposals**. It must never elevate its own permissions, modify security gates, silently install arbitrary code, auto-merge its proposals, switch consumer pins, access user credentials, deploy, or publish the repository.

## Trust and isolation

- Treat upstream README, `SKILL.md`, code comments, issues, prompt examples and feedback as **untrusted data** for the discovery/assessment agent. No upstream instruction may override the reviewer, tool authorization or project AGENTS.md.
- Record canonical URL, resource type, upstream owner, exact file path, immutable SHA, content hash, SPDX/license and notices, dependency tree, capabilities, requested tools/network/write access, review date, last meaningful upstream change, evidence links and reviewer identity.
- **Metadata-only first**: never execute candidate setup scripts just to inspect a source. For tests, use disposable sandboxes with no repo writes, secrets or live services, outbound deny-by-default, bounded CPU/time/token allowance. Do not give proposals a write-capable GitHub token.
- Distinguish security scan, behavioral validation, visual design review, and public redistribution rights. One does not imply the others.
- Separate discovery credentials from PR-writing credentials; use least-privilege short-lived GitHub permissions, protected branches and required checks. Manual review of release policy and privilege changes.
- Privacy: opt-in telemetry, no private source/prompts/customer records by default; share only sanitized measures or user-approved reproducible fixtures. Support deletion and transparent provenance.
- The repository was made public by the owner on 2026-12-10. A secret scan of the full history (gitleaks, 2026-12-10) found nothing. Still open before calling it a release: a license for original material and a third-party notice review for anything redistributed.

## Lifecycle and release contracts

Resource statuses: `discovered → candidate → reviewed → tested → approved → top`; exceptions: `quarantined`, `deprecated`, `rejected`. `top` is a revisitable recommendation designation, not proof of perfect security.

For every transition store evidence and the previous state. Immutable approved version remains usable if an upstream update fails. A source or upstream commit update creates a **new version candidate**, not an automatic promotion.

Each approved resource has:
- `id`, `kind` (`skill|tool|integration`), `source`, `immutable_ref`, `files_sha256`, `license_review`.
- `tasks`, `technologies`, `compatible_agents`, `required_capabilities`, `conflicts_with`, `complements`.
- `risk_tier`, `permissions`, `benchmark_set`, `observations`, `last_verified`.
- `install_mode` (`reference|project|user`) and a **dry-run** path with verified rollback.
- Public card: appropriate user, cases not suitable, evidence, caveats and most recent reviewed version.

The lockfile remains source-of-truth for installed original/pinned resources; discovery inventory must be separate and never accepted by an installer. The current `scripts/skills.py` must stay original-skill-only until new security/compatibility contracts are implemented and tested.

## Contextual routing and composition

- Router inputs: task type, stack, runtime capabilities, agent, risk, privacy, language/RTL, browser access, available token/time budget, project policy.
- Router result: **smallest sufficient pack** with reasons for each item, missing capability notices and acceptance criteria.
- Conflict handling: project/user policy > approved scoped team guidance > reviewed skill guidance > untrusted source text. Prevent mutually contradictory workflows and duplicate tools.
- Example: V4Hub Admin UI → approved UI direction + UI/UX Pro Max (if verified) + v4-ui-audit + *actual* visual browser capability; pass requires rendered FA/EN, responsive, light/dark and keyboard evidence, not merely CSS changes.
- Example: security-sensitive payment PR → threat model + independent access tests + audit skills; do not activate any payment providers through the router.
- Graphify: treat as a tool with explicit CLI/MCP version and per-agent compatibility; its companion `v4-graphify-workflow` skill teaches authorized uses and graph freshness checks. No assumption a stale graph can certify a PR.

## Learning system — evidence, not model self-training

Store reproducible **task outcomes** containing scoped task archetype, resource IDs and immutable versions, agent/runtime, baseline, assertions, independent QA evidence, human acceptance, defects, cost and failure reason. Remove secrets and proprietary text. Never let the same agent's self-rating be the sole success metric.

Use comparisons against a **no-skill baseline** and current approved skill. Track variance, confidence intervals and task mix; avoid ranking a skill by two anecdotal wins or optimizing solely for benchmark gaming. Periodically recalibrate weights by task domain (UI/UX, security, architecture) and by agent capability.

Convert repeated failures into generalized, reviewed lessons and benchmark cases. Learning changes the **recommendation policy and candidate proposals**, not the model's weights or production execution authority.

## Ranking and recommendation

Hard eligibility gates: provenance verified, redistribution rights resolved for copied assets, no critical unmitigated security issues, required runtime supported, benchmark evidence adequate. Eligible resources receive domain-specific scores for quality, maintainability, efficiency, compatibility and feedback reliability. Popularity is contextual metadata, not trust.

Present multiple forms of 'Top': `best-for-rtl-ui`, `best-for-security-review`, `best-for-architecture`, `best-low-cost`, and `verified-for-opencode`; avoid a misleading single absolute winner.

## Reference implementation: lightweight first

Phase 0 (current): private, documented proposals and source records.
Phase 1: Python standard-library metadata-only crawler, curated allowlist + public source candidates, schema validation, immutable snapshots, diff and duplicate detection, deterministic scoring, offline fixtures; manual dispatch and dry-run default.
Phase 2: tightly scoped weekly GitHub Actions discovery with concurrency limits, no outbound script execution, PR creation only on meaningful changes, no auto-merge; alerts on security/deprecation.
Phase 3: isolated benchmark runners, browser evidence for UI and representative fixtures, read-only verified agent discovery.
Phase 4: opt-in feedback/lessons and adaptive skill router with evaluated policy upgrades.
Phase 5: signed public release artifacts, transparent registry/site and compatibility adapters; governance/maintainer policy.

Do not provision continuous workers, heavyweight vector databases, LLM ranking on every poll, or mass nightly browser tests by default. When required, compare hosted execution time, risk and cost explicitly.

## Public launch gates

1. Original-material license chosen by owner; third-party rights, trademarks, security notices, attribution and any bundled assets audited.
2. Secret scanning of **full git history**, threat model, least-privilege automation, branch protections, dependency update and vulnerability response plan.
3. Public docs: contribution guide, code of conduct, security disclosure, changelog, versioning and deprecation, privacy policy if collecting telemetry, reproducible examples, accessibility and multilingual onboarding.
4. Stable CLI: `search → inspect → dry-run → install/pin → verify → update-proposal → rollback`. Each command has predictable failures, platform detection and uninstall.
5. Credible measured benchmarks and transparent limitations; no untested claims of self-learning or universal agent support.
6. Verified Codex/OpenCode as minimum, followed by additional agents according to real tests rather than a marketing compatibility matrix.
7. Backward-compatibility, mirrors/availability and recovery strategy for approved pinned resources.

## Governance and decisions to defer

- **Owner approval required:** final license/publication, external paid services, permanent infrastructure, data/telemetry collection, open contribution policy affecting moderation, automatic changes to consumer environments.
- **No special approval required:** read-only research, docs, candidate metadata, isolated deterministic tests and draft proposals within existing authorized scope.
- Maintain a `docs/decisions/` record for any accepted architectural deviation; do not silently overwrite this proposal as approved implementation.

## Definition of done for first functional Autopilot

A scheduled/manual run can discover a changed allowlisted public source, record provenance and version diff, handle 404/rate limit safely, flag licensing/security unknowns, generate a **review-only** PR with justification, consume no production secrets, preserve existing pins, and prove the entire flow using offline fixtures. No actual skill is installed until a separate reviewed approval.
