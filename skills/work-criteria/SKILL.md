---
name: work-criteria
description: Use when a kind of work in a repository needs written rules and acceptance criteria, or the existing ones do not let a writer and a judge agree on what done means.
---

# Work criteria

Write or tidy the one file that tells writers and judges what a good result is for one kind of work in one repository. Start small and grow it from demonstrated problems.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST read repository instructions, existing standards, automated checks, [intended-use proof](references/use-case-proof.md) and examples of the work in scope.
- MUST reuse a file that already owns these rules, and link to rules other files own rather than repeat them.
- MUST gather available evidence: accepted and rejected results, operator corrections and review findings. A repeated correction outweighs a single one.

## Requirements

- The file MUST serve writers and judges alike, and say who it is for.
- MUST define requirement words once and grade every rule with them. The grade tells a judge whether a finding is a violation or a recommendation.
- MUST state where authority comes from, and that writers flag a missing decision or reason instead of inventing one.
- MUST state the designed use cases and evidence that gives confidence in them, following [intended-use proof](references/use-case-proof.md). Explain which risks the evidence addresses and why its cost is justified.
- Where results contain independently delivered parts, MUST distinguish local acceptance from required composition proof and name how the latter is assigned to integration stages. Link the testing rules that own each boundary rather than repeat their taxonomy.
- MUST bound coverage by designed use cases, important journeys and required guarantees. Additional cases need a concrete risk or binding requirement; exhaustive hypothetical edge-case coverage is not a default.
- Quality rules MUST be checkable on the result alone, without the writer's explanation.
- SHOULD state what judges may not demand, so review does not add work the purpose does not need.
- SHOULD name the automated checks and what they miss.
- SHOULD state how rules are added and pruned.
- Each rule SHOULD trace to a demonstrated problem or an operator statement. A single example SHOULD NOT become a general rule without a reason.
- Gaps the inputs cannot fill in the file's required parts, and choices of meaning, MUST go to the operator through operator-survey. A missing meaning of done is a blocking question. Other questions follow operator-survey's rule on blocking; a provisional default is marked as provisional in the file.
- MUST preserve accepted terms and supplied reasons. Reasons SHOULD sit beside the rules they explain.
- When the caller hands over an approved review setup (judge roles, what each looks for, review schedule), MUST record it in the file under its own heading, replacing any earlier setup. Recording a setup needs nothing else from this skill: write it into the existing criteria file.
- MUST follow repository writing and working-file conventions, also for the file's name and place.
- MAY include a `simplicity-review` judge in the review setup when over-building has been a demonstrated problem.
- MAY read the [example criteria](references/example-criteria.md) for the shape.

## Result

Return the file, what changed, the evidence behind each new rule, parts left out and open questions. The caller chooses the next activity.
