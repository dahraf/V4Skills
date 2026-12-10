# Additional discovery intake — nexu-io and BluPay (2026-11-15)

**State:** Discovery/research only. Not approved, installed, executed or validated as safe. Sources were viewed on GitHub and the BluPay public website. No credentials or payment information supplied.

## Nexu organization: https://github.com/nexu-io

This is an organization containing multiple independent projects, not one single installable skill. Shortlist:

| Repository | Classification | Why evaluate | Initial risk / verification |
|---|---|---|---|
| https://github.com/nexu-io/open-design | Design app/framework | AI-assisted collaborative UI, prototyping, dashboard and design workflows | Compare with Stitch and existing UI skills; review execution permissions, data handling, hardware and external models |
| https://github.com/nexu-io/looper | Autonomous agent orchestration | PR review/fix/ship loop | **High agency risk**: disallow unattended merge, destructive commands and secret access; require sandbox and explicit approval |
| https://github.com/nexu-io/harness-engineering-guide | Engineering reference/skills | Agent harness quality and evaluation guidance | Compare with existing testing/spec/eval guidance; verify source-specific license |
| https://github.com/nexu-io/open-design-agent-plugins | Agent plugins | Potential design agent components | Review individual plugin commands, provider requirements and licenses |
| https://github.com/nexu-io/nexu | Desktop agent client | OpenClaw, messaging, BYOK and local agent runtime | Full runtime, not a small skill; inspect integrations, outbound network, auth and secrets |
| https://github.com/nexu-io/openmotion | Motion/video framework | Visual/motion creation workflows | Resource cost, third-party video/AI providers, licensing |
| https://github.com/nexu-io/codex-slides | Presentation tool | Image-native slide generation workflows | Check actual no-cost path, local resources and dependency policies |

**Priority:** open-design and harness-engineering-guide first; looper only in a restricted design review. No bulk import from the organization.

## BluPay: https://www.blu-pay.co/

The public website describes stablecoin-enabled conversational cross-border transfers and demonstrates a chat-style payment flow and estimate. Treat BluPay as a **product and UX inspiration reference**, **not** a free skill/MCP/CLI or validated payment provider. Do not infer production licensing, transfer availability, security, regulatory authorization or payment integration from marketing copy. No V4Hub payment-method change is implied.

## Instagram-sourced candidates

When a user shares a public Instagram post or Reel, examine available public metadata and original-source links, verify claimed repositories or tools independently, and attach the originating URL and provenance to research notes. Instagram may block direct public content access. Request a screenshot, caption, or video file when needed; never ask for credentials, cookies, session tokens or scraper-based login workarounds. Do not automatically scrape saved posts or private feeds.

## Gates before registry approval

Exact repo/skill subpath and immutable commit, repository and file-level licenses, cost model, supported agents, security/privacy assessment, existing skill overlap, small isolated evaluation, explicit operational approval.
