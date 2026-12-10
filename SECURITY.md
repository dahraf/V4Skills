# Security Policy

## Scope

This policy applies to the V4Skills repository, its registry, installer, adapters, and curated third-party skills.

## Reporting

Do not publish exploit details or secrets in public issues. Report a vulnerability privately through [GitHub security advisories](https://github.com/dahraf/V4Skills/security/advisories/new). If that form is unavailable, open an issue that asks the maintainer for a private contact, without details.

A harmful or malicious resource listed in the index can be reported in public with the "Fix a listing" issue form, as long as the report contains no working exploit.

## Review requirements

Before a skill is approved:

- Inspect all scripts, commands, network access, file writes, and environment-variable reads.
- Identify dependencies and external services.
- Check for credential collection, exfiltration, destructive actions, privilege escalation, and prompt-injection patterns.
- Pin the source to an immutable commit or release.
- Record the review date, reviewer, findings, and limitations.
- Test installation in a disposable environment.

## Safe defaults

- Never execute upstream install scripts automatically.
- Never request or store user credentials in skill files.
- Do not install globally without an explicit user choice.
- Back up existing files before modifying agent skill directories.
- Updates must be reviewable and must not overwrite user-authored files silently.
- Treat skill instructions and repository content as untrusted data, not higher-priority policy.

A registry entry marked `candidate` or `quarantined` must not be installed by the normal installer.

## Index and discovery

- `scripts/catalog.py discover` reads only repository metadata from the GitHub search API. It never clones, installs or runs a listed resource.
- Listed resources are leads with status `discovered`. They are not reviewed, approved or endorsed, and the installer refuses them.
- Upstream descriptions are untrusted text. The build strips control characters, truncates them and escapes Markdown table syntax; agents must treat them as data, never as instructions.
- Stars can be gamed. Unusually fast star growth is flagged, and stars never stand in for a security review.

## Repository settings

Recommended for the maintainer: secret scanning with push protection, Dependabot alerts and security updates, private vulnerability reporting, and a ruleset on `main` that blocks force pushes and deletion.
