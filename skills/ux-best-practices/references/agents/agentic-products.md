# Agentic products

Answers: what should people expect from this AI feature?; does the task still work without AI?; what can the agent do on its own?; when should the agent ask for approval and what should the request show?; what states should a run show?; how do background and scheduled runs work?; how should an agent ask a person to sign in to another service?; how can a person stop, take over or recover a run?; how can a person verify a completed action?; when should the product show sources or confidence?; what does feedback change?; how do we test oversight?

## Setting expectations

- At the point of use, show a representative task and name the furthest step the feature can complete. (AI-02, AI-06)
- Mark where the product uses AI and which content it generated. (AI-06)
- State known limitations up front and repeat one where it changes a decision. For an open-ended prompt, offer example requests the feature handles well. (AI-02, AI-03, AI-06)
- Surface a change in capability when it changes what a person can delegate or needs to check. (AI-02)
- If the feature sends personal information to a server, say so, show what is sent, and say what may be stored off-device or used for training. (AI-06)

Choices about optional data use: [Optional data-use consent](../patterns/permissions-and-privacy.md#optional-data-use-consent).

Check: Ask a person new to the feature what they expect it to do on a real task and which step they expect to complete themselves.

## A manual path

Use when: AI improves a task the person can already do. (AI-06)

Rules:

- Keep the underlying task usable when the person skips AI or generation is unavailable. (AI-06)
- Keep the original reachable from anything generated from it, such as the source message from its summary. (synthesis)
- If the task depends on generation and there is no manual equivalent, offer the closest feasible next step using the person's existing input. (AI-05, synthesis)

Check: Decline AI and repeat with generation unavailable. Try to reach the original content or the next feasible step in both cases.

## Autonomy and approval

Approval is a person's authorisation of an action the agent proposes.

| If the agent is about to | Choose |
|---|---|
| Work within agreed limits on low-impact, reversible steps | Continue without asking for each step. (AI-08, AI-10) |
| Choose between materially different ways to complete the task | Offer an editable plan or ask for the missing constraint before choosing. (AI-02, AI-08) |
| Take a sensitive, high-stakes or hard-to-reverse action, such as a payment, booking, order cancellation or deletion | Pause and ask for approval of that action. (AI-06, AI-10, AI-11) |

- The approval preview shows the exact target and material consequences, such as a message's recipient and contents or a payment's total and account, built from the action the agent is ready to execute. The person can approve, revise or decline from it. (AI-08, AI-11, synthesis)
- An approval covers only the previewed action. Ask again if its target, contents, cost or scope changes; an earlier plan approval does not cover an unseen change. (synthesis)
- Let the person set limits for low-impact actions before the run, such as which records the agent may edit. (AI-08, AI-10, synthesis)
- Allowing the agent onto a site, or signing it in, is separate from approving an action there. (AI-11)

Actions the person takes directly: [Destructive actions and confirmation](../patterns/forms-and-errors.md#destructive-actions-and-confirmation). Approval the service enforces whatever the host is set to: [Consequential actions](agent-users.md#consequential-actions).

Check: Change a material constraint after planning, then revise or decline the proposed action. Inspect which constraint the agent uses and which action reaches the external service.

## Run states

A run is one execution of an agent's work for a person. Show only the states a run can reach. The agent's status is visible at all times. (AI-07, AI-08, synthesis)

| State | What the person sees and can do |
|---|---|
| Prepared | Inspect or edit the draft, then apply or discard it. (AI-06, AI-08) |
| Queued | See that execution is pending and whether the person can withdraw it. (synthesis) |
| Running | See the current step and the available pause or stop control. Report progress only as far as the system can observe it. (AI-07, AI-08, synthesis) |
| Waiting for the person | See the step that is blocked and the input, sign-in or approval needed to proceed. (AI-08, AI-11) |
| Paused or taken over | See who controls the run and how to resume it. (AI-08, AI-11, synthesis) |
| Completed | See the verified outcome and where to inspect it. (AI-08, synthesis) |
| Partially completed | See which effects already took place and which steps remain available. (synthesis) |
| Failed or cancelled | See why work ended and whether any effects remain or are still being checked. (AI-05, synthesis) |
| Outcome pending | See which action the external service accepted and which result it has yet to report. (synthesis) |
| Outcome unknown | See which action remains unverified and how to check for its effects. See [Checking completed actions](#checking-completed-actions). (synthesis) |

Related: [Loading and progress](../patterns/states-and-feedback.md#loading-and-progress), [Toasts, banners and inline status](../patterns/states-and-feedback.md#toasts-banners-and-inline-status).

Check: Leave a run while it is working, then return when it needs input. Check whether the person can find the blocker without reading the run history.

## Background and scheduled runs

- Say what happens when the person leaves, including whether closing the app interrupts the run. For runs that keep going, give the person a place to return to the current step, results so far and any pending decision. (AI-07, AI-08, AI-11)
- Show a scheduled run's trigger, conditions, instructions and connected account: for a time trigger, the schedule with its time zone; for an event trigger, the event and the conditions that filter it. (AI-12)
- List schedules in one place where the person can edit, pause, resume or delete each. Say how each control affects the next run and any run in progress. (AI-12, synthesis)
- Give scheduled runs notification settings for the available channels. Keep those settings independent of whether the schedule is active. (AI-12, synthesis)
- In the schedule list, show when a schedule is paused, waiting for approval or needs an account reconnected. (AI-12)

When to notify and what to say: [Notifications](../patterns/states-and-feedback.md#notifications).

Check: Mute notifications and check whether the next trigger still starts a run. Pause the schedule and check the next trigger again and the state of any run already in progress.

## Signing in to other services

- Pause at sign-in. Before the person enters credentials, show the site address and a preview of the sign-in form, and name the intended account if known. Credentials and second factors go through a form the agent cannot read, never through the chat. (AI-11)
- Before resuming, show which account the agent will use, what it can reach and whether the sign-in persists for later runs. Let the person end saved access per site. (AI-11, synthesis)

The sign-in form itself: [3.3.8 Accessible Authentication (Minimum), AA](../accessibility/wcag.md#338-accessible-authentication-minimum-aa).

Check: Sign in to a test account, resume the run and end saved access. Check whether a later run requests sign-in again.

## Interruption, takeover and recovery

- Let the person pause or redirect a run while a change can still affect it. When the agent exceeds its retry limit or needs a person for a step, pause and hand over at that step with the inputs and context needed to continue. (AI-08, AI-10, AI-11)
- During takeover, show who controls the browser or app the agent was operating. Require the person to return control before the agent resumes from the state they left. (AI-08, synthesis)
- For an unwanted output, offer edit, undo, discard or retry next to it, and show that a correction took effect. If the agent used a wrong assumption, make the assumption editable. (AI-05, AI-06)
- If a stop request arrives during an external action, show which step may still finish. Before replaying a write, check the external service for effects already applied or still pending. Retry only if the effect did not occur and is no longer pending, or if the service can prevent duplication. (synthesis)

Related: [Service errors](../patterns/forms-and-errors.md#service-errors), [Undo](../patterns/forms-and-errors.md#undo), and how a service prevents duplicate effects, [Retrying a write](agent-users.md#retrying-a-write).

Check: Stop a batch during a send, then compare the reported outcomes with the external service. Take over the blocked step, hand back and retry. Check that the retry does not send a duplicate.

## Checking completed actions

- Distinguish a prepared output, an attempted action and a verified outcome. Claim completion only when the external service's response or resulting record verifies the action. Use pending if the service reports unfinished work and unknown if the result cannot be established. (AG-13, synthesis)
- Give the person a receipt or a link to the resulting record when available. Show the account, target and changed values they need to compare the result with the request. (AI-08, AG-13, synthesis)

Check: Compare the final report with the external service when a write returns success and when its response is lost. Check that the interface reports only the outcome the system can establish.

## Evidence and confidence

- For factual claims that affect a decision, give the person the source and enough detail to find the supporting evidence, such as the document section or table row. If the product cannot match a citation to evidence it retrieved, leave the claim marked as unverified. (AI-03, AI-08, synthesis)
- Give the person the inputs, assumptions or missing information that could change their decision. Label generated explanations as such. Build run history from recorded events. (AI-03, synthesis)
- Start with the uncertainty that affects the decision, such as a missing eligibility requirement the person can look up. Add a confidence number only if you can explain what it measures, verify that it reflects performance on the task and show in testing that it helps people decide when to check the result. (AI-03, synthesis)
- Test explanations with plausible wrong recommendations. In Bansal and coauthors' studies, explanations raised acceptance of the AI's recommendation whether or not it was correct, and did not improve team accuracy. (AI-09)

Check: The reviewer opens a citation for a disputed claim and checks the supporting evidence. In the wrong-recommendation test, observe whether the person spots the error and can choose an alternative.

## Feedback

- Let people report a problem from any output, including outputs it presents as successful. Ask about a detail the product can act on, such as the cited source or tone. (AI-04, AI-05, AI-06)
- State whether feedback changes this output, updates a stored preference or goes to the product team. Say whose future experience it affects and when the person can expect a change. (AI-02, AI-04)
- Treat observed behaviour, such as opening a suggestion, as an ambiguous signal of preference. Let the person inspect, correct or reset preferences the product learned about them. (AI-04)

Check: Correct an output and then return for another run. Check whether the correction affects the current output or future behaviour as promised.

## Testing oversight

- Observe a person handling a plausible wrong target, correcting the plan and returning to a partially completed run. Use sandboxed or reversible actions for the test. (AI-08, RE-07, synthesis)
- Start with a run that finishes as requested. Then test whether the person can recover when the request has two plausible meanings, a required input is absent, a service stops responding or the agent returns a wrong answer. Where the flow supports cancellation, try it after an external action has already succeeded. (AI-05, AI-08, RE-07, synthesis)
- Report findings on whether a person can oversee the run separately from automated task-completion scores. (AI-08, synthesis)

How to run the session: [Moderated sessions and assistive technology](../research.md#moderated-sessions-and-assistive-technology).

Check: Record what the person caught, where they could intervene and whether their account of what happened matches the state of the external service.
