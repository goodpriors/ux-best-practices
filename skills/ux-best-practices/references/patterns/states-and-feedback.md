# States and feedback

Answers: Which states does this view need?; skeleton, spinner or progress bar?; what do users see on first use or after success?; what if data is incomplete, stale or offline?; toast, banner or inline?; how do we show who else is editing and resolve conflicts?; when should we notify, and what does the notification say?; how do users follow a background job and find the failing step?

## Choosing the states

- Give a condition its own treatment where it changes what the user can trust, what they can do, or what they should do next. Apply it to the smallest affected area, such as a dashboard panel with its own data source. (DS07, DS08, synthesis)
- Specify each transition by trigger, affected area, visible status, enabled actions and exit condition. (DS08, A14, synthesis)
- An initial state is the view before the user starts a task. If results depend on an explicit choice, show the starting control before any request starts. Use loading once a request is pending and empty once a successful request establishes there is no data. (DS07, DS08, synthesis)
- If the user can stop work, distinguish a pending cancellation request from a cancelled operation. (DS26, synthesis)

### Other states

- Service error: [Service errors](forms-and-errors.md#service-errors).
- Validation error: [Validation and service errors](forms-and-errors.md#validation-and-service-errors).
- Permission restricted: [Service errors](forms-and-errors.md#service-errors) for access rights. [After denial](permissions-and-privacy.md#after-denial) for device access.
- Destructive confirmation: [Destructive actions and confirmation](forms-and-errors.md#destructive-actions-and-confirmation).

Check: Open the view before starting the task. Then slow the response and exercise each applicable exit from loading. Check the state of adjacent areas and the context the user needs to continue.

## Loading and progress

Use when: A request or operation is still pending and its outcome is material to the next action. (DS08)

| Pattern | Choose it when |
|---|---|
| Skeleton, a placeholder shaped like the expected content | The initial load has a known structure, such as a table or cards. (DS08) |
| Inline loading indicator | One action or region is busy. Place the indicator where the request started or where the result will appear. (DS08) |
| Whole-view loading indicator | The operation prevents the user from working anywhere in the view. (DS08) |
| Determinate progress, which measures work completed | The operation can measure completed work against a reliable total, such as bytes transferred out of the known file size. (DS63) |
| Indeterminate progress, which signals activity without measuring completion | The operation takes long enough to warrant progress feedback and the system lacks a reliable total. Change to determinate progress once the total is known. (DS63) |

Rules:

- Acknowledge a consequential action when it starts. (DS08)
- While an action is pending, prevent repeat submissions that could duplicate the result. Keep unrelated actions available when the pending operation allows them. (synthesis)
- Reserve space for predictable content and render independent sections as they become usable. Use skeletons for content containers and leave actual controls and dialog shells intact. (DS08)
- Name the operation during a long wait. Include the current step if known and an estimated finish only if the system can support it. (DS63, synthesis)
- Offer cancellation when the system can stop safely. State what happens to work already completed if cancelling has consequences the user needs to know. (synthesis)
- If leaving the view would free the user to do other work, let the operation continue where supported and provide a way back to its status. (DS26, synthesis)

Continuing work after navigation: [Background jobs](#background-jobs).

Check: Throttle the request and activate the control twice. Verify that the loading indicator is scoped to the operation, content appears without unexpected jumps and the operation ends in the actual outcome.

## Empty

Use when: The view or region has no records to display after the system establishes what is available. (DS07)

Rules:

- Put the explanation in the space the content would occupy. On first use, name what belongs there and offer the action the user can take to create, import or connect the first item. (DS07)
- Point to the regular control if teaching its location helps the user repeat the task later. (DS07)
- After a user clears a collection, describe the resulting state and provide a next action only if one serves the task. (DS07)
- Keep the reason and action in text if the empty state uses an illustration. (DS07, synthesis)

Search or filters removed all matches: [No results](navigation-and-search.md#no-results).

Sample data and first-run help: [Sample data](onboarding.md#sample-data) and [First run](onboarding.md#first-run).

Restoring removed content: [Undo](forms-and-errors.md#undo).

Check: Open an unused view and empty an existing collection. Verify that the explanation fits each cause and the first-use action is available with that user's permissions.

## Success

Use when: The result the user expected has been confirmed. (DS64, DS66)

Rules:

- State the outcome at the level the system has verified. If the system has received an application and a decision is pending, confirm receipt and state when the user can expect the next update if known. (DS66, synthesis)
- If the changed item itself clearly shows the outcome, use that change as feedback. Add a separate message when the result is otherwise hard to see, such as saving settings when the screen looks the same afterwards. (synthesis)
- At the end of a public-service transaction, use a dedicated result page when the user needs a record or next steps. Include any reference number, next steps and their timing, service contact details and a way to retain the record. (DS66)

Unknown submission outcome: [Service errors](forms-and-errors.md#service-errors).

Check: Delay the outcome after the system accepts the request. Verify that each displayed status matches what has happened and that any receipt can be found again.

## Partial, stale and offline

| State | Trigger | Treatment |
|---|---|---|
| Partial | Some of the expected data is usable and some is missing. | Keep the usable data visible. Mark which part is missing and qualify any total or decision that depends on it. (DS08, synthesis) |
| Stale | The view shows data whose freshness the system can no longer vouch for. | If users can still act on it, say when the data was current, if known, and whether the user can refresh it or needs to wait for an automatic update. Disable actions that need fresh data or refresh before running them. (synthesis) |
| Offline | The system cannot reach the network. | Keep supported offline tasks available. Say which actions need a connection. If the system has a saved copy, identify it as the last available copy when its age matters to the task. (DS67, synthesis) |

Rules:

- If the system stores changes locally to send on reconnect, show that they are waiting to sync, meaning they have yet to reach the shared copy. (DS67, synthesis)
- Keep any draft the user is working on when refreshing the data underneath it. (DS25, synthesis)

A partial load that failed: [Service errors](forms-and-errors.md#service-errors).

Check: Fail one independent panel, change the data from another client, then disconnect and reconnect. Verify what remains usable, what is marked stale and which changes reached the shared copy.

## Toasts, banners and inline status

| Pattern | Choose it when |
|---|---|
| Toast, a message that floats above the view | A brief, low-priority update can be read without interrupting the current task. (DS64, synthesis) |
| Banner, a notice across the page's content area | A condition affects the page or the service as a whole, such as scheduled downtime. Place it above the page’s main heading. (DS65) |
| Inline status, a message in the flow next to the affected item | The user needs to see the state of a specific item or operation while working with it. (DS64) |

Rules:

- Let a toast expire only if the information can still be found where the user needs it. Give the user a way to dismiss an overlay sooner. Keep any sole route to action visible until it is taken or deliberately dismissed. (DS64, synthesis)
- Place toasts where they will not cover the task's controls or keyboard focus, including at narrow widths. Group bursts of related updates if separate toasts would obscure the view. (DS64, synthesis)
- Keep a banner visible while users still need the information to make a decision. (synthesis)
- Avoid stacking banners. Combine related notices, and if they cannot be combined, show only the most consequential one, as GOV.UK does. (DS65)
- For status updates presented without a change of context, make the message available to assistive technology without moving focus, per WCAG 2.2 SC 4.1.3. Include enough context in the announcement to identify the affected item. When disappearance is the only visual sign that waiting ended, make that outcome available too. (A14)

Criterion scope, exceptions and test: [4.1.3 Status Messages](../accessibility/wcag.md#413-status-messages-aa).

Undo actions in toasts: [Undo](forms-and-errors.md#undo).

Blocking interruptions or contextual help: [Modal, drawer or inline](layout-and-disclosure.md#modal-drawer-or-inline) and [Popovers and tooltips](layout-and-disclosure.md#popovers-and-tooltips).

Check: Trigger updates while tabbing at a narrow width with a screen reader. Verify that each status is understandable in context, focus stays on the task and any action remains reachable after a toast expires.

## Co-editing and conflicts

Use when: More than one person can change a shared item. (DS25, DS32)

Rules:

- Show who is currently editing the shared item and, when known, the area they are editing. When the connection drops, stop presenting last-known activity as live. (DS25, DS32, synthesis)
- When offline edits reach the shared copy, update their status so the editor knows other people can now see them. (DS25, synthesis)
- On reconnect, apply changes that can be combined safely. For a conflict, where combining changes requires a choice, take the user to the smallest affected unit, such as a paragraph, and show both versions side by side. Let the user keep either version or combine them where the editor supports it. (DS25, DS67, synthesis)

Saving an individual draft: [Autosave](forms-and-errors.md#autosave).

Check: Edit the same paragraph on two clients, take one offline, then reconnect. Verify that both edits survive to the point of resolution and both clients show the resolved version.

## Background jobs

Use when: System work can continue after the user leaves the view, such as generating an export or running a build. (DS08, DS26, synthesis)

Rules:

- When the system accepts the background job, give the user a link to its status. Keep that link available from the affected item or job history after navigation or reload. (DS26, synthesis)
- Show whether the job is running, succeeded, failed or cancelled. Link successful jobs to their output when there is one. (DS26, synthesis)
- If accepted work is waiting to start, show it as queued. When the job is running, show its current step if available. (synthesis)
- In developer tools, link a failure to the failing log step or line when known. If there is no step to link to, open the failed job details. Show the linked log only to users who can already read that job's logs. (DS26, synthesis)

When and how to tell the user a job finished or failed: [Notifications](#notifications).

Agent work: [Run states](../agents/agentic-products.md#run-states).

Check: Start a job and leave the page. Reload the job status. Follow a successful job to its output and a failed job to the correct log step or job details.

## Notifications

Use when: An event needs the user's attention while they are away from the relevant view, or they have asked to hear about it. Use an enabled channel, such as email or push, if the user needs to learn about it while away from the product. (DS68, synthesis)

Rules:

- Keep the outcome findable in the product. Use in-product status alone when the user can learn about the outcome the next time they visit. (DS26, synthesis)
- Offer failure-only notifications for recurring background jobs where routine success needs no action. (DS68, synthesis)
- Name what happened and which item or background job it concerns. Link to the result or to the place where the user can act on it. (DS68, synthesis)

Asking to send notifications: [Asking for access](permissions-and-privacy.md#asking-for-access).

Check: Trigger an event with external notifications enabled and disabled. Verify when it appears in the product, when it reaches the enabled channel and where its link lands.
