# <Delivery result>: checklist

Run: active | on hold
[Overall plan](plan.md) · [Agreement](plan.md#agreement)

<!-- Template for the live checklist. The coordinator keeps it current from subagent results
     and operator decisions. One line per item: state, readable link, readiness when needed,
     next action. Link reasoning and proof; do not copy them here.
     Delete these comments in a real checklist. -->

## Legend

- Milestone: 💡 planned · 🔭 product design · 📐 high-level design · 📋 low-level design · 🏗️ delivery · 🏁 complete · 🗑️ dropped
- Wave: ✍️ drafting · 👀 agent review · 📨 waiting on your survey · 🔒 converged
- Stage: 🧱 planned · 🔨 implementing · 👀 reviewing · 🧪 validating · 🏁 complete · 🗑️ dropped
- Readiness: 🟢 ready: <next action> · 🟡 waiting: <[<open blocker name>](<link>), decision or permission> · 🔴 on hold

## Delivery

<Delivery result>: <milestones complete>/<milestones>; combined proof: <outstanding | [<what proves it> <(#<n>) if any>](<link>) | <what was observed>>.
Domain model: <[<model>](<path>) | missing | skipped> <readiness if any>
Next: <next action, blocker or decision>

## Waiting for your approval

<!-- Product decisions agents went on with after a design was accepted. Not done while one is open. -->

- <question>: we chose <pick> over <other options>, because <why it clearly wins>. Effect: <what users notice>. To undo: <cost>. <[<what the change is> (#<n>)](<link>)>

## Milestones

<!-- Ordered as in the overall plan. Each milestone uses the shape for its state:
     complete or dropped milestones collapse to one line; a milestone in a design phase lists its
     current wave; a milestone in delivery lists its lanes bottom to top with stage counts. -->

1. <🏁 | 🗑️> [<Milestone>](<milestone>/plan.md): <outcome, proven by [<what proves it> <(#<n>) if any>](<link>) or <what was observed> | reason dropped>
2. <🔭 | 📐> [<Milestone>](<milestone>/plan.md): <phase> <readiness if any>
   - <wave state> Wave <n>: [<survey topic> survey](<path>)
   - Designs: [<area or component>](<path>)
3. 📋 [<Milestone>](<milestone>/plan.md): low-level design <readiness if any>
   - <✍️ | 👀 | 🔒> [<component>](<path>)
4. 🏗️ [<Milestone>](<milestone>/plan.md): delivery, <done>/<total> stages
   1. [<Component lane>](<milestone>/plan.md#<lane>): <done>/<total>
      1. <stage state> [<milestone>/<lane>/<stage>](<low-level design>#<stage section>) <Stage name>: <[<what the PR is> (#<n>)](<link>) when one exists> <readiness if any>
5. 💡 [<Milestone>](<milestone>/plan.md) <readiness if any>

## Deferred

<!-- Work moved to a milestone also goes into that milestone's plan, with its conditions. -->

- <work or decision> → <milestone, revisit condition or [<what the issue is> (#<n>)](<link>)>
