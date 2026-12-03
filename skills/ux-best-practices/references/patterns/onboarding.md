# Onboarding

Answers: what should users see on first run?; when can they skip setup?; should I offer sample data?; when should I use a tip, tour or tutorial?; how do I tell existing users about a new or moved feature?; what should I default or personalise?; how do I tell if onboarding helped?

## First run

Use when: deciding what a new user sees after first launch or first sign-in.

Rules:

- Let the user start the task straight away and learn by doing it. Put guidance in context, near the control it explains, and keep any up-front tutorial brief and optional. (DS28, L02)
- Open an invitation in the workspace it names, with the inviter and purpose visible. Offer import to a user who is switching tools and already has data. (synthesis)
- Ask what brought the user here only if the answer changes the next step, and let them skip the question. (synthesis)
- Ask for a rating or an optional purchase only after the user has used the product. (DS28)

Check: start from a blank account, then from an invitation or import link where supported. A newcomer can find help; an experienced user can finish the first task without it.

## Setup flows

Use when: a task depends on configuration the user has not done yet.

Rules:

- Postpone setup that the first task does not need; give it a working default instead. Ask each required question at the step that depends on it and say what the answer enables. (DS28, synthesis)
- Ask for optional profile details where the answer helps, such as saving a format preference after an export. Say what it changes and let the user continue without it. (synthesis)
- Remember a declined optional request across visits. Ask again only if the user reopens it or the intended use of the information changes. (DS83, DS59, synthesis)
- For setup that spans visits, use a checklist with a status per action, as GOV.UK's complete multiple tasks pattern (task list) does. Link actions the user can start; leave blocked actions unlinked with a status such as "Cannot start yet"; allow any order the dependencies permit. (DS57)
- Derive an action's completion from its result, including work finished elsewhere. Let the user mark it complete when completion is their judgement, not something the product can detect. (DS57, synthesis)
- Mark optional checklist items apart from prerequisites. A dismissed optional checklist stays reachable on request with its progress intact. (synthesis)

Related: [Multi-step forms and check answers](forms-and-errors.md#multi-step-forms-and-check-answers), [Requiring an account](accounts.md#requiring-an-account), [Device permission](permissions-and-privacy.md#device-permission), [Notification permission](permissions-and-privacy.md#notification-permission), [Optional data-use consent](permissions-and-privacy.md#optional-data-use-consent).

Check: skip every optional question and complete the first task. Finish an action outside the checklist and verify the checklist reflects it. Dismiss the optional checklist, return, and reopen it with its progress intact.

## Sample data

Use when: a complex product needs data before the user can try its main interactions. (DS07)

Rules:

- Sample data lets the user perform the task with the product's real controls and inspect the result. (DS07, DS28)
- Offer a template, a starting structure for real work, when the user knows the task and needs a head start on configuration. (DS07)
- Label sample data wherever it appears, including reports. Practice actions never send real messages or change live data. (synthesis)
- Let the user clear sample data without touching their own work, and show the empty state once it is gone. (DS07)

Empty view before data is added: [Empty](states-and-feedback.md#empty).

Check: do the task with sample data, add real data, then clear the sample data. The real data remains and practice had no live effects.

## Feature discovery

| Pattern | Use when |
|---|---|
| Contextual tip, or coach mark when it highlights the control | The user can act now and needs help with this step. (DS28) |
| Tour | The user needs orientation across an unfamiliar flow. Cover only what helps them attempt it, and never block the first task with it. (L02, synthesis) |
| Interactive tutorial | The user needs to practise an unfamiliar interaction. Let them perform a safe action and see its result. (DS28) |

Rules:

- Stop automatic help for an action the user has already performed. (synthesis)
- Let the user dismiss a tip, tour or tutorial at any step without losing their place. After a skip, do not show it again automatically; keep it reachable from help, account or settings. (DS28)
- To announce a change to existing users, say whether it moved (where it is now) or works differently (how, with a way to try it), and what it does for their task. (DS58)
- Help that appears on its own must be operable and dismissible by keyboard without trapping focus, and must not fully hide the focused control ([2.1.1](../accessibility/wcag.md#211-keyboard-a), [2.1.2](../accessibility/wcag.md#212-no-keyboard-trap-a), [2.4.11](../accessibility/wcag.md#2411-focus-not-obscured-minimum-aa)). (A01, A05)

Descriptions on hover or focus: [Tooltip](layout-and-disclosure.md#tooltip).

Check: follow one task on first use, after dismissing help and after completing the action; the user finishes each time and can reopen the tour. Repeat by keyboard and watch focus while help is open.

## Defaults and personalisation

Use when: the product chooses a starting value or adapts a view to one user.

Rules:

- Choose defaults that let most users start the task without configuring anything, and keep each one easy to change. (DS22, DS28)
- Detect what the system already knows, such as appearance or a connected device, instead of asking for it. (DS22)
- Apply an explicit preference within the scope the user chose, such as this workspace or this device. Use an inferred default only where no explicit choice applies. (synthesis)
- Leave a choice open when a wrong guess has consequences, such as sending a report to the wrong recipient. (synthesis)
- Personalisation, the product adapting to one user, still needs a usable starting view for a user with no history. (synthesis)
- For a recommendation, show its basis when the result could surprise, and let the user correct the preference or dismiss the recommendation. (AI-03, AI-04)
- Keep the full collection reachable from a personalised view. A reset says which choices it clears. (synthesis)

Related: [In-context controls and settings](navigation-and-search.md#in-context-controls-and-settings), [Language switching](navigation-and-search.md#language-switching), and for AI explanations and learned preferences, [Evidence and confidence](../agents/agentic-products.md#evidence-and-confidence) and [Feedback](../agents/agentic-products.md#feedback).

Check: start with no history and save a workspace preference. Reopen that workspace, switch to another and see which value applies. A reset clears only the choices it names.

## Measuring first-run success

Use when: judging whether first-run help gets users through their first task.

- Define activation as an observable result of the first task, such as viewing an imported report, never as finishing a tour. (synthesis)
- Fix who enters the measure, the event that starts the clock and the time allowed. Report the share who activate and how long they took. (synthesis)
- Comparing users who used help with those who skipped it cannot show the help's effect, because users chose which group to join. Use the step where users stop to decide what to test next. (synthesis)

Related: [What each kind of evidence can show](../research.md#what-each-kind-of-evidence-can-show), [Writing a testable hypothesis](../research.md#writing-a-testable-hypothesis).

Check: finishing a tour alone does not count as activation, and users who bypass help count once they reach the task result.
