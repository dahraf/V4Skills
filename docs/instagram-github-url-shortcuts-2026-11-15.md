# Instagram discovery: GitHub URL shortcuts (2026-11-15)

Origin: https://www.instagram.com/amirrezatube/reel/Dfj76baxMpz/ (post by @amirrezatube). Browser-connected session exposed the **caption**, which describes one-word URL changes for prompt-ready repository text and architecture diagrams. The video's actual frames were not inspected. The specific service names below are **independently identified likely matches**, not confirmed as directly shown in the reel.

## Candidates

| Tool | URL transformation | Source | Repo-level license | Use | Risks |
| --- | --- | --- | --- | --- | --- |
| Gitingest | `github.com/owner/repo` → `gitingest.com/owner/repo` | https://github.com/coderamp-labs/gitingest | MIT (GitHub metadata, 2026-11-15) | Prompt-ready repository digest, structure and approximate token counts; CLI/Python self-hostable | Avoid copying entire repo into model context; no third-party hosted upload for confidential sources; use local mode if authorized |
| GitDiagram | `github.com/owner/repo` → `gitdiagram.com/owner/repo` | https://github.com/ahmedkhaleel2004/gitdiagram | MIT (GitHub metadata, 2026-11-15) | Visual AI-generated architecture overview and Mermaid exports | Generated diagram samples files, may omit connections; not proof of actual runtime dependencies; hosted access/private repo tokens and quotas require review |

## Recommendation

Register as **discovered** candidates, not approved. Gitingest may complement existing codebase onboarding but conflicts with context-budget discipline if applied blindly. GitDiagram may complement architecture visualization but must be checked against actual source graph. Prefer authorized local CLI/API reading of private V4Skills/V4Hub repos and never transmit private repository code or tokens to third-party services without explicit review and permission.

## Validation pending
- Review per-file licensing and dependency scripts, identify immutable versions.
- Confirm no-cost local/hosted limitations, secret and token handling, actual runtime, supported target agents.
- Compare limited pilot against existing GitHub connector/Graphify and small codebase onboarding tasks; measure quality and token footprint.
