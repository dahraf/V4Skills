# RFC — V4Skills Taxonomy, Discovery UX & Community Contribution Model

Status: **M0 implemented 2026-12-10** (taxonomy, classification, discovery index and search in `registry/taxonomy.json` and `scripts/catalog.py`); M1 onward proposed  
Date: 2026-11-15  
Relation: Complements `docs/architecture/AUTOPILOT_PUBLIC_PLATFORM_RFC.md`; does not override existing security, license or publication gates.

## Product outcome

Make V4Skills a comprehensive, reliable, multi-domain directory and capability platform in which users can discover, compare, evaluate, safely adopt and (through authorized runtimes) use skills and complementary tools. Community proposals must expand coverage without compromising provenance, category consistency, trust or ease of search.

## Classification: separate orthogonal dimensions

Do **not** treat directories as the only taxonomy, or mix a tool's purpose with its implementation type.

- **kind** (one primary type): `skill`, `mcp-server`, `cli-tool`, `plugin`, `agent-runtime`, `workflow`, `framework`, `knowledge-reference`, `hosted-service`. Migrations to existing schema's `kind` contract require validation before implementation.
- **primary_category** (one): `ai-agents`, `software-engineering`, `design-creative`, `security-devops`, `data-research`, `product-business`, `marketing-content`, `automation-productivity`.
- **subcategories** (zero or more, controlled vocabulary): e.g. `frontend`, `backend`, `architecture`, `ui-ux`, `accessibility`, `testing`, `browser-qa`, `model-routing`, `agent-memory`, `observability`.
- **task/use-case tags**: `review-ui`, `debug-api`, `audit-security`, `compare-llms`, `manage-context`, etc. Normalize aliases and support multilingual search phrases without forking records.
- **filters/facets** independent of category: programming languages, frameworks, agents/versions, supported OS/runtime, execution environment, license, local/hosted mode, free/paid/BYOK model, privacy/data-egress, required permissions, maintainer, verified date, evidence confidence and lifecycle status.

A record is canonical by **source + immutable identifier + resource subpath**. One resource can appear in multiple search paths without copied entries. Relationships include `requires`, `recommends`, `complements`, `conflicts-with`, `replaces`, `belongs-to-pack`, and `compatible-with`. Never infer agent compatibility solely from an upstream README claim.

## Public information architecture (proposal)

- Discover: category navigation, task-oriented search, facets, results with type/trust/cost
- Resource detail: upstream attribution, immutable version, owner, activity, license, compatibility evidence, dependencies, permissions, pricing caveats, inspection history and safe adoption guidance
- Compare: side-by-side scope, constraints, security, compatibility, benchmark evidence; explain unverified gaps
- Packs & Workflows: smallest sufficient approved compositions; identify conflicts, permissions and external costs
- Submit/Contribute: suggestion and issue forms, status, contribution guide, feedback and provenance
- Docs/CLI and optional Premium Workspace: keep free discovery and public factual verification accessible

## Community intake with GitHub Issues

Initial labels are proposed (not created): `type:skill`, `type:tool`, `type:workflow`, `type:category`, `type:feature`, `type:bug`, `type:security-private`; `status:needs-triage`, `status:needs-info`, `status:reviewing`, `status:blocked-license`, `status:benchmark-needed`, `status:accepted`, `status:declined`; `area:registry`, `area:search`, `area:installer`, `area:community`.

Issue template families to create after publication review:
1. **Suggest resource**: canonical URL, resource kind, exact path, intended tasks, description, dependencies/auth, price and license evidence, claimed agent compatibility, related/duplicate entries; optional screenshot
2. **Report resource issue**: pinned resource/version, reproducible failure, affected agent/version, expected vs actual, nonsecret evidence
3. **Propose category or taxonomy change**: user search examples, rationale, duplicate/alias analysis, migration impact
4. **Feature request**: user segment, problem, outcome, alternatives and acceptance criteria
5. **Contribution/benchmark proposal**: deterministic fixtures, baseline/metrics, license and expected cost
6. **Security report**: **not a public GitHub issue**; route to private disclosure as defined in SECURITY.md

Flow: public proposal (or private internal intake while repo is private) → automated metadata validation and duplicate screening (no source execution) → human triage → license and risk review → isolated benchmark if applicable → review-only PR → explicit approval and immutable pin → publish/reviewable history → monitor and accept subsequent reports. Do not let self-submitted evidence alone promote to approved. No auto-merges.

## Governance and moderation

- Maintain clear ownership and Code of Conduct; reserve curator decisions for security, licensing, spam and quality.
- Contributors receive visible attribution and upstream creator credit; do not imply ownership transfer.
- Track decisions and provide reasons, timestamps and appeal path.
- Rate-limit submissions and make duplicate detection explainable. Do not auto-close genuine new use cases as duplicates based only on similarity.
- Only validated, pinned, approved items may be installed from stable Packs. Unknown license → reference-only.
- Keep category evolution versioned: slugs stable, deprecated IDs mapped via aliases, redirect links preserved.

## Rollout sequence

**M0 (private):** approve terminology and category tree; audit existing catalog, map legacy `category` to new fields *without changing installer behavior*; create JSON/YAML examples, schema tests, static search fixture and migration proposal.

**M1 (public-directory pilot after publication approval):** website search, categories, resource details, source attribution, submit via GitHub issues, no authentication requirement for browsing.

**M2:** contributor workflows, comparison, maintained indexes, optional CLI/agent integration, approval and version pin pipelines.

**M3:** Premium private registries/workspaces, team review policies, usage and cost insights using supported connected providers, optional execution with explicit budgets and consent.

## Quality gates and metrics

- Search relevance for a representative bilingual task corpus, navigation success, duplicate rate, category stability, contribution review lead time, verified coverage per category.
- Separate `discovered`, `reviewed`, `tested`, `approved` and `deprecated`; include freshness date and evidence in ranking.
- Public growth must not require model calls for ordinary search or impose unbounded CI/benchmarks.
- Future revenue should come from private teamwork, governance, monitoring and authorized orchestration, not paywalling third-party free licenses.

## Decisions reserved for owner

Final name and top-level categories, license of original material, repository publication, moderation policy, premium pricing, handling of private customer data, external paid infrastructure and any autonomous execution authority.
