# WCAG 2.2 AA

Answers: what does WCAG 2.2 AA require here?; how do I test this criterion?; which exceptions count?; is a 24 CSS px gap required?; does keyboard support satisfy the dragging criterion?; is this threshold AA, AAA or native platform guidance?

## Scope and baseline

- Use WCAG 2.2 AA for web content unless the requester specifies another target. Label AAA criteria as improvements unless the requester requires them. (synthesis)
- This file covers the criteria that decide most audits, not all of AA. A conformance claim needs every applicable A and AA criterion (or a conforming alternate version), on full pages and every page of a complete process: use section 5 of the standard for that. (A01)
- WCAG 3 is an incomplete draft and will not replace WCAG 2 for years. Do not audit against it. (A02)
- 4.1.1 Parsing is removed in WCAG 2.2. Report it only when the requester's target is WCAG 2.0 or 2.1. (A01)

For testing with users, see [Moderated sessions and assistive technology](../research.md#moderated-sessions-and-assistive-technology).

## Keyboard and focus

### 2.1.1 Keyboard, A

Requires: The user can operate all functionality through a keyboard interface without precisely timed keystrokes. (A01)
Check: Complete the task without a pointer, including initial activation, changes within composite controls and secondary actions. (synthesis)
Exceptions: The underlying function itself depends on the path of movement, as in freehand drawing. A path-dependent implementation of an endpoint-based action provides no exemption. (A01)

### 2.1.2 No Keyboard Trap, A

Requires: The user can move focus away from any component they reached by keyboard using only the keyboard. Give instructions if leaving takes more than standard exit keys. (A01)
Check: Enter and leave embedded widgets and overlays by keyboard. Focus may stay inside an open modal if the user can dismiss or complete it by keyboard and continue. (A35)

For modal behaviour, see [Modal, drawer or inline](../patterns/layout-and-disclosure.md#modal-drawer-or-inline).

### 2.1.4 Character Key Shortcuts, A

Requires: For a shortcut made solely from printable characters, let the user turn it off or remap it to include a non-printable key such as Ctrl, or enable it only while its component has focus. (A01)
Check: Try a bare letter shortcut with focus outside its component. If it fires, verify that turning it off or remapping it prevents that activation. (A01, synthesis)

### 2.4.3 Focus Order, A

Requires: When sequential navigation affects meaning or operation, focus follows an order that preserves both. (A01)
Check: Tab forward and back through the task, including after controls appear or disappear. Judge whether the sequence preserves context and operation. Several sequences can meet the criterion. (A36)

### 2.4.7 Focus Visible, AA

Requires: Each keyboard-operable interface has a mode in which the user can see the keyboard focus indicator. (A01)
Check: Navigate by keyboard and identify which component has focus at each stop. For contrast of the cue, apply [1.4.11](#1411-non-text-contrast-aa). (A01)
AAA: 2.4.13 Focus Appearance adds an indicator area at least as large as a 2 CSS px perimeter of the component, with 3:1 contrast between the same pixels focused and unfocused. Browser-default indicators are exempt. (A01)

### 2.4.11 Focus Not Obscured (Minimum), AA

Requires: When a component receives keyboard focus, author-created content leaves at least part of the component visible. (A01, A05)
Check: Tab in both directions with sticky headers, banners and floating panels present, including at narrow widths. Inspect the component itself and apply 2.4.7 separately to its indicator. (A01, A05)
Exceptions: Use initial positions for content the user can reposition. An overlay the user opened may cover the component if the user can reveal it while keeping keyboard focus there. (A01, A05)
AAA: 2.4.12 keeps the entire focused component clear of author-created content. (A01)

## Pointer input

### 2.5.1 Pointer Gestures, A

Requires: For functionality that uses several simultaneous points of contact or requires a specific pointer path, offer a way to do it with one pointer and no prescribed path. (A01)
Check: Try the same function with a single mouse pointer or finger and with no prescribed trajectory. (A01)
Exceptions: The gesture is essential to the function. Gestures handled by the browser or assistive technology itself fall outside this criterion. (A01)

### 2.5.2 Pointer Cancellation, A

Requires: For a function operated with one pointer, at least one holds: nothing runs on press; it completes on release and can be aborted before or undone after; or release reverses the press. (A01)
Check: Press, move outside the target and release. The action should not run; if it ran, it can be undone. (A01, synthesis)
Exceptions: Completion on press is essential, as when emulating a keyboard key. (A01)

### 2.5.7 Dragging Movements, AA

Requires: Anything operated by dragging in web content also works with one pointer without holding it down through movement. (A01, A18)
Check: Complete the same operation with taps or clicks only, such as choosing an item's new position from a menu. A keyboard alternative does not satisfy 2.5.7; it covers [2.1.1](#211-keyboard-a). (A01, A18)
Exceptions: Dragging is essential to the function, or the browser supplies the behaviour and the author leaves it unchanged. (A01, A18)

For alternatives in the interface, see [Swipe and drag alternatives](../patterns/layout-and-disclosure.md#swipe-and-drag-alternatives).

## Target size

### 2.5.8 Target Size (Minimum), AA

Requires: Each pointer target, the area that accepts a click or tap, can contain a 24 × 24 CSS px square aligned with the page axes, unless an exception applies. (A01, A04)
Check: Measure the hit area in the browser, including padding that responds to input. For a smaller target, apply the spacing test below to its hit area and neighbours. (A04)
Exceptions:

- Spacing: A 24 CSS px circle centred on the bounding box of each undersized target intersects no other target and no other undersized target's circle. There is no fixed 24 CSS px gap; the gap needed depends on the targets' sizes. (A01, A04)
- Equivalent: Another control on the same page does the same thing and meets this criterion. (A01, A04)
- Inline: The target is in a sentence, or its size is constrained by the line height of non-target text. (A01, A04)
- Browser control: The browser sets the target size and the author leaves it unchanged. (A01, A04)
- Essential: The target's presentation is essential or legally required for the information it conveys. (A01, A04)

AAA: 2.5.5 uses 44 × 44 CSS px, with exceptions for equivalent targets, inline text, unmodified browser sizes and essential presentation. Spacing alone cannot satisfy it. (A01)

### Native touch target units

- Apple advises a hit area of at least 44 × 44 pt; Android advises at least 48 × 48 dp for touch. These are platform guidance, not WCAG levels. (DS12, DS34)
- Report native controls in iOS points (pt) or Android density-independent pixels (dp), and web targets in CSS px. Never convert one to another to claim a pass. (synthesis)

Check: Measure the hit area in the platform's layout inspector. (synthesis)

## Colour and contrast

### 1.4.1 Use of Color, A

Requires: Where colour communicates information, signals an action, prompts a response or distinguishes a visual element, the difference must also be visible without relying on hue. Shape or wording can supply that cue. Lightness can distinguish two colours at 3:1 or higher if users can recover the meaning without identifying a particular hue. (A01, A34)
Check: Verify that required fields, validation errors, selected items, links and chart series still have a visible cue if the user cannot tell the hues apart. (synthesis)

### 1.4.3 Contrast (Minimum), AA

Requires: Text and images of text reach 4.5:1 against their background. For large text the threshold is 3:1. Large means at least 18 pt (24 CSS px) or 14 pt bold (about 18.7 CSS px), at 1 pt = 1.333 CSS px, or the equivalent size for Chinese, Japanese and Korean fonts. (A01, A07)
Check: Use the rendered foreground and background colours from the styles, including opacity and backgrounds under the text. Test placeholders and text over images. Do not round the ratio: 4.499:1 fails 4.5:1. (A07)
Exceptions: Text in a logo or brand name, an inactive control, pure decoration, content hidden from everyone, or a picture with substantial other visual content has no minimum under this criterion. (A01, A07)
AAA: 1.4.6 raises the thresholds to 7:1 for ordinary text and 4.5:1 for large text, with the same exceptions. (A01)

### 1.4.11 Non-text Contrast, AA

Requires: Visual information needed to identify a control, its state or the meaning of a graphic reaches 3:1 against adjacent colours. (A01, A08)
Check: Locate the cue a user actually needs, such as a checkbox tick or a focus ring. Measure against the colours touching the cue in the current state. A border is optional if another cue identifies the control. (A08)
Exceptions: Inactive controls, control appearances the browser supplies and the author leaves unchanged, and graphics whose particular presentation is essential to the information. (A01, A08)

## Reflow, zoom and spacing

### 1.3.4 Orientation, AA

Requires: Users can view and operate the content in both portrait and landscape. (A01)
Check: Rotate the device and use the affected controls in both orientations. (synthesis)
Exceptions: A particular orientation is essential to the function or information. (A01)

### 1.4.4 Resize Text, AA

Requires: Text can reach 200% of its original size without assistive technology and without losing content or functionality. (A01)
Check: Use the browser's resizing or zoom controls to enlarge text through 200%. Check for clipping, overlaps and actions hidden by responsive layout changes. For the separate viewport test, apply [1.4.10](#1410-reflow-aa). (A01, synthesis)
Exceptions: Captions and images of text. (A01)

### 1.4.10 Reflow, AA

Requires: Preserve information and functionality with scrolling along only the intended axis at a viewport width of 320 CSS px for vertically scrolling content, or a viewport height of 256 CSS px for horizontally scrolling content. (A01, A06)
Check: Use the target viewport dimension, or 400% browser zoom from a viewport 1280 CSS px wide or 1024 CSS px high, respectively. Complete the task at that size and look for inaccessible controls or two-dimensional scrolling. (A06)
Exceptions: A region may scroll both ways when its layout needs two dimensions for meaning or operation, as with a map or data table. Check the surrounding page and the content of individual table cells separately. (A01, A06)

### 1.4.12 Text Spacing, AA

Requires: Where markup supports text spacing overrides, content and functionality survive setting all applicable properties together. (A01)
Check: Without changing other styles, set line height, spacing after paragraphs, letter spacing and word spacing to 1.5, 2, 0.12 and 0.16 times the font size. Look for clipping, overlap and lost controls. The criterion tests these values as a user override; the design need not use them. (A01)
Exceptions: Skip properties the language and script do not use. (A01)

### 1.4.13 Content on Hover or Focus, AA

Requires: When hover or focus reveals extra content that hides again on loss of hover or focus, the content is dismissible, hoverable and persistent. (A01)

- Dismissible: The user can close the content without moving the pointer or keyboard focus. (A01)
- Hoverable: If the pointer triggers the content, the user can move it onto the content and keep it visible. (A01)
- Persistent: The content stays visible until hover or focus ends, the user closes it, or the information no longer applies. (A01)

Check: Trigger it by hover and keyboard focus where supported. Move the pointer from the trigger to the content, wait, then try dismissal without moving focus or the pointer. (A01)
Exceptions: An input error message or content that neither covers nor replaces other content can omit in-place dismissal. Browser-controlled presentation the author leaves unchanged is exempt. (A01)

For choosing the pattern, see [Popovers and tooltips](../patterns/layout-and-disclosure.md#popovers-and-tooltips).

## Content and control semantics

### 1.1.1 Non-text Content, A

Requires: Provide a text alternative that serves the purpose of non-text content. For a graphical control, the name conveys the action or purpose. (A01)
Check: Inspect the exposed alternative in context. For a diagram, the alternative gives the information the task needs. (A01, synthesis)
Exceptions: Pure decoration, formatting and invisible content can be ignored by assistive technology. Time-based media, sensory experiences and tests that would be invalid as text need at least descriptive identification. A CAPTCHA needs a text equivalent that identifies its purpose and alternative challenges that use different senses. (A01)

For image markup, see [Images and media](code-checks.md#images-and-media). For charts, see [Chart text alternatives](../patterns/collections.md#chart-text-alternatives).

### 1.2.2 Captions (Prerecorded), A

Requires: Provide captions for prerecorded audio in synchronised media such as a video with sound. (A01)
Check: Play the media with captions and check timing, dialogue and meaningful sounds. (A01, synthesis)
Exceptions: The media presents an alternative to existing text and is labelled as such. (A01)

### 1.3.1 Info and Relationships, A

Requires: Information, structure and relationships conveyed by presentation are available as text or exposed in a way software can read. (A01)
Check: Navigate by headings and inspect what identifies form groups and data cells when read with assistive technology. Compare the relationships available there with those shown visually. (A01, A09)

### 2.4.1 Bypass Blocks, A

Requires: Give users a way to skip content blocks that recur across pages. (A01)
Check: On pages that share a navigation block, verify that a bypass mechanism reaches the content beyond it. (A01, synthesis)

### 2.4.2 Page Titled, A

Requires: Each page has a title that describes its topic or purpose. (A01)
Check: Read the browser tab title after navigation, including after a client-side route change. (A01, synthesis)

### 2.4.4 Link Purpose (In Context), A

Requires: A user can determine what a link does from its text alone or with context software can associate with the link. (A01)
Check: Read repeated links with their associated context and verify that each has enough information to tell its destination or action. (A01)
Exceptions: The purpose would be ambiguous to users generally. (A01)

### 2.4.6 Headings and Labels, AA

Requires: Headings and labels that are provided describe the corresponding topic or purpose. (A01)
Check: Compare headings and labels with the content and controls they introduce, including when encountered in a screen reader's headings list or during form navigation. (synthesis)

### 2.5.3 Label in Name, A

Requires: If a control has a visible label with text or an image of text, the accessible name, the text software uses to identify the control, contains the visible wording. (A01)
Check: Inspect the accessible name of the control. Try its visible wording with voice input if available. (A01, synthesis)

### 3.1.1 Language of Page, A

Requires: Software can determine each page's default human language. (A01)
Check: Compare the language exposed to assistive technology with the page's primary text, including after navigation to a different locale. (A01, synthesis)

For markup, see [Page language and direction](code-checks.md#page-language-and-direction).

### 3.1.2 Language of Parts, AA

Requires: Software can determine the language of each passage or phrase that differs from the page language. (A01)
Check: Inspect quotations, names of other-language content and language switcher entries for their own language setting. (A01, synthesis)
Exceptions: Proper names, technical terms, words of indeterminate language, and words that have become part of the surrounding text's language. (A01)

For markup, see [Page language and direction](code-checks.md#page-language-and-direction).

### 4.1.2 Name, Role, Value, A

Requires: Software can determine each control's accessible name and role (its type), read and change states, properties and values the user can set, and receive notification of changes. (A01)
Check: Inspect exposed controls in the browser's accessibility tree, its view of what assistive technology can read. Operate custom controls and verify that their exposed information updates. (A01, synthesis)

For markup checks, see [Semantics and ARIA](code-checks.md#semantics-and-aria).

### 4.1.3 Status Messages, AA

Requires: In markup, roles or properties let assistive technology present status messages without moving focus. A status message reports a result, progress, waiting or an error without changing the user's context. (A01, A14)
Check: With a screen reader, trigger an update such as a save result or a search result count. Listen for the message and its context while focus stays on the current control. If the busy message simply disappears when the action finishes, verify that the screen reader announces completion. (A14)
Exceptions: An error dialog that takes focus is a change of context. Checking the expanded state of a control belongs to [4.1.2](#412-name-role-value-a). (A14)

For status placement and timing, see [Toasts, banners and inline status](../patterns/states-and-feedback.md#toasts-banners-and-inline-status).

## Forms

### 3.2.2 On Input, A

Requires: Changing a control's setting triggers an automatic change of context, such as navigation or moving focus, only if the user was told what would happen before using it. (A01)
Check: Change selections or field values and identify any automatic navigation, focus jump or comparable context change. Verify any advance notice. (A01, synthesis)

### 3.2.6 Consistent Help, A

Requires: Help that repeats across a set of pages keeps its order relative to the other content. This covers contact details, ways to reach a human, self-help and automated contact, including direct links to them. (A01)
Check: Compare the order of help in the page's reading order across pages at the same breakpoint. (A01)
Exceptions: The user initiates the change, for example by zooming or rotating the device. (A01)

### 1.3.5 Identify Input Purpose, AA

Requires: When a field collects information about the user for a purpose listed in WCAG and the technology supports identifying that purpose, expose the purpose so software can read it. (A01)
Check: Inspect the purpose supplied to the browser for fields such as a name or billing address. Verify that the purpose matches whose information each field collects. (A01, synthesis)

### 3.3.1 Error Identification, A

Requires: When the interface detects an input error automatically, identify the affected item and describe the error in text. (A01)
Check: Submit missing and invalid data. Verify that the text identifies the field and describes what is invalid or missing. (A01)

### 3.3.2 Labels or Instructions, A

Requires: Provide labels or instructions where the user has to enter information. (A01)
Check: Before submission, verify that the user can determine what each field expects, including any required format or value that is otherwise unclear. (A01, A09)

### 3.3.3 Error Suggestion, AA

Requires: When the interface detects an input error automatically and knows a correction, give the user a suggestion. (A01)
Check: Trigger a validation error with a known remedy and verify that the user can find the next valid action. (A01)
Exceptions: A suggestion would undermine the security or purpose of the content. (A01)

### 3.3.4 Error Prevention (Legal, Financial, Data), AA

Requires: For submissions that create legal commitments or financial transactions, change or delete stored data the user controls, or submit test answers, offer at least one safeguard. The submission can be reversed, data is checked for errors and can be corrected, or the user can review, correct and confirm the submission before it takes effect. (A01)
Check: Complete the applicable flow and use the safeguard to recover from an incorrect submission or prevent it. (synthesis)

### 3.3.7 Redundant Entry, A

Requires: When a process asks again for information the user already supplied or received in that process, fill it in or let the user select it. (A01)
Check: Follow the complete process, including any handoff. At each repeat request, verify that the earlier value is available to reuse. (A01, synthesis)
Exceptions: Re-entry is essential, the information is needed to secure the content, or the earlier information is no longer valid. (A01)

For patterns beyond criterion checks, see [Forms and errors](../patterns/forms-and-errors.md#fields-and-labels).

### Cognitive accessibility guidance

- At a step that depends on earlier context, show the information the user needs for the current decision. This is W3C guidance, not a WCAG criterion. (A10)

Check: Start at that step and identify what the user would still have to remember from an earlier screen to proceed. (synthesis)

## Authentication

### 3.3.8 Accessible Authentication (Minimum), AA

Requires: At each authentication step, requiring recall, manual transcription, puzzle solving or another cognitive function test is allowed only under one of the exceptions below. (A01, A11)
Check: Test sign-in, additional factors, recovery and challenges that appear after failed attempts. If relying on assistance, verify that password managers can fill credentials and that a pasted one-time code works in full, including across segmented fields. (A11)
Exceptions: Provide one of the following at the step with the test. (A01)

- An alternative method that requires no cognitive function test. (A01)
- A mechanism that helps the user complete the test. (A01)
- Recognition of objects. (A01)
- Identification of non-text content the user supplied to the site. (A01)

Under 3.3.9 Accessible Authentication (Enhanced), AAA, only the alternative method and assistance options apply. (A01)

Scope: This criterion applies to authentication of existing users. For new account creation, allowing paste and password managers is guidance. (A11)
Guidance: Offer an alternative method or assistance before relying on recognition of objects or personal content, which can still block some users. (A11)

For choosing sign-in methods, see [Sign-up, sign-in and passkeys](../patterns/accounts.md#sign-up-sign-in-and-passkeys).

## Time limits and motion

### 2.2.1 Timing Adjustable, A

Requires: For each time limit imposed by the content, provide at least one of these options unless an exception applies. (A01)

- Before the timer starts, let the user turn it off. (A01)
- Before the timer starts, offer an adjustable range that reaches at least 10 times the default duration. (A01)
- Warn before expiry, allow at least 20 seconds to extend with a simple action, and permit at least 10 extensions. (A01)

Check: Use the offered option through to completion on each timed flow, and answer any extension prompt before expiry. (A01)
Exceptions: A real-time event needs the limit and has no alternative, extending the limit would invalidate an activity where timing is essential, or the time limit exceeds 20 hours. (A01)

### 2.2.2 Pause, Stop, Hide, A

Requires: When movement, blinking or scrolling starts automatically alongside other content and lasts more than 5 seconds, the user can pause, stop or hide it. Auto-updating content that starts automatically alongside other content has no 5-second allowance: the user can pause, stop or hide it, or control how often it updates. (A01)
Check: Observe rotating content and updates while using nearby controls. Verify that the user can control both kinds of change where they occur. (A01)
Exceptions: The movement or update is essential to the activity. (A01)

### 2.3.1 Three Flashes or Below Threshold, A

Requires: Every part of a page either flashes at most 3 times in any 1-second period or remains below the general flash and red flash thresholds in WCAG. (A01)
Check: Include embedded media. When something flashes more than 3 times a second, measure it against the standard's general and red flash definitions. (A01)
AAA: 2.3.3 Animation from Interactions lets the user turn off motion triggered by interaction, unless it is essential. (A01)

For implementation, see [Motion](code-checks.md#motion).
