# High-level design

For how an agreed result will work, before the operator approves it: a high-level design, a domain model or a plan.

## Read first

- The operator's own words on the subject, then the product design, or the goal and its requirements.
- The product's docs for the use cases and personas it links to.
- The code, configuration and data it changes.
- The project's stage: who depends on it today, and what must keep working.

## Reviewers

| Role | Questions |
|---|---|
| Product owner | Does each item link to a real use case and persona, best practice or business value that supports it? Is every product decision visible, with its effect, and marked as the operator's or ours? Does a choice marked "none" or called technical change what people see, get, keep or lose, what is stored, or a domain rule? Is an exception to the operator's words, a changed rule or a switch hidden in an option or under "Added by us"? |
| Software architect | Does it deliver all that was agreed, without changing it? Does each piece of state, and each domain concept, have one owner? Do components agree where they meet? Are choices that are costly to undo named? In "Improve what exists": was the code really looked at, and does the change make a part worse, double it or leave it unused without saying so? For security, data and operations: what could leak, be lost or stop, who would notice, and how is it restored? |
| Correctness, simplicity and ambiguity | **Correctness:** Is today's state true in the code, configuration and data? What happens to stored data and users during the change, and can it be undone? In a plan, can the result be proven, in this order? **Simplicity:** Which part, layer, option or addition serves nothing that was agreed? **Ambiguity:** Can the operator read it once and know what they approve? Where could two readers expect different results? |

For a domain model or a plan, use the questions that fit it.

## Not checked

Files, tables and code: they belong in the low-level design.

## Good enough

The operator can see each product decision and costly choice, what it does to users and what it costs, and nothing in it lacks a reason.
