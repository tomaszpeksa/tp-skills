# Kinds of maintenance

What is easy to get wrong in each kind. Read only the parts in scope. The repository's own rules for tests, updates, releases and alerts come first.

## Architecture

- Start where work is about to happen or has just finished: the benefit comes soonest there, and the area is still fresh.
- Ask what can be removed, not only whether the code matches its design. A check against the design never questions the design.
- Look at each contract alone: every field, option and default needs someone who uses it.
- Join two similar parts only if they are one concept. Parts that only look alike will need to change separately.
- Before moving code, have tests that hold its behaviour. Refactoring and a change of behaviour never share a change, because a reviewer cannot tell them apart.

## Tests

- Judge stable tests too: a test that can never fail is always green.
- Ask of each: is it the right thing, at the right level, with the right set-up, stand-ins and assertions? If you doubt that it can fail, break the code on purpose, or when only looking, name the mistake it would miss.
- Give each one verdict: keep, rewrite, move, merge or delete. With too many to read, start with those that failed, are slow or guard what matters most, and give the rest a verdict per group.
- For whether tests are worth keeping, read the next part too.

## Unreliable and slow tests, builds and releases

- The fault can be in the product, the test or the machine. Do not blame the browser or the load without proof.
- First judge whether the test is worth keeping. Then repair it.
- Make the failure happen on demand, then show that the fix stops it. A series of green runs alone proves little.
- A slow query or a timeout in a test can be the same fault that users meet. Look there before tuning the test.

## Live errors and alerts

- Compare the first occurrence with releases, configuration changes and restarts.
- Silence is not health. Look for failures that are logged as success, jobs that stopped running and reports that nobody receives.
- An alert that nobody needs to act on hides the ones that matter. Find out why it fires before proposing to change it.

## Speed and cost

- Compare before and after with realistic amounts of data. A benchmark shows that a fix can work; only the live system shows that it does.
- Stop when nobody would notice the next gain.

## Updates and security

- Do real updates with the tools already in place, not a new review programme.
- Look also at what update tools miss: base images, servers, runtimes, versions and model names written in code, certificates and keys that expire.
- Handle a security hole that can be reached separately and first. Say how it could be reached here; a severity score alone does not tell.
- Read what a major update breaks before starting it, and ask the operator before merging it.

## Data and backups

- A green backup job proves nothing. Restore the latest backup into a throwaway environment, as private as the original and cut off from live systems and users. Find records known to have existed, then remove the copy.
- Check that data which should be deleted by now really is.

## Documentation and issues

- When a document and the code disagree, find the decision behind them. Either can be wrong.
- Cut what no reader needs before improving the rest.
- Close issues that are already solved, with the proof. Look for forgotten TODO and FIXME notes in the code.

## Clean-up

- "Unused" needs proof beyond a search in one repository: other repositories, installed clients, scheduled jobs, scripts and settings can still use it.
- Before removing a check or an odd-looking line, find out what it protects.
- Never delete by a name pattern alone: names do not show the owner.
- List what you may not delete, with its owner and size, so that the operator can decide once.
