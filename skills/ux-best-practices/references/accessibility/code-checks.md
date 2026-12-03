# Code checks

Answers: what should I check in this web code?; why is this control hard to use with a keyboard or screen reader?; how do I report findings by file and line?; what causes this hydration mismatch?; where do I set page language and direction?; why does this date or price format wrongly for some users?

## Output format

- Group findings under file paths. Start each finding with `file:line` at the code that needs to change, then give its severity, status, observed behaviour or risk, smallest fix and source ID. (synthesis)
- Within each file, order findings from highest to lowest severity. Use the team scale if it has one, or S0 to S3 as defined in the [Severity scale](../audit.md#severity-scale). (synthesis)
- Status is `confirmed`, `likely risk` or `not verified`. Code alone confirms a finding no runtime can change, such as a `div` with only a click handler. Runtime behaviour, such as focus order or announcements, stays a likely risk until run. Name the observation or the missing check. (synthesis)
- For a checked file without findings, write `No findings in the checks run` and name any requested checks still pending. (synthesis)

Example shape (use your own evidence): `src/Save.tsx:42 | S3 | confirmed | Save responds to clicks only and has no Tab stop, blocking keyboard submission | render a submit button | A28`

Check: Trace each finding to the cited line and evidence. A wrapper can hide a native element, generate a label or change how focus moves. Follow the wrapper to the rendered element before drawing a conclusion.

## Semantics and ARIA

- Flag navigation wired only to a click handler when the rendered element has no `href`. Flag actions wired to a generic element such as a `div` where a native `button` fits. (A27, A28)
- For a custom widget, open the matching pattern from the ARIA Authoring Practices Guide (A13). Check its role, required attributes and keyboard behaviour. An ARIA role changes what assistive technology receives. The implementation supplies the key handling. (A03)
- In a search combobox, an input that opens a list of suggestions, check that `aria-expanded` tracks the list visibility and `aria-controls` identifies the list when open. While focus stays on the input, `aria-activedescendant` should identify the suggestion highlighted by keyboard navigation. (A20)
- Give icon-only controls an accessible name, the label exposed to assistive technology. Use `aria-labelledby` to reference suitable text or `aria-label` to supply the name directly. (A26, A28)
- For a control with visible label text, check that its accessible name contains that text, so speech input users can say what they see ([2.5.3 Label in Name](wcag.md#253-label-in-name-a)). (A01)
- Use `aria-hidden="true"` on a decorative icon inside a named control. Keep it off focusable elements and their ancestors. (A26, A30)
- If the page uses a skip link, wire its fragment to the main content and make the link visible when focused. (A01, A21)
- For a native `<dialog>` opened by script as a modal, check that the handler calls `showModal()`. (A21)
- For a custom modal, place `role="dialog"` and the accessible name on its container. Set `aria-modal="true"` only when outside content is visually obscured and interaction with it is blocked. (A12)
- For a status message that arrives without moving focus, use a role such as `status` for routine updates. If using `role="status"`, mount the container before inserting the message. Reserve interrupting announcements such as `role="alert"` for messages urgent enough to interrupt speech. (A14, A26, A33)

Check: Inspect the browser accessibility tree, the roles and names exposed to assistive technology. Change the widget state and verify the exposed state follows it. Trigger each relevant status update with a screen reader and listen for the announcement.

For modal behaviour, see [Modal](../patterns/layout-and-disclosure.md#modal).

## Table markup

- Check that `<th>` cells identify the applicable data cells. Use `scope` when the row or column association is ambiguous, or `id` and `headers` when the structure needs explicit mappings. (A31)
- If a table has a visible title, check that the title is associated with the table in markup, for example with `<caption>`. (A29, A31)
- In a table sorted by one column, put a button inside each sortable header cell. Set `aria-sort` on the active `<th>` and move it when another column becomes active. (A30)

Check: Navigate data cells with a screen reader and listen for the applicable headers. Sort with the keyboard and compare the announced direction with the resulting row order.

For table layout and row actions, see [Tables](../patterns/collections.md#tables).

## Focus

- If CSS removes the browser outline, give keyboard focus a replacement indicator, for example with `:focus-visible`. (A01, A22)
- Check positive `tabindex` and CSS reordering against the intended keyboard sequence. Use `tabindex="-1"` when a normally unfocusable element needs focus from a script without adding a Tab stop. (A01, A12, A21)
- Look for page-load `autofocus` or unconditional `.focus()` that can move the user past the start of the content or open the on-screen keyboard before they act. (synthesis)
- When a sticky header or footer covers focus or a fragment target, use a scroll offset such as `scroll-padding` on the relevant scroll container. (A05, synthesis)

Check: Tab forward and back with sticky elements visible. Activate any skip link and verify the next Tab continues from its destination. For a modal, check focus on open, while it is open and after it closes.

For criterion thresholds and exceptions, see [Keyboard and focus](wcag.md#keyboard-and-focus).

## Forms

- Associate a visible field label with its control by matching `for` to `id` or wrapping the control in the label. Check that clicking the label activates the intended checkbox or radio. (A09, A21)
- Group related radio buttons or checkboxes with `fieldset` and name the group with `legend` when its prompt supplies context the individual labels lack. (A09, A21)
- Pick `type` for the kind of value and `inputmode` to hint which on-screen keyboard helps enter it. For digit strings such as card numbers, use text with `inputmode="numeric"` so the control does not treat the value as a quantity. (A21)
- Use field-specific `autocomplete` tokens where applicable, such as `email` or `one-time-code`. Inspect paste handlers on credentials and codes, including split code inputs, to ensure they accept the complete pasted value. (A11, A21)
- With custom validation, convey a detected invalid value with `aria-invalid="true"`. Add the inline error ID to `aria-describedby` alongside any help text IDs the user still needs. If an error summary links to a field, check the link points to that field's ID. (A09, A26)
- For a React input controlled by state, check that `onChange` updates the state backing `value` or `checked` synchronously. For an input whose value the browser manages, set the initial value with `defaultValue` or `defaultChecked`. An input must not switch between the two modes. (DS33)

Check: Submit invalid data, follow an error link and correct the field. Click a choice label, test autofill and paste on the affected fields, and inspect the keyboard on a mobile browser when the input type or mode matters. For React inputs in scope, check that edits persist after rendering.

For when a validation error appears and where focus goes, see [Validation timing](../patterns/forms-and-errors.md#validation-timing) and [Error summary](../patterns/forms-and-errors.md#error-summary).

For which fields need their purpose exposed, see [1.3.5 Identify Input Purpose](wcag.md#135-identify-input-purpose-aa).

## Motion

- Offer a reduced or static presentation for non-essential motion. Check CSS under `@media (prefers-reduced-motion: reduce)` and script-driven motion under `matchMedia('(prefers-reduced-motion: reduce)')`. For motion triggered by interaction this is 2.3.3, AAA, so under an AA audit report it as an improvement. (A01, A23, A24)
- For auto-starting moving content that needs a pause, stop or hide control, wire that control to the running animation or media. Test the control with the keyboard. For looping motion, check again when the next cycle would have begun. (A01, A21, synthesis)
- Flag code that blocks input until a transition ends when the next action could safely run during it. (DS69, synthesis)

Check: Set the system or browser to prefer reduced motion, reload and trigger the affected interactions. Verify that decorative motion is gone or reduced and that changes such as expanded content are still apparent. Test pause separately with the default motion setting. Try the next supported action before a transition ends, for example closing a panel while it opens.

For when playback controls are required, see [2.2.2 Pause, Stop, Hide](wcag.md#222-pause-stop-hide-a).

## Images and media

- Give informative `img` elements alternatives that convey the information needed in context. Use `alt=""` for decoration or a picture redundant with adjacent text. If an image alone names a link or action, its text alternative gives the destination or action. (A25)
- For a chart image, use short `alt` text to identify it and place the detailed equivalent in reachable HTML, for example a description and a data table linked from the figure caption. (A15)
- Check that images have space reserved before loading, for example through `width` and `height` attributes that establish an aspect ratio on `img`. Otherwise a control can shift under the pointer as the image loads. (A21, synthesis)
- Check that timed captions are exposed as captions, for example with `<track kind="captions">`. Verify that any transcript or described version the media needs is reachable and that custom playback and caption controls are keyboard operable. (A01, A21)

Check: Inspect the accessible name of image links and controls. Open the long description from the figure. Where media is in scope, verify keyboard playback and compare captions against speech and meaningful sounds.

For what the long description should convey, see [Chart text alternatives](../patterns/collections.md#chart-text-alternatives).

## Viewport zoom

- Flag `user-scalable=no` or a valid `maximum-scale` below 2, such as `maximum-scale=1`, in the viewport `meta` tag. (A32)

Check: Pinch-zoom to at least 200% on a mobile browser.

For the criterion and exceptions, see [1.4.4 Resize Text](wcag.md#144-resize-text-aa).

## Hydration

- Hydration is how React attaches to server-rendered HTML. For a mismatch on the first browser render, check for render-time dates, locale or time-zone formatting, or branches that read browser-only APIs. Supply the same initial data or placeholder on both sides, then render any browser-specific content after hydration. (DS30)
- Limit `suppressHydrationWarning` to the element with an unavoidable text or attribute difference. It suppresses the warning one level deep, and React leaves mismatched text unpatched. (DS30)

Check: Load the server-rendered route directly in a browser with a different locale or time zone from the server. Look for hydration warnings and compare the initial render with the server HTML.

## Page language and direction

- Set `lang` on the root `html` element to the language of the rendered page, such as `zh-Hant` for Traditional Chinese. Use `lang` on passages in a different language so speech software can switch pronunciation. On a client-side locale change, update the root attribute when the new content renders. (A16, A21, synthesis)
- Set `dir="rtl"` on the root for a right-to-left document. Use `dir` on nested elements when their base direction differs. Wrap an inline value with unknown direction in `bdi`, or use `dir="auto"` on its existing wrapper, to keep neighbouring punctuation in the surrounding text's direction. (A16, A21)
- Put `translate="no"` on the element containing text that automatic translation must preserve verbatim, such as a command or product identifier. (A21)

Check: Open the same route in left-to-right and right-to-left locales, then switch locale without a full reload if the app supports it. Inspect the root attributes and render a mixed-direction name beside a number and punctuation. In a supported translation tool, check that the identifier stays intact while its surrounding sentence is translated.

For layout and icons, see [Right-to-left layout](../patterns/layout-and-disclosure.md#right-to-left-layout). For choosing a locale, see [Language switching](../patterns/navigation-and-search.md#language-switching).

## Localised formatting

- Check that display formatters such as `Intl.DateTimeFormat` and `Intl.NumberFormat` receive the intended locale, which selects conventions such as date order and decimal separators. (DS70)
- When a timestamp has a required display time zone, pass it as `timeZone` so formatting does not fall back to the runtime's zone. (DS70)
- For a monetary amount, pass its currency code as `currency` with `style: "currency"`. (DS70)

Check: Render the same date and amount in supported locales with different conventions. Test a timestamp near midnight in the intended time zone with the runtime set to a different zone. Verify the currency still matches the amount when the locale changes.
