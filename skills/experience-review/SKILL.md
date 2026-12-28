---
name: experience-review
description: Use as one reviewer's method for judging a prototype or product by using it - comparing alternatives, challenging an experience, checking a converged composition, or walking a journey as the project's personas. Does not imply real-user research, automatic redesign, or production certification.
---

# Experience review

Explain strengths, failures and choices requiring attention through direct use and expert critique. Base findings on direct inspection, not creator claims. State whether the reviewer also created the prototypes.

This is a method for one reviewer. The caller owns reviewers, rounds, fixes and the operator's answers.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST read purpose/phase, audience, fixed decisions, versions, journeys/states and simulation limits.
- MUST derive criteria from the question. Focused comparisons need equivalent starting conditions; broad concepts can use different models. Expose fidelity bias.
- For throwaway HTML prototypes, leave out integrations and accessibility. MUST respect the devices, themes and choices already settled.

## Requirements

- MUST inspect candidates directly in a browser before making experience claims. Walk named journeys from entry; record seeded deep links separately. Capture revision, viewport, state and evidence.
- MUST reset/isolate state when it affects comparison. Reopened historical revisions need fresh runtime checks.
- SHOULD examine value for the target users, the attention it asks of them, visual craft/originality, hierarchy, density, pacing, copy, agency, trust and consequences where relevant. Preserve strengths; no universal scorecard.
- In convergence, MUST inspect seams between selected patterns: redundant decisions, labels, transitions, state and consequences.
- Each material finding MUST state location/reproduction, observed fact, consequence, evidence, limit/counterpoint and proposed improvement or acceptance condition.
- MUST distinguish UI observations, source findings, expert/aesthetic judgments, hypotheses, historical reports and supplied real-user evidence. Personas/AI predictions/operator taste do not establish customer behavior. Static views, simulations, native-platform approximations and expert critique have distinct limits; mark unrepresented behavior unexperienced.
- MUST recommend retention by value: useful candidates/parts, comparisons, product insights or reusable methods. Distinguish these recommendations from operator picks.
- MUST preserve operator authority over visible choices. New directions are made with `design-exploration`, not in a review.
- When asked to review a repair, MUST recheck it against the reproduction and the affected journey. Operator rejection records a disposition, not disappearance of observed behavior.

## Personas

When the role is the users, or the caller asks for personas, follow the [persona walk](references/persona-walk.md). It replaces the inputs above: the reviewer gets only the personas, their goals and how to open the result.

## Result

Return purpose, reviewed versions, evidence-linked strengths, prioritized findings, coverage gaps and next moves. Keep pending and verified-closed findings distinct. The caller records the operator's answers and hands accepted changes and labeled proposals over for product-doc revision.

MUST NOT modify candidates or delegate. Expert review does not establish demand, customer usability or production readiness.
