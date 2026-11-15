# V4Hub ↔ V4Skills feedback loop

Status: pilot operating model  
Initial agents: Codex and OpenCode  
Pilot project: `dahraf/V4Hub`

## Objective

Use V4Skills to improve real V4Hub delivery while using V4Hub engineering work to improve V4Skills. V4Hub is the first proving ground, not a dependency of the reusable library.

## Separation of concerns

- V4Skills owns reusable, agent-neutral skills, source records, packs, compatibility adapters, installer logic, and quality gates.
- V4Hub owns product requirements, architecture, code, tests, design contracts, operational policies, and project-specific agent instructions.
- V4Hub must consume versioned V4Skills releases or pinned commits. It must not become the canonical home of reusable skills.
- V4Skills must never absorb V4Hub secrets, customer data, private source code, proprietary product decisions, or project-only instructions.

## Operating loop

1. **Select:** At the start of a V4Hub task, identify only the skills relevant to the task. Reuse installed ECC and UI/UX Pro Max skills; do not reinstall or duplicate them.
2. **Apply:** Follow V4Hub's `AGENTS.md`, current handoff, architecture, security, design, CI, and release contracts. A skill supplements these contracts and never overrides them.
3. **Observe:** Record concrete friction, missing guidance, repeated mistakes, useful workflows, and verification gaps. Separate facts from suggestions.
4. **Generalize:** Ask whether the finding is reusable across projects and agents. If not, keep it in V4Hub.
5. **Propose:** Create a V4Skills proposal with problem, trigger, expected outcome, evidence, source/provenance, overlap analysis, license, security review, and test plan.
6. **Review:** Compare against the existing catalog and current upstream version. Do not add duplicate skills or update pinned sources without review.
7. **Validate:** Test the candidate in an isolated V4Hub worktree or disposable fixture. Validate Codex and OpenCode discovery separately.
8. **Promote:** Update the V4Skills registry, lockfile, pack and compatibility tests. Release a pinned version; only then update V4Hub's consumed version.
9. **Measure:** Record whether the skill improved delivery, reduced rework, or caught a defect. Retire skills that create noise or duplicate existing capabilities.

## Skill selection policy for V4Hub

- Read the V4Hub repository instructions first.
- Use a small task-specific skill set, not the entire catalog on every turn.
- For UI work, combine the V4Hub design contract with relevant design-direction, design-system, accessibility, and UI audit guidance.
- For bugs, use systematic debugging before changing code; use project-specific regression tests to verify the fix.
- For multi-step work, plan only when complexity warrants it; do not force a planning ritual on trivial edits.
- For security, payment, identity, data, deployment, and release work, V4Hub's explicit policies and approval gates take precedence.
- Never let a skill authorize destructive actions, production changes, payment activation, credential handling, or deployment.

## Contribution record

Every proposed V4Skills improvement originating from V4Hub must include:

- V4Hub task/PR reference (public repository reference only; no private content copied)
- Generalized problem statement
- Existing skills checked for overlap
- Proposed skill or documentation change
- Source and immutable revision, if third-party
- License and security review status
- Minimal reproducible validation
- Expected benefit and known trade-offs

## Success criteria for the pilot

- Codex and OpenCode discover the same portable skill from the shared user-level location, without duplicate copies.
- V4Hub tasks use project instructions and only relevant skills.
- Every third-party skill is pinned and has provenance, license, security, and compatibility records.
- No V4Hub project-only data or code is copied into V4Skills.
- New skills are adopted only after a real task demonstrates a gap and a measurable benefit.
- A V4Skills update can be rolled back independently of V4Hub.

## Current limitations

The current Codespace reports that its terminal process exits with code 1. Repository edits and runtime installation must therefore be completed in a functioning terminal or through a separately verified workflow. Do not claim Codex discovery, dual-agent parity, or V4Hub runtime integration until each is tested.
