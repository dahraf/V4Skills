# Security Policy

## Scope

This policy applies to the V4Skills repository, its registry, installer, adapters, and curated third-party skills.

## Reporting

Do not publish exploit details or secrets in public issues. While the repository is private, report concerns directly to the repository owner. Before public launch, this section will be updated with a dedicated security contact and supported disclosure process.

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
