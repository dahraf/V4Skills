# RFC — V4Skills Evidence-Based Resource Ranking & Community Feedback

Status: **Proposed, not implemented or deployed**  
Date: 2026-11-15  
Related: `AUTOPILOT_PUBLIC_PLATFORM_RFC.md`, `TAXONOMY_COMMUNITY_RFC.md`.

## Mission and product differentiation

Create an explainable, trustworthy ranking layer for skills, MCPs, tools and workflows, combining public popularity, usage signals (where legally and technically accessible), active maintenance, verified functional coverage and independent measured performance. Free/public community participation fuels the catalog, evaluation and discovery layer; a commercial tier may use approved ranked resources in private workspaces, task-scoped selection, agent/usage management and authorized orchestration. Do not paywall upstream free resources, misrepresent sponsorship, or assume third-party rights.

## Separate three concepts

1. **Popularity/adoption** — public social proof (stars, forks, contributors, growth, release adoption; all source-labeled and time-scoped).
2. **Verified quality** — reproducible benchmark outcomes, defects, task success and failures, performance/cost under specified conditions.
3. **Contextual fit** — suitability for a specific task, agent/runtime/version, stack, language/RTL, risk tier, privacy policy, budget and user constraints.

Store these independently. Public UI may display a category-relative `global_score` with **confidence interval/evidence sufficiency**, but actionable recommendations must use `task_match_score` and eligibility gates. Never rank a skill, CLI and cloud service on a single incomparable raw leaderboard.

## Proposed initial scoring dimensions (weights are calibration hypotheses, not facts)

- Verified task success and output quality: **30%**
- Capability/use-case coverage against a published checklist: **20%**
- Trustworthy user experience and repeat adoption: **15%**
- Popularity and adoption metadata: **10%**
- Maintenance, compatibility stability and responsiveness: **10%**
- Efficiency (latency, tokens, inference, tool costs and host resources): **15%**

**Hard gates before approved/recommended use**: source authenticity, security/risk acceptability, legal rights/license for the intended use, required capabilities, compatibility, permissions and explicit user authorization for irreversible/payable operations. A high score never overrides a failed gate. An upstream reference-only listing is not equivalent to an installable approved resource.

Use per-domain ranking profiles after evidence accrues; for security-sensitive tasks emphasize independent QA and threat-model coverage; for UI/UX measure accessibility and actual rendered interaction alongside aesthetics. Include a clear `not_yet_tested` / `insufficient_evidence` state and never fabricate zero scores.

## Public signal handling

- Collect GitHub stars, forks, contributors, issue closure latency, meaningful releases, commit activity and growth over a consistent window with attribution, timestamps and caching; stars alone do not establish correctness.
- Normalize skew (e.g., log scale, age and size), inspect spikes, discourage star-farming and popularity monopolies.
- Downloads/install counts: use only reliable providers or explicitly opt-in, deduplicated install events. `CLI install`, `agent invocation`, `task completed`, `successful audited task`, `repeat usage` are distinct metrics, never interchangeable.
- Treat self-reported benchmark and developer ratings separately from independent reproducible evidence.
- Handle sparse samples conservatively, with confidence/Bayesian shrinkage and minimum sample requirements; never inflate an item with two reviews above heavily validated results solely on small-sample averages.
- Negative events (security incidents, deprecated APIs, major broken upgrades) trigger review/quarantine rather than purely subtracting points.

## Coverage model for crowded domains (e.g., UI/UX)

Build a task-specific **capability matrix** with testable assertions:
- visual direction/style and brand identity
- component hierarchy/spacing/typography
- responsive layout and mobile behavior
- accessibility (WCAG-relevant checks, semantics, keyboard, focus)
- RTL/LTR and i18n
- light/dark, empty/loading/error/success states
- rendered screenshots and browser interaction evidence
- workflow support for Codex/OpenCode and tool dependencies
- design-to-code, performance, and maintenance outcomes.

Distinguish `claimed`, `documented`, `tested` and `verified` capability coverage. Each coverage cell links to dated evidence and target versions. A resource can rank #1 for visually polishing an existing page and be poor for accessibility audit or brand system creation.

## Community and integrity

- Public issue templates support resource suggestions, user experience reports, benchmark proposals, corrections and version/deprecation signals; security reports use private disclosure.
- Contributors receive recognition; upstream maintainer attribution preserved.
- Reviews include agent/runtime, task archetype, exact resource version, reproducible steps, observed outcomes, cost/latency, optionally redacted evidence, and conflict-of-interest disclosure.
- Rate-limit and de-duplicate, detect review spam and brigading; distinguish maintainers' reports from independent users; avoid using engagement clicks or paid subscriptions as a proxy for quality.
- Collect **no project code, prompts, secrets, production logs or personally identifiable usage history by default**. Optional metrics must be user-consented, minimized, aggregate where possible, revocable/deletable, and transparent. Do not silently claim metrics from external agents that cannot be measured.

## Selection for Premium product

1. Understand user's task, required features and operating policies.
2. Query category/subcategory/capability graph for resource candidates.
3. Filter by mandatory legal, security, permission, cost, runtime and version gates.
4. Compare contextual performance, evidence strength and coverage; show alternatives and uncertainty.
5. Choose the smallest sufficient approved pack; explain choices and any resource conflicts.
6. Plan/run only via authorized agent/tool connections, with usage and cost ceilings and human approval for sensitive actions.
7. Independently verify results and optionally collect **consented** sanitized outcome measures for future calibration.

**Premium does not imply unlimited access** to third-party commercial models or automatic permission to execute newly discovered code. External service subscriptions and metered inference are separate and disclosed.

## MVP progression with minimal CI/resource cost

**R0 — Metadata foundations:** collect star/fork counts, dated repo health and canonical source facts; introduce separate popularity index and evidence flags; validate taxonomy/schema. No customer telemetry.

**R1 — Category-specific coverage:** write UI/UX pilot capability matrix, small offline task fixture set, compare 3–5 representative resources; score with baseline and reproducible evidence. Avoid claiming verified browser output when not observed.

**R2 — Community reviews:** GitHub Issues and moderated proposals with evidence, dedupe, attribution and anti-gaming review policy. Set rules for hidden/removed content and publisher conflicts.

**R3 — Contextual recommendations:** rule-based ranker with reproducible snapshots, deterministic tests, explainability and conservative unknown handling.

**R4 — Premium connection:** optional workspace policy, verified agent compatibility, supported usage metrics, budget control, approved safe composition and outcome feedback. Rollout behind a feature flag.

**Cost policy:** prefer static precomputed indexes, GitHub API caching, batched incremental refresh, no continuously polling workers or unbounded Actions/LLM runs. Benchmark only changed/strategic candidates and relevant workloads.

## Acceptance criteria for first ranked directory

- Category tree and resource type remain independent; same canonical resource never duplicated across subcategories.
- Public source metrics have timestamps and URLs; missing metrics are labeled unknown.
- Changing a UI task from visual polish to accessibility changes recommendations based on published coverage assertions, not popularity alone.
- Score explanation exposes weight, evidence count, test runtime/version, last validated date, trade-offs, unknowns and sponsorship distinction.
- Hard security/license gates cannot be bypassed by high stars or paid plans.
- No collection of private project usage or model-provider account data without informed opt-in.
- Automated source changes generate proposals only; no unreviewed upgrades, installs or merges.
