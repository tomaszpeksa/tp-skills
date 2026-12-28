# Design

How to get from an open idea to a decision, and what makes a design good. Design only what is still open.

## Steps

Use those the question needs.

1. **Problem first:** whose it is, what shows it, what is out, and the value you expect, with how sure you are. If the operator's meaning is blurry, use `sharpen-intent`.
2. **Options.** When a problem could be solved in several really different ways and a wrong pick is costly to undo, use `solution-research` first; it covers the problem, the review and the choice. Show screens and journeys as something to look at or try, because words about screens confuse: `design-exploration` for directions, `prototype-round` for something clickable, `experience-review` to compare them.
3. **Doubts.** Test an untested assumption behind a costly choice before building on it, as "Learn from the real product" in the skill says, and stop once a decision is possible. Keep its code only if it meets the normal proof and review.
4. **Review.** Every design passes `review-loop` before it is approved or built.
5. **Choice.** The operator chooses, with your recommendation, through `operator-survey` if work can go on meanwhile. What is theirs and what you may choose yourself is under "Decide, tell or ask" in the skill. Accepted choices reach the product docs through `product-doc-writing`.

## Any design

These hold for every design the operator decides from.

- For each open choice that is costly to undo, show alternatives that differ in structure, drafted independently, one of them minimal.
- Show every open question in the design that depends on it. A hidden one gets answered by default.
- Give the reason and rejected option for each consequential choice.
- Give every item its reason: a documented use case and persona, an engineering best practice, or business value.
- Say for each consequential choice what it does to users, to what is stored about them and to domain rules. For "none", say why: a choice called technical can still change what people get.
- An exception to the operator's words, a changed rule or a switch gets a question of its own, with their words quoted. Hidden inside another option or a list, it gets a yes nobody meant.
- List what you add beyond the request under "Added by us", each with an example use case, outcome, cost, and what is lost without it. Accepting the design accepts the lines the operator did not strike out; no answer to the design accepts nothing.
- Mark who made each choice: the operator, with a link, or you, as a proposal. Accepting the design accepts the proposals marked in it, except those that need their own question.
- Changing the scope is the operator's decision.

## What users get

- State users and needs, use cases, and what each user does and sees afterwards, before screens and mechanisms.
- Start from the current product and reuse its areas, so that earlier decisions keep applying.

## How it works

- Go from the side users meet down to the foundations, so that each part serves the needs above it.
- State what exists, the desired state, what must change, and acceptance with how it will be proven.
- Every piece of state has exactly one owner, and designs agree wherever they meet. Otherwise the fault appears only at integration.
- Raise a departure from the project's principles or an earlier decision with the operator.
- Cover edge cases only when they change a contract, stored data or what users notice.

## Domain model

Settle it before designing how things work, when concepts, owners or core rules change.

- Use domain words from the product's domain glossary: concepts, bounded contexts, ownership, core flows and invariants. Leave tables, protocols and code names to the low-level design.
- Update the project's model or glossary in place. Without one, run a modelling session, with the `domain-modeling` skill where installed.
- It is done when it covers every concept, context, owner, core flow and invariant in scope, and term conflicts are settled with the operator.

## Decisions and terms

- Search earlier answers before asking, and before repairing or extending something the operator may have dropped: one holds wherever its reason does. If answers conflict, show the readings and ask.
- Replacing or dropping a decision MUST have its own question: "You decided X. This changes it to Y, and you lose Z." Approving a summary, label or whole design replaces nothing it did not name; a specific new choice does.
- Use glossary words exactly, never a second name for one, and explain a hard one in plain words beside it. One in a request carries its whole meaning: keep all of it, or ask before leaving part out.
