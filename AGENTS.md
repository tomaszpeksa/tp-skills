# AGENTS.md

This repository is public and installs as one plugin in Claude Code, Codex, pi and Antigravity.

- Each skill is `skills/<name>/SKILL.md`, with its details in `references/`. Name another skill only in backticks, without the `tp-skills:` prefix: pi has no prefixes.
- Treat skill names as permanent: a renamed skill disappears for its users without a warning.
- A skill must also work when started alone. Do not make it depend on the skill that calls it.
- Never add private details: names of people, products, companies or servers, e-mail addresses, local paths.
- Leave `version` out of the plugin files: with one, Claude Code keeps the old text until the number changes.
- When a skill is added or removed, update the list in `README.md`.
- Run `python3 scripts/check.py` before every commit.
- Merge only with the owner's approval.
