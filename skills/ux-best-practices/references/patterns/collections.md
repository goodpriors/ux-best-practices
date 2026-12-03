# Collections

Answers: should this be a table, list or cards?; how should a table behave on a narrow screen?; how should sorting, selection and bulk actions work?; should I paginate, use load more or use infinite scroll?; how many items should load by default?; what belongs on the dashboard and what should users drill into?; what text does this chart need?

## Tables, lists and cards

| Pattern | Use when |
|---|---|
| Table | The user compares the same fields across records or finds a record by scanning a column. (DS09, synthesis) |
| List | The user scans item names or reads items in sequence, with enough context to recognise each item in its row. (DS36, synthesis) |
| Cards | Each item needs a preview, such as an image or summary, to help the user choose which detail to open. (DS36) |

Check: Give the user a representative lookup or comparison. Watch whether they need to open items to get the fields that decide the task.

## Tables

Rules:

- Keep the record identifier and the fields used to compare records visible by default. Move occasional detail into an expanded row or a record page. (DS09, synthesis)
- Make rows taller when cells hold two lines of content or when users tap adjacent controls on a touch screen. (DS09, synthesis)
- Put a row's actions directly in the row when there are only a few, and group the rest in a row menu. Keep the action that dominates the task in the row. Carbon's threshold for a menu is three actions. (DS09, synthesis)
- Keep the row menu trigger visible on touch screens, where hover cannot reveal it. (DS09)
- Reserve the table toolbar for actions on the whole collection, such as export or table settings. (DS09)
- On a narrow screen, show a summary per record when lookup is the task. Preserve the tabular layout in a scrollable region when column alignment is needed for comparison and let the surrounding page reflow (WCAG 1.4.10). (A06, synthesis)
- Give each expandable row a dedicated button that shows whether its details are open, separate from the controls for selecting or opening the record. (DS09, A44)
- Keep expansion tied to the record through sorting. When users compare details across records, let them keep several rows expanded at once. (DS72, synthesis)

Check: Compare records at narrow width and with zoom. Check that the user can still pair values with their column and record. Reach the intended row action with both keyboard and touch. Expand a row and sort so it moves. Check that its details follow it and stay open when another row is expanded if the task requires comparison.

