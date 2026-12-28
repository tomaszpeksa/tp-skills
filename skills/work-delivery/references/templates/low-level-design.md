# <Component>: low-level design

High-level design: [<component>](<path>), accepted <date>
Milestone: [<milestone>](<path to milestone plan>) | none
Status: draft | in review | accepted | superseded

<!-- Template for one component's low-level design. The reader is the agent that builds a stage.
     Facts, paths and checks only; reasons stay in the high-level design.
     Angle brackets are placeholders. Delete these comments and unused lines in real designs. -->

## Shared by all stages

Today: <what exists, with paths>
Contracts: <operations, messages, data shapes, errors that others rely on>
State: <what> → owned by <component>

## Stages

<!-- In the order of work. One builder gets one stage. Stage names follow the milestones
     reference; without milestones they are <component>/<stage>. -->

### <milestone>/<component>/<stage>: <Stage name>

Delivers: [<item, improvement or addition in the high-level design>](<path>#<item>)
Needs: [<stage code>](<path>#<stage section>) <Stage name>: <result needed> | none
Assumes: <assumption and its source, or the stage that tests it> | none
Change:
- <file or module>: <what changes>
Data: <migration, and what happens to existing data> | none
Remove: <what this makes unused> | none
Acceptance: <condition>; check <automated test or manual action>; expect <observable result>
Traps: <what is easy to get wrong here> | none
