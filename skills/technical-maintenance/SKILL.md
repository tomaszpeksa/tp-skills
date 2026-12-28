---
name: technical-maintenance
description: Use when asked to look after the health of code, tests, data or a running system, or when other work uncovers such a need - refactoring, flaky or slow tests and builds, failing releases, error reports and alerts, speed and cost, dependency and security updates, backups, outdated docs, unused code, old branches, full disks. Not for changing what a product does or fixing a known product bug.
---

# Technical maintenance

Keep code, tests, data and the running system safe to change and to rely on.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14). The project's own rules win, but never remove the independent review or a question to the operator.

## Scope

- Cover the kinds named, or only the need that came up. If neither, look briefly at every kind, work on the one where the harm is greatest, and list the rest.
- **Go only as far as the request's words.** The first three change nothing, and each includes the ones before it:
  - **Check, look or report,** such as "check Sentry": list what is there, with its impact. Do not look for causes.
  - **Investigate:** group the problems and find the cause of each group.
  - **Propose solutions:** give options and a recommendation for each group. Use `solution-research` when a group has several really different solutions.
  - **Clean up error reports or alerts:** investigate, then close those whose cause is explained and is fixed or over, with the cause noted on them.
  - **Fix, maintain or clean up anything else,** or a need that other work uncovered: all the steps below.
- **Product behaviour stays the same.** Changing what a product does, fixing its defects and correcting wrong stored data are done with `product-work`, which says who must agree.
- Infrastructure changes and work in several stages are done with `work-delivery`.

| Kind | Ask |
|---|---|
| Architecture | Where do faults return or changes cost too much? What can be removed? |
| Tests | Would each one catch a mistake that matters, at the right level? |
| Unreliable and slow tests, builds and releases | Which causes block the most merges and releases? |
| Live errors and alerts | What hurts people now? What fails without anyone being told? |
| Speed and cost | What do people wait for? What do we pay for without need? |
| Updates and security | Which known holes can be reached? What expires or loses support? |
| Data and backups | Could we get the data back today? |
| Documentation and issues | What would mislead the next reader? |
| Clean-up | What does nobody use any more? |

Before working on a kind, read [its part](references/kinds.md).

## 1. Find what matters

Finish looking before you fix: the first problem found is rarely the worst. The exception is serious harm happening now: tell the operator at once.

- Use evidence from real use, and note its dates and gaps.
- Check recent changes, open pull requests, issues, working notes and the operator's earlier decisions. Skip what is solved, dropped by the operator or in another session's hands.
- Unless you were asked only to check, group findings by cause: ten errors can be one fault. Have a separate subagent investigate each group of errors or alerts.
- Keep one list, most harmful first, each finding with:
  - **Impact** on users, product and business, and its likelihood.
  - **Cause,** "unknown" or "not looked for".
  - **Proof** a reader can check.
  - **Next step:** fix, issue, operator's choice or nothing, and why.

Old or untidy is not a finding by itself. Say what it costs.

## 2. Explain the cause

Before fixing a failure, you MUST explain how the cause produces it. Otherwise the fix may only hide it.

- Say also why now, where else the same cause exists, and why nothing caught it.
- If a test, alert or rule should have caught it, correct that one before adding another.
- If the cause stays unknown, say what would show it next time. If the request goes as far as fixing, improve the logs to show it, then close the issue if its impact is low or moderate; the next failure reopens it and counts as the second. Keep it open if the impact is high.

## 3. Fix

| Finding | What to do |
|---|---|
| Low impact | File an issue that makes sense on its own. Fix it now only if it is what you were asked to clean up |
| Higher impact, obvious fix, easy to undo | Fix it |
| Higher impact, unclear fix | Design it and have the design reviewed. Build it without asking if it is easy to undo and holds no unanswered product decision |
| A choice listed below | Ask, with a recommendation, and go on with the rest |

**The operator's choices:**

- A step that is hard to undo, or a change to stored data that must be kept.
- Weakening, switching off or deleting a test, alert, check or other safeguard. Only a duplicate test needs no question, once a reviewer agrees that another catches the same mistake at the same level.
- Deleting infrastructure, or anything that cannot be rebuilt.
- A technical choice that is costly to undo, or good practice that clearly costs more than the simple version.

**Each fix:**

1. One cause per change, so that it can be undone alone. Similar small clean-ups can go together.
2. Prove it where it did harm, before and after. For refactoring, prove that behaviour stayed the same.
3. Review it with `review-loop`.
4. Merge when the review is clean and every check passes; for shared standards, agent rules, skills or dotfiles, ask first. Release it, then check the released result.
5. Close the issue or error report, with the proof.

## 4. Stop

Stop when every finding in scope is fixed, filed, waiting for the operator, or not worth its cost. Mention serious trouble outside the scope in one line; do not start on it.

## Report

Answer the question asked first, and say what you looked at and what you only sampled. Then one short list:

- **Needs your choice:** what happens if nothing is done, options, recommendation.
- **Fixed:** cause, proof, whether it is live.
- **Found, not fixed,** when you were not asked to fix: most harmful first, with the next step.
- **Cause unknown:** what will show it next time.
- **Filed, left alone or not checked:** why.