For table markup and sort announcements, see [Table markup](../accessibility/code-checks.md#table-markup).  
For WCAG, see [1.3.1 Info and Relationships](../accessibility/wcag.md#131-info-and-relationships-a) and [1.4.10 Reflow](../accessibility/wcag.md#1410-reflow-aa).

## Lists and cards

Rules:

- When item names repeat or look alike, show in each row the field that tells them apart, such as date or author. (synthesis)
- In a card, let the preview stand on its own and provide a path to the details. Move text or imagery shared by the whole collection outside the individual cards. (DS36)

Check: Scan the list or cards at narrow width. Check that wrapping leaves each item's identifying detail and destination apparent.

## Selection and bulk actions

Use when: The user needs to apply the same action to several records. A bulk action applies to the current selection. (DS09)

Rules:

- Give selecting and opening a record separate controls. (synthesis)
- Show the bulk actions and the selected count as soon as the user selects the first record, and keep them in view while the user selects more. Carbon swaps the table toolbar for a batch action bar above the rows. (DS09, synthesis)
- Let the user leave bulk selection in one step, such as Cancel or clearing every selection. (DS09)
- Label select-all with its scope. If the user can select every matching record beyond the current page, make that a separate action from selecting the current page. (synthesis)
- Keep selection tied to record identity through sorting and page changes. If a filter change clears selection, say so. If selection persists, show how many selected records are outside the current results. (synthesis)
- For range selection, define the anchor, the record a range starts from, such as the last record selected on its own. Extend from it to the new endpoint in the current displayed order. (A49, DS71, synthesis)

Check: Select records on different pages, sort, then apply a filter that hides one selected record. Compare the displayed count and scope against the records the bulk action would affect. Where range selection is supported, extend a selection before and after sorting with the supported keyboard and pointer inputs. Check which records fall between the anchor and the endpoint.

For destructive bulk actions, see [Destructive actions and confirmation](forms-and-errors.md#destructive-actions-and-confirmation).

## Sorting

Use when: Ordering the collection by a field helps the user locate or compare items. (DS09, DS24)

Rules:

- Sort by value when users look for the highest or lowest values, and by category name when they look for a particular category. (DS24, synthesis)
- In a table, put the sort control in the column heading. Show the active field and its direction at all times, not only on hover. (DS09)
- Sort the full result set before dividing it into pages. Resolve ties in a stable order so equally ranked records keep predictable positions while the data stays the same. (synthesis)

Check: Sort a collection with ties across a page boundary. Confirm the order continues across pages and the control reveals both the active field and direction.

## Pagination, load more and infinite scroll

| Pattern | Use when |
|---|---|
| Pagination | Users look for a specific item in an ordered list, need a page they can return to, or usually need only the first few pages, and a single page would load too slowly. (DS37, DS74) |
| Load more | Users browse or scan rather than look for one item, such as news, events or filterable search results. (DS74) |
| Infinite scroll | The user browses an open-ended feed, a list that loads another batch as they approach the end. (A38, synthesis) |

Rules:

- **Pagination.** Mark the current page. When the last page is known, keep the first and last pages reachable and collapse skipped ranges with an ellipsis. Give each page its own URL on the web. (DS37, synthesis)
- **Page size.** In a work table, offer a page-size control when tasks vary between scanning a few items and working through many records. (DS09, synthesis)
- **Load more.** Append after existing items without resetting the reading position. After activation, give the user a way to continue from the first new item. (synthesis)
- **Collection progress.** When the total is reliable, show how many items are displayed out of the total beside the load more control. Update the count after each successful batch. (DS74, synthesis)
- **Product lists.** Baymard's testing favours load more combined with lazy loading, which fetches items as they near the viewport. (EC-04)
- **Infinite scroll.** Automatic loading can keep keyboard users from reaching what follows the feed, and GOV.UK advises against it for that reason. (DS37) If you use it, let screen readers read into new items in reading mode and give a documented way out of the feed, such as Ctrl+End to jump past it and Ctrl+Home to jump before it. (A38)
- **Return from detail.** Restore the page or loaded items and the user's place in the collection when they return from an item. (synthesis)

Check: Continue through multiple batches with keyboard and a screen reader, open an item and return, then reach the controls after the collection. Where progress is shown, verify that the displayed count reaches the total on the final batch.

For narrowing a collection, see [Search](navigation-and-search.md#search) and [Filters and facets](navigation-and-search.md#filters-and-facets).  
For a search or filter with no matches, see [No results](navigation-and-search.md#no-results).  
For an empty collection, see [Empty](states-and-feedback.md#empty).

### Items loaded by default

Rules:

- Set the initial batch size by testing whether it gives users enough items to judge the range before the next loading step. Test the cost to load and scan that batch on the device used for the task. (EC-04, synthesis)
- Use Baymard's product-list ranges as starting points for the initial batch. On desktop, start with 100 to 150 products when users choose by image or 50 to 100 when they compare specifications. On mobile, start with 15 to 30. (EC-04)
- For ranked product search, end the initial batch before a sharp drop in relevance if the relevance scores show one. (EC-04)

Check: Compare candidate batch sizes on a representative device. Observe whether the user sees enough variety to keep looking and can scan without losing their place.

## Dashboards

Use when: The user needs an overview to monitor a situation and decide what to investigate. (DS24)

Rules:

- Lead with metrics the user acts on. Give each metric its unit and time window, plus the target or baseline when the decision depends on it. (DS24, synthesis)
- For comparisons, use the same metric definition and comparable time windows. If the current window is incomplete, compare it with the equivalent elapsed part of the earlier window or mark it as partial and show the dates. (DS24, synthesis)
- Offer drill-down, a path from a summary to its supporting records or breakdown. Open the detail with the time window and filters that produced the summary. (DS24, synthesis)
- When users' recurring tasks need different layouts, ship a usable default and let them edit it from a visible Edit control. Keep their saved layout on return and offer a way back to the default. (DS73, synthesis)
- For layout changes that use dragging, offer equivalent controls that work by keyboard and by click or tap, such as a Move menu for rearranging panels (WCAG 2.5.7 for the pointer alternative). (A18)

Check: Follow a changed metric to its detail. Verify that the records account for the number and that the comparison is still valid partway through the reporting window. Where layout editing is available, try the drag alternatives by keyboard and by click or tap. Save the layout, reopen the dashboard and return to the default.

## Chart text alternatives

Rules:

- Give an informative chart a short text alternative that identifies what it shows (WCAG 1.1.1). (A01, A15)
- For a complex chart, give the user a discoverable fuller description of the findings the chart conveys, such as a trend or an exception. Include scales and values where the task depends on them. Use a labelled data table when the user needs exact lookups. (A15)
- If the user changes the displayed series or time window, update the alternative to match the chart they now have. (synthesis)

Check: With the chart hidden, use the alternative to answer the same trend or value question. Repeat after changing the chart's time window.

For text alternatives in markup, see [Images and media](../accessibility/code-checks.md#images-and-media).  
For WCAG 1.1.1, see [Non-text Content](../accessibility/wcag.md#111-non-text-content-a).
