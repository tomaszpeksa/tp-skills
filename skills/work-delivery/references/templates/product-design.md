# <Product area>: <increment in a few words>

Milestone: [<milestone>](<path to milestone plan>)
Phase: Product design, wave <n>
Status: draft | in review | accepted | superseded
Inputs: [<overall plan entry>](<path>) · [<other source>](<path>)

<!-- Template for one product area's design. Angle brackets are placeholders.
     Describe the end state after the milestone, from the users' side.
     Delete these comments in real designs. -->

## Operator decisions covered

<!-- Link each one. A replaced or dropped decision links the question that named it. -->

- [<decision in the operator's words>](<path>): <kept | replaced by [<new decision>](<path>) | moved to [<plan>](<path>)>

## Expected value

<!-- For users and for the business. If real use should teach something, say what, and which
     result would change the design. -->

- <value> for <whom>: <how sure, and why>

## Users and needs

<!-- The target users first, by their persona in the product docs, then others affected.
     What each of them needs from this increment. One user per item. -->

- <user>: <need>

## Use cases

<!-- What each user achieves, as short scenarios: situation, action, outcome. -->

1. <user> <situation> → <action> → <outcome>

## What the user does and sees

<!-- The visible result after the milestone: screens, messages, commands, notifications. -->

- <surface>: <what the user does> → <what they see>

## Rules

<!-- Product rules this area relies on. Give examples of distinct kinds,
     so a rule cannot quietly fit only one kind. -->

- <rule>
  - Example (<kind A>): <example>
  - Example (<kind B>): <example>

## Decisions

<!-- Consequential choices in this design. A changed rule, a switch or an exception to the
     operator's words also links its own survey question. -->

- <decision>: <chosen way>, because <reason>, by <[operator](<path>) | us>. Effect: <what users see, get, keep or lose; what is stored about them>. Instead of: <other way, and what it would give>.

## Added by us

<!-- What nobody asked for. Never a changed rule, a switch or an exception. -->

- <addition>: <example use case> → <outcome>. Costs <to build and keep>. Without it: <what is lost>

## Open decisions

<!-- Questions the operator still has to decide, each with a link to the survey question that asks it. -->

- <decision> ([<what the question asks>](<survey path>#<question id>))
