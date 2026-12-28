---
name: prototype-round
description: Use when an agreed concept, journey, or interaction comparison needs a clickable local HTML prototype with browser inspection and targeted behavior validation. Applies to throwaway experience slices, not production delivery or visual critique alone.
---

# Prototype round

Build the smallest clickable experience that makes an agreed question reviewable. Accept a concept or comparison brief directly.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST read purpose/phase, target users, expected value, what the round should teach, selected ideas, fixed/open choices, authority and fidelity; resolve material conflicts before encoding behavior.
- MUST define entry point, journeys/states, functioning versus simulated behavior and case-specific devices/themes. Copy/data precision SHOULD increase as choices converge.
- The design profile is throwaway local HTML, without integrations or accessibility work. Sharing experimental code does not approve production reuse.

## Requirements

- SHOULD use whole sites for competing organizing models and focused slices for local choices. MAY use an option switch for a local comparison. Hold irrelevant behavior constant where useful.
- If generating new directions, MUST include a dedicated outside-the-box subagent. Executing selected ideas needs no new brainstorm. If unavailable, report the gap and ask how to proceed with brainstorming.
- MUST implement the relevant path and label simulated outcomes, shortcuts and native/platform behavior HTML approximates or cannot reproduce. Separate observed HTML behavior from unexperienced real outcomes/platform behavior.
- MUST prevent shared state from biasing comparisons. MAY use resets, seeds, fixed clocks or isolation where needed.
- MUST inspect the rendered journey in a browser from its actual entry point. Record direct-link checks separately; capture screenshots with version, viewport and state.
- MUST validate consequential behavior and state/failure transitions proportionally. Test nontrivial domain rules with cases that catch incorrect behavior; styling needs no blanket TDD.
- MUST recheck affected journeys after fixes and report unchecked devices, skipped probes and defects. A build or implementer report is not experience evidence.
- MUST assess retention by value: useful candidates/parts, contrasts, product insights or reusable methods. Keep active comparisons reachable through review; retire only authorized disposable output and mark retired runtime paths. Preserve original sources, operator evidence and Git history; runnable archives are optional.
- Proposals within agreed open dimensions remain proposals. MUST obtain operator agreement before adopting new visible behavior or exploring beyond scope. Scoped technical decisions MAY be logged rulings.

## Result

MUST save a checkpoint containing:

- Purpose, phase, exact feedback and decision scope.
- Revision, uncommitted files, launch/reset instructions and candidate/state rules.
- Built/checked coverage, screenshots, defects and next owner/action.

Keep planned, built, inspected and operator-reviewed distinct; verify revision and pending repairs on resumption.

Return artifact links, coverage, simulation limits and open choices. After each operator-reviewed round, MUST hand accepted meaning, exact settled copy and labeled proposals to the caller for product-doc revision. Operator controls continuation/stopping; preserve skipped/stopped/unfinished status. No automatic production or later-skill transition.
