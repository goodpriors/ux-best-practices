# Security

## What this repo runs on your machine

The skill is Markdown. It has no scripts, makes no network calls and reads no credentials. Agents load its text as instructions, so review it as you would any prompt you give an agent.

`install.sh` is the only executable meant for users. It copies the skill folder into `~/.agents/skills` and `~/.claude/skills`, or into the folder you pass with `--dir`. When run through a pipe it downloads this repository from `codeload.github.com` with `curl` and unpacks it in a temporary folder that it removes afterwards. It does not use `sudo`, change your shell profile or write anywhere else.

`scripts/` holds the check and a test of `install.sh`. They run in development and in GitHub Actions, read the repo and write only to a temporary folder.

The live audit part of the skill tells an agent to run your product. It also tells the agent to show you a plan first, to use a local or test copy, and to ask before touching production, real accounts or anything that costs money. Those are instructions, not enforcement: keep your agent's own permission settings on.

## Report a vulnerability

Use [Report a vulnerability](https://github.com/goodpriors/ux-best-practices/security/advisories/new) on GitHub, which opens a private report to the maintainers. Examples worth reporting: `install.sh` writing or deleting outside the folders above, or skill text that leads an agent to send data out or to act without the approval the skill promises.
