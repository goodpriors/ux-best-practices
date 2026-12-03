# Contributing

Corrections matter most here: a rule that is wrong, a source that changed, a criterion that was misread. Small fixes are welcome without an issue first. For a new topic or a change to how the skill routes requests, open an issue so the scope can be agreed before you write it.

## Report a problem

[Open an issue](https://github.com/goodpriors/ux-best-practices/issues/new/choose) and give the file and section, what the rule says now, what it should say, and a link to the source that supports the change. If an agent using the skill gave a bad answer, include the prompt and the part of the answer that was wrong.

## Change the skill

1. Edit the files under `skills/ux-best-practices/`. [AGENTS.md](AGENTS.md) describes the section format and the rules for sources.
2. Give every rule a source ID from `references/sources.md`, or mark it `(synthesis)`. A new source needs a page you opened yourself, added as a row with its evidence type and today's date.
3. Run the check:

   ```sh
   python3 scripts/check.py
   ```

   It needs Python 3.9 or later and no packages. It fails on a broken link, a source ID that is not listed, a README number that no longer matches the skill, or an image with metadata.
4. Try the change. Install your copy with `sh install.sh` or `npx skills add ./`, ask an agent a question the changed section should answer, and say in the pull request what you asked and what came back.

## What gets merged

- Rules a reader can act on and verify, each with a source or the `synthesis` label.
- Sources that are standards, public design systems, platform documentation or published research. Blog posts that restate these are not sources.
- Wording that is plain and specific, in British English, with no en or em dashes.

The skill does not cover visual style, brand voice, legal compliance certification or page-speed tuning, so changes in those areas will be declined.

By contributing you agree that your work is released under the [MIT licence](LICENSE).
