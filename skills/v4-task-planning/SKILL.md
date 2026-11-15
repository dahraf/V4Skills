---
name: v4-task-planning
description: Use for complex, multi-step engineering work when implementation needs dependencies, acceptance criteria, risk gates and a concise plan. Skip for small reversible edits.
---

# V4 Task Planning

Use an incremental, task-sized plan that supports both Codex and OpenCode. This is an original V4Skills skill, not a copy of Superpowers writing-plans.

## Trigger

Use only if work crosses multiple modules or boundaries, requires sequencing across contributors, changes a public contract, or has meaningful release/rollback risks. Do not force a plan for a small isolated fix.

## Procedure

1. Read the active project's agent instructions and task-specific architecture/security/design contracts. Project rules override this generic workflow.
2. Identify current branch, concurrent changes, target behavior, acceptance criteria and what is explicitly out of scope.
3. Build a compact dependency-ordered plan of 2–7 verifiable steps. For each step: affected boundary, test/evidence, and stop condition.
4. Mark changes requiring human authorization (irreversible writes, security/identity changes, payments, external costs, production deployment). Continue independent safe steps while approval is pending.
5. Execute one coherent increment at a time. Keep task context lightweight; don't demand extra agents, worktrees or full repo scans unless relevant.
6. Verify affected behavior with risk-based checks; differentiate code review, tested, merged, deployed and user-validated states.
7. End with a factual handoff: changed paths, commit/revision, commands and results, unresolved risks, next authorized action.

## Output contract

A one-paragraph objective and constraints; a numbered short plan with objective and evidence for each step; a short closing evidence record. Don't invent verification or ask the user to approve routine reversible steps.

## Exclusions

Does not run shell commands, create agents, change Git branches, merge, deploy, or override project release gates. It does not require other skills to exist.
