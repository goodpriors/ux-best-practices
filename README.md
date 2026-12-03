<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
    <img src="assets/hero-light.png" width="830" alt="UX best practices for coding agents">
  </picture>
</h1>

<p align="center">
  A skill that gives your coding agent 170+ UX patterns, principles and WCAG criteria.<br>
  It reviews an app, designs a flow or fixes interface code, and names the source behind each rule.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/patterns-170%2B-ff48b0?style=flat-square&labelColor=18181b" alt="170+ patterns">
  <img src="https://img.shields.io/badge/sources-276-00a95c?style=flat-square&labelColor=18181b" alt="276 sources">
  <img src="https://img.shields.io/badge/WCAG-2.2_AA-62c3ec?style=flat-square&labelColor=18181b" alt="WCAG 2.2 AA">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-ffbe3d?style=flat-square&labelColor=18181b" alt="MIT licence"></a>
  <a href="https://github.com/goodpriors/ux-best-practices/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/goodpriors/ux-best-practices/check.yml?branch=main&style=flat-square&labelColor=18181b&label=check" alt="Status of the repository check"></a>
</p>

```sh
npx skills add goodpriors/ux-best-practices
```

That installs it for Claude Code, Codex, Cursor, Gemini CLI, OpenCode or GitHub Copilot. There are [other ways to install](#install): plugins for Claude Code and Codex, and a script that needs no Node. Then ask your agent:

```text
Review the UX of this project: walk the main user flows in the code and give me
a short audit report, with the fixes to make first.
```

## Mistakes it catches

Each print shows one rule from the skill as a mistake and its fix. Select a print to read the rule.

<p align="center">
  <a href="skills/ux-best-practices/references/patterns/forms-and-errors.md#service-errors"><img src="assets/failed-save.gif" width="400" alt="Failed save keeps the work. Mistake: an invoice fails to send and the form comes back empty. Fix: the same failure keeps the client, amount and note, and offers Try again."></a>
  <a href="skills/ux-best-practices/references/agents/agent-users.md#cli-output-without-a-terminal"><img src="assets/non-interactive-cli.gif" width="400" alt="Non-interactive CLI. Mistake: an agent runs an export command, the tool prompts for an account, nobody answers and the run times out. Fix: with no terminal the tool exits with 'error: missing --account', and the agent reruns it with the flag and gets 86 rows."></a>
</p>

## What to ask

The skill picks how to work from what you ask. These are the kinds of request it handles, each with a prompt to copy.

**Review a screen or flow.** It walks the flow from the user's intent and checks its states and accessibility. The report has one row per change: where, what was seen, the change to make, how to verify it, a severity from S0 to S3, and the source. Each finding is marked confirmed, likely risk or not verified.

```text
Review the UX of the checkout flow in src/checkout. Give me a short audit report,
with the fixes to make first.
```

**Audit the running app.** It reads the code, picks the journeys, runs a local or test copy and walks each journey: slow and failed requests, double submits, an expired session, Back and reload, the keyboard alone, a phone width. It reproduces every serious finding before reporting it, then removes the accounts and data it made. It asks before touching production, real accounts or anything that costs money.

```text
Run the app and walk the sign-up and invite-a-teammate journeys.
Show me where people get stuck.
```

**Design a flow.** You get a flow spec: the task, the main path and its branches, a table of states and what ends each one, where focus lands, and acceptance scenarios to test against.

```text
Design the password reset flow for this app as a flow spec, before we write any code.
```

**Check interface code.** Findings come grouped by file, each starting with `file:line`, then severity, status, the smallest fix and the source.

```text
Check src/components/Modal.tsx and src/components/DataTable.tsx for accessibility
and UX problems. Change nothing yet.
```

**Fix something.** It walks the affected flow, makes the change, checks the changed web files, and verifies the result with the keyboard and at narrow and wide window sizes.

```text
Fix how the sign-up form handles a failed submit, then tell me what you changed
and what you verified.
```

**Choose a pattern.** The pick comes in the first line, followed by the conditions that would change it, the trade-off against the nearest alternative, and the sources.

```text
Modal, drawer or inline: which should we use for editing a row in this table?
```

**Look up an accessibility requirement.** It gives what the WCAG 2.2 criterion requires, how to test it, which exceptions count, and whether a threshold is AA, AAA or platform guidance.

```text
What does WCAG 2.2 AA require for the focus indicator on our custom buttons,
and how do I test it?
```

**Check what agents use.** For an MCP server, CLI, API or docs page, the user is the calling agent. It checks tool names, parameters, results, errors, retries, pagination, auth and what happens with no terminal.

```text
Check this MCP server as an agent would use it: tool names, parameters, results and errors.
```

**Test a principle or plan research.** It says what a law of UX claims, how to apply it and how it gets misused, or which research method fits your question and how many people you need.

```text
Does Hick's law mean we should cut this settings menu to five items?
```

## What it knows

The skill has 195 sections in 14 topic files. Each section covers one pattern, principle or WCAG criterion: its rules, the source beside each rule, and in most cases a check you can run. Four more files cover audit formats, live audits, research methods and the source list.

<details>
<summary><b>Screens and flows</b>: forms, states, layout, navigation, lists, onboarding, accounts, permissions, checkout</summary>

| File | Covers |
|---|---|
| [`forms-and-errors.md`](skills/ux-best-practices/references/patterns/forms-and-errors.md) | Fields and labels, when validation runs, error messages, failed saves and submits, multi-step forms and check answers, names, addresses, dates and card fields across locales, undo, autosave, destructive actions and confirming them |
| [`states-and-feedback.md`](skills/ux-best-practices/references/patterns/states-and-feedback.md) | Which states a view needs, loading, empty, success, partial, stale and offline, toast, banner or inline status, co-editing and conflicts, background jobs, notifications |
| [`layout-and-disclosure.md`](skills/ux-best-practices/references/patterns/layout-and-disclosure.md) | Modal, drawer, bottom sheet or inline, popovers and tooltips, tabs, accordions, steppers, carousels, responsive layout, alternatives to swipe and drag, translated text, right-to-left layout |
| [`navigation-and-search.md`](skills/ux-best-practices/references/patterns/navigation-and-search.md) | Information architecture, header, sidebar or bottom bar, breadcrumbs, search and suggestions, no results, filters and facets, command palette, settings, language switching |
| [`collections.md`](skills/ux-best-practices/references/patterns/collections.md) | Table, list or cards, tables on narrow screens, selection and bulk actions, sorting, pagination or infinite scroll, dashboards, chart text alternatives |
| [`onboarding.md`](skills/ux-best-practices/references/patterns/onboarding.md) | First run, setup flows and skipping them, sample data, tips and tours, announcing changed features, defaults, measuring whether onboarding helped |
| [`accounts.md`](skills/ux-best-practices/references/patterns/accounts.md) | Requiring an account, guest access and guest checkout, sign-up, sign-in, passkeys, account recovery and deletion |
| [`permissions-and-privacy.md`](skills/ux-best-practices/references/patterns/permissions-and-privacy.md) | Device and notification permission prompts, what works after a denial, cookie banners, optional data-use consent, changing or withdrawing consent |
| [`commerce.md`](skills/ux-best-practices/references/patterns/commerce.md) | Product lists and pages, cart, checkout step order, payment status after a redirect or delay, subscription cancellation, honest persuasion and dark patterns |

</details>

<details>
<summary><b>Accessibility</b>: 42 WCAG 2.2 criteria and checks for web code</summary>

| File | Covers |
|---|---|
| [`wcag.md`](skills/ux-best-practices/references/accessibility/wcag.md) | For each criterion, what it requires, how to test it and its exceptions: keyboard and focus, pointer input, target size, colour and contrast, reflow and zoom, names and semantics, forms, authentication, time limits and motion. It keeps AA apart from AAA and CSS px apart from iOS pt and Android dp |
| [`code-checks.md`](skills/ux-best-practices/references/accessibility/code-checks.md) | Semantics and ARIA, table markup, focus, forms, motion, images and media, viewport zoom, hydration, page language and direction, locale formatting, and the format for findings by file and line |

</details>

<p align="center">
  <a href="skills/ux-best-practices/references/patterns/states-and-feedback.md#empty"><img src="assets/empty-states.png" width="400" alt="Empty states. Mistake: an empty invoice table says only 'No data', with no way to start. Fix: it says 'Invoices you send show here' above a Create invoice button."></a>
  <a href="skills/ux-best-practices/references/accessibility/wcag.md#247-focus-visible-aa"><img src="assets/visible-focus.png" width="400" alt="Visible focus. Mistake: with no focus ring, three Tabs and Enter turn on access for the wrong person. Fix: a visible ring shows that Enter will act on Leo Marsh, and his access is turned off."></a>
</p>

<details>
<summary><b>AI features people use</b>: approval, run states, takeover, recovery</summary>

| File | Covers |
|---|---|
| [`agentic-products.md`](skills/ux-best-practices/references/agents/agentic-products.md) | Setting expectations, a manual path, autonomy and approval, run states, background and scheduled runs, an agent signing in to other services, interruption, takeover and recovery, checking completed actions, sources and confidence, feedback, testing oversight |

</details>

<details>
<summary><b>Agent experience</b>: the tools, CLIs, APIs and MCP servers agents call, and the pages they read</summary>

| File | Covers |
|---|---|
| [`agent-users.md`](skills/ux-best-practices/references/agents/agent-users.md) | The agent's task as a flow, pages and docs agents fetch, screens agents operate, the tool set, deferred loading, names and descriptions, parameters, outputs, errors, retrying a write, pagination, auth and scopes, delegated access, access before sign-up, state between calls, long-running work and MCP tasks, annotations for calls that change or delete data, untrusted returned content, CLI output without a terminal, evaluation |

</details>

<p align="center">
  <a href="skills/ux-best-practices/references/patterns/commerce.md#payment-states"><img src="assets/failed-payment.png" width="400" alt="Failed payment. Mistake: 'Payment failed, your payment of £86.00 could not be completed' leaves the person asking whether £86.00 was taken. Fix: 'Card payment failed, no charge to card ending 4417', with a button to pay from the balance."></a>
  <a href="skills/ux-best-practices/references/agents/agentic-products.md#checking-completed-actions"><img src="assets/done-only-when-verified.png" width="400" alt="Done only when verified. Mistake: an assistant says 'Done, Northlight Print is paid' while the payment is still a draft that was never sent. Fix: it reports that Calder Bank confirms the payment was sent and links to the bank's record."></a>
</p>

<details>
<summary><b>Principles and research</b>: laws of UX and their misuse, heuristics, research methods</summary>

| File | Covers |
|---|---|
| [`principles.md`](skills/ux-best-practices/references/principles.md) | Fitts, Hick, Miller, Tesler, Postel, Jakob and other laws of UX, each with what it says, how to apply it and how it gets misused as a limit, plus usability heuristics, cognitive load, familiar against novel, and whether a psychology claim is sound enough to cite |
| [`research.md`](skills/ux-best-practices/references/research.md) | Choosing a research method, sample size, writing a testable hypothesis, what each kind of evidence can show, moderated sessions and testing with assistive technology |

</details>

It does not cover visual style, brand voice, legal compliance certification or page-speed tuning.

## How your agent loads it

```text
skills/ux-best-practices/
├── SKILL.md              routes the request, maps topics to files, lists the audit steps
├── agents/openai.yaml    name and default prompt for Codex
└── references/
    ├── patterns/         nine files on screens and flows
    ├── accessibility/    wcag.md, code-checks.md
    ├── agents/           agentic-products.md, agent-users.md
    ├── principles.md
    ├── research.md
    ├── audit.md          report formats, severity scale, finishing checklist
    ├── live-audit.md     auditing a running product
    └── sources.md        every source ID with its owner, URL and check date
```

Your agent keeps only the skill's name and description in context. When a request matches, it reads `SKILL.md`, finds the topic in the map and opens only the sections the task needs. A question about empty states does not load the WCAG file. The skill is Markdown only: no scripts, no network calls and nothing to configure.

To call it by name, type `/ux-best-practices` in Claude Code (`/ux-best-practices:ux-best-practices` when installed as a plugin) or `$ux-best-practices` in Codex.

## Sources

The rules cite 276 sources from 86 publishers and authors, among them W3C WAI, GOV.UK Design System, Apple Human Interface Guidelines, Nielsen Norman Group, Baymard Institute, the Model Context Protocol, Anthropic and OpenAI. [`sources.md`](skills/ux-best-practices/references/sources.md) lists each one with its owner, URL, evidence type (normative, guidance, research or expert) and the date it was last opened.

A rule with no published source is marked `synthesis`. In an audit, each finding carries its source ID or that label, and the skill tells your agent never to invent personas, quotes, metrics, test results or sources.

## Install

Pick the one for your agent.

**Any of the agents above.** It asks which agents to install for and puts the skill in the current project. Add `-g` to install it for every project.

```sh
npx skills add goodpriors/ux-best-practices
```

**Claude Code, as a plugin.**

```sh
claude plugin marketplace add goodpriors/ux-best-practices
claude plugin install ux-best-practices@goodpriors
```

Inside a session, one line does both:

```text
/plugin install ux-best-practices --marketplace goodpriors/ux-best-practices
```

**Codex, as a plugin.**

```sh
codex plugin marketplace add goodpriors/ux-best-practices
codex plugin add ux-best-practices@goodpriors
```

**Gemini CLI.**

```sh
gemini skills install https://github.com/goodpriors/ux-best-practices.git --path skills/ux-best-practices
```

**Without Node.** [`install.sh`](install.sh) copies the skill folder into `~/.agents/skills`, which Codex, Cursor, Gemini CLI, OpenCode and GitHub Copilot read, and into `~/.claude/skills` when `~/.claude` exists. It leaves a folder it did not install alone unless you pass `--force`, and `--dir` points it at one folder of your choice.

```sh
curl -fsSL https://raw.githubusercontent.com/goodpriors/ux-best-practices/main/install.sh | sh
```

### Update and uninstall

Use the lines for the way you installed.

```sh
# npx skills (add -g if you installed with -g)
npx skills update ux-best-practices
npx skills remove ux-best-practices

# Claude Code plugin
claude plugin update ux-best-practices@goodpriors
claude plugin uninstall ux-best-practices@goodpriors

# Codex plugin: upgrade the marketplace, then add the plugin again
codex plugin marketplace upgrade goodpriors
codex plugin remove ux-best-practices@goodpriors

# Gemini CLI: run the install command again to update
gemini skills uninstall ux-best-practices

# install.sh: run it again to update
curl -fsSL https://raw.githubusercontent.com/goodpriors/ux-best-practices/main/install.sh | sh -s -- --uninstall
```

## Contributing

Report a rule that is wrong, out of date or missing by [opening an issue](https://github.com/goodpriors/ux-best-practices/issues/new/choose). To change the skill yourself, read [CONTRIBUTING.md](CONTRIBUTING.md): every rule needs a source, and `python3 scripts/check.py` must pass. Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## Licence

[MIT](LICENSE)
