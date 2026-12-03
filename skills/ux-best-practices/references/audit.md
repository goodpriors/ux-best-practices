# Audit formats

Answers: what goes in a short audit report?; what should a full audit report add?; how do I specify a new flow?; how do I rate severity?; what should I check before a screen is ready?

## Short audit report

- Lead with the fix to make first and the consequence it prevents. If the decision hinges on a likely risk, lead with the check that would settle it. (synthesis)
- One row per change; list every location it fixes under Where. (synthesis)

| Where | Finding | Change | Verify | Severity | Basis |
|---|---|---|---|---|---|
| Step, trigger | Evidence, consequence | New behaviour or text | Action, expected result | S0 to S3, status | Source ID |

- Finding: what was seen and what it costs the task, plus the evidence note for its status: how it was observed (confirmed), what would confirm it (likely risk) or what access is missing (not verified), as in [audit step 7](../SKILL.md#audit-steps). (synthesis)
- Verify: the action that shows the fix worked and the result to expect, such as "submit with Email empty: focus moves to the error". (synthesis)
- Severity: the rating and the status, such as `S2, likely risk`. (synthesis)
- Basis: the source ID, with the criterion number where one applies, or `synthesis`. (synthesis)
- End with `Checked` (the conditions exercised) and `Not checked` (the missing artifact, state or input method), plus any assumption that changes a finding. (synthesis)

Check: Pick a row. You can find the evidence, tell which part was observed and run the Verify step without guessing the intended behaviour. (synthesis)

## Full audit report

- **Decision.** Lead with the change or verification that should happen first and the task outcome it affects. (synthesis)
- **Scope.** The artifact and version, tasks, user roles, platforms and input methods in scope. Name unavailable builds, access or data where they limit a conclusion. (synthesis)
- **Coverage.** For each task, the steps, states and conditions exercised, the evidence used and any material gap, with a locator such as a screenshot label, timestamp or file and line. (synthesis)
- **Findings.** Each finding gets an ID, location and reproduction conditions, evidence, consequence for the task, severity, status with its evidence note ([audit step 7](../SKILL.md#audit-steps)) and basis. (synthesis)
- **Fix and verification.** For each finding ID, the changed behaviour and a check with an observable result. Order fixes by severity, then reach (how many users meet the finding), then dependencies. Say when reach is unknown and would change the order. (synthesis)
- **Accessibility results.** The WCAG criteria tested and under which conditions. Record a pass only where the test shows the criterion was met. (synthesis)

For heuristic evaluation, see [Usability heuristics](principles.md#usability-heuristics). For a finding that needs evidence from users, see [Choosing a method](research.md#choosing-a-method) and [Writing a testable hypothesis](research.md#writing-a-testable-hypothesis). For a conformance claim, see [Scope and baseline](accessibility/wcag.md#scope-and-baseline).

Check: Trace the first proposed fix to its finding, then to the conditions and evidence that justify its priority. Each material gap names what would close it. (synthesis)

## Flow spec

- **Task.** The user role, the task, and the result the user can observe when it is done. The starting conditions: platform, connectivity or offline needs, and data the flow receives or sends. (synthesis)
- **Main path and branches.** Entry points and step order. Include branches that change access, what the user enters, the record changed, or whether the user can resume or leave. Specify any handoff (to another system, a person or a later session) and how the user learns its outcome. (synthesis)
- **Information structure.** For each step, the object the user acts on, the data it needs or produces and what the user must know before acting. Include role restrictions and dependencies where they change the flow. (synthesis)
- **State transitions.** A row wherever a condition changes the available actions, the information the user can rely on or how the flow resumes. (synthesis)
- **Accessibility.** The supported input methods and the behaviour the implementer must preserve, including where focus lands when a transition moves the user. (synthesis)
- **Acceptance.** Scenarios as starting condition, user or system action, and observable result. Include a recovery path where failure or interruption can leave work in progress. (synthesis)

| State and trigger | What the user sees | Available actions | What persists, where focus lands | What ends the state |
|---|---|---|---|---|
| Condition entering the state | Visible or announced result | Actions available now | Data, selection or location carried over | Event and next state |

For grouping destinations, see [Information architecture](patterns/navigation-and-search.md#information-architecture). For which states the flow needs, see [Choosing the states](patterns/states-and-feedback.md#choosing-the-states).

Check: Walk the main path and a branch that alters it. At each step, the spec gives the next action and resulting state; at the end, the acceptance scenario shows the stated result. (synthesis)

## Severity scale

- Use the team's scale if it has one. Otherwise rate the consequence for a user who meets the finding on S0 to S3. (synthesis)
- Nielsen combines frequency, impact and persistence in one rating. (RE-08) This scale rates impact only: record reach, fix effort and evidence status separately, and use reach to order fixes at the same severity. (synthesis)
- When two levels fit, take the higher if the same user pays the recovery cost on every use. (RE-08, synthesis)
- Rate what is left behind, not the action that left it. When the user can see a duplicate or wrong record and undo it, rate the undo: S1 for a step inside the flow, such as deleting a duplicate note from the list, S2 for rework or a workaround outside it. (synthesis)
- A duplicate, lost, wrong or wrongly shared record is S3 when it has charged someone, sent something to them or exposed data to them, or when the product reports success and shows nothing that reveals the fault, so the user loses the work or acts on a false result. (synthesis)
- A risk read only from code gets the severity its consequence would have and the status `likely risk`. (synthesis)
- A feature the product does not have is a question for the owner, not a finding. It becomes a finding only when a key task cannot be completed without it. (synthesis)
- A WCAG criterion's level is not its severity: levels were set by feasibility, workarounds and whether assistive technology can repair a failure, as well as impact. (A37)

| Severity | Consequence when met |
|---|---|
| S3 | The user cannot complete a key task in a supported context, or can lose significant work or take a consequential wrong action. |
| S2 | The user faces substantial rework or needs a workaround outside the expected path. |
| S1 | The user completes the task in the flow with extra effort, such as repeating a recoverable step. |
| S0 | An improvement with no demonstrated obstacle to the task. |

Check: Name the affected task, the consequence and the available recovery. Keep the rating when the only new information is that the finding is rare or costly to fix. (synthesis)

## Finishing checklist

- **Control variants.** Check the variants that carry meaning: a momentary press, a toggle that stays on, a checkbox for mixed selection, a read-only field against an unavailable one. Activate a control again while its write is pending and inspect the resulting record. (synthesis)
- **Input methods.** Exercise the primary action, and secondary actions behind hover, long-press, shortcuts or gestures, with each input method in scope. A custom web control with an ARIA role promises that role's keyboard behaviour: test it with the keyboard and the assistive technology in scope. (A03)
- **Content extremes.** A sparse case with optional data absent and a dense case with long values and enough items to overflow, in supported locales and real formats. Include values that become ambiguous when clipped, such as identifiers with matching prefixes, signed amounts or dates with time zones. (synthesis)
- **Return paths.** Open a shared link in a fresh session with the intended role. From a list or form, follow a link and come back with the browser or platform Back control; compare the selection, scroll position and unfinished input with what the user needs. (synthesis)

| When checking | Section |
|---|---|
| Initial, pending, empty and completion conditions | [Choosing the states](patterns/states-and-feedback.md#choosing-the-states) |
| Submission and retry | [Validation and service errors](patterns/forms-and-errors.md#validation-and-service-errors) |
| Form controls | [Fields and labels](patterns/forms-and-errors.md#fields-and-labels) |
| Localised input | [Names, addresses and dates across locales](patterns/forms-and-errors.md#names-addresses-and-dates-across-locales) |
| Current location and linked entry | [Navigation models](patterns/navigation-and-search.md#navigation-models) |
| No matches | [No results](patterns/navigation-and-search.md#no-results) |
| Single, range and bulk selection | [Selection and bulk actions](patterns/collections.md#selection-and-bulk-actions) |
| Long lists | [Pagination, load more and infinite scroll](patterns/collections.md#pagination-load-more-and-infinite-scroll) |
| Hover disclosures | [Popovers and tooltips](patterns/layout-and-disclosure.md#popovers-and-tooltips) |
| Gesture alternatives | [Swipe and drag alternatives](patterns/layout-and-disclosure.md#swipe-and-drag-alternatives) |
| Width changes | [Responsive layout](patterns/layout-and-disclosure.md#responsive-layout) |
| Localised layout | [Translated text expansion](patterns/layout-and-disclosure.md#translated-text-expansion) and [Right-to-left layout](patterns/layout-and-disclosure.md#right-to-left-layout) |
| Keyboard order, focus visibility and traps | [Keyboard and focus](accessibility/wcag.md#keyboard-and-focus) |
| Actual hit area | [Target size](accessibility/wcag.md#target-size) |

Check: Exercise the task in a running build with representative data, including a failed or interrupted attempt that changes what the user can do next. Mark runtime behaviour seen only in a static design as `not verified`. (synthesis)
