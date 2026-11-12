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

The installer should support dry-run, explicit target selection, backups, conflict detection, and an uninstall manifest. It must not execute third-party scripts by default.
