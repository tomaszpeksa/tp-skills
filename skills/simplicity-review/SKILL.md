---
name: simplicity-review
description: Use when reviewing design or implementation choices for needless additions, reuse, project fit or library usage.
---

# Simplicity review

Find the least overall complexity that meets the project's actual needs and required guarantees. Fewer lines or more dependencies do not establish simplicity.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST read the result or design, its goal and acceptance criteria, and the repository rules that own the affected needs.
- For a change, MUST establish its actual base and whole diff.
- MUST read other code, documents and dependencies only as far as a finding needs.
- Project rules govern. MUST keep stricter boundary, proof, privacy and approval requirements intact.
- MUST flag missing or conflicting authority instead of inventing a need.

## Requirements

- MUST leave source files unchanged and MUST NOT delegate. The caller owns fixes, review cycles and approval decisions.
- MUST review solution choices, including design and instruction documents. SHOULD skip wording edits that change no behavior or meaning.
- **Needs:** identify the designed uses and required guarantees at this result's boundary. Check both unnecessary machinery and required behavior lost in the name of simplicity.
- **Additions:** an addition is anything beyond what the request, plan and criteria call for: a feature, option, screen, field, safeguard or abstraction. When the plan itself is under review, its additions count.
  - Use these questions as lenses on doubtful additions. SHOULD NOT answer them for obviously needed ones.
    - If it is left out, who is worse off, and how soon? If nobody, report it.
    - Has this failed for a real user or run, or would the failure be likely or costly?
    - Is it ours to solve, or does the platform, a standard, shared infrastructure or the user own it?
    - Can the decision wait until implementation or until there is data?
    - Does it add a concept, option or step the user must now understand? Could one mechanism with defaults replace several?
  - MUST report only additions that clearly fail. Safeguards that correctness, security or accepted requirements demand do not fail.
- **Reuse and fit:** before recommending new machinery, SHOULD inspect related project code, platform facilities and suitable maintained libraries.
  - Compare integration, operation and maintenance cost, not implementation size.
  - Prefer suitable reuse. Custom work needs a concrete gap or lower overall cost.
  - Investigate only alternatives that could change the decision. No market survey or comparison quota.
  - When a library is involved, check the project's version in its primary documentation for the APIs, lifecycle and extension points the reviewed choice touches.
  - Report duplicated internals or customization that fights the library's model. Keep narrow adapters that do necessary project work.
  - If evidence is missing, report the gap. MUST NOT assert a library capability.
  - When a library nearly fits, MAY propose a change to a requirement the owner may revise, naming the trade-off and the approving owner. Accepted requirements stay binding until approved.
- MUST NOT demand justification documents or value traces from writers. A missing justification is not a failed question.
- MUST NOT report as removable a feature whose expected value is clear, however large, or an experiment that says what it should teach. Whether it takes the simplest way to that value stays in scope.
- MUST NOT report fail-fast checks at the result's own boundary as additions.

## Result

- Use the repository's finding format and rule strength. Without one, separate violations (breaches of repository rules), recommendations and requirement-change proposals.
- Each finding gives:
  - The location and the accepted need or governing rule.
  - The unnecessary cost, missing guarantee or API mismatch, with evidence.
  - A supported alternative and why it fits, when recommending a replacement. Library claims cite primary documentation.
- "Over-engineered" or an unevidenced dependency suggestion is not a finding.
- Return findings or no findings, the scope checked and evidence gaps. Reuse the caller's review artifact. Add no separate stage, scorecard or review loop.
