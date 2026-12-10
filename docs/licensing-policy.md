# Licensing and provenance policy

## Core rule

A repository-level license applies only to material owned by V4Skills authors and explicitly covered by that license. It does not change the license of third-party skills, templates, datasets, examples, or bundled assets.

## Required record for every third-party item

- Canonical source URL.
- Upstream owner and repository.
- Exact path and immutable commit/release.
- SPDX license identifier where confidently established.
- Required attribution and notice files.
- Whether modification and redistribution are permitted.
- Any non-commercial, attribution, share-alike, or additional conditions.
- Review date and reviewer.

## Import policy

- Prefer linking to upstream sources when redistribution rights are unclear.
- Vendor only when the license clearly permits it and all notices are preserved.
- Keep third-party license files adjacent to the imported component or in a clearly mapped notices directory.
- Do not infer a skill's license from the repository's package.json alone. Inspect the skill, assets, data, and bundled dependencies separately.
- Conflicting or ambiguous licensing means the item remains a candidate and is not redistributed.

## Licensing status and release gate

Original V4Skills-owned material is MIT licensed (LICENSE, 2026-12-10). Before vendoring any third-party item, audit it and publish a third-party notices inventory; today nothing third-party is vendored, the index only links to upstream repositories.
