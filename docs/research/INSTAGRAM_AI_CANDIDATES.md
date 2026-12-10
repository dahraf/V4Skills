# Instagram AI collection — candidate research

Date: 2026-11-16

This note records candidates discovered from the user's saved Instagram AI collection and follow-up research against upstream GitHub repositories and official documentation. It is a discovery document, not an approval to install, execute, redistribute, or activate the listed resources.

## High-priority candidates for V4Skills' initial software/product development scope

| Candidate | Type | Potential use | Review state |
|---|---|---|---|
| Impeccable | Skill / design workflow | UI critique, audit and polish | Candidate; inspect scripts/hooks and benchmark in isolated Codex/OpenCode project |
| Hallmark | Skill with lint tooling | Design guidance and rendered lint checks | Candidate; measure false positives, RTL and responsive coverage |
| Playwright CLI | Browser automation tool | Real browser interaction, screenshots and visual QA | Candidate; bounded benchmark and agent compatibility verification |
| Anthropic Frontend Design | Skill | Distinct visual direction and non-generic UI guidance | Candidate; compare against existing local design skills |
| Unslop | Skill | Product-specific critique and iterative UI refinements | Candidate with CC BY 4.0 attribution conditions |
| Vercel Web Design Guidelines | Skill | Accessibility, interaction and UX review | Candidate; pin moving rules source for reproducibility |
| Google Stitch extract-design-md | Skill | Extract design tokens/patterns from frontend source | Candidate; source review; source analysis does not replace rendering |
| UI UX Pro Max | Existing skill | Searchable design guidance | Already present in V4Skills catalog as local-only; resolve license conflict before redistribution |
| Context7 | Tool / docs integration | Retrieve version-aware upstream documentation | Candidate; hosted service, rate limits and untrusted content handling |

## Cross-domain candidates

| Candidate | Category | Note |
|---|---|---|
| Supabase Agent Plugin | Database integration | Useful only for Supabase projects; inspect permissions and license before adoption |
| Startup Skill | Product / startup validation | Candidate for Product category; evaluate source freshness and research quality |
| AI YouTube Shorts Generator | Content creation | MIT-reported, but outside initial development MVP; local/API modes and costs need review |
| Instagram Agent Skill | Social media workflows | MIT; drafts content but does not auto-post; English-centric measurement may limit Persian results |
| Social Media Instagram Skill | Content creation | Local-first production and preview; scheduling/publishing features need side-effect and credential review |
| Claude God Mode | Agent operations | Low-priority; extreme token savings claims unverified, broad hooks/MCP/global setup need deep audit |

## Findings and evidence limits

- Instagram captions and comment-to-DM funnels are discovery signals, not evidence of quality. The “eight open-source tools” reel did not reveal the actual eight links in the accessible caption.
- Exact upstream revisions and immutable commit hashes have not yet been pinned for these candidates; none is install-approved.
- Upstream README claims about stars, supported agents, features and cost are not benchmark results. Popularity and performance must remain distinct.
- Security review, dependency/script inspection, isolated execution, and a common benchmark are outstanding.

## Suggested UI/UX evaluation workflow

Use a fixed UI brief and baseline. Compare design guidance (Anthropic Frontend Design, Impeccable, Hallmark, Unslop) separately from checks (Playwright CLI, accessibility rules). Record agent/version, source commit, task, render screenshots at desktop/tablet/mobile including RTL, accessibility findings, task completion, defects, human review, rework and token/runtime cost. Avoid combining overlapping skills in a single run until each has a baseline; then evaluate composition and conflicts.

This catalog proposal is not an install or global activation request. Only entries promoted to `approved` with an immutable revision, license review and security review become eligible for installation under the existing V4Skills policy.

## Leads that could not be identified from the available Instagram posts

- The reel promising “eight open-source tools” did not expose the names or links in its caption; no reliable eight-item list can be attributed to it yet.
- The “21 design websites” PDF was offered through comments/DM; the PDF and site list were not available in the visible post.
- Posts for a free LLM API, a Claude-limit replacement, SEO, a generic “design website” resource, and an Instagram productivity skill did not provide a stable repository/product link in the visible caption.
- “Claude God Mode” was a reel title only. A public GitHub repository with that name was found independently, but the available evidence does not prove that it is the exact resource shown in the reel. Its catalog entry is therefore a low-priority name-match lead and must not be treated as an attribution or recommendation.
- The neighboring “startup” reel’s actual source skill was identified as ferdinandobons/startup-skill from repository search, but the post itself only requests a comment to send the link; attribution should be reconfirmed from the creator’s link before claiming it was the reel’s exact source.
