# Manifests

- `skills.lock.json`: the exact installable skills, each pinned by the SHA-256
  of its `SKILL.md`. The installer refuses any file that does not match.

Source provenance and license status for every catalogued upstream live in
`registry/catalog.yaml` (`sources:`), so there is no separate `sources.json` or
`licenses.json`. Add those only when third-party content is actually vendored
and needs a per-file notice inventory.

Lockfile entries must be generated from reviewed registry records, not
maintained as unverified guesses. `python3 scripts/skills.py verify` checks that
every locked skill has a matching registry entry and every original skill in the
registry is locked.
