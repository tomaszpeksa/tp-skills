---
name: docs-setup
description: Use when a repository needs a documentation map or standard, or existing documents have unclear purpose, depth or topic ownership.
---

# Set up documentation

Create or tidy the smallest useful reader/topic map. Reuse working ownership rather than rebuilding it each round.

Uppercase keywords follow [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) and [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174).

## Inputs

- MUST read repository instructions, entrypoints, standards and current owners; inventory relevant docs and draft/historical status.
- MUST distinguish the active checkout from other branches/worktrees and identify reader tasks, scope and gaps before asking questions.
- MUST report conflicting instructions/source status rather than invent product meaning.

## Requirements

- Each document MUST have a purpose, intended reader and useful depth.
- Each rule/topic MUST have one canonical owner; other documents link to it. Separate product decisions, factual references/contracts, proposals, evidence and working records where needed. Authority MUST fit the purpose: approval establishes product decisions, not factual accuracy.
- SHOULD choose files by reader need, preserving useful ownership. Explain moves/merges. No fixed tree, empty placeholders or one-file-per-noun requirement.
- If brainstorming new organization, MUST include a dedicated outside-the-box subagent. Mapping settled ownership alone is not a brainstorm. If unavailable, report the gap and ask how to proceed with brainstorming.
- MUST reuse an existing standard. If none exists and one is requested, write a short standard covering purpose, ownership, authority, standalone meaning, writing and maintenance; give it one owner.
- MUST preserve accepted terms, deliberate copy and supplied rationale. Missing rationale remains a gap.
- MUST use repository working-file conventions for provenance and reports.
- MUST apply organization changes only within requested scope. A map-only request returns proposed moves, not edits.

## Result

Return map, moves/reasons, ownership questions, inspected scope and actual changes. After edits, MUST check links, duplicate owners and purpose/depth agreement. Setup does not reconcile all sources, create product policy or automatically launch another skill.
