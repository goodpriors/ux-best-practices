# Forms and errors

Answers: how do I label these fields?; when should validation run?; what should an error message say?; where should users see a failed save or submission?; should this be one page, multiple steps or a check answers page?; which name, address, date and card formats should work?; will users get their draft back?; should this action offer undo or ask for confirmation?

## Fields and labels

Rules:

- Ask once for information the product needs to complete the task. Reuse answers it already has when they still apply. (DS03)
- Keep the label and any needed format example or unit beside the field. Reserve placeholder text for extra cues because it disappears during typing and can have low contrast. (A39)
- When a short question serves as both the page heading and the field or group label, present it once. (DS03)
- Show which fields users can skip before they submit. GOV.UK adds “(optional)” to optional labels and never marks required fields with asterisks. (A39, DS03)
- Offer an answer like “I don’t know” when the product can accept it. (DS03)
- Put a short hint beside the field when it tells users where to find the value or which value to use. Put explanations that need links or multiple paragraphs in the body before the field. (DS03)
- Use a choice control when the valid options are known and complete. Keep text entry when valid answers can fall outside the options you can list. (synthesis)
- Let the browser fill supported personal details such as the user’s name or postal address. See [WCAG 1.3.5](../accessibility/wcag.md#135-identify-input-purpose-aa) and [3.3.2](../accessibility/wcag.md#332-labels-or-instructions-a). (A01, DS39, DS40)

Check: Fill the form using the keyboard and browser autofill. With fields populated, identify what each field asks for, which can be skipped and the unit or format needed to edit it.

For web markup, see [Forms in Code checks](../accessibility/code-checks.md#forms).

## Validation timing

Use when: A value is missing, impossible or too ambiguous for the product to use, and the user can correct it. (DS01)

Rules:

- Show validation errors when the user tries to move on, not while they are still entering an answer. Early errors cause problems for users who type slowly. GOV.UK validates only on Continue or Submit, never on field exit. (DS01)
- Keep Submit enabled while the form is incomplete or has errors so users can trigger validation and see what to fix. Disabled buttons have poor contrast and confuse some users. (DS46, synthesis)
- Validate before the user finishes only where research shows it solves more problems than it causes, such as a character count that flags an exceeded limit while the answer can still be shortened. (DS01)
- Check relationships between fields after the user has had a chance to complete all the fields involved. For an early format or availability check, wait for a value that can be checked and discard responses for values the user has since edited. (synthesis)
- Accept equivalent formats when they resolve to the same value, such as a postal code with harmless extra spaces. Keep characters that affect meaning. (DS01)
- Enforce the same rules on the server even when the browser gives early feedback. (DS01)

Check: Type slowly, paste a valid variant and edit a value while a check is pending. Submit with an empty required field and with invalid data that bypasses the browser check.

## Validation and service errors

### Error message content

Use when: An action or operation has already failed. A warning describes a consequence that can still be avoided. (DS13, DS14)

Rules:

- Name the operation or field, what happened and the consequence if it changes the next decision. Give the next action the user can actually take. State the cause only when the system knows it. (DS14)
- For a validation error, give the applicable correction. Distinguish a missing answer from a value the product cannot use. Identify the error in text even when the field also changes colour. See [WCAG 3.3.1](../accessibility/wcag.md#331-error-identification-a) and [3.3.3](../accessibility/wcag.md#333-error-suggestion-aa). (DS01, A01)
- Label recovery controls with their action. Keep diagnostic details available to support and include a reference only if support can use it to find the failure. (DS14, synthesis)

Check: Read the message and its controls without the surrounding screen or colour. Identify what failed and take the recovery action from the message. Example shape for invalid input: “The end date falls before the start date. Enter an end date on or after 12 June.”

### Error summary

Use when: A submission fails with several errors or an error the user may not see. In a short form with one visible error, focus the affected field and show the correction there. (synthesis) GOV.UK shows a summary for every failed submission, even with one error. (DS02)

Rules:

- Put the error summary, a linked list of fields that need correction, before the form and send keyboard focus to it after the failed submission. Each link goes to the affected field or group. (DS02)
- When a failed submission reloads the page, start the page title with `Error: ` so screen readers announce the failure first. (DS01)
- Put the same wording beside each affected field so users have it when they arrive. Retain submitted answers that can safely be shown again, including the answer the user needs to correct. (DS01, DS02)

Check: Submit with errors both inside and outside the visible part of the form. Check that the summary receives focus and is announced, follow each link, then fix one answer and submit again. The remaining errors and previously entered values should still be available.

### Service errors

Use when: A load, save or submission fails because the product failed or the connection dropped. (DS01, DS38)

Rules:

- Match placement to impact. Put a local failure beside the affected section and a whole-task failure in the main content. Use a blocking dialog only if the user must make a decision before continuing. (DS13, DS05, synthesis)
- If access or eligibility rules prevented the action, explain the rule and link to the route the user can take, such as requesting access or checking eligibility. Ask for corrected input only when changing it can resolve the failure. (synthesis)
- Keep entered work where it can safely be retained. After a failed save or submit, tell the user whether they can continue from the same draft. (DS38, synthesis)
- Match recovery to the operation. Retry a failed load if repeating it has no side effects. Offer a route that still works, or give the user a way to get help if the product remains unavailable. (DS38, DS14, synthesis)
- If a timed-out save or submit may already have succeeded, check its status or have the server recognise a retry of the same operation and prevent a duplicate effect. Until the outcome is known, label it as unknown. (synthesis, AG-11)

Check: Force a failed load, a dropped connection mid-edit and a submission that succeeds on the server but loses its response. Confirm the user can recover without losing work or submitting twice.

For what stays usable when data is incomplete or the product goes offline, see [Partial, stale and offline](states-and-feedback.md#partial-stale-and-offline).

## Multi-step forms and check answers

### Multi-step form

Use when: A guided transaction has distinct questions or later questions depend on earlier answers. Start with a page for each main question, as in GOV.UK services. (DS03)

Avoid when: In a repeated task, users need to compare or edit related fields together. Group those fields on one page and verify the choice on a representative task. (synthesis, DS03)

Rules:

- Name the current question in the step heading. In a page-based flow, give users a Back control and preserve answers when they use it or the browser’s Back button. If Back returns to a completed one-time action such as a payment, show its outcome and prevent another submission. (DS03)
- Offer relevant earlier answers as prefilled values or selectable options when the product needs them again. See [WCAG 3.3.7](../accessibility/wcag.md#337-redundant-entry-a). (DS03, A01)
- Shorten and reorder the questions before adding a progress indicator. With branching, use a section label or current step when the total is still unknown. (DS03, synthesis)

Check: Take each branch, go back by both routes, and change the answer that controls the branch. Confirm the form asks only for answers that still apply.

For the progress indicator widget, see [Stepper](layout-and-disclosure.md#stepper).

### Check answers

Use when: Users need a chance to correct a significant submission. A check answers page lists the answers that will be sent and offers Change links before final submission. In a very long transaction with several sections, a check answers page at the end of each section can help. (DS04)

Rules:

- Show which optional answers the user skipped. Name the final action by its effect and show any declaration the user makes by submitting. See [WCAG 3.3.4](../accessibility/wcag.md#334-error-prevention-legal-financial-data-aa). (DS04, A01)
- Provide a Change link with the answer or section in its accessible name. Open the prefilled question, ask any newly relevant follow-ups, then return to the updated check answers page. (DS04)

Check: From the check answers page, change an early answer that adds a question and removes another. Complete the new question, return to check answers and verify only the current answers will be sent.

## Names, addresses and dates across locales

See [translated text expansion](layout-and-disclosure.md#translated-text-expansion), [right-to-left layout](layout-and-disclosure.md#right-to-left-layout), [language switching](navigation-and-search.md#language-switching), and [page language and direction](../accessibility/code-checks.md#page-language-and-direction).

### Names

Rules:

- Use a full-name field when the product needs the whole name. Ask for separate parts only if the product uses them, and allow for a person with just one name. Distinguish the name someone uses from a name required as printed on a document. (DS39)
- Preserve the person’s spelling through entry, storage and display. Support their scripts and characters, including spaces, accents and punctuation. (A16, DS39)

Check: Submit and reload a single name, a name with punctuation and a name in a non-Latin script. Verify that the returned spelling matches the input.

### Addresses

Rules:

- Let the address country determine the labels, order and required parts when you need structured data. Use a multiline field when the product only needs the address as written. (A16, DS40)
- Give address lookup a manual entry route for valid addresses the lookup does not cover or find. (DS40)

Check: Use a country without postal codes and an address the lookup misses. Verify that both can be entered and displayed in their intended order.

### Dates

Rules:

| Task | Input |
|---|---|
| Recall a known date | Use labelled day, month and year fields in the user’s local order. If you show a numeric example, choose a date whose day cannot be mistaken for the month. (A16, DS41) |
| Copy a date from a document | Match the document’s format. (DS41) |
| Pick an available date or compare days of the week | Offer a calendar where the dates relate to one another. Keep typed entry available when using a JavaScript calendar. (DS41) |

- Accept an approximate date when the product can use it and users may know only the month or year. (DS41)

Check: Enter the same date in each supported locale and verify the saved or displayed date means what the user entered. Try an impossible date and make sure the correction points to the relevant part.

## Payment card fields

Rules:

- Keep card fields together, in the order they appear on the card. Ask for the name on the card separately from the contact name when both are needed. (DS42)
- Name the security code in words, not an acronym such as CVV. Once the card type is known, adapt the hint to where that card prints the code. (DS42)

Check: Complete the fields with supported cards whose security codes appear in different places, and verify the hint also works before any card is identified.

For step order and outcomes after a handoff, see [Checkout](commerce.md#checkout) and [Payment states](commerce.md#payment-states).

## Undo

Use when: Users often make the change and the product can reverse its full effect, as with text edits or moving an item to trash. (DS43, DS45)

Rules:

- Name what Undo or Redo will change when its target might be unclear. After it runs, reveal the result if the affected content is offscreen. (DS43)
- For repeated editing, support successive undo and redo through the platform’s usual commands and shortcuts, such as the Edit menu and Command-Z on macOS. (DS43)
- For an item moved to trash, keep a restore route after any immediate Undo control expires. Use a toast for the shortcut only if users can reach it in time with their input method. (synthesis, DS43, DS45)

Check: Undo and redo a series of edits, including one outside the visible area. Restore a removed item after the immediate Undo control is gone.

For the toast itself, see [Toasts, banners and inline status](states-and-feedback.md#toasts-banners-and-inline-status).

## Autosave

Use when: The product can save drafts or reversible edits while users work. Autosave keeps those changes as the user makes them. Sending, publishing or paying still takes an explicit action. (DS44, synthesis)

Rules:

- Save a discrete setting change when the user makes it. For ongoing text edits, save after a pause or at intervals so the product can keep a recent draft without a request per keystroke. (synthesis, DS44)
- Distinguish saving, saved and failed saves. If only the current device holds a copy, say so. Show “Saved” only when the latest edits have reached the storage the user expects. Make save status available without moving focus, per [WCAG 4.1.3](../accessibility/wcag.md#413-status-messages-aa). (synthesis, A14)
- Restore the latest recoverable draft when the user returns. For edits that overwrite a document, provide version history when users need to recover an earlier version. (DS44, synthesis)
- If leaving would discard edits that neither the product nor the device can preserve, explain the loss and let the user stay. (DS05, synthesis)

Check: Edit while disconnecting the network, leave during a pending save, then reopen the draft. Compare the recovered edits with what the save status promised. Where version history is available, restore an earlier version.

For shared edits and sync after reconnecting, see [Co-editing and conflicts](states-and-feedback.md#co-editing-and-conflicts).

## Destructive actions and confirmation

Choose by what the action changes and what recovery can restore. A destructive action removes data, work or access. (synthesis, DS45)

| Situation | Pattern |
|---|---|
| Routine action with reliable recovery, such as moving an item to trash | Let it take effect and offer [Undo](#undo). (DS45) |
| Action with lasting consequences, such as permanently deleting a project | Ask for confirmation before applying the change. For permanent deletion of stored data the user controls on the web, see [WCAG 3.3.4](../accessibility/wcag.md#334-error-prevention-legal-financial-data-aa). (DS45, DS05, A01) |
| Submission where the risk comes from incorrect details | Let the user [check and change answers](#check-answers) before committing. (DS04, A01) |

- Name the affected item or scope and what will be lost, including effects on other people when applicable. Label the confirm control with the action it performs. (DS05, DS45, synthesis)
- Leave the dialog without a default button, the one Enter activates, when the user must read it before choosing. Apple also never makes Cancel the default. (DS45)
- Judge reversibility by the effect the user cares about. Restoring an item in the app cannot recall a message already delivered to other people. If the action already has a check answers step, put the lasting effect and the final action on that page. (synthesis, DS04)

Check: Cancel after selecting several items and verify that none changed. Confirm and verify that only the items described were affected.

For confirmation dialog behaviour, see [Modal, drawer or inline](layout-and-disclosure.md#modal-drawer-or-inline).
