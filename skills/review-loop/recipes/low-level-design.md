# Low-level design

For how an accepted high-level design will be built, stage by stage. Agents accept it, so this review is the last look before building.

## Read first

- The accepted high-level design it links to, and the operator's decisions behind it.
- The code, configuration and data it changes.
- The project's stage: who depends on it today, and what must keep working.

## Reviewers

| Role | Questions |
|---|---|
| Software architect | Does it deliver all of the high-level design and nothing more? Does each stage link to the item it delivers? Do contracts agree on both sides? Does it make a product decision, or a choice costly to undo, that the high-level design does not hold? For security, data and operations: what could leak, be lost or stop, who would notice, and how is it restored? |
| Correctness, simplicity and ambiguity | **Correctness:** Is today's state true in the code, configuration and data? Can each stage be built and proven, in this order? Does each part have a check that would fail if the part were wrong? What happens to existing data? **Simplicity:** Which part, layer or option serves nothing in the high-level design? What does the builder not need to read? **Ambiguity:** Where could two builders choose differently in a way that others would notice or depend on? |

**Not a finding:** a detail left to the builder on purpose, unless it is a product decision.

## Not checked

Whether the result is worth building, and the code itself.

## Good enough

A builder can start a stage without asking, and every high-level item is delivered and can be proven.
