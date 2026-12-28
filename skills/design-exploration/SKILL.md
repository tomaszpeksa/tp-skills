---
name: design-exploration
description: Use when exploring visual or interaction directions, refining a chosen concept, or recombining selected ideas into visible local HTML proposals. Applies to throwaway product/design exploration, not production implementation or review-only requests.
---

# Design exploration

Make different directions visible, or strengthen a selected one, so the operator can choose the next move.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST reuse the brief, decisions, references and feedback; research material gaps. Accept rough ideas and established directions.
- MUST state purpose, target users, expected value, what to learn, divergence/convergence phase, fixed/open dimensions and reviewable slice. Exploration need not invent a measurable hypothesis.
- The design profile is throwaway local HTML, without integrations or accessibility work. MUST choose devices/themes and copy/data precision for the case; rough copy can improve over rounds.

## Requirements

- Divergence SHOULD vary organizing ideas, expression or interaction, not merely skins. Convergence SHOULD refine selected parts and expose redundant patterns and composition seams.
- Every brainstorm MUST include a dedicated outside-the-box subagent with settled constraints and freedom to challenge the framing. MUST integrate or explain its contribution. If unavailable, report the gap and ask how to proceed.
- MUST build enough to expose the idea. When interaction determines the choice, MUST make that slice clickable. MAY use contrasts, reference analysis or fewer steps; no fixed concept count.
- MUST inspect rendered pages in a browser, capture named screenshots with viewport/state and fix defects hiding the contrast. Test nontrivial domain logic if implemented; styling needs no blanket TDD.
- MUST record self-critique, source/version, launch instructions and unexperienced limits. Git provenance is not a runnable comparison; separate runs and historical archives are optional.
- MUST assess output value against purpose and feedback. Keep active comparisons reachable through review. Retain useful artifacts/parts; compress others into consequential findings or a reusable method's question, approach and lesson.
- MUST retire only authorized disposable output; preserve original sources and operator evidence. Effort spent is not a retention criterion.
- MUST distinguish exploration proposals from accepted choices and release approval. Proposals within agreed open dimensions remain proposals; adopting new visible behavior or exploring beyond scope requires operator agreement.

## Result

Return artifacts, contrasts, critique and next moves. MUST checkpoint purpose/phase, candidate versions, built/inspected/reviewed status, exact feedback, accepted choices, proposals and gaps. Resume from that record.

After each operator-reviewed round, MUST hand accepted meaning and labeled proposals to the caller for product-doc revision. The operator controls continuation/stopping. Record unfinished work; do not automatically start production or documentation work.
