# UX best practices for coding agents

A skill that gives your coding agent 170+ UX patterns, with the rules, what to check and the sources behind them. It reviews an app, designs a flow, or fixes the interface code.

![A failed save that wipes the form, beside one that keeps the work](assets/failed-save.gif)

## Install

```sh
npx skills add goodpriors/ux-best-practices
```

Then ask your agent:

> Review the UX of this project: walk the main user flows in the code and give me a short audit report, with the fixes to make first.

## What you get back

One row from an audit of [Conduit](https://github.com/gothinkster/react-redux-realworld-example-app), an open-source demo app:

| Where | Finding | Change | Verify | Severity |
|---|---|---|---|---|
| Post comment, `CommentInput.js:26`, `reducers/article.js:22` | Text clears before the response. Failure sets comments to `null`, hiding the thread. | Clear on success only, keep existing comments on error, use `ListErrors`, and disable Post while pending. | Force a 422: text and thread remain, error appears. | S3, confirmed |

That audit reported 12 findings. Each was checked against the code, and all 12 were real.

## What it covers

- **Apps:** forms and errors, loading and empty states, navigation and search, lists and tables, layout, onboarding, sign-in, permissions, checkout and payments
- **Accessibility:** WCAG 2.2 AA, criterion by criterion, with checks for web code
- **AI features:** approval, run states, takeover, recovery
- **Agent experience:** the tools, CLIs, APIs and MCP servers agents call, and the pages they read
- **Research:** which method to use, sample size, what the evidence can show

Rules cite one of 276 sources, including W3C, GOV.UK, Apple, Nielsen Norman Group and Baymard Institute, or are marked as synthesis. Your agent reads only the section the task needs.

## More to ask

- "Use the ux-best-practices skill. Is a modal or a drawer better here?"
- "Run the app and walk the sign-up journey. Show me where people get stuck."
- "Check this MCP server's tool names, outputs and errors."
- "Fix the form errors in this file."

## Licence

[MIT](LICENSE)
