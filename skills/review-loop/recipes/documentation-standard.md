# Default documentation standard

Used for a review when the repository has no documentation standard. It does not become repository policy. Judge each criterion by the document's purpose and scope.

Uppercase keywords follow [BCP 14](https://www.rfc-editor.org/info/bcp14).

## Meaning

- Purpose, reader and useful depth MUST be clear. Each rule MUST have one canonical owner; other docs link to it. Separate files SHOULD serve distinct reader needs, not a fixed tree.
- Canonical authority MUST fit purpose: accepted decisions for product behavior; applicable evidence and contracts for facts and procedures. Drafts, proposals and history MUST retain their status.
- Content MUST stand alone through repository or public references, because a reader may have nothing else. Terms, deliberate copy and requirement strength MUST agree. Glossary terms MUST be used exactly, without a second name for the same thing.
- Supplied decision reasons SHOULD accompany their decisions where relevant. Missing reasons MUST remain identified gaps, not invented explanations.
- Wording MUST preserve implementation freedom and avoid accidental guarantees. Plain descriptions of behavior need no requirement keywords.
- Detail MUST be proportional to the size of the thing documented; a small thing takes one line. Examples, lists and edge cases that are not required work MUST say so, or readers take them as work.

## Reading

- SHOULD use short, direct English, answer first, one idea per bullet and useful comparison tables: long text loses focus.
- Completeness MUST be judged by purpose, not by every imaginable concern.
- Procedures SHOULD cover relevant starting conditions, actions, effects and corrections. UI screens, failures and other devices matter when documented behavior depends on them.
