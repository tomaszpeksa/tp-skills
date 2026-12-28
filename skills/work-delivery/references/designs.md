# Designs

How designs and the domain model move from draft to accepted, and what each must hold.

Each is a short current proposal: decision first, settled choices folded in, history left out. Work built on a design that is not accepted is lost when it changes, so start only from accepted ones.

## Order

| Kind | Files | Starts when | Ready when | Accepted by |
|---|---|---|---|---|
| [Product design](templates/product-design.md), if what users get is open | One per product area | The plan names the need | It can be split into components | Operator |
| [Domain model](templates/domain-model.md), if concepts, owners or core rules change | One for the whole scope | Before the first high-level design; revisited only when new concepts appear | It covers every concept, context, owner, core flow and invariant in scope, and term conflicts are settled with the operator | Operator |
| [High-level design](templates/high-level-design.md), always | One per component that changes | The designs above are accepted. Settle the component list in the first wave: later designs depend on those boundaries | The operator can see every product decision and what it does to users | Operator |
| [Low-level design](templates/low-level-design.md), always | One per component that changes | The high-level designs it depends on are accepted, with no question open that it relies on | A builder can start without asking | Agents, once its review is clean |

Skip a product design or domain model when nothing is left to decide in it, and give the reason in the plan. The writer and reviewers of a design get this file, its template and `references/design.md` of `product-work`; for a product, all of `product-work`.

## Waves

Designs of one kind affect each other, so they are judged together, in waves.

1. **Draft** or revise every design of that kind.
2. **Review** the whole set with `review-loop`, using the recipe of its kind: neighbours that agree, simplicity of the whole, earlier decisions, readability. The domain model uses `high-level-design`. A wave counts as one review round, with that round's strictness; a reviewer checks the fixes before the operator sees them.
3. **Ask** in one `operator-survey` for the set, findings still open included.
4. The operator answers for another wave or accepts. After five waves, stop and bring them the cause, options and a recommendation: an endless loop spends their attention.

Low-level designs show one way, without alternatives. They skip steps 3 and 4: agents accept them once the review is clean. The limit of five waves holds.

When a decision, dependency or accepted design no longer holds, reopen that choice and update everything that relies on it.

## The chain

Every item has a reason one level up. An item without one is how unwanted extras get in: take it out, or bring it up as a proposal.

- **High-level item:** links to a documented use case and its persona, an engineering best practice with the reason it matters here, or business value.
- **Low-level stage:** links to the high-level item it delivers. Every high-level item is delivered by a stage.
- Link to the exact item, by its name.
- A missing use case or persona is first added to the product design or product docs. Never write one to justify a finished idea.
- For infrastructure or a tool, personas are the people who run it or depend on it.
- A reason explains why an item is there. It does not make a product decision for the operator.

## Product, domain and high-level designs

The operator decides from these, so nothing they own may hide in them. "Any design" in `references/design.md` of `product-work` holds for all three, for infrastructure too: it covers alternatives, effects, exceptions, additions and open questions. So do its parts on what users get, how it works and the domain model, each for its kind.

## High-level design

Written from the side of its users, by persona and use case, in plain words, for the operator to read.

- From top to bottom: first an outline of all ideas and decisions as a list with several levels, then the discussion of each in the same order. What users meet comes first, foundations last.
- Explain the mechanism, not only an example of it.
- Say which component owns what, and agree with the neighbours.
- **"Improve what exists" is always filled in,** also when the answer is nothing, so that upkeep is thought about before more is added: the parts looked at, and what to improve, simplify or remove.
  - Only parts this change touches or leans on; a wider clean-up is its own work.
  - Say what each costs today. Untidy is no reason by itself.
  - Accepting the design accepts the picks: "now" becomes a stage, "later" an issue.
- File names, tables and code belong in the low-level design.

## Low-level design

Written for the agent that builds: high signal, low noise.

- Its structure is the order of work. It defines the component's stages, each a result that can be proven alone.
- A stage that proves several components together stands in the design of the last one built.
- Only what the builder needs: no background, alternatives or repeated reasons. The links hold them.
- State what exists, what changes, and acceptance with how it will be proven.
- Cover edge cases when they change a contract or stored data. One that changes what users notice is a product decision and belongs one level up.
