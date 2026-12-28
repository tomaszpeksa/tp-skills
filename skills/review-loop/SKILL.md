---
name: review-loop
description: Use when a problem statement, design, solution proposal, investigation, plan, document, code or infrastructure change, prototype or product needs a review, check or second opinion, and before a change of meaning is merged.
---

# Review loop

Independent reviewers find what authors no longer notice. A repository's or calling skill's own review setup wins where it differs, but never removes the independent review.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14).

## How much review

Before merging or applying, every change MUST be reviewed, except typing errors, formatting, comments and links that change no meaning.

- **A small change, easy to undo:** one reviewer for all roles, starting with those that get less to read.
- **Anything else:** one per role, in parallel.

Asked only to review: same reviewers, one round; return findings, change nothing.

## Who reviews

Use the recipe or roles the calling skill names, or the matching row. If none fits, pick two to four roles, say which mistake each should catch, and go on. The software architect covers security, data and operations; add that role when a change touches one of them.

| Under review | Reviewers |
|---|---|
| What is wrong or wanted, before a solution is chosen | Read [problem statement](recipes/problem-statement.md) now |
| Several solutions to choose from | Read [solution proposal](recipes/solution-proposal.md) now |
| What users will get, as a written design | Read [product design](recipes/product-design.md) now |
| How it will work, for the operator to approve: high-level design, domain model, plan | Read [high-level design](recipes/high-level-design.md) now |
| How it will be built, for the agents who build it: low-level design | Read [low-level design](recipes/low-level-design.md) now |
| The answer to a question of fact, such as the cause of a failure | Read [investigation](recipes/investigation.md) now |
| Finished documentation, standards, agent instructions | Read [documentation](recipes/documentation.md) now, and the [default standard](recipes/documentation-standard.md) if the repository has none |
| A change to code or infrastructure | Correctness, simplicity and ambiguity |
| Something clickable, using `experience-review` | Prototype: creative set. Built result: as code, plus users and product owner when users would notice more than a fix |

Read only the matching recipe. Its "Read first" does not widen what users and the business stakeholder get.

**A document that asks for two kinds of decision:** the main recipe is the one for the decision its reader must make next; read the other too. Each recipe, limits included, applies only to its own sections. One reviewer per role gets both lists. Where they conflict, operator decisions win, then repository rules, then the main recipe; report the conflict. Ask the author to split a document of three kinds.

**Creative set: is this the right thing?**

- **Users,** one agent for all personas: the persona walk in `experience-review`. For infrastructure or a tool, personas are the people who run it or depend on it. Gets only personas, goals and how to open the result.
- **Product owner:** expected value for the target users, scope, priorities, dropped operator decisions.
- **Software architect:** feasibility, cost to build and change; what could leak, be lost or stop, who would notice, and how it is restored.
- **Business stakeholder:** worth against cost and risk, timing, legal and reputation effects. Gets only goal, costs and result.

**Correctness, simplicity and ambiguity: is it right?** One reviewer covers all three and reports on each.

- **Correctness:** claims against code, sources and decisions; unmet acceptance, gaps, contradictions.
- **Simplicity:** by `simplicity-review`.
- **Ambiguity:** sentences two careful readers could act on differently, or read as more work than meant: quote, both readings, what each leads to.

## Brief

- Reviewers MUST be subagents that wrote none of the result. They MUST NOT see each other's reports or the author's conversation or view, so they judge the result, not an account of it. Share your suspicions only after the first report.
- They MUST NOT change the result or delegate. Use a model at least as capable as the writer's.
- Unless role or recipe says less, each gets the whole change, goal, acceptance, governing rules, proof, how the cause produces the failure (for a fix), how any estimate was made, role, its recipe's questions and limits, and strictness. Add, to read first, the operator's own words for each decision on the subject, also those the result does not mention, and which choices are agents' proposals. From round two, add findings rejected or with the operator, with reasons.

Without subagents, say no independent review happened and ask how to proceed.

## Always checked

- Each criterion's proof, repeated or inspected. Proof assigned to a later step is not missing.
- Every operator decision covered. One changed or lost, without the operator's answer to a question naming it, is a finding. So is a glossary word swapped or losing part of its meaning. "The design says so" is no answer when the operator's words say otherwise.
- Product decisions, as `product-work` defines them, that no operator decision or accepted design holds, also when called technical. One under "Waiting for your approval" is a finding only if it had to wait.
- Agents' proposals, even if a plan builds on them. Operator decisions stand; report one whose reason no longer holds.
- For a product, except what the recipe leaves out: its own docs first, then value for its target users, the attention it asks of them, and whether they can trust what it shows.
- For a fix: whether the explanation of how the cause produces the failure holds, and the fix removes that cause.
- For an estimate: a brief note on how it was made.
- The operator can read it without looking anything up.

## Rounds

- A round is one pass over one frozen version: a named commit, or files the authors leave alone. No hashes or copies.
- Later rounds need only reviewers with findings or whose area a fix touched.
- Rounds 1-2 try to break it, borderline failures included; 3-4 report what a careful reader or user would meet; 5 only clear violations.
- Stop at the first round without a finding that matters, at most five: endless rounds spend the operator's attention. From round three, record why it does not settle. After five, the operator decides open findings from cause, options and a recommendation; nothing merges before that.
- The version to merge MUST have passed the last clean round; only changes without meaning may follow. After round five, one review of the fix the operator chose replaces it.

## Findings

Each gives location, consequence, evidence, and whether it breaks a requirement or suggests a change. No quota. Each ends in one way:

- **Fixed** and reviewed. You may check typing, formatting, comment and link fixes yourself.
- **Rejected,** with a reason from the goal or requirements. You may reject a suggestion alone. One on requirements, security, data loss or permissions is rejected only if its reviewer agrees; otherwise the operator decides.
- **Decided by the operator:** product meaning, scope or accepted risk.

A fix that needs a new product decision is a proposal, never a required change: the finding names the problem, and the choice follows "A product decision found late" in `product-work`. Rules invented in review reach users without anyone choosing them.

Drop persona findings an operator decision answers; if the decision itself stops a persona, say so once. If you wrote the result, a reviewer checks every fix and agrees to every rejection.

## Result

Version, reviewers, rounds, each finding with its ending, what is unresolved or unchecked.
