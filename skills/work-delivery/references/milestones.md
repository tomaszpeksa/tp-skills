# Milestones

Each milestone delivers something worth having alone and moves through these phases: product design if what users get is open, high-level design, low-level design, delivery.

- Only the product design may be skipped. The overall plan gives the reason.
- Later milestones may be researched, designed and planned while one is built. Before building, align the plan with what was delivered and decided since.
- Finished milestones keep working. One that changes shared data or contracts covers the existing data and repeats the proof of those it affects.

## Plans

| File | Holds |
|---|---|
| Overall plan | Outcome, scope, milestones and what each needs from others, combined acceptance, agreement with the operator |
| Milestone plan, in the milestone's own folder | Value, links to designs, order across components, the milestone's combined acceptance |
| Low-level design, one per component | That component's stages, in order of work |
| Checklist | Live status of everything; replaces the overall plan's Status section |

- Every milestone has a plan from the start. A distant one stays coarse: value, boundaries, known acceptance and open questions.
- Approving the overall plan covers its milestones; say so when asking. A milestone plan goes back to the operator only when it goes beyond that in meaning, scope or cost, or holds a design they must approve.
- Name who proves what: a stage its own acceptance, a milestone its combined acceptance, the overall plan what only the milestones together show.
- A header's status describes the document; the checklist alone describes progress.

## Lanes and stages

- Stages sit in lanes, one per component, and are defined in its low-level design. What others depend on comes first, so that each stage builds on finished results.
- A dependency is a result another stage needs. Sharing a milestone is not one.
- Independent stages may run at the same time, each in its own worktree, unless they change the same files. A stage built on unmerged work merges only after that work has.
- Each lane's acceptance includes updating the project's documentation, because designs and plans are interim.

## References

The operator may follow several efforts at once, so every reference reads without memory or lookup.

- Name a stage by code and short name, linked to its section: `m2/export/file-store` File store. The code is milestone, lane and stage, and never changes once planned.
- Links to change requests, issues, runs and commits say what they are: `[Export test flake (#12)](…)`.
- A waiting item names only what blocks it now.
