# V4Skills

**The AI Agent Skills Ecosystem**  
Curated · Verified · Universal

V4Skills is a vendor-neutral, agent-agnostic library for discovering, evaluating, organizing, installing, and maintaining AI agent skills and engineering workflows.

Its goal is to make high-quality engineering capabilities reusable across projects and supported coding agents, without duplicating skills or silently executing untrusted code.

## Principles

- **Portable first:** prefer the open Agent Skills format and keep agent-specific adapters thin.
- **Curated, not accumulated:** every included skill has a documented purpose, source, license, compatibility, and review status.
- **No silent execution:** installation and updates must not run third-party scripts by default.
- **Reproducible:** pin upstream sources to immutable commits or releases in the lockfile.
- **License-aware:** preserve upstream notices and track each component's actual license. Repository-level licensing does not relicense vendored content.
- **Project-independent:** V4Skills is not coupled to V4Hub; project-specific instructions stay in their own repositories.
- **Cost-conscious:** prefer local, free, deterministic workflows and lazy-load skill instructions only when relevant.

## Autopilot and future public platform

V4Skills is being designed as a **verified skill-and-tool ecosystem**, not a bulk mirror of third-party skills. The [Autopilot public-platform RFC](docs/architecture/AUTOPILOT_PUBLIC_PLATFORM_RFC.md) describes discovery, reproducible benchmarks, an adaptive skill router, tool entries such as Graphify, opt-in learning from real work, and controlled proposal-based updates. This is a **design**, not an implemented or enabled autonomous updater. Public launch, licensing, external automation privileges and telemetry require separate review and approval.

## Repository status

This repository is in its bootstrap phase. The initial scope is a reliable shared library for **Codex and OpenCode**, followed by adapters for other agents after compatibility is verified.

No skill should be considered approved for global installation merely because it appears in a registry proposal. Only entries marked `approved` in the registry and pinned in the lockfile are eligible.

The original skills in the V4Hub pilot lockfile are **pilot-only**, not approved
global releases. The pilot installer defaults to a dry run; applying it requires
an explicit destination and never overwrites an existing skill. Test in an
isolated project directory before enabling anything in an agent runtime.

## Planned structure

```text
registry/       Catalogs and machine-readable skill metadata
skills/         Original V4Skills skills and reviewed portable adaptations
packs/          Curated bundles for common engineering workflows
adapters/       Agent-specific installation and compatibility logic
manifests/      Lockfiles, source records, and license inventory
scripts/        Audit, install, update, and verification utilities
docs/           Policies, architecture, and contributor guidance
```

## Lifecycle

1. Discover a candidate skill.
2. Inspect its source, scripts, dependencies, license, provenance, and maintenance.
3. Compare it with existing skills to identify overlap and conflicts.
4. Record the decision and immutable upstream reference.
5. Test in an isolated project-level environment.
6. Promote to a pack only after verification.
7. Install/update through an explicit, reviewable operation.

## Current scope

- Bootstrap the repository and governance.
- Inventory existing ECC and UI/UX Pro Max skills before importing or copying anything.
- Build a shared registry and lockfile.
- Support Codex and OpenCode first.
- Keep third-party skills' licenses and notices alongside the imported material.

## Security

Treat skill content as executable guidance and potentially untrusted input. Review scripts and external dependencies before use. See [SECURITY.md](SECURITY.md).

## Licensing

V4Skills original code, documentation, and original skills will receive an explicit repository license before public release. Third-party skills remain under their respective upstream licenses; see [docs/licensing-policy.md](docs/licensing-policy.md).

**The current repository is private and not yet a public release.**
