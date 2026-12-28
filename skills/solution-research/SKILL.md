---
name: solution-research
description: Use when a problem could be solved in several really different ways and the operator wants the options explored and compared before choosing ("brainstorm solutions", "what are our options", "find me the best way to", "which approach should we take"). Ends with a recommendation, not with building. Not for working out what the operator wants (sharpen-intent), trying out how screens look or behave (design-exploration), or looking up facts when there is nothing to choose.
---

# Solution research

Turn one sharp problem statement into really different ideas, explore each one fairly, and recommend one for the operator to decide on.

An **idea** is one way to solve the whole problem. It usually holds several decisions, each with its own **variants**.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14). A repository's own rules win.

You coordinate: start the subagents, take their questions to the operator and bring back the exact words. You write none of the ideas or the comparison, so that nobody judges their own work.

Files go to the session's working folder unless the repository says otherwise.

## Full or light form

Both take the same steps. The difference is how deep each idea is explored:

- **Light,** when the choice is cheap to undo: the author of step 1 explores all ideas, in the same file. Use it without asking, and say so.
- **Full,** when it is costly to undo: each idea gets its own subagent, which researches, deepens and explores only that idea. Estimate the agent runs for both forms when you ask for agreement to the statement; the operator chooses.

If there are more ideas than the agreed cost covers, explore the most promising, with the bold one and at least one per aim included, and list the rest with the reason.

Without subagents, offer the light form written by you, and say that no independent review happened.

## Ask when something is ambiguous

This holds in every step. When two readings would lead to a different result, the agent returns the question with both readings and a recommendation, and you ask the operator. Only work that depends on the answer waits. A smaller doubt is settled by the agent and marked as its assumption.

## 1. Problem and solution space

One author writes `problem-and-solutions.md` from its [template](references/templates/problem-and-solutions.md), in this order:

1. **Problem statement,** made sharp with `sharpen-intent`, the **status quo** and a discussion of the problem. The status quo is what exists today that is relevant, how well it works and what it costs; finding nothing is a result too. Solutions the operator mentioned but did not decide wait for the search.
2. **Review** of the statement: `review-loop` with the `problem-statement` recipe.
3. **Agreement.** The operator MUST agree to the reviewed statement before anyone looks for solutions, because every later run builds on it. Show what the review changed, and recommend stopping here if the problem is not worth solving.
   - **Full form:** make sure you both mean the same problem. Show the problem, the goal, the criteria and what is out of scope in a few lines, settle every open point, and wait for their clear yes.
   - **Light form:** if they are away and nothing in it is ambiguous, go on and mark it as not agreed.
4. **Search** for ideas along two axes, as a table. Aim for at least one proposal in every cell. One idea may fill several cells; a cell that makes no sense for this problem says why.
   - **Aim,** what the idea is best at:
     - **Easiest to undo:** we can try it, learn and change course.
     - **Simplest:** the least work that meets the goal, or a smaller goal that keeps most of the value. Say what it leaves out; the operator decides whether that is enough.
     - **Best in the long term:** what we would choose if we had to live with it for years.
   - **Perspective,** whose view of the problem it starts from: the two to four that matter here, such as the user, the business, whoever builds and runs it, or someone who could misuse it.
5. **Outline** of everything found, as one list with several levels: ideas, the decisions inside each, and the variants of each decision.
6. **Discussion** of each idea in its own section, ending with its variants.

The ideas:

- MUST differ in how they solve the problem; otherwise they are variants of one idea. When the whole choice is one decision, such as which database, each serious candidate is an idea.
- SHOULD include a bold one, with high expected value or much to learn. It may question a limit in the statement if it says which. Expected value decides, not size.
- Are found with the axes, but chosen by the agreed criteria.

## 2. Explore each idea

In the full form, one new subagent per idea, all at the same time. Each gets `problem-and-solutions.md`, its idea and the operator's own words on it, but not the other idea files, so that it thinks for itself. It writes `ideas/<idea>.md` from its [template](references/templates/idea.md).

In both forms:

- Make the strongest honest case. Back claims with sources or a small trial, and mark guesses.
- An idea that cannot work is a useful result: show why and stop.
- A really different new idea goes back to you. If it could win, have it explored like the others, and tell the operator.

## 3. Compare and recommend

One new subagent that wrote none of the ideas writes `recommendation.md`:

- **Comparison** of all ideas and the status quo against the criteria and context of the agreed statement. If the criteria cannot separate them, ask the operator. Never bend them to fit an idea. If an idea questions a limit, judge it with and without that limit; the operator decides whether the limit stays.
- **Expected value** of each, learning included, how sure it is, its cost, and the cost to undo it. High value with low certainty calls for an experiment, not for dropping the idea.
- **Parts worth combining.** A combination nobody explored goes through step 2 before it is recommended.
- **Recommendation:** one idea with its variants, or leaving things as they are. Say why it beats the strongest rival, what it gives up, and what would change the pick. If an experiment should come first, name it and still give today's pick.
- **Open trade-offs** that only the operator can settle.

## 4. Review

Run `review-loop` with the `solution-proposal` recipe over all the files as one version.

- Each finding goes back to the agent that wrote the part: the idea, the comparison, or both. If that agent is gone, a new one gets the file and the finding.
- When an idea changes in substance, the comparison is updated too.
- A finding against the agreed statement goes to the operator.

## 5. Decide with the operator

- Show the recommendation, then discuss the open trade-offs one at a time, the most important first: what each side gains, what it gives up, and what you recommend. Use `operator-survey` if they would rather answer in writing.
- Record their choice after the recommendation, in their own words.
- Stop there. A choice is not permission to build or to run an experiment.
