# Contributing to V4Skills

V4Skills prioritizes trustworthy, portable, maintainable skills over catalog size.

## Suggest a resource for the index

The index is generated, so do not edit `index/` by hand.

- **Missing resource:** add its `owner/repo` to `seeds` in
  `registry/discovery.json`, or add a search to `queries` if a whole topic is
  missing. Then run `python3 scripts/catalog.py discover` and `build`.
- **Wrong kind, category or tags:** add a correction under `records` in
  `registry/overrides.json`, keyed by lowercase `owner/repo`, and run `build`.
- **Off-topic or harmful entry:** add it to `exclude` in the same file.
- **New use case:** add a tag with keywords and Persian aliases to
  `registry/taxonomy.json`; keep tag IDs stable once published.

Run `python3 -m unittest discover -s tests` before opening a pull request.
Listing a resource never approves it for installation.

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
