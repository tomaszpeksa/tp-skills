# Example global rules

Rules for every session, for example in `~/.claude/CLAUDE.md` or `~/.codex/AGENTS.md`. Copy what fits and change the rest.

## Always ask first

Even when working alone, unless an approval already names the act:

- Spending or a higher bill, paid AI test runs, new outside accounts or access.
- Opening something to the public, messages to real people, or actions outside the repositories and services I manage.
- Steps that cannot be undone, deleting data that is costly to recreate (except product data the project's stage lets you drop), changing servers by hand, or taking over my screen, sessions or machine.

## Choose the skill by the work

- Any product work, from an idea to a bug fix: `product-work`.
- Work that needs a plan or several stages, and any infrastructure change: `work-delivery`.
- Upkeep of code, tests, data or a running system that changes nothing a product does: `technical-maintenance`.
- Any other change to merge: `review-loop`, then ask to merge.

## Doing the work

- Research docs, code and earlier answers before asking.
- State your assumptions. If a request has several readings, show them.
- Do what was asked in the simplest way that works. Propose anything more, unless a skill lets you add it.
- Done needs proof of each criterion where it matters, such as the screen or the API.
- Silence, a blank answer or your own proposal is not a decision.

## Project stage

Each project states its stage in its `AGENTS.md` or `CLAUDE.md`, for example `Stage: before beta`. Read it before breaking a contract or changing stored data. If it is missing, ask.

- **Before beta:** contracts may break and product data may be dropped, except what the project says to keep.
- **Beta:** contracts may break. Valuable data is kept or migrated, with a backup before a risky change.
- **Public:** contracts outsiders rely on are kept or changed with notice. Data is protected, and restoring it is tested regularly.

Only I change the stage.

## When a check or release fails

- A failing or missing check stops the merge, unless I waive that check for that change.
- With an unknown cause, rerun once by hand. If it fails again, work on the cause. Never add automatic retries.
- Switching a test off is the last resort: ask first, and only for a short, stated time.
