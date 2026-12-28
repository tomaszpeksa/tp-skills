---
name: operator-survey
description: Use when operator answers are needed through a researched survey, or when a survey comes back answered.
---

# Operator survey

Turn researched choices into written questions the operator answers later, while work continues on provisional defaults. Supports product, technical and workflow decisions.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST read the goal, relevant decisions, docs/code and evidence before framing options. Verify unstable claims; reuse sufficient research.
- MUST ask only material questions. An unknown operator goal is a question, not a guessed premise.

## Blocking or not

- A question is nonblocking when work built on a wrong guess is cheap to reverse, as in documentation or design work. Otherwise it is blocking.
- For each nonblocking question, MUST preselect the recommended option as the provisional default, so that build effort does not quietly decide. State its reversal cost, proceed on it and leave a TODO naming the question ID wherever work depends on it.
- If the reversal cost stops being cheap as work grows, MUST stop the dependent work and tell the operator the question is now blocking.
- Blocking questions alone go through the agent's question tool, not a survey.
- A mixed set MAY share one survey. Mark blocking questions and wait for their answers before dependent work.
- While a question is open, MUST NOT release its default to users if they would notice it, unless the operator accepts the work with the question open: a default is not their decision.
- After answers arrive, MUST resolve every TODO naming an answered question, or report it open.

## Requirements

- SHOULD use editable Markdown. Read [question format](references/question-format.md) before writing questions. In chat, keep only its options, recommendation and reason.
- Each question MUST be answerable from the survey alone. Assume the operator knows the product, not the conversation.
- Each question MUST hold one decision; small related details can share a confirm-or-change list. When many answers depend on each other, offer whole designs to compare instead.
- For screens and journeys, SHOULD show versions to look at or try and ask what to judge; words about screens confuse.
- MUST give plausible options and a reasoned recommendation. Allow free text and rejection of the framing.
- SHOULD prioritize high-impact questions and keep batches manageable.
- The answered survey is the answer record. Use answers in place rather than creating separate receipts, answer digests or answer-history files.
- The operator can edit answer fields until submission. The agent MUST leave issued question text and operator answers unchanged. Partial edits are not final.
- MUST keep agent interpretation separate from operator answers. Distinguish settled, conditional, delegated, deferred, declined and open status when acting on answers. Blank or tentative answers are not approval; a provisional default is not an answer.
- MUST ask a focused follow-up when competing readings change scope or behavior. Continue unrelated work.
- For delegated choices, MUST keep the agent's decision within the bounds in the operator's answer and distinguish it from a direct operator selection. A later answer replaces an earlier one only for what it covers.
- MUST NOT treat survey completion as new authorization for implementation, publication, participant contact or unrelated edits. Preserve existing scoped authorization.

## Result

Return the survey for answering. After submission, use its answers to resolve dependent TODOs and briefly report remaining conditions, open choices, open TODOs and affected artifacts. Update only requested records. Label recommendations as advice and flag downstream contradictions. Folding answers and other sources into current decisions is separate work. The caller chooses the next activity.
