---
name: work-delivery
description: Use when work needs a plan, several stages or designs with approval, when asked to plan, run or resume a delivery, and for any infrastructure change.
---

# Work delivery

Deliver agreed results to their users, with only as much process as being wrong would cost.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14). A project's own rules win, but never remove the independent review or a question to the operator.

This skill owns the workflow: size, plans, approval, stages, status and documents. Product work, conceptual or engineering, in a design, plan or stage, is done with `product-work`.

## Size the work

First write what breaks if this is wrong and how it is undone. Then add only the parts whose trigger is present, because each costs attention. If one appears later, pause the affected work, add the part and tell the operator.

| Trigger | Part |
|---|---|
| One change, easy to undo, nothing left to design beyond a question or two | **Light path, no plan file.** Product: `product-work` alone. Infrastructure: one writer, proof, `review-loop` with one reviewer who repeats the proof, merge, release, check |
| Anything larger | [Plan](references/templates/plan.md), then for each component that changes a [high-level design](references/templates/high-level-design.md) and a [low-level design](references/templates/low-level-design.md). A component changed only to fit another is covered in that one's designs. Length follows the work: half a page can do |
| Unclear cause of a defect | Investigation, no plan file, reviewed with the `investigation` recipe of `review-loop` before the fix. The fix is then sized by this table |
| What users get is open, beyond what one survey settles | [Product design](references/templates/product-design.md) |
| Domain concepts, owners or core rules change | [Domain model](references/templates/domain-model.md) |
| Several results, each worth having alone | Milestones: [plan](references/templates/milestone-plan.md), [checklist](references/templates/checklist.md) |
| A mistake is costly, or access, money or personal data handled differently | The software architect joins its reviews |

Read:

- `references/use-case-proof.md` of `work-criteria` when writing acceptance or proving a result.
- [Designs](references/designs.md) when there is a plan.
- [Milestones](references/milestones.md) when there are milestones or parallel stages.

## Plan

A plan MUST work without the chat: why, how, acceptance and all references.

- Settle costly choices before building. If the operator wants "the simplest" for an open choice, record those words without guessing which that is; the high-level design proposes one.
- Say briefly how an estimate was made.
- A stage delivers a result that can be proven alone. Proof that needs several stages belongs to a named one.
- Derive missing acceptance from the request; ask if it does not tell what done means.
- Every plan and design passes `review-loop` before approval or building. A plan uses its `high-level-design` recipe, with one reviewer for all roles if everything in it is easy to undo.

Asked only for research, a trial outside the real product, a plan or a design, stop there: agreeing to one is not agreeing to build.

## Approval

The operator approves:

- **The plan:** result, scope, size, order, spending, and what they want to see before it merges. A clear request is approval, unless the work grew beyond it.
- **Every product design, domain model and high-level design,** before work is built on it. Ask for it together with the plan when both are ready.

Accepting the high-level designs is the last approval: low-level design, building, merging and releasing follow without another question, unless an action or decision of theirs is still open. One recorded under "Waiting for your approval" does not stop them.

- Approval covers merging and releasing every stage to production: unmerged work helps no user. It MUST NOT be stretched to:
  - a failing or missing check, or a review `review-loop` requires that is missing or not clean
  - a change the operator wants to see first or has put on hold
  - anything else the operator's global agent rules, if any, say to ask about first, or changes to shared standards, those rules or our own skills
- Once the operator agrees to an experiment on the real product, it is released like any other agreed work. The usual limits stay for money, personal data and steps that cannot be undone.
- **A product decision that comes up after approval,** also in infrastructure:
  - Found in low-level design: it goes back to the operator through the high-level design, or the product design if it changes what users get. Stages that depend on it wait.
  - Found while building: follow "A product decision found late" in `product-work`.
- A choice that is costly to undo belongs in the high-level design; one found later goes back there.
- Changing what was approved needs a new answer, except where "found late" lets you go on; build steps are yours to change, recording why. If one part is not approved, only work that depends on it waits.
- Before a long run without the operator, ask for all decisions and access at once.
- A hold, or the operator stopping work, stops what it names, or everything if it names nothing, merges and releases included, until lifted. Only safe shutdown, clean-up and saving evidence may finish.

## Decisions and terms

"Decisions and terms" in `references/design.md` of `product-work` holds here, for infrastructure too. What a summary leaves out is lost in everything built from it, so a delivery adds:

- Keep one list of the operator's decisions, in the plan or `decisions.md` beside it: their words, date and link, added as they are made. Agents' choices stay out; they stand in the designs or under "Waiting for your approval".
- Each design and plan links the decisions it covers and says which it keeps, replaces or moves. Mark a replaced one as replaced.
- After a new decision, search designs, plans, open changes and code for what it ends.

## Run each stage

The **coordinator** plans, dispatches, keeps status, merges and reports, but writes no design or stage result. One **writer** subagent owns a stage and its fixes. It gets goal, acceptance, sources, decisions and limits, reports claims it cannot trace to them, and stops at a costly design choice or a product decision the accepted design does not hold. The coordinator handles it as [Approval](#approval) says.

1. **Do and prove the work.** Explain how a cause produces the failure before fixing it. A stage of product work follows `product-work`; its review, merge and release are steps 2-4 here. Any other includes tests, documentation and removal of what it replaces.
2. **Review** with `review-loop`; for product work, give it the rules `product-work` names for its review. A size trigger the plan missed is a finding.
3. **Open a change request:** what to judge, proof and its limits, choices with reasons.
4. **Merge, release and check the released result.**

A stage fixes faults it caused, even after merging.

**Other infrastructure defects,** judged by their impact on users, product and business:

- **Low:** file an issue and carry on.
- **Higher:** if the fix is obvious, easy to undo and needs no approval under [Approval](#approval), fix it within the current work. If it is unclear, investigate and design it, with review; then build it without asking on the same conditions, if it holds no unanswered product decision. The current work's permission to merge, if any, covers the fix.
- **Hard to undo, or it changes stored data that must be kept:** ask. Correct wrong data without asking only when the impact of a mistake is small, the right values are clear and a working backup exists, and tell the operator. A wrong guess could lose people's data.

**Real users affected** by a fault in prices or charges: tell the operator at once who was affected, how, since when, and what you recommend. The work MUST NOT count as done until they decide and that step is taken.

## Status

The plan's Status section, or the checklist, is the one record of where work stands. Update it in the same step as the change, deferred work included.

- Work counts as moved only once the receiving plan lists the same thing with its conditions; until then it stays open where it was.
- **"Waiting for your approval"** lists every product decision agents went on with, until the operator answers.
- Work logs tell agents why, with links; append only.
- On resumption, keep using the delivery's own folder, and check plans, decisions and status against the repository. An older plan keeps its format, agreement and gates, including merges it leaves to the operator.

## Done

A stage is done when merged, released and proven. Each milestone, and the whole, is done when its combined acceptance passes and someone who did not build it has tried the result as its users would, against the accepted designs and the decisions behind them; a service without a screen is called. Merged work missing proof or sign-off, or with a decision still waiting for approval, is not done.
