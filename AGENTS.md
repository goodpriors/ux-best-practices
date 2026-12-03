# ux-best-practices

An agent skill: Markdown that coding agents load to review, design and fix interfaces. The skill is `skills/ux-best-practices/`. Everything else in this repo installs it, describes it or checks it.

## Before you commit

Run `python3 scripts/check.py` (Python 3.9 or later, no packages). It must end with `ok`. It checks the frontmatter and manifests, every link and named section, every cited source ID, the numbers the README states, the images and `install.sh`. GitHub Actions runs the same command on each push and pull request.

After editing `.claude-plugin/`, also run `claude plugin validate .` when Claude Code is installed.

## Layout

| Path | Holds |
|---|---|
| `skills/ux-best-practices/SKILL.md` | The request routes, the topic map, the audit steps and the guardrails. Agents read this first |
| `skills/ux-best-practices/references/` | The rules, one topic per section, loaded only when a task needs them |
| `skills/ux-best-practices/references/sources.md` | Every source ID with its title, owner, URL, evidence type and check date |
| `.claude-plugin/` | Plugin and marketplace manifests. Claude Code and Codex both read them |
| `install.sh` | Copies the skill into skills folders, for people without Node |
| `scripts/check.py` | The check |
| `assets/` | The images the README shows |

## Changing the skill

- One topic per section. Pattern sections use `Use when:`, `Rules:`, `Check:` and `Related:`. Laws use `Says:`, `Apply:` and `Misuse:`. WCAG criteria use `Requires:`, `Check:` and `Exceptions:`.
- End each rule with its source ID in brackets, such as `(DS38)`, or with `(synthesis)` when it is an inference. Open the source page before citing it. Never cite from memory.
- A new source gets a row in `sources.md`, in the table for its kind, with the next free number for that table's prefix, the URL in angle brackets, one of `normative`, `guidance`, `research` or `expert`, and today's date as the check date.
- Links between skill files are relative and stay inside `skills/ux-best-practices/`, because the folder is installed without the rest of the repo.
- A new section needs its topic added to the matching row of the topic map in `SKILL.md`.
- Keep the frontmatter `description` under 1024 characters. It decides when agents load the skill, so say what the skill is for and what it is not for.
- The skill is written in British English.

## Changing the rest

- The README's numbers are counts of the skill, and the check compares them. When a count changes, change the README. Keep "170+" as the headline number while the skill has at least 170 topic sections.
- `assets/` holds only images the README uses: PNG or GIF, no metadata, under 600 kB, each with alt text that says what the picture shows.
- `install.sh` is POSIX `sh`. Test it with a temporary home: `HOME=$(mktemp -d) sh install.sh`.
- Offer an install command in the README only after running it.
- Plain, specific wording. No en or em dashes, no hype words, no claims the repo cannot back with a count or a source.
- Add a line to `CHANGELOG.md` for any change a person who installed the skill would notice.
