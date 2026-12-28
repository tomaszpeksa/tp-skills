# <Delivery scope>: domain model

Status: draft | in review | accepted | superseded
Scope: <total scope of work this model covers>
Inputs: [<source>](<path>)
Survey: [<domain model survey>](<path>)

<!-- Template for the scope-level domain model. Angle brackets are placeholders.
     Keep this strictly at the whole-product / domain level: no database tables, column types,
     indexes, protocols or code identifiers. Update an existing model in place when the repo
     already has one; use this template when creating one.
     Delete these comments in real models. -->

## Summary

<!-- Answer-first bullets of what the model settles: ownership splits, canonical terms,
     key rules, and what stays deferred to the high-level designs. -->

- <key domain decision or boundary settled by this model>

## Canonical language

<!-- Domain words from the product's domain glossary: avoid technical identifiers and UI-only jargon.
     Include terms introduced or sharpened for this scope; note unchanged terms reused from
     the project glossary so readers know what stays stable. -->

| Term | Meaning | Replaces / Not to be confused with |
|---|---|---|
| <term> | <concise domain meaning> | <retired, overloaded or adjacent term> |

## Bounded contexts and ownership

<!-- Every domain concept and piece of state belongs to exactly one context.
     Quote Mermaid node labels that contain parentheses or brackets; avoid HTML tags. -->

```mermaid
flowchart LR
    A["<Context A>"] -->|"<domain collaboration>"| B["<Context B>"]
```

| Context | Owns | Does not own | Collaborates with |
|---|---|---|---|
| <context> | <concepts and state owned here> | <explicit exclusions> | <adjacent contexts and direction> |

## Core flows and concrete examples

<!-- Describe 1–2 key domain lifecycles as domain steps (not service calls or protocols),
     then stress-test context and term boundaries with 2–3 concrete scenarios of distinct kinds. -->

### <Core flow>

1. <step>
2. <step>

### Concrete examples

- **<scenario A (distinct kind)>:** <situation> → <how the model resolves it across contexts and terms>
- **<scenario B (distinct kind / edge case)>:** <situation> → <expected boundary outcome>

## Domain invariants

<!-- Rules that hold regardless of implementation (e.g. identity, visibility/isolation,
     lifecycle, neutrality/fairness). -->

- **<invariant name>:** <rule that must always hold>

## Settled decisions

<!-- While drafting, replace this heading with "## Open domain questions" and link each open
     choice (with concrete variants) to the wave's operator survey. Once accepted, keep only
     the settled decisions and note what is deferred to the high-level designs. -->

- <settled decision and brief reason>
