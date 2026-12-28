# Documentation

For finished documentation, standards and agent instructions. A design or proposal is not documentation yet.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14).

## Read first

- The repository's documentation standard or review instructions. Without one, the [default standard](documentation-standard.md), for this review only.
- The scope that was asked for. Without one: for a change, the affected docs and the links needed to understand them; otherwise all maintained docs. A large scope MAY be split into batches of linked docs.

## Reviewers

Ambiguity is judged first, from the docs, standard and glossary alone, because a reader has nothing else. Give the sources, the operator's words and rejected findings as links to open afterwards. Reviewers MAY be reused across rounds; a new one judges ambiguity better, because it does not know the sources yet.

| Role | Questions |
|---|---|
| Correctness, simplicity and ambiguity | **Correctness:** Are claims true to their sources? Is the scope complete, and do the docs agree with each other? Where documented: do actions, effects, corrections, failures and behavior on other devices work out when walked through? Is behavior missing, or only left free to the implementer? **Simplicity:** Which docs, sections or rules serve no reader? **Ambiguity:** Can the intended reader understand it from the docs alone? Then for each paragraph, bullet and table entry: is there a plausible second reading with a different consequence? Does a reading imply more work than the smallest one that fits its purpose, and how much more? |
| Editing | Are wording, requirement strength, depth and the owner of each topic right? What is repeated, or split into files without need? Suggest wording without choosing behavior |

**Readings that imply extra work** often come from examples that read as requirements, exhaustive lists, edge cases without a stated scope, requirement keywords on optional items, and detail out of proportion to the thing.

**Not a finding:** a contrived reading, a harmless paraphrase, a choice left open on purpose, or one outside the document's purpose.

## Findings and fixes

- Say whether each finding is a violation, a recommendation or a justified exception. Give no overall score. Reports go where the repository keeps working files.
- A missing reason goes to the operator with questions of product meaning; nobody invents one. A technical or editorial ruling settles only what it was made for.
- After an edit, the author MUST recheck the passages and flows it affects.

## Not checked

Whether the documented product works, and whether docs match sources the reviewers did not see. Say so in the result.

## Good enough

The intended reader can act on the docs alone, no plausible reading leads to different or extra work, and nothing breaks the standard.
