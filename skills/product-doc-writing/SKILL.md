---
name: product-doc-writing
description: Use when accepted product decisions need standalone documentation, or product docs need revision after an operator-reviewed design or prototype round.
---

# Write product documentation

Describe accepted product meaning in canonical owners. For every operator-reviewed round in the authorized writing scope, revise relevant docs or record no accepted change.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST read repository instructions, standard, ownership and affected docs.
- MUST use approved decisions/deltas and supporting evidence; no prior skill invocation is required.
- MUST identify purpose, reader, scope and depth. Reuse owners, not a fixed product-doc tree.
- MUST separate accepted behavior, proposals and unknowns. Operator silence or a working prototype is not approval.

## Requirements

- MUST document product-important results: accepted behavior, boundaries and supplied reasons. Candidate histories and reusable exploration methods belong in separate scoped records.
- MUST research apparent conflicts; return unresolved product choices to the operator while continuing unaffected writing. Flag missing reasons; ask when necessary for accurate writing or required by repository policy.
- MUST preserve conditions, exceptions, terms, identifiers, requirement strength and deliberate copy.
- MUST place supplied reasons beside their decisions; flag missing rationale without inventing it. Accepted behavior can be written while rationale is open unless repository rules require it before publication.
- Each rule MUST have one canonical owner; link broader/deeper docs and contracts.
- SHOULD describe relevant starting conditions, actions, effects and corrections at the document's depth. Include UI screens, failures or other devices when accepted behavior depends on them.
- MUST preserve implementation freedom; wording cannot add unapproved storage, retry, synchronization or performance guarantees.
- SHOULD use short, simple English, one idea per bullet and useful comparison tables.
- Canonical content MUST be standalone and timeless through repository/public references. Unaccepted alternatives stay in working records; requested drafts MAY show labeled proposals/questions.

## Result

MUST compare the patch with approved sources for semantic fidelity and recheck owner links/neighboring flows. Source fidelity belongs to the author; independent prose review is separate.

Return actual revisions/no-change, source/decision links, scoped rulings, unresolved gaps and review status. Follow repository review requirements; do not infer complete migration or working behavior, or automatically start review/design.
