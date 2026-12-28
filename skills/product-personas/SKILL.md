---
name: product-personas
description: Use when a product's target users or personas need to be defined, redefined, reviewed or checked for gaps ("who are our users?", "do our personas cover everyone?"), or when a new user type or real use no longer fits them. Not for trying out a product as its personas (experience-review).
---

# Product personas

A product serves its target users extremely well, and its docs name them as personas. Others may use it too, but they don't shape it. Designs are judged by these personas, so a missing or invented one leads to wrong choices that look well founded.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14). The repository's own rules for product docs win.

Asked only to check personas: do steps 1, 3 and 4 with the existing ones, judge them by step 2 and the page rules in step 5, and change nothing. Return findings and open questions; if they do not describe target users, say that first.

Asked only who the users are: if approved personas answer it, answer from them and stop.

## 1. List what must be covered

Use the product itself, its docs, earlier operator answers and evidence of real use. List before studying existing personas: they hide whoever they left out.

- **Needs** people bring to the product.
- **Use cases** it supports or has agreed to support.
- **Journeys** from first contact to leaving, also when something goes wrong.
- **User types,** including people invited or affected without choosing the product, and software acting for someone.

**Who the target users are, and who comes first, is the operator's decision.** Look for it in their earlier words and approved docs. If it is missing, unclear or sources conflict, propose target users and others, with reasons, and ask before drafting: everything below builds on the answer. Point out anyone the product fails without.

## 2. Draft the personas

Write the fewest target users that behave differently: merge two if no design would serve one and fail the other. Name each after what they do, without an invented life story.

| Part | States |
|---|---|
| **Need** | What they want done in each main use case, in words they would use, and how they manage today |
| **Knows** | What they already understand, and what they do not |
| **Can provide** | The data, access and accounts they have |
| **Situation** | When, where and on what device, and what limits them, such as hurry, language or disability |
| **Effort** | How much attention and effort they give, before seeing value and in regular use, and what makes them quit |
| **Served extremely well** | What is true for them when the product does its best: an observable result, not a feature |

- **Behavior, not demographics.** If age or job changes what they do, write what they do.
- **Specific enough to choose by.** Of two plausible designs for one journey, the persona shows which serves it better.
- **No screens, features or product decisions,** so that a reviewer can try the product as this persona without knowing the design.
- **Others** get one line each: who they are, what they use the product for, and why they are not a target.

**Evidence.** Sort each statement about what people do, know or have, and keep the sorted list, with sources, as a working file:

- **Known,** with its source: what real users did or said, or usage data. An operator who is such a user counts: ask them instead of guessing. Leave out names and private details of real people.
- **Guess:** everything else, including older personas and expectations in product docs. The published page MUST NOT present a guess as known, because designs built on it would look proven.

### Existing personas

- They are a source, not the frame. Say for each: kept, changed, merged, split or dropped, and why.
- Test data or scenarios called personas are not replaced: leave them in place, use the user types they show, and propose a clearer name.
- Before replacing or dropping any the operator approved, ask, naming each and what is lost; one question may cover several with the same fate.

## 3. Check coverage

One table, with a row for each item from step 1 and a column for each persona:

| Item and kind | Source | Persona A | Persona B | Result |
|---|---|---|---|---|
| Need, use case, journey or user type | Link, or guess | What in this persona decides how they act here; empty if it does not concern them | ... | Covered, others or gap |

- **Covered** means a target persona's own text already says how they act here. Otherwise it is a gap, unless only others need it.
- **A gap** needs a new or changed persona, or the operator accepts it.
- **A need the product does not serve yet** is a finding about the product. Report it; do not describe it as existing.

Keep the table as a working file.

## 4. Have it challenged

Run `review-loop` with one independent reviewer, without a persona walk: personas cannot judge themselves. The reviewer gets the sources, the operator's own words, the personas, the evidence list and the table, and lists who would use the product before opening the last three. Then they look for anyone or anything missing, traits assumed from job, age or culture, and failures of steps 2 and 3.

## 5. Get approval and publish

Show the operator each target user in one line, who is deliberately not one, what changed from existing personas, the gaps, and the guesses that would change most if wrong. Recommend an answer to each open choice.

The operator MUST approve the personas before they are merged. Personas found in merged product docs count as approved, unless the page or the operator says otherwise. Approval turns no guess into a fact.

The published page describes people for a reader who knows nothing of how it was made:

- Say once, near the top, that the descriptions of people are assumptions. Put what is known in its own section, each item with its kind of source, such as "a user said" or "usage data". Leave the section out if nothing is known.
- State priorities and choices as plain facts. MUST NOT mark single statements as decided, proposed or guessed, say who decided or approved what, or mention the operator: readers take everything unmarked as undecided.

The personas live where the repository keeps product docs, on one page if they fit, linked from the product's main page: target users in the operator's order, others, and who or what is not covered. Where another page lists who the product is for, replace the list with a link.

When the product takes on a new user type or journey, or real use contradicts a persona, repeat the steps for the affected part.
