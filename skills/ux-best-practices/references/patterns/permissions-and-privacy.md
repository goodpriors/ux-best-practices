# Permissions and privacy

Answers: when should we ask for device or notification access?; what works after denial?; when should we offer system settings?; do we need a cookie banner?; how should we ask for optional data-use consent?; how can someone change or withdraw consent?

## Asking for access

### Device permission

Use when: the person starts a task that needs protected access, such as recording with the microphone. (DS18, DS20)

Avoid when: a system picker or one-time control does the task without the broader permission, such as Android's photo picker or the location button on Apple platforms. (DS62, DS20)

Rules:

- Ask for the narrowest access the task can use, such as approximate location instead of precise, or a typed address or postcode when location is needed only once. (DS62)
- Ask at launch only when the app cannot function without the access and the reason is obvious, as with location in a navigation app. (DS20)
- Say in the request how the app will use the resource in this task. On Apple platforms this is the purpose string shown in the system alert. (DS20)
- An explanation screen before the system prompt is optional. On Android, show one when the system indicates a rationale is needed, and let the person cancel it and keep using the app. On Apple platforms, use one only when context is missing: a single button labelled "Continue" or "Next" that opens the system alert, never "Allow", and no close or cancel unless the law requires a separate consent. (DS18, DS20)

Check: from a fresh install, open unrelated features first, then start the task. Note when the prompt appears, what it asks for, and whether the task works with the narrowest grant offered.

### Notification permission

Use when: the person does something that makes a specific notification useful, such as asking to be told when a delivery arrives. (DS19, DS60)

Rules:

- Before the system prompt, say what the notifications are for and which event sends one. (DS19, DS60)
- Each prompt is scarce. On Apple platforms it appears once; later requests return the recorded answer. On Android 13 or later, an app that targets Android 13 or later chooses when the prompt appears; an app that targets 12L or lower gets it at startup once it creates a notification channel, and one "Don't allow" blocks further prompts until reinstall or until the app targets 13. (DS19, DS60)
- On Apple platforms, provisional authorisation delivers notifications quietly to the notification centre so the person can keep or turn them off after seeing them; it shows no prompt, so it can be requested at first launch. (DS60)
- Check the current notification setting before sending or scheduling, because the person can change it at any time. (DS19, DS60)
- After denial, keep the task and its in-app status working, and show that the alert is off. A denied delivery alert still leaves order tracking available. (DS18, DS19, synthesis)
- On Android, swiping the prompt away leaves the permission unchanged, so the request can come again from the relevant task. (DS19)

Check: request an alert and test granting, denying and, where supported, swiping away the prompt. The app shows the actual permission and the person can still reach the status of their task.

When to send a notification and what it says: [Notifications](states-and-feedback.md#notifications).

## After denial

### Continue without access

Use when: device permission is denied, expires or is withdrawn in system settings. (DS18)

Rules:

- Keep every feature that works without the permission, even in a degraded form. Explain the limitation where the missing result would appear, naming the feature and the permission, and never with a blocking full-screen warning. (DS18)
- Offer another way to finish the task, such as typing an address after location is denied. (DS18, DS62)
- Do not nag. On Android, denying the same permission twice in one installation stops the system prompt for good. (DS18)
- Do not push the person toward system settings to reverse a denial; Android advises against linking there to persuade. When the person deliberately retries a feature the system will no longer prompt for, name the setting and offer a link, or the path when no link exists. (DS18, DS22, synthesis)
- Check the permission each time the feature runs and on return from settings. Restore the feature if access was granted; keep the alternative path if not. (DS18)

Check: deny access, complete an unaffected task and try the affected feature. On Android, deny twice and retry. If settings are offered, return once with the permission unchanged and once restored. Revoke a grant in system settings and try the feature again.

Where app controls live: [In-context controls and settings](navigation-and-search.md#in-context-controls-and-settings).

## Cookie consent

### Cookie banner or cookies page

| Pattern | Use when |
|---|---|
| Cookie banner linking to the cookies page | The service sets cookies that need consent. Accept and reject are equally prominent on the banner. (DS31, DS61, DS83) |
| Cookies page without a banner | The service sets only essential cookies, those it cannot work without. Disclose them on a cookies page linked from the footer. (DS21, DS31) |

Rules:

- Set no cookie or equivalent storage (local storage, service workers) that needs consent until the person opts in. This covers cookies set by the server and by third-party scripts. (DS21, DS31, DS61)
- The banner says what the optional cookies do. The cookies page lists each cookie under its purpose with its name, use and expiry, and names the third party that sets it. (DS21, DS31)
- Show the banner on every visit until the person accepts or rejects. Save a rejection as well as an acceptance. (DS31)
- Submitting the choice keeps the person's place, including anything typed into a form on that page. (DS31)
- Keep the banner in the page flow, not fixed to the viewport, so it cannot cover the focused element ([2.4.11](../accessibility/wcag.md#2411-focus-not-obscured-minimum-aa)). (DS31)

Check: in a fresh browser profile, inspect storage and network requests before choosing, after rejecting and after accepting. Note when the banner returns, and tab past it to confirm focus stays visible.

## Optional data-use consent

### Opt-in by purpose

Use when: the service relies on the person's consent for an optional use of their data. (DS59)

Rules:

- Ask separately from the general terms. Name who relies on the consent, what they do with the data and why, and how to withdraw. (DS59)
- Each purpose stays off until the person actively turns it on. Refusing keeps the rest of the service usable. (DS59)

Check: skip the choice, decline it, then opt in to one purpose. Verify which data uses happen in each case and that other purposes stay off.

## Revisiting consent

### Persistent privacy controls

Use when: a person wants to see, change or withdraw a saved choice about cookies or optional data use. (DS21, DS59)

Rules:

- Link to cookie settings from the footer. On the cookies page, give each category of non-essential cookie its own control, set to off on a first visit and showing the saved choice after that. (DS21)
- Withdrawing takes no more effort than opting in, and the data use stops as soon as the service can act on it. (DS59)
- Ask again before a use outside the original consent: a new non-essential cookie, more sensitive data or a new purpose. Set nothing new until the person agrees. (DS21, DS59, DS61)

Check: opt in, reopen the controls from another page, then withdraw. Reload; the choice persists and that data use stops. For a changed purpose, start from an existing consent and confirm the new use stays off until the person opts in.
