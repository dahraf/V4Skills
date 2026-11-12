# Contributing to V4Skills

V4Skills prioritizes trustworthy, portable, maintainable skills over catalog size.

## Before proposing a skill

Provide:

- Canonical upstream repository and exact path.
- Immutable commit SHA or release tag.
- License and required notices.
- Purpose and supported workflows.
- Supported agents and any agent-specific assumptions.
- Dependencies, scripts, network access, and required credentials.
- Overlap with existing V4Skills, ECC, and installed project skills.
- Evidence of maintenance and security review.

## Contribution rules

- Do not copy a skill until its license permits the intended use.
- Preserve upstream attribution and license files.
- Do not modify upstream content without recording the changes and retaining provenance.
- Prefer small, focused adaptations over broad rewrites.
- Keep agent-specific behavior in adapters where practical.
- Add or update registry and lockfile records with every approved skill.
- Never commit secrets, tokens, private user data, or generated runtime state.

## Review states

`candidate` → `reviewing` → `approved` or `rejected`.

Only `approved` entries pinned in the lockfile may be included in stable packs.
