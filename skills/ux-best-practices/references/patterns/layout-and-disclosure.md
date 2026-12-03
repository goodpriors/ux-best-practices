# Layout and disclosure

Answers: modal, drawer or inline?; when is a tooltip enough?; tabs, accordion or read more?; does this flow need a stepper?; is a carousel acceptable here?; how should the layout change at narrow widths?; what can users do instead of swiping or dragging?; what should expand or mirror in translation?

## Modal, drawer or inline

| Pattern | Placement | Can the user keep working in the main view? |
|---|---|---|
| [Modal](#modal) | Dialog over the view | After dismissal. (DS05, A12) |
| [Drawer](#drawer) | Panel beside or over the view | Yes when non-modal. An overlay can still obscure needed content. (DS47) |
| [Bottom sheet](#bottom-sheet) | Panel at the bottom of the view | Yes with a non-modal sheet. (DS48, DS54) |
| [Inline](#inline) | Content within the main view | Yes while reading or using it. (DS05, synthesis) |

### Modal

Use when: The user needs to make a short, separate decision before continuing. (DS05)
Avoid when: Give an extended task its own page. Keep routine feedback in the view where it applies. (DS05)

Rules:
- Open from a user action by default. An imminent session timeout can justify interrupting without one. (DS05)
- Start focus on the first control that serves a short task. If that would skip context needed for the decision, start at the title or opening text. If the modal ends a step that is hard to undo, such as deleting data or paying, start on the least destructive control. (A12)
- Keep keyboard focus inside while the modal is open and prevent interaction with the content behind it. (A12)
- Provide a visible way to close and support Escape for a dismissible modal. (A12, DS06)
- If a decision is required, give the user explicit ways to accept or decline. Let a backdrop click dismiss the modal only when leaving without a decision is safe. (DS05, A12, synthesis)
- After dismissal, resume keyboard focus where the user opened the modal. If that control is gone or the modal result gives the user a specific next action, focus the control that lets them continue. (A12)

Example shape: Extend an expiring session or sign out.

Check: Open with the keyboard and inspect where focus lands. Tab in both directions, close and continue from the expected control. Try at narrow width with zoom and verify with a screen reader that the background is unavailable while open and reachable again after closing. (A12, DS06)

For the decision to interrupt for a destructive action, see [Destructive actions and confirmation](forms-and-errors.md#destructive-actions-and-confirmation).

### Drawer

Use when: Secondary details or a short related task need space of their own. (DS47)
Avoid when: Give prolonged work its own page or workspace. Keep multi-step work in a drawer short; Fluent caps it at two or three steps. (DS47)

Rules:
- Place the drawer beside the view when the user needs to consult or operate both. If the window cannot fit both, keep the needed context available within the narrow layout, for example by showing the selected item’s summary above the drawer controls. (DS47, synthesis)
- Keep the rest of the view operable and keyboard focus free to leave a non-modal drawer. If the drawer blocks the view, apply the [modal](#modal) behaviour. (DS47, A12)
- Give a temporary drawer a visible close control, which can be the same control used to open it if the control remains visible. (DS48, DS23, synthesis)
- Keep overlay drawers from stacking. (DS47)

Example shape: Inspect a selected item in a side drawer while continuing to browse the list.

Check: Open and close at the narrowest supported width. If the task needs both surfaces, complete it with the drawer open using pointer and keyboard. (DS47, synthesis)

### Bottom sheet

Use when: A short, contextual task or set of choices needs a separate surface in a compact view. A bottom sheet opens from the lower edge. (DS48, DS54, synthesis)

Rules:
- On Android Material, use a standard sheet if the user still needs to act in the main view, or a modal sheet when the choice needs their full attention. On mobile web, use the same decision to choose the sheet’s behaviour. (DS54, synthesis)
- For an iOS or iPadOS sheet, a view for a short task related to the current context, choose a non-modal sheet when its controls need to stay available as users work in the main view. (DS48)
- Apply [modal](#modal) behaviour to a sheet that blocks the main view. Provide a visible dismiss control for a temporary sheet that can also close by swiping. (A12, DS48, DS23, synthesis)

Example shape: Choose where to share an item without leaving its screen.

Check: Dismiss via the visible control. If the sheet stays open during the task, verify that the user can still reach the relevant part of the main view. (DS48, DS54, synthesis)

For controls near a screen edge, see [Safe areas for edge controls](#safe-areas-for-edge-controls).

### Inline

Use when: Users need a piece of information next to the control or content it qualifies. (DS05, synthesis)
Avoid when: Give a separate workspace to a longer task that would displace the current one. (DS47, synthesis)

Example shape: Put the scope of a change beside the control that applies it.

Check: Read the information while using the related control at a narrow width. Both should remain available in the same flow. (synthesis)

## Popovers and tooltips

| Pattern | What opens it | Can the user act inside it? |
|---|---|---|
| [Popover](#popover) | Activation of a control | Yes, for related actions. (DS49) |
| [Tooltip](#tooltip) | Hover or keyboard focus | Focus stays on the trigger. (A40) |

### Popover

Use when: Optional preview content or a few related actions need temporary space next to a control. (DS49)
Avoid when: Show a warning in an alert or an inline message in the view. In compact iOS or iPadOS views, use a sheet when the content needs more room. (DS49, synthesis)

Rules:
- Position the popover next to its trigger while keeping the trigger and the context needed to use it visible. Change sides if it would clip at the edge. (DS49, synthesis)
- Use one popover at a time. (DS49)
- Provide keyboard dismissal and a visible way to close when tapping outside is hard to discover. If the user can dismiss by tapping outside, preserve edits unless the user explicitly cancels. (DS49, synthesis)

Example shape: Open a few display choices beside a view control.

Check: Open from a trigger near the edge with keyboard and touch. Verify that controls inside are reachable, dismissal works and reopening retains edits when expected. (DS49, synthesis)

For menus that expose a hierarchy of destinations, see [Navigation models](navigation-and-search.md#navigation-models).

### Tooltip

Use when: Brief optional text can clarify a control that the user can already find and operate. (A40, synthesis)
Avoid when: Put instructions needed to finish the task inline. Use a popover for links or other controls. (A40, A41, synthesis)

Rules:
- Keep focus on the trigger. Leave the tooltip visible as the pointer moves from the trigger onto it and let the user dismiss it with Escape. (A40, A41)
- When touch or another input cannot reveal the tooltip, make any useful explanation available through visible text or a separate help control. (DS23, synthesis)

Example shape: Explain what an unfamiliar icon does when the user pauses on it.

Check: Reach it by hover and keyboard focus, move the pointer onto the text, then dismiss without moving focus. Try the control on touch. (A40, A41, DS23)

For WCAG 2.2 criterion 1.4.13, see [Content on Hover or Focus](../accessibility/wcag.md#1413-content-on-hover-or-focus-aa).

## Tabs and accordions

| Pattern | Content structure | What stays open |
|---|---|---|
| [Tabs](#tabs) | Peer views | One panel. (A42) |
| [Accordion](#accordion) | Related sections under stacked headings | Open panels can coexist. (DS50, A43) |
| [Read more](#read-more) | Optional detail attached to a summary | The summary and the detail it reveals. (DS52, A44) |

### Tabs

Use when: Users switch frequently between peer views within the same context. (A42, DS50)
Avoid when: Use visible sections or an accordion to support comparison. Use a stepper to indicate progress through a known sequence. (DS50, DS51, synthesis)

Rules:
- Make the selected tab visually distinct from a tab that only has keyboard focus. (synthesis)
- Let arrow keys move between tabs. Activate on focus only when the panel can appear without a noticeable wait. Otherwise activate with Enter or Space. (A42)
- Preserve local work when the user switches panels and returns. (synthesis)
- If translated labels or narrow widths make horizontal tabs hard to scan, use vertical tabs when users still need one panel at a time, or an accordion when sections should stay open together. (A42, DS50, A17, synthesis)

Example shape: Switch between a record’s details and its activity.

Check: Use the keyboard to reach a later tab, make a change there and switch away and back. Verify that the selected panel and the change are still identifiable. (A42, synthesis)

### Accordion

Use when: Different users need different parts of a page, and the headings are enough to choose which parts to open. (DS50, A43, synthesis)
Avoid when: Put content every user needs directly on the page. (DS50)

Rules:
- Keep panels independently open when users need to compare content across them. (DS50)
- Make open and closed states distinguishable on the heading control. (DS50, A43)
- Use headings or a separate page if the content would otherwise need nested accordions. (DS50)

Example shape: Open two policy sections to compare their exceptions.

Check: Scan the collapsed headings, then open the relevant panels with the keyboard and compare them without losing either panel. (DS50, A43)

## Read more

Use when: The page needs a small amount of detail that only some users will read. Read more expands that detail in place beneath the summary. (DS52, A44)
Avoid when: Keep information needed for the current decision visible. Give a standalone article its own link. (DS52, synthesis)

Rules:
- Write a summary that makes sense before the detail is opened. (synthesis)
- Name the extra content in the control if generic wording would leave several identical choices. (DS52)

Example shape: Summarise a data export and offer to show the included fields beneath it.

Check: Read the summary without expanding it. Then open the detail using the keyboard and confirm that the summary still gives the detail context. (DS52, A44, synthesis)

For expandable rows, see [Tables](collections.md#tables).

## Stepper

Use when: The user needs to see their position in a known sequence of named steps across several pages. (DS51)
Avoid when: For a flow whose answers change the total, show the current step without a fixed count. For work that can be done in any order, use a task list. Skip it for very short flows; USWDS uses it only for three or more steps. (DS51, synthesis)

Rules:
- Distinguish the current, completed and upcoming steps with text or an equivalent state cue as well as colour. (DS51)
- Name the steps by what happens in them. If showing the current position and total, count the named steps consistently across screens. (DS51, synthesis)
- Provide Back and Continue outside the stepper. Give the current screen its own heading. (DS51)

Example shape: Details, Evidence, Review.

Check: Move forward and back, including between screens in the same step. Check that the step and total still describe the route the user is on. (DS51, synthesis)

For validation, returning to earlier steps and reviewing answers, see [Multi-step forms and check answers](forms-and-errors.md#multi-step-forms-and-check-answers).

## Carousel

Use when: Optional items can be browsed individually in the space available. A carousel shows successive slides in that space. (A19, synthesis)
Avoid when: Use a list or grid when every item needs to be found or compared. (synthesis)

Rules:
- Keep previous and next controls visible and operable by keyboard and tap. Keep focus on the control when the slide changes. (A19, A18)
- Start with manual navigation. If slides rotate automatically, put the stop and start control before the rotating content in keyboard order. (A19, synthesis)
- Stop automatic rotation on hover and on keyboard focus. After focus enters, wait for the user to restart it. (A19)
- Keep controls in hidden slides out of the keyboard sequence and the screen reader reading order. (A19, synthesis)

Example shape: Browse optional photos using previous and next controls.

Check: Reach each slide by keyboard and by tapping without swiping. Move keyboard focus into a rotating carousel and verify it stays put until the user restarts rotation. (A19, A18)

For WCAG 2.2 criterion 2.2.2, see [Pause, Stop, Hide](../accessibility/wcag.md#222-pause-stop-hide-a).

## Responsive layout

- Base the number of panes on the usable window space. In an Android list-detail layout, show both panes on a wide window and keep the user’s current pane when there is room for only one. (DS10, synthesis)
- Carry open work into the new layout, including unsaved edits and the active destination when Android Material navigation changes between a bottom bar and a side rail. (DS10, DS11)
- On the web, reflow ordinary content at narrow widths and under zoom so users can read it without scrolling in both directions under WCAG 2.2 criterion 1.4.10. (A06)

Check: Start editing a record in a wide view. Narrow the window until the layout switches, including by rotation on a mobile device. Confirm the same record and edit are still open. Repeat with larger text or browser zoom and reach the primary action. (DS10, A06, synthesis)

See [Reflow](../accessibility/wcag.md#1410-reflow-aa) for web sizes and exceptions, [Native touch target units](../accessibility/wcag.md#native-touch-target-units) for platform sizing and [Tables](collections.md#tables) for narrow tables.

### Safe areas for edge controls

- In an edge-to-edge layout, keep custom controls pinned near an edge inside the safe area, the part of the window clear of display cutouts and system bars. Use the platform’s current safe area rather than fixed padding. (DS75, DS76, DS77)

Check: On a device or simulator with a display cutout, tap the edge controls in each supported orientation. Verify that the cutout and system bars leave each control fully visible and tappable. (DS10, DS75, DS76, DS77)

## Swipe and drag alternatives

- For a path-based swipe, which the interface recognises only if the pointer follows an expected direction or route, put a visible tap or click control for the same action where the swipe would happen. WCAG 2.2 criterion 2.5.1 covers pointer gestures. (DS23, A45, synthesis)
- For dragging, offer a way to achieve the same result with clicks or taps that do not require holding the pointer down. For example, select an item and then select its destination. WCAG 2.2 criterion 2.5.7 covers dragging movements. (A18)
- Make the alternative keyboard operable as well. A keyboard shortcut alone still leaves out users who use clicks or taps. (DS23, A18)

Check: Find and use the alternative with touch, mouse and keyboard. Compare the outcome with what the gesture produces. (DS23, A45, A18, synthesis)

For requirements and exceptions, see [Pointer Gestures](../accessibility/wcag.md#251-pointer-gestures-a) and [Dragging Movements](../accessibility/wcag.md#257-dragging-movements-aa).

## Translated text expansion

- Let labels and buttons grow or wrap. A short source label can grow proportionally much more than a paragraph, and a translation can take more width even with fewer characters. (A16, A17)
- Let a row grow in height as translated labels wrap. Where text needs more room, reflow adjacent actions without hiding them. (A16, A17, synthesis)

Check: Compare real translations at narrow widths and larger text sizes. Look for clipping, overlap and controls pushed out of reach. Include short labels and at least one script with different character widths. (A16, A17, synthesis)

## Right-to-left layout

- In a right-to-left interface, mirror reading order and the layout tied to it. Place controls that start the reading order at the right edge and mirror an arrow that means Back. (A16, DS53)
- Preserve the orientation of logos, universal marks and icons for physical objects whose meaning does not depend on reading direction. Keep arrows that indicate a physical direction pointing that way. (DS53)
- Keep an embedded phrase or value in its own reading direction. For example, a Latin product code inside an Arabic message stays left to right, with punctuation belonging to that value kept with it. (DS53, A46)

Check: Use an Arabic or Hebrew version and follow the navigation in both directions. Inspect an actual sentence containing a number, a Latin product code and surrounding punctuation. (DS53, A46, synthesis)

For page and mixed-text markup, see [Page language and direction](../accessibility/code-checks.md#page-language-and-direction). For the language selector, see [Language switching](navigation-and-search.md#language-switching).
