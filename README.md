# V4Skills

[![V4Skills MCP server on Glama](https://glama.ai/mcp/servers/dahraf/V4Skills/badge)](https://glama.ai/mcp/servers/dahraf/V4Skills)

**The AI Agent Skills Ecosystem**  
Curated · Verified · Universal

V4Skills is a vendor-neutral, agent-agnostic library for discovering, evaluating, organizing, installing, and maintaining AI agent skills and engineering workflows.

Its goal is to make high-quality engineering capabilities reusable across projects and supported coding agents, without duplicating skills or silently executing untrusted code.

## Use it from your agent

**Claude Code plugin** (search tool plus the `find-agent-skills` skill):

```
/plugin marketplace add dahraf/V4Skills
/plugin install v4skills@v4skills
```

**Any MCP client** (Codex, Cursor, Gemini CLI, OpenCode, Claude Desktop and others): run
`python3 plugin/server/mcp_server.py` from a checkout as a stdio server. It needs only
Python 3.10+, is read-only, and offers `search_resources`, `list_use_cases` and
`get_resource`. Outside a checkout it downloads the index once a week and caches it.

```json
{"mcpServers": {"v4skills": {"command": "python3", "args": ["/path/to/V4Skills/plugin/server/mcp_server.py"]}}}
```

**Website:** search in English or Persian at https://dahraf.github.io/V4Skills/

## Find a skill, agent or tool

The [index](index/README.md) classifies **1,764 actively maintained resources**
found on GitHub: agent skills and skill collections, free coding agents, MCP
servers, agent frameworks, plugins, tools and directories. Each has a kind, a
category, use-case tags, compatible agents, license, cost model and status.

```sh
python3 scripts/catalog.py find "token saving"             # free text
python3 scripts/catalog.py find "کاهش مصرف توکن"            # Persian works too
python3 scripts/catalog.py find --tag memory-learning --agent claude-code
python3 scripts/catalog.py find --kind coding-agent --limit 20
```

- **Use cases** include token and cost saving, memory and learning, code search
  and context, multi-agent orchestration, model routing and local models, UI/UX
  design, browser automation, security audit, testing, documentation and more
  (30 in [registry/taxonomy.json](registry/taxonomy.json)).
- **Any agent can use it:** [llms.txt](llms.txt) is the entry point,
  `index/tags/<use-case>.json` gives a small list per use case, and the
  [find-agent-skills](skills/find-agent-skills/SKILL.md) skill teaches an agent
  to search the index and shortlist options without installing anything.
- **Reviewed resources:** the top 5 for token saving, memory, UI/UX design and
  browser automation have a [static review](registry/reviews/README.md) pinned
  to a commit: license, install hooks, telemetry defaults, config writes, and a
  verdict with cautions. Reviewed means read, not endorsed or runtime-tested.
- **Discovered is not approved.** Listed resources are leads. Stars are not a
  quality rating, descriptions are upstream text, and only lockfile-pinned
  V4Skills skills are installable.

Refresh the index with `python3 scripts/catalog.py discover` (GitHub search
API, metadata only, about 5 minutes; set `GITHUB_TOKEN` for higher limits) and
then `python3 scripts/catalog.py build`. Fix a wrong classification in
[registry/overrides.json](registry/overrides.json).

## Principles

- **Portable first:** prefer the open Agent Skills format and keep agent-specific adapters thin.
- **Curated, not accumulated:** every included skill has a documented purpose, source, license, compatibility, and review status.
- **No silent execution:** installation and updates must not run third-party scripts by default.
- **Reproducible:** pin upstream sources to immutable commits or releases in the lockfile.
- **License-aware:** preserve upstream notices and track each component's actual license. Repository-level licensing does not relicense vendored content.
- **Project-independent:** V4Skills is not coupled to V4Hub; project-specific instructions stay in their own repositories.
- **Cost-conscious:** prefer local, free, deterministic workflows and lazy-load skill instructions only when relevant.

## Autopilot and future public platform

V4Skills is being designed as a **verified skill-and-tool ecosystem**, not a bulk mirror of third-party skills. The [Autopilot public-platform RFC](docs/architecture/AUTOPILOT_PUBLIC_PLATFORM_RFC.md) describes discovery, reproducible benchmarks, an adaptive skill router, tool entries such as Graphify, opt-in learning from real work, and controlled proposal-based updates. This is a **design**, not an implemented or enabled autonomous updater. The repository is public and MIT licensed; external automation privileges and any telemetry still require separate review and approval.

## Repository status

The library works end to end for the original pilot skills: they are pinned in
the lockfile, listed in the registry, checked by `verify`, and can be installed
and removed for **Codex, OpenCode and Claude Code**. Third-party resources are
catalogued and some statically reviewed; none is approved or redistributed. The discovery index and
taxonomy implement milestone M0 of the
[taxonomy RFC](docs/architecture/TAXONOMY_COMMUNITY_RFC.md).

No skill should be considered approved for global installation merely because it appears in a registry proposal. Only entries marked `approved` in the registry and pinned in the lockfile are eligible.

The original skills in the V4Hub pilot lockfile are **pilot-only**, not approved
global releases. Test in an isolated project directory before enabling anything
in an agent runtime.

## Using the installer

`scripts/skills.py` needs only Python 3.10+ (PyYAML is optional and enables the
registry cross-check). It never downloads or runs skill code, and `install` and
`uninstall` are dry runs until you pass `--apply` with `--target` or `--agent`.

```sh
python3 scripts/skills.py list                       # lockfile skills and their hash state
python3 scripts/skills.py verify                     # lockfile, frontmatter, adapters, registry
python3 scripts/skills.py install --agent claude-code                      # preview ~/.claude/skills
python3 scripts/skills.py install --agent codex --project ../V4Hub --apply # V4Hub/.agents/skills
python3 scripts/skills.py install --target ~/.agents/skills --skill v4-ui-audit --apply
python3 scripts/skills.py uninstall --agent claude-code --apply
```

- Install refuses to overwrite an existing skill directory and rolls back a
  partial install. It warns when the same skill ID already exists in another
  agent's discovery directory.
- Each target gets a `.v4skills-install.json` receipt. Uninstall removes only
  skills listed there, and only while their `SKILL.md` is unchanged and alone in
  its directory, so local edits are never deleted.
- `~/.agents/skills` (the default) serves Codex and OpenCode with one copy.
  Claude Code needs its own copy in `~/.claude/skills` or a project's
  `.claude/skills`. See [adapters/](adapters/README.md).

## Structure

```text
registry/       Reviewed catalog, taxonomy, discovery queries, discovered leads, overrides
index/          Generated index: index.json, per-use-case JSON, per-category pages
llms.txt        Entry point for agents
plugin/         Claude Code plugin: MCP server (plugin/server) and the find skill
site/           Static search site published to GitHub Pages
.claude-plugin/ Marketplace file that makes this repository installable
skills/         Original V4Skills skills
packs/          Curated bundles for common engineering workflows
adapters/       Per-agent discovery paths (Codex, OpenCode, Claude Code)
manifests/      Lockfile with SHA-256 pins
scripts/        skills.py (install, verify), catalog.py (discover, build, find), review.py (static review)
tests/          Installer, catalog, index, MCP and review tests
docs/           Policies, architecture, research, handoff notes and the launch kit
```

Run the tests with `python3 -m unittest discover -s tests`.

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
- Support Codex, OpenCode and Claude Code.
- Keep third-party skills' licenses and notices alongside the imported material.

## Security

Treat skill content as executable guidance and potentially untrusted input. Review scripts and external dependencies before use. See [SECURITY.md](SECURITY.md).

## Licensing

V4Skills' original code, documentation and skills are released under the [MIT License](LICENSE). Third-party skills and tools listed in the index remain under their own upstream licenses; listing one does not relicense it. See [docs/licensing-policy.md](docs/licensing-policy.md).

## Contributors

- **Farhad** ([@dahraf](https://github.com/dahraf)): owner and maintainer.
- **Claude** (Anthropic's AI model, through Claude Code): co-author of the installer, adapters, discovery index, taxonomy and tests. Its commits carry a `Co-Authored-By: Claude` trailer.

Upstream skill and tool authors keep full credit for their own work; V4Skills only links to it.
