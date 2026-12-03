# Navigation and search

Answers: how should I group content so users can find it?; should I use a header, sidebar or bottom bar?; do I need breadcrumbs?; where should search look and what should it suggest?; how should product search work?; what should I show when nothing matches?; which filters and facets should I offer?; should I add a command palette?; does this control belong in settings?; how should users switch languages?

## Information architecture

Rules:

- Choose a primary way to group destinations based on what the user knows before they start. Group by task for users who know what they need to do, by object for users who know what they need to work on, or by time for users looking for events by date. Base the choice on where users first look in tree tests, where they choose a route through a text-only navigation hierarchy. (synthesis)
- Use categories for destinations users browse and tags for attributes that cut across those destinations. Give an item one canonical page and link to it from each relevant route. Merge tags that users treat as synonyms. (synthesis)
- Link to the next task or prerequisite from the page where the need arises. Add an index page listing destinations when users need to scan across branches. (synthesis)
- If a task needs a link to open a separate tab or window, tell the user before activation. (DS80)

Check: Give users a task without naming its destination. Trace mistaken first choices, backtracking and whether users can reach the same item from another plausible branch. Follow public cross-links while signed out, and in a single-page app confirm that browser Back restores both the source URL and its content. (synthesis)

For card sorting and tree testing, see [Choosing a method](../research.md#choosing-a-method).

## Navigation models

Rules:

| Pattern | Use when |
|---|---|
| Header links | The primary links fit in one row beside the site logo. Use a dropdown to preview links to pages within a section. Switch to a mega menu, a dropdown with grouped links, when a section's list grows too long to scan; USWDS keeps plain dropdowns to six links or fewer. (DS55) |
| Header with a More menu | Width varies and frequent destinations can stay visible while secondary ones move into overflow. Keep the visible links in the same order as space changes. (synthesis) |
| Sidebar | Users repeatedly switch among sections or projects in a work tool and the window can spare the width. Use a labelled sidebar when a compact rail, a narrow column of destinations, would leave unfamiliar icons unexplained. (synthesis) |
| Bottom bar or rail | For a small set of Android destinations, use a bottom bar when either window dimension is compact or a foldable is half-open in tabletop posture. Use a rail otherwise. (DS11) |
| Collapsed menu | Space cannot hold a usable set of visible links. Keep a separate route to a frequent task if opening the menu on every visit adds a step. (synthesis) |

- Open dropdowns on click, tap or keyboard activation. Hover alone fails on touch screens and is hard for some users; USWDS never opens on hover, and where hover also opens a submenu, delay its closing. (DS55, A50)
- Mark the current destination in the navigation that contains it. When it moves under More or Menu, keep its selected state inside that control and show the destination name on the page. (EC-03, synthesis)
- Keep navigation visible during scrolling when users repeatedly need it far down a page. Check that a sticky bar leaves space to work and cannot fully cover a control that receives keyboard focus under WCAG 2.2 SC 2.4.11. (A05, synthesis)
- In a retail catalogue, expose product categories in the first layer of the mobile menu. Give broad categories their own destination so customers can browse before committing to a subcategory. (EC-03)
- Show which navigation items open a submenu. When a parent item also links to a page, give its submenu a separate toggle. Keep a closed submenu closed when its toggle receives focus through Tab. (A50)
- When a submenu cannot fit beside its parent, expand its links below the parent within the same menu. (DS82, synthesis)

Check: Open a deep link, identify the active destination and switch to a sibling at wide and narrow widths. Open and dismiss any collapsed navigation by keyboard and touch. With keyboard and pointer, find a submenu toggle, open it, reach its links and close it. Repeat at a width where the links can only fit below the parent. (A50, DS82)

For in-page view switching, see [Tabs and accordions](layout-and-disclosure.md#tabs-and-accordions). For WCAG focus requirements, see [Keyboard and focus](../accessibility/wcag.md#keyboard-and-focus).

## Breadcrumbs

Use when: The user can arrive on a nested page from outside the site or from search and needs a route up through its parent sections. (DS56)

Avoid when: The main navigation already reveals the parent section or a sidebar shows the section hierarchy. Use Back to return to the previous view and a [stepper](layout-and-disclosure.md#stepper) to show progress through a flow. (DS56, synthesis)

Rules:

- Use the site's hierarchy even when the user took a different route. Link the ancestors and display the current page as text if the trail includes it. (DS56)
- If the full trail crowds a narrow view, retain a link to the immediate parent. (DS56)

Check: Open a nested page from an external link and from an internal search result. Confirm the same trail appears and the parent is reachable in both layouts.

## Search

Use when: Users can name what they need more readily than they can choose its category, or need to find a specific item in a large collection. (synthesis)

Rules:

- Give app-wide search one predictable entry point when finding content is central to the task. Add local search for a distinct collection or an open document, and name what each field searches. (DS29)
- If users can change the scope, identify the active scope alongside the search field or results. (DS29)
- Keep the submitted query editable and carry it forward when the user broadens the scope. (synthesis)
- Use the matching field or a short excerpt to explain why a result appeared when the title alone would leave the match unclear. Keep an exact identifier match ahead of approximate ones when an identifier is recognised. (synthesis)
- When returning from a result to the list, restore the query, filters and position so the user can continue comparing. (synthesis)

Check: Search for an exact identifier and an alternate term a user would say. Look for an item outside the active scope, then broaden the search. Open a result and go back.

For result ordering and list length, see [Sorting](collections.md#sorting) and [Pagination, load more and infinite scroll](collections.md#pagination-load-more-and-infinite-scroll).

### Suggestions

Use when: Likely queries can be drawn from a known set of names, titles or terms. (synthesis)

Rules:

- Distinguish suggestions that submit a query from suggestions that open a destination. Label category-scoped suggestions with the category they will search. (synthesis)
- In a search field with an editable combobox, an input with a pop-up list of possible values, let the user submit typed text. Use Enter to accept an actively selected suggestion. Let Escape dismiss the suggestions while retaining the typed query so users can revise it. (A20, synthesis)
- If showing recent queries, give users a way to clear them. Omit history where others could see sensitive queries. (DS29, synthesis)

Check: Type an unlisted query and submit it. Reopen suggestions, move through them with arrow keys, dismiss them with Escape and confirm the typed query is still editable.

For web markup, see [Semantics and ARIA](../accessibility/code-checks.md#semantics-and-aria).

### Product search

Rules:

- Test exact product names and model numbers, generic product types, attributes such as colour, use cases, abbreviations, compatibility needs, symptoms and non-product queries. Pick examples that occur in the catalogue and its help content. (EC-02)
- Resolve alternate names and likely typos to the product or category the customer meant. Match compatibility against known product relationships and show the matching model or specification on the result. (EC-02, synthesis)
- Return relevant help pages for searches about the store, such as returns or delivery. Offer a relevant category as a way to narrow a broad query while keeping matching products visible. (EC-02)
- In each supported catalogue language, test the names customers encounter in local product listings or reviews, including alternate names for the same product. (EC-02)

Check: Use a misspelt product name, a query for a compatible accessory and a return-policy query. Verify the intended product, compatible match and policy are each easy to recognise.

## No results

Use when: The query or applied filters completed successfully and returned no matches. (DS07)

Rules:

- Replace the results area with a no-match message. Keep the query, scope and applied filters visible so the user can identify what to change. (DS07, EC-14, synthesis)
- Offer the fastest plausible recovery for the cause, such as clearing restrictive filters, widening the scope or trying a suggested spelling. Label suggestions and related items as alternatives. (DS07, synthesis)
- When a no-results status appears in place without moving focus, make it available to assistive technology under WCAG 2.2 SC 4.1.3. (A14)

Check: Produce no matches with an unfamiliar query, then with a restrictive filter combination. Confirm the message and recovery fit each cause. Trigger a failed request separately and confirm it shows a service error.

For a collection with no content, see [Empty](states-and-feedback.md#empty). For failed requests, see [Service errors](forms-and-errors.md#service-errors).

## Filters and facets

Use when: Users can rule out items by attributes the collection reliably records. A facet groups filter values under one attribute, such as the available values for Size. (DS29, synthesis)

Rules:

- Turn shared attributes that users combine across product types, such as size or colour, into facets so users can revise those choices within the same list. (EC-03)
- Show applied filters beside the results, including filters inherited from an entry link. Allow users to remove each filter there or clear all filters while retaining the query. (EC-14, synthesis)
- For alternatives within a facet, match any selected value. Across independent facets, require every selected attribute. Use different logic where the task calls for it, such as finding records with all selected tags, and name that behaviour in the control. (synthesis)
- If showing counts, make each count reflect what selecting its value would return under the other active constraints. Keep an applied value visible and removable when it yields no matches. If an unavailable value is useful for orientation, keep it visible and explain how to make it available. (synthesis)
- Apply changes immediately when updates are fast and users can continue selecting in place. Offer an Apply action when users need to batch several changes or each update is costly. Make pending choices distinguishable from applied filters. When the panel covers the list and a count is available before applying, show the pending result count on the Apply action. (synthesis)

Check: Select alternatives within one facet and combine them with another facet. Confirm results match any selected value within a facet and satisfy every active facet. On a narrow screen, confirm users can see and remove applied filters without reopening the filter panel.

## Command palette

Use when: Users repeat commands or jump between destinations often enough to benefit from one searchable control that opens from the keyboard. (DS27)

Avoid when: Users mainly need to find content. Give that task a search field with a scope that matches their intent. (DS29, synthesis)

Rules:

- Offer a visible way to open the palette alongside the shortcut. Keep commands available in the relevant menus or views. (synthesis)
- Check shortcut conflicts in the supported browser, operating system and text editor. (DS27)
- Show the scope that controls suggestions and give users a way to change it. Distinguish results that navigate from commands that change something. (DS27, synthesis)
- Let users dismiss the palette without executing the highlighted command. Return focus to the starting control if the palette closes in place. (DS27, synthesis)

Check: From inside an editor, open the palette, find a destination and change the scope. Reopen it, highlight a command and dismiss it. Confirm the command did not run and typing can resume.

## In-context controls and settings

Rules:

| Put the control in | Use when |
|---|---|
| Current task | It affects the current work, such as the display density of the table the user is reading. (DS22) |
| App settings | It changes future behaviour across the app, such as the default view across projects. (DS22, synthesis) |
| System settings | The platform owns the preference. In Apple apps, honour system-wide preferences such as scrolling or accessibility accommodations. Keep those controls in system settings. (DS22) |

- If a control can set a preference at more than one scope, label the scope where the user makes the change, such as “This project” or “Default for new projects”. (synthesis)

Check: Change a local option, open a different project and revisit the original. Confirm the change persisted only within the scope the control stated.

For sending users to system settings after a denial, see [After denial](permissions-and-privacy.md#after-denial). For choosing defaults, see [Defaults and personalisation](onboarding.md#defaults-and-personalisation).

## Language switching

Rules:

- Make the language choice visible from every page that has an alternate version. Write each destination language in its own language and script so users can recognise it from an unfamiliar starting language. (A16)
- Switch to the equivalent page and retain the user's work where the translated flow supports it. If the page has no equivalent, identify the available destination before sending the user there. (synthesis)
- Keep language distinct from country or region when each choice controls different behaviour. (synthesis)
- On first entry to a page with equivalent translations, use the browser's declared language preferences in order if the URL and the user's choices leave the language open. If none match, serve the site's default language or offer a language choice. Keep inferred location out of that decision. (A47, A51)
- Carry an explicit language choice through subsequent pages that are available in that language. (A47)

Check: Open a deep link in a language you cannot read and switch to a familiar one. Navigate onward and confirm the chosen language persists. Try a page with no translated equivalent.

See [Translated text expansion](layout-and-disclosure.md#translated-text-expansion), [Right-to-left layout](layout-and-disclosure.md#right-to-left-layout), [Page language and direction](../accessibility/code-checks.md#page-language-and-direction) and [Names, addresses and dates across locales](forms-and-errors.md#names-addresses-and-dates-across-locales).
