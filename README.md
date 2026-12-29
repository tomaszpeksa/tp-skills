# tp-skills

Skills that take product work from a rough idea to a proven release. Agents do the work and review each other; you own the decisions about your product.

## Before you install

- **Agents may merge and release to production without asking again.**
  - `work-delivery` does so for every stage once you approve the plan and its designs. A clear request can count as approval too.
  - `product-work` and `technical-maintenance` do so for smaller work, without a plan.
  - Some small product decisions found while building may be released first and wait for your approval afterwards. A "no" means the agent undoes them.
  - Agents may also fix defects they find on the way, and correct wrong stored data when the risk is small, the right values are clear and a backup exists.
- **To be asked first,** write "Ask me each time before merging, releasing or changing stored data, even after I approved a plan" in your project's rules: `CLAUDE.md` for Claude Code, `AGENTS.md` for the others. Project rules win over the skills.
- **Set your own limits.** The skills rely on your agent's global rules for what always needs your permission, such as spending money or steps that cannot be undone. If you have none, start from the [example rules](examples/AGENTS.md).
- **Reviews use subagents,** so larger work uses more tokens. pi needs a subagent package for this.
- **Design and prototype skills need a browser tool,** such as Playwright.
- **Codex:** installing is tested, real work with the skills is not yet.

## Install

**Claude Code**

```sh
claude plugin marketplace add tomaszpeksa/tp-skills
claude plugin install tp-skills@tp-skills
```

**Codex**

```sh
codex plugin marketplace add tomaszpeksa/tp-skills
codex plugin add tp-skills@tp-skills
```

**pi**

```sh
pi install git:github.com/tomaszpeksa/tp-skills
```

**Antigravity**

```sh
agy plugin install https://github.com/tomaszpeksa/tp-skills
```

## Start

Describe what you want, or name a skill. In Claude Code:

- `/tp-skills:product-work fix the broken export button`
- `/tp-skills:work-delivery plan and build a dark theme`
- `/tp-skills:review-loop review this design`

The skills call you **the operator**: the person the agents work for, who owns the decisions.

## Skills

**Main**

- [`product-work`](skills/product-work/SKILL.md): any work on a product, from an idea to a bug fix
- [`work-delivery`](skills/work-delivery/SKILL.md): larger work with a plan, designs, approval and stages; also infrastructure
- [`technical-maintenance`](skills/technical-maintenance/SKILL.md): the health of code, tests, data and running systems

**Decide**

- [`sharpen-intent`](skills/sharpen-intent/SKILL.md): work out what you really want
- [`solution-research`](skills/solution-research/SKILL.md): explore and compare different solutions
- [`operator-survey`](skills/operator-survey/SKILL.md): written questions you answer when it suits you

**Design the product**

- [`product-personas`](skills/product-personas/SKILL.md): define who the product is for
- [`design-exploration`](skills/design-exploration/SKILL.md): try visual and interaction directions
- [`prototype-round`](skills/prototype-round/SKILL.md): build a clickable prototype
- [`product-doc-writing`](skills/product-doc-writing/SKILL.md): write down accepted product decisions

**Review**

- [`review-loop`](skills/review-loop/SKILL.md): independent reviewers, in rounds, until nothing important is left
- [`experience-review`](skills/experience-review/SKILL.md): judge a product by using it as its personas
- [`simplicity-review`](skills/simplicity-review/SKILL.md): find what is not needed
- [`work-criteria`](skills/work-criteria/SKILL.md): agree on what "done" means for a kind of work

**Write and learn**

- [`docs-setup`](skills/docs-setup/SKILL.md): give a repository's documents clear places and purposes
- [`writing-standards`](skills/writing-standards/SKILL.md): write clear rules and guidelines
- [`reflect-work`](skills/reflect-work/SKILL.md): learn from finished work

## Update

- **Claude Code:** `claude plugin marketplace update tp-skills`, then `claude plugin update tp-skills@tp-skills`
- **Codex:** `codex plugin marketplace upgrade`
- **pi:** `pi update --extensions`
- **Antigravity:** run the install command again

## License

[MIT](LICENSE). If you build on these skills, please mention Tomasz Pęksa and link to this repository.
