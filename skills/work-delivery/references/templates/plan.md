# <Delivery result>

Status: draft | in review | accepted | superseded
Inputs: [<source>](<path>)

<!-- The one plan file for work without milestones, and the overall plan for work with them.
     Name it plan.md in the session's working folder, with the designs beside it. Angle brackets are placeholders.
     Delete these comments and unused sections in real plans. -->

## Outcome

Value: <who benefits, how, and how sure that is>.
Scope: <whole promise>. Excluded: <exclusions>.
If wrong: <what breaks and how it is undone>.
Size: <parts added and the trigger for each>.
Approach: <consequential choice and reason; rejected option> (<operator's decision | agent's proposal>).
Domain model: <[<model>](<path>) | no concept changes>.

## Agreement

<!-- What the operator approved. Without a line: no building on unmerged stages, no new spending,
     no step or review reserved. -->

Approved: <what the approval covers, with a link or the date>.
Operator reviews before merge: <which changes, or none>.
Building on unmerged stages: <yes | no>.
Reserved for the operator: <steps, or none>.
Spending: <limit and purpose>.
Review: <reviewer roles beyond the default>.

## Decisions

<!-- The operator's decisions, or a link to decisions.md. -->

- <date> "<the operator's words>" ([<survey or conversation>](<link>)): <kept | replaced by <new decision> | moved to [<plan>](<path>)>

## Stages

<!-- Without milestones: components in the order of work, what others depend on first.
     The stages themselves stand in the low-level designs. -->

1. <Component>: [high-level design](<path>) · [low-level design](<path>). Needs: <component and the result needed> | none.

## Milestones

1. [<Milestone>](<milestone>/plan.md): <value it delivers>.
   Needs: [<Milestone>](<path>): <result needed> | none.
   Phases: all | skips product design: <reason>.

## Combined acceptance

<!-- What only the parts together can show, and the stage that proves it. -->

Proven by: <stage, added with the low-level designs>.
Criterion: <condition>; check <check>; expect <observable result>.

## Status

<!-- Without milestones. With milestones, link the checklist here instead. -->

- <planned | building | in review | merged, proof outstanding | waiting: <blocker> | on hold | done | deferred to <where> | dropped: <reason>> <Stage name>: <[<what the change is> (#<n>)](<link>)>

### Waiting for your approval

<!-- Product decisions agents went on with after a design was accepted. Not done while one is open. -->

- <question>: we chose <pick> over <other options>, because <why it clearly wins>. Effect: <what users notice>. To undo: <cost>. <[<what the change is> (#<n>)](<link>)>

Needed from the operator: <decision or act, or nothing>.
