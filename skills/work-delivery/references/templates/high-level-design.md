# <Component>: <change in a few words>

Milestone: [<milestone>](<path to milestone plan>) | none
Phase: High-level design, wave <n>
Status: draft | in review | accepted by the operator on <date> | superseded
Inputs: [<product design>](<path>) · [<domain model>](<path>) · [<other source>](<path>)

<!-- Template for one component's high-level design. The operator reads and approves it.
     Plain words, from the side of the component's users. No file names, tables or code.
     Angle brackets are placeholders. Delete these comments in real designs. -->

## Outline

<!-- Everything in the design on one screen, broad before deep: what users meet first,
     foundations last. The discussion below keeps this order and these names. -->

- <What users can do, or a quality they get>
  - <Decision inside it>
    - <chosen way> (rec)
    - <other way>
  - <Decision inside it>
    - <chosen way> (rec)
- <Item>

## Discussion

<!-- By: an exception to the operator's words, a changed rule or a switch also links its own
     survey question. -->

### <Item from the outline>

For: [<persona>: <use case>](<path>#<use case>) | <engineering best practice>, because <reason it matters here> | <business value>
How it works: <the mechanism in plain words>
Owns: <what this component is responsible for here> | <component that does>
Example: <one real case from start to end>

#### <Decision>

Chosen: <way>, because <reason>
By: [operator](<path to their decision>) | our proposal | found late, waiting for approval
Effect: <what users see, get, keep or lose; what is stored about them; which rule changes> | none, because <reason>
Instead of: <other way, and what it would give>
Cost: <to build, to keep, to undo>

## Improve what exists

<!-- Always filled in, also when nothing needs to change. -->

Looked at: <parts of today's code this change touches or leans on>

- <Improve | simplify | remove> <part>: <what it costs today, with a link>
  For: <best practice, because <reason> | use case | business value>
  Gain: <what gets easier, safer or faster, and for whom>
  Effect: <what users notice> | none, because <reason>
  Cost: <to do it now>. If we leave it: <what it costs later>
  Pick: now, before the change | now, with the change | later, as an issue | leave it

Nothing to improve: <why, when the list is empty>

## Added by us

<!-- What nobody asked for. A changed rule, a switch or an exception to the operator's words
     is a decision with its own question, never a line here. -->

- <addition>: <example use case> → <outcome>. Costs <to build and keep>. Without it: <what is lost>

## Open questions

- <question> ([<what the survey asks>](<survey path>#<question id>))

## Operator decisions covered

<!-- Link each one. A replaced or dropped decision links the question that named it. -->

- [<decision in the operator's words>](<path>): <kept | replaced by [<new decision>](<path>) | moved to [<plan>](<path>)>
