# V4Skills architecture

## Goals

- One canonical, agent-neutral source of truth.
- Thin adapters for agent-specific discovery and installation paths.
- Reproducible installations from pinned source references.
- Explicit separation of original, adapted, and third-party skills.
- Project packs that can be selected without installing the entire catalog.

## Content classes

1. **Original:** authored by V4Skills.
2. **Adapted:** modified for portability or quality; retains upstream provenance and license obligations.
3. **Vendored:** upstream content redistributed unchanged under a compatible license.
4. **External:** referenced but not copied; fetched or linked according to its source terms.

## Runtime model

The registry is the catalog. The lockfile is the reproducible source of truth for exact versions. Packs are curated selections. Adapters map approved skills to each agent's supported discovery paths.

Codex and OpenCode are the first targets. Their global skill paths and precedence rules must be verified against current official documentation before installer implementation. Project-level skills must not be overwritten by global installation.

## Installation safety

`scripts/skills.py` implements this: dry run by default, an explicit `--target` or `--agent` for `--apply`, no overwriting, rollback of a partial install, warnings when the same ID exists in another agent's discovery directory, and a per-target `.v4skills-install.json` receipt that `uninstall` uses. Uninstall refuses to remove a skill whose files were edited or added to, so no backup copy is needed. It never executes third-party scripts.

Adapters are JSON files in `adapters/` that record each agent's user and project skill directories.
