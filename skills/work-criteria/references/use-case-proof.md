# Intended-use proof

Proof gives confidence that a result serves its purpose. Choose it for what is uncertain and what failure would cost, not as a ritual for every changed file.

- An acceptance criterion states a condition, a check that can fail and the observable result. Check it at the level it names: UI through the UI, API through the API.
- Use the least costly check that exposes the concrete risk. A small change that preserves behaviour may need only existing tests and a focused look.
- A new behaviour test must be seen failing on the old code for the right reason.
- Exercise important journeys through the real interacting parts and observe responses, visible results and saved effects. Passing parts do not prove the whole: when that proof belongs to a later step, the whole is not done until it passes.
- Look at the rendered states a visual change affects, with the layout around them.
- When a misreading of guidance for agents would be costly, have a fresh agent apply it to a representative task.
- Turn a one-off check into a test when its protection repays the upkeep. Reuse proof the parts already have instead of repeating it.

Report what was observed, what failed and what did not run, with the reason and the remaining risk. A build, a favourable review or instructions for a future check is not proof. Missing access leaves a criterion unverified; needing proof does not permit touching production, waive a required check or loosen a repository's stricter criteria.
