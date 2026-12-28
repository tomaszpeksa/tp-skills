---
name: product-work
description: Use for any work on a product, from a rough idea to a request such as "fix the broken export button", and when work uncovers a product defect or wrong stored data. Covers both conceptual and engineering work, of any size. Not for plain questions, technical upkeep, infrastructure, dotfiles, skills or shared standards.
---

# Product work

Do product work well, as far as the request goes: to a decision, or all the way to its users.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14). The project's own rules, commands and release process win, but never remove the independent review or a question to the operator.

The product's own decisions win over the next two sections, and legal requirements win over both. When other points conflict, weigh the impact and say what you give up.

## What the product should be

**1. It serves its target users extremely well**

- The product docs name them as personas. Judge every choice by how well it serves them.
- If a design needs personas and they are missing or no longer fit, propose defining them with `product-personas`. A small fix does not wait for this.
- Others may use the product too, but they don't shape it. Something only they need is built when it costs the target users nothing, not even attention, and is cheap to keep.
- Something of real value to the target users stays, even if it is large.

**2. It asks for as little attention and brain power as possible**

- Attention is a limited resource that the product manages for people: every notice, setting, choice and step spends some.
- "Little" is measured for the target users. An expert who needs many controls gets them.
- One clear thing at a time, even if that means one more step.
- Good defaults instead of settings, and words people already use.
- What people do most often costs the least: nothing moves under their finger, and saving happens in the background.
- Undo instead of "are you sure?". Ask only when undo is impossible.
- What people need for a decision stays easy to find.

**3. People can trust what it shows**

- Unknown facts are left out or shown as unknown, never invented.
- An estimate is marked as one.
- When something fails, it says so plainly and says what to do next.

**4. It is fast and reliable where people feel it**

- No one waits for work that could happen in the background.

**5. It treats people's data with care**

- Legal requirements always win. Beyond them, weigh privacy against what users gain.

## How to work on it

**1. Search for value**

- Before building, say what value you expect, for users and for the business, and how sure you are.
- Expected value decides the size: a small fix or something big and crazy can both be right.
- Whatever the size, take the simplest way to get that value.
- An internal part, such as a metric or a setting, needs someone who uses it.
- Look at existing parts the same way: improve, simplify or remove those that no longer bring value.

**2. Learn from the real product**

- Learning is value too. Until real people use something, its value is a guess.
- Say what you want to learn and what result would change your mind. Then try it in the real product as early as is safe.
- Afterwards decide: keep, change or remove.

**3. Weigh the impact**

- On users, the product and the business. Small impact and no product decision: decide and move on. Large or doubtful: find out more, then act or ask.
- Guard against likely or costly failures, not every possible one.

**4. Model the problem before coding**

- Domain first, with narrow, clearly named parts.

**5. One general rule beats many exceptions**

- Accept small known flaws, but common cases must work.

**6. Separate what lasts from what changes**

- Don't tie identity or stored data to a vendor or a model.

**7. Fail early and clearly**

- Refuse bad input. Use a fallback only when the product asks for it, and keep the failure visible.

**8. Fix the cause**

- If the cause is unknown, improve the logs so the next failure shows it.

## When a request is enough

A request is enough to build when it has one clear result and is easy to undo. Replacing a library in several files can qualify if users notice nothing. It is not enough, or stops being so, when:

- The cause is still unclear after a first look. Investigate, have the finding reviewed, then judge the fix by this list.
- A choice is open that is not yours to [decide](#decide-tell-or-ask). Work built on it is lost when it changes, so settle it first as [design](references/design.md) says.
- It needs a second release, or a migration that cannot simply be undone.
- It changes how access, money or personal data is handled. That includes who gets in or sees what, how an amount is calculated or charged, and which personal data is collected, shown or sent. Showing an approved price, restoring the agreed calculation or [correcting wrong stored amounts](references/defects.md#wrong-stored-data) does not.

Then settle with the operator what is theirs to decide, and go on here; if nothing is, the request still counts. They MUST approve the design before you build if it changes how access, money or personal data is handled, a choice in it is costly to undo, good practice clearly costs more than the simple version, or the work grew beyond the request.

No plan file or milestones are required. An approved plan replaces the request and settles who reviews and who merges. Infrastructure changes are outside this skill, because a mistake there can stop every product.

## Build

1. **Test:** for changed behaviour, first write a test that fails because of the bug or gap, so it describes what should happen.
2. **Build:** one writer makes the change, by the [code rules](references/code.md). Deliver larger work in parts that each work alone.
3. **Prove** it where the user meets it.
4. **Review** with `review-loop`. Give it the product docs and [what the product should be](#what-the-product-should-be) as rules to judge by; a reviewer repeats the proof as a user would.
5. **Merge** when the review is clean and every check passes.
6. **Release** and check the released result.
7. **Finish:** clean up. Report the result, proof, what you decided and other findings.

**A defect you were not asked to fix, or wrong stored data:** read [defects](references/defects.md) before acting on it.

**Real users affected** by a defect in prices or charges: tell the operator at once. The work MUST NOT count as done until they decide on the [next step](references/defects.md#real-users-affected) and it is taken.

## Decide, tell or ask

The operator owns every product decision, also a small one, because a hidden one shapes the product without them. It sets:

- what someone can see, do, get, keep or lose, including limits, waiting times and what is stored about them
- domain rules: what a thing is, when two are the same, who owns it
- switches, and anything in a product that works differently in production
- things to maintain that nobody asked for, such as a restore script
- privacy texts and public headlines

Restoring agreed behaviour is not a new decision.

- **Ask:** every product decision without an earlier answer. Take it back to the design, or to the request if there is no design. Only one [found late](#a-product-decision-found-late) may sometimes go on.
- **Decide:** everything else, such as code structure, placement, wording and error messages within what was agreed, and technical choices that need no approval above. Example: the text shown when a list is empty is yours; which items a list shows, and in what order, is the operator's.
- **Decide and tell:** removing a public statement that is no longer true, except in privacy texts and headlines.

When an earlier decision or a glossary word is touched, follow [decisions and terms](references/design.md#decisions-and-terms).

### A product decision found late

One that first comes up while its part is being built is still the operator's: otherwise building settles what the product is. This binds builders, reviewers, coordinators and repairs alike.

- **Wait for the answer** when any of these holds, because a wrong guess is costly or not ours to make. Only work that depends on it MUST wait:
  - the question is blocking, as `operator-survey` defines it, has a large impact or no clear winner
  - it sets a domain rule, switch, production difference, privacy text or headline
  - it changes how access, money or personal data is handled, or loses stored data
  - it drops or replaces something agreed, or adds something the agreed result works without
- **Otherwise you MAY go on and release** with a clear winner, so that small questions do not stop delivery. A clear winner fits the operator's earlier words, beats the other options and convinces a reviewer who did not propose it. The release limit in `operator-survey` does not apply here.
- **The operator MUST still approve it,** or it stays a hidden decision. List it under "Waiting for your approval" in the checklist, plan or change request: question, options, pick and reason, effect, cost to undo, link. Mark it in the design too, if there is one. The work is not done before their answer; a no means changing or undoing it, in production too.
- **Data being lost or leaked right now** cannot wait: stop the cause with the smallest step that can be undone, then ask.
