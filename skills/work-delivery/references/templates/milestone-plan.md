# <Milestone>

Delivery: [overall plan](../plan.md)
Status: draft | in review | accepted | superseded
Inputs: [<source>](<path>)
[Checklist](../checklist.md) · [Agreement](../plan.md#agreement)

<!-- Template for a milestone plan. Angle brackets are placeholders.
     The plan exists from the start in coarse form: Value, Design and acceptance intent.
     The low-level designs add Lanes and complete Combined acceptance.
     Delete these comments in real plans. -->

## Operator decisions covered

<!-- Link each one. A replaced or dropped decision links the question that named it. -->

- [<decision in the operator's words>](<path>): <kept | replaced by [<new decision>](<path>) | moved to [<plan>](<path>)>

## Value

Result: <what the milestone delivers and to whom>.
Boundary: <guarantees and exclusions>.
Depends on: [<Milestone>](<path>): <result needed> | [<milestone>/<lane>/<stage>](<path>#<stage section>) <Stage name> | none.

## Design

<!-- Links to the designs as they are written; open design questions until they are settled.
     When the product design is skipped, what it would have settled is written here. -->

- Product designs: [<area>](<path>)
- High-level designs: [<component>](<path>)
- Low-level designs: [<component>](<path>)
- Open design questions: <question>

## Lanes

<!-- Added with the low-level designs. One lane per component, ordered bottom to top in reverse
     dependency order: what others depend on comes first. Its stages stand in its low-level design. -->

### <Component lane>

Stages: [low-level design](<path>#stages)
Lane acceptance: <criteria>; the project's documentation describes the delivered state.

## Combined acceptance

<!-- State the acceptance intent first. The low-level designs complete it. -->

Owner: <integration work>.
Criterion: <condition>; check <check>; expect <observable result>.
Evidence: <required observation and its limits>.
Documentation: the project's documentation describes the milestone's delivered state.
