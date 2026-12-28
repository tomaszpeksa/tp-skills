# Editable decision survey

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

These rules are complete. The [example survey](example-survey.md) shows one way to apply them; where it differs from a rule, the rule wins.

## Survey

- The survey exists for one thing: the operator giving the requested information. Leave out whatever does not help with that.
- MUST be plain Markdown: headings, short lines and bullet lists.
- MUST open with a title and one sentence of purpose.
- MAY give a short landscape for the whole survey or for one part: the shared picture its questions sit in. Context only one question needs stays in that question.
- MAY group questions into parts.
- MUST separate questions with a `---` line and bigger sections (landscape, parts) with a `===` line.

## Question

- MUST have a heading with a stable ID and the question itself. The ID is a short slug that survives reordering, such as `Q-layout`.
- SHOULD open with a `Why:` line: what work raised the question, what depends on it and what is unverified.
- SHOULD add a `Situation:` line with a concrete case when it makes the options easier to judge.
- SHOULD have an `Impact:` line with the assessment made before asking:
  - Nonblocking: which option work continues on meanwhile, and what changing it later costs.
  - Blocking: what work waits, and why a wrong guess is expensive to reverse.
- Context SHOULD match the size of the decision: one line for a small one, a short walk-through for a contested one.

## Options and answers

- Each option MUST state its main consequence or trade-off; where users would notice the choice, what changes for them.
- MUST mark the recommended option `**(rec)**` inline and give the reason in one line after the options.
- Each question MUST end with a clearly labelled answer area (`Answer:` or `Your answer`) where the operator can enter their response, including qualifications, alternatives or rejection of the framing.
- MUST use the lightest answer form that fits the decision inside that area. Some forms that work; invent a better one when the decision calls for it:
  - One choice: an empty line for a letter or free text; keep lettered options above the answer area.
  - Several picks: a `[ ]` checklist and an empty `Additions or qualifications:` line.
  - Confirm or change: statements each ending in a colon for the response.
  - Rating many items: one empty response slot per item, with a small legend, e.g. `[+]`, `[-]`, `[?]`.
- A blocking question MUST say `BLOCKING` in its heading.

## References

- MUST be inline Markdown links, placed where they support a claim.
- SHOULD point at the exact section or line.
- MUST include every reference the operator needs to answer or check the question, and no others.
