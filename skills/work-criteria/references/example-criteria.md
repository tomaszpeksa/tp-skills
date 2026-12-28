# Example criteria

Example criteria for one kind of work, maintained documentation. It shows the shape of a criteria file. Rules should come from a repository's own problems, so copy the shape, not the rules.

Reader, requirement words, authority, checkable quality rules and proof of done are required parts. A review setup is recorded once the operator has approved one. The others are here because this repository needed them. The file says authors and reviewers where the skills say writers and judges, and it leaves out the reasons that sit beside its rules in the original.

| Part | How this example fills it |
|---|---|
| Reader | First line: who the file is for. |
| Requirement words | "Requirement language". |
| Authority | "Meaning and decisions": operator approval for meaning; flag, do not invent. |
| Checkable quality rules | "Purpose and ownership", "Meaning and decisions" and "Writing". |
| Limits on judges | "Coverage and review": implementation freedom is not a gap. |
| Automated checks | "Coverage and review": the reference check and what it misses. |
| Proof of done | "Done": evidence addresses the intended use, risk and uncertainty. |
| Review setup | "Review setup": recorded after the operator approved it for one run. These three roles fit this work; other work may need one judge or different ones. |
| Adding and pruning rules | "Maintenance". |

---

## The file

### Documentation standard

For humans and agents who write or review repository documentation.

### Requirement language

- **MUST / MUST NOT** mean a mandatory requirement or prohibition.
- **SHOULD / SHOULD NOT** mean a strong default. Exceptions need a considered reason.
- Only uppercase keywords carry these meanings.

### Purpose and ownership

- Documents MUST make their purpose and intended reader clear.
- Each document MUST stay at one level of detail and link to broader or deeper material.
- Each rule MUST have one canonical owner. Other documents MUST link to that owner rather than repeat the rule.
- Authors SHOULD NOT split a document unless the new file serves a useful reader purpose.

### Meaning and decisions

- Maintained documentation MUST stand alone and describe what is.
- Canonical documentation MUST present settled behavior. Authors MUST flag missing decisions and reasons to the operator instead of inventing them.
- Changes to product meaning MUST have operator approval.
- Reasons MUST sit beside the decisions they explain.
- Authors MUST resolve readings that change meaning. A fix that chooses product meaning needs operator approval.
- Authors MUST NOT add guarantees or implementation obligations by accident.

### Writing

- Writing MUST use short, simple, direct English.
- Each bullet SHOULD express one idea.
- Documents SHOULD answer the reader's main question first.
- Documents SHOULD NOT exclude behavior readers would never assume.

### Coverage and review

- Reviewers MUST judge completeness against the document's purpose and scope.
- Reviewers MUST NOT treat implementation freedom as a missing requirement.
- Documented flows MUST cover each of these that fits their purpose: starting state, action, saved effect, next screen and correction.
- Authors and reviewers MUST run the repository-reference check. It finds common outside paths; review covers references written as plain text.

### Done

- A change is done when the evidence gives confidence that intended readers can use the changed documents for their purpose and important guarantees hold.
- Evidence MUST be proportionate to risk and uncertainty, following [intended-use proof](use-case-proof.md). For substantial guidance changes, an agent applying them to representative work can expose ambiguous instructions; for a journey or screen document, a reader's walkthrough can expose missing states and transitions. A small, localized, low-risk correction may need only focused inspection.
- MUST explain what the evidence establishes and what remains uncertain. Record observed outcomes for checks performed; cover important guarantees, not every hypothetical edge case.

### Review setup

- Understanding: comprehension, completeness and agreement between documents. Walks flows forward and backward.
- Misinterpretation: tries other readings that fit the context. Reports the quote, the readings and the consequence.
- Editing: wording, requirement strength, depth, ownership and duplication. Suggests prose without choosing behavior.
- Review schedule: the default rounds of `review-loop`.

### Maintenance

- Rules SHOULD address demonstrated problems.
- Authors SHOULD prune rules that add ceremony without improving understanding.
- A single example SHOULD NOT become a universal requirement without justification.
