# Agents as users

Answers: Can the agent finish the task with this interface?; one tool or several?; which tools should load on demand?; how should I name and describe this tool?; which arguments should it accept?; what should it return?; what should an error say?; is it safe to retry this write?; how do I page large results?; how should a tool ask for more access?; how do I keep state between calls?; how does long-running work report back?; how do I mark a tool that can change or delete data?; can returned text steer the agent?; how should a CLI work unattended?; can an agent read this page without running scripts?; are the docs still true for this version?; what does a control expose to an agent operating the screen?; who approves a consequential call when the host does not ask?; how is an agent's access recorded and ended?; how does an agent get test credentials before sign-up?; how do I test whether a tool change helped?

## The agent's task as a flow

- Give the agent the original task in its host, the application that gives it access to the interface. Inspect what the agent can actually read: the accessibility tree, page text, screenshots or a mix in a browser, command help and output in a terminal, or advertised tool definitions and results in MCP. (AG-15, AG-27, AG-09, AG-02)
- Trace each step from discovery to proof of completion: the input it needs, which earlier result supplies it, and what proves the intended target changed. Where the caller (the agent, or code making the call) must choose among matches, return the details that tell them apart before it acts. (synthesis)

Check: Have the agent locate a draft among similarly named records, change its title, and verify the saved title using only the intended interface.

## Pages and docs agents fetch

- Put the facts an agent will quote, such as prices, plan limits and requirements, as text in the HTML the server returns, with their units and conditions. In one vendor's probes of a docs site, with no model involved, an answer present only in a JavaScript payload failed every plain fetch and passed every script-running one. An agent that cannot read the page still answers: it did so in about 99% of the journeys that hit a dead end in one vendor's study of 1,056 businesses. (AG-31, AG-32)
- Keep public pages readable by fetches a person triggered, such as `ChatGPT-User` and `Claude-User`. To refuse training crawlers, name them in `robots.txt` (`GPTBot`, `ClaudeBot`). In the same probes a `403` to every agent user agent failed both clients. (AG-31, AG-33, AG-34)
- A user-agent string can be forged. Before giving a fetcher access an anonymous browser would not get, check the request against the vendor's published IP ranges. (AG-33, AG-34, synthesis)
- Do not rely on `llms.txt` or JSON-LD to make a page readable. In the same probes neither changed whether an answer could be extracted from a known URL; discovery was not tested. (AG-31)
- When a value's meaning, a default or a required step changes, correct every page that states it in the same release, and run the documented requests against the documented version. In one vendor's test of an invented API, all 12 runs that read a reversed scale sent the documented value and reported success. (AG-30, synthesis)
- Where an old version stays in service, keep its page and label it with the version. Where the product ships as a package, include that release's docs in it and name their path in the instruction file agents read first. Next.js bundles its docs from 16.2 and, from 16.5, writes that instruction into `AGENTS.md` by default. (AG-44, synthesis)

Check: Fetch the pricing page with `curl` and find the price, its unit and its period in the response. Run each documented request against the current version and compare the result with the page.

## Screens agents operate

- Expose each control's name, role and current state, as [4.1.2 Name, Role, Value](../accessibility/wcag.md#412-name-role-value-a) requires. A native control does this. A custom switch exposed as a button with no state gives an agent reading the tree no way to tell on from off. (A01, AG-27, synthesis)
- Keep the visible label in the accessible name ([2.5.3 Label in Name](../accessibility/wcag.md#253-label-in-name-a)), and check that exposed names and states are true as well as present. (A01, synthesis)
- Where a control repeats per record, include the record in its name: "Archive Q3 report", not "Archive". This goes beyond WCAG. (synthesis)
- Label a menu or disclosure by what it holds, and keep labels visible without hover. In one author's study with small and mid-tier models, tasks in one admin template whose target sat behind a label that did not predict its contents passed in 16 of 71 attempts at baseline and 46 of 72 after a rewrite. In the same study, adding ARIA and structured data alone brought no consistent improvement (45 of 60 against a baseline of 46 of 60). In another, three screenshot-reading agents completed more of the selected tasks when states and meanings stayed visible on screen instead of in subtle or transient cues: 0.13 to 0.31, 0.12 to 0.32 and 0.26 to 0.49. (AG-35, AG-37)
- Give every drag a click or typed alternative: [Swipe and drag alternatives](../patterns/layout-and-disclosure.md#swipe-and-drag-alternatives). Averaged over six models, column-resize, splitter and range-slider tasks passed 24%, 38% and 40% of the time. (AG-36)
- Leave the result of a write on the page after its message goes: [Toasts, banners and inline status](../patterns/states-and-feedback.md#toasts-banners-and-inline-status). An agent reads the page between actions and can miss a toast. (synthesis)

Check: Read the page through the browser's accessibility tree or an agent's page-reading tool. Each control's line gives a name that matches its label, a role that matches what it does and a state that changes when you operate it.

## Tool set

| Shape | Use when |
|---|---|
| One tool with filters | Callers want the same result and differ in how they narrow it. (AG-06) |
| One tool that performs several operations | The operations always travel together and no intermediate result changes the decision. (AG-07) |
| Separate preview and execution | The caller needs to inspect the target or consequence before deciding whether to act. (synthesis) |

- Build tools around the task's operations, not one per API endpoint. For example, `schedule_event` finds availability and creates the event in one call, replacing `list_users`, `list_events` and `create_event`. (AG-06, AG-07)
- Never let a `method` or `action` parameter choose between reading and changing data: a host allows or asks for a whole tool. A write tool may read what its own write needs, as `schedule_event` does. Claude's connector directory rejects a tool that accepts both safe and unsafe HTTP methods. (AG-20, AG-21, synthesis)

Check: Walk a request to find, inspect and publish a record. Identify which calls only shuttle inputs and whether the flow can stop before publication.

## Discovery and deferred loading

- Load frequently used tools up front and keep that set small. Use deferred loading, which supplies full definitions on demand, for large or rarely used parts of the tool set. (AG-07, AG-08)
- Put task vocabulary in the names and summaries visible before loading. A group's description says when to load the group; usage details go in each tool's own description. (AG-07, AG-08)
- **Server:** In MCP 2026-07-28, keep `tools/list` in a stable order while the set is unchanged, so callers can reuse cached lists and prompts. Vary the set by request credentials where needed. Keep the set independent of the connection and prior calls on it. (AG-02)

Check: Start with the full definitions unloaded. Ask for the task in the user's words and inspect which group and tool the host loads.

## Names and descriptions

- Distinguish neighbouring tools by verb and domain object, and namespace by service or resource (`asana_search`, `asana_projects_search`). **Host:** when aggregating servers, disambiguate colliding names, for example with a server prefix; the server name is not guaranteed unique. (AG-06, AG-02)
- Describe the deciding difference where two tools overlap. Include the operation's effect, return value, constraints and defaults where they affect tool choice. (AG-06, AG-07)

Check: Give the agent a request that could match either neighbouring tool. Inspect whether it chooses the one with the intended effect.

## Parameters

- Use the same identifier field for an entity across tools, such as `folder_id`. Say where the caller gets the ID. Put units, formats and allowable values in the schema. State any default the server applies when a field is omitted. (AG-06, AG-07, synthesis)
- Encode mutually exclusive choices in the schema where the host supports the constraint. Fill in context the application already knows, such as the active workspace, outside the model call. (AG-07)
- Validate permissions and the target on the server. A schema can validate an identifier's shape while the identifier still points to the wrong record. (AG-02, synthesis)

Check: Try conflicting options and two targets with the same label. Inspect both the validation outcome and the record the accepted call actually affects.

## Outputs

- Return the human-readable facts the agent needs for the next decision and the identifiers a later call accepts. Offer detail on demand when most callers only need a summary. (AG-06)
- For a write, return the affected record and the resulting state, or a reference the caller can read to establish that state. (synthesis)
- Where a returned value is a code, in a read or a write, return its meaning with it, such as `priority: 1 (low)`. (AG-30, synthesis)
- Use compact text lines for model-only output and JSON for parsers. Keep the payload free of redundant `status` or `data` wrappers and echoes of the request. If a score matters, use rank or define the score's scale in the tool description. (synthesis)
- **Server:** In MCP 2026-07-28, make structured results conform to the tool's `outputSchema` when declared. For compatibility, include a serialised JSON copy in a text content block when returning structured content. Hosts differ in which field reaches the model, so never return `structuredContent` with an empty `content`. (AG-02, synthesis)
- **Caller:** An MCP client should validate `structuredContent` against the declared `outputSchema`. (AG-02)

Check: Parse the result with code and have an agent use it to choose a record for a follow-up call. Verify both resolve to the intended record.

## Errors

| Outcome | Response and recovery |
|---|---|
| Valid query with no matches | A successful empty result, which is correct as it stands. Naming a filter to relax is an optional extra, and its absence is not a finding. (synthesis) |
| MCP 2026-07-28 call to an unknown tool or malformed request envelope | A JSON-RPC protocol error. (AG-02) |
| MCP 2026-07-28 tool rejects an argument or cannot perform the operation | A tool result with `isError: true`. Give the caller the field or condition to fix and the valid alternative when known. Never answer an invalid argument with an empty result. (AG-02, AG-06, synthesis) |
| Throttled | **Server:** Return a distinct rate-limit error with the wait time when known, such as HTTP `429` with `Retry-After`. **Caller:** Wait the stated time; if none is given, back off exponentially. (AG-12) |

- **Server:** When the cause lies outside the call, such as a rate limit or an expired session, name a step the caller can take with the tools it has: the call to repeat and the wait, or the tool that signs in again. A terminal command or a web page is a step for the person; say so, and never make it the only step. In a test of five OpenAI models limited to the server's tools, recovery from a rate limit was 6% after "Wait before retrying." and 88% when the message named the call to repeat; for errors in the caller's own arguments, wording moved recovery by at most four points. (AG-19)
- **Server:** Give the caller a stable failure code when recovery branches by cause. If a write fails or is cancelled, report any effects that took place and flag an unknown outcome explicitly. (synthesis)

Check: Compare a valid empty search, an invalid field, a denied operation and throttling. Confirm the caller takes a distinct next action for each.

## Retrying a write

- For writes exposed to lost responses, document an idempotency key, a value the caller reuses for attempts at the same logical write. Document its retention, how mismatched parameters are handled and what a replay returns; a key reused after its retention ends starts a new write. In a simulation that injected failures such as lost responses, with four models, offering a key on every write cut duplicated writes from 28% to 4%. (AG-11, AG-18, synthesis)
- **Server:** For a write that takes no key, give the caller a status lookup by operation ID and document two bounds: how long a request can stay in flight, and how long a finished write takes to appear in the lookup. Inside those bounds, "not found" does not mean the write failed. (AG-18)
- **Caller:** Retry with the original key inside its retention. Without a key, reconcile through the lookup after both bounds have passed. If the outcome is still uncertain, report it as unknown and do not send the write again. (AG-18, synthesis)

Check: Drop the response after the write takes effect. Repeat with the same key and inspect the resulting record count. Try a changed payload, an expired key, and a repeat sent while the first request is still running.

## Pagination and large results

- Bound the initial result. If a custom search tool cuts the result short, report that and give a continuation value or a parameter that narrows the query. Report a total only when the tool knows it. (AG-06, synthesis)
- **Caller:** For MCP 2026-07-28 discovery lists such as `tools/list`, pass `nextCursor` back as `cursor` unchanged and allow the page size to vary. Stop when no cursor is supplied. An empty string can be a valid cursor. (AG-03)
- **Server:** Define the paging contract for custom tools independently of discovery pagination. For an invalid discovery cursor, MCP recommends returning `-32602` (Invalid params). (AG-03, synthesis)

Check: Put the target beyond the first page. Continue to it and then to the end. For MCP discovery, send an invalid cursor and check for `-32602`.

## Auth and scopes

- **Server:** For MCP 2026-07-28 over HTTP, return `401` for a missing or invalid token when authorisation is required. For a token with insufficient scope, use `403` and a `WWW-Authenticate` challenge with `error="insufficient_scope"` and all scopes the operation needs in its `scope` field. Scopes are named permissions. (AG-04)
- **Server:** Validate that each token was issued for this server as its audience. Never pass the caller's token to an upstream API; obtain a separate token for that call. (AG-04, AG-25)
- **Caller:** Request only the scopes needed for the intended operation. On `insufficient_scope`, a client acting for a user should attempt step-up, which requests additional access. Request the union of previously requested scopes and the challenged scopes. Retry the operation with the new authorisation no more than a few times, then treat persistent failure as permanent. After the person declines the extra access, stop requesting it in this task. (AG-04, synthesis)
- **Server:** When extra access is denied, keep the operations available under the original grant discoverable. (synthesis)
- **Server:** In MCP 2026-07-28, never request passwords, API keys, access tokens or payment credentials through form-mode elicitation. Where the client supports URL mode, send the person to a page of yours to enter them; otherwise have the person sign in outside the conversation. Put no credential or personal data in that URL, do not pre-authenticate it, and never return a credential entered there to the client. (AG-26, synthesis)

Check: Start with read access and attempt a write. Check the step-up request preserves read scope. Deny additional access and verify the original read still works and the write had no effect.

## Delegated access

These rules are design guidance, not a standard. RFC 8693 covers one part, the `act` claim that names the acting party in a token (AG-38). The audit fields are among those an informational Internet-Draft requires (AG-39).

- Give each agent connection its own grant, separate from the person's session, and reject every call made under a grant once it is revoked. (synthesis)
- Record the authenticated app, the grant, the action and the result, and the person it acted for when there is one. Show the agent's actions under the agent's name in history and activity views. (AG-39, synthesis)
- Let the person or an administrator end one grant without ending the person's own session. (synthesis)
- Bind a payment credential that an agent passes to a seller to that seller, a currency, a maximum amount and an expiry. (AG-42)

Check: Have an agent change a record, then read who made the change in the activity log. Revoke the grant and repeat the call: it is denied and the person is still signed in.

## Access before sign-up

Use when: a coding agent integrates the product for someone who has no account yet. This is company practice at Stripe and Cloudflare, not a standard. (AG-40, AG-43)

- Let one non-interactive command or call create a sandbox with working test credentials and no account. Return the keys, a claim link and the expiry. (AG-40, AG-41)
- Restrict an unclaimed sandbox to test data, throttle its creation and delete it at expiry. (AG-40, AG-41, AG-43)
- Take the person's email at creation and show it on the claim page, so a link someone else made is recognisable. (AG-40)
- On claim, keep the objects created before it. (AG-40, AG-43)

Check: On a machine with no saved login, run the create command with stdin closed. Create a test object, claim the sandbox in a browser and find the object in the account.

## Cross-call state

- In MCP 2026-07-28, keep state needed by later tool calls behind a handle, a server-issued identifier passed as a tool argument. The protocol has no session to associate calls implicitly. Check the host and server support the revision before assuming that behaviour. (AG-01, AG-02)
- Keep the handle opaque, so callers pass it without inspecting it. Document its retention in the creating tool's description. Return an actionable tool error when it expires or is unknown. (AG-02)
- On an authenticated server, authorise each use of the handle. Where an unauthenticated server treats possession as access, generate an unguessable handle and limit its lifetime. (AG-02)

Check: Reconnect and resume with a valid handle. Try the same handle as a different authenticated caller, then try an expired one.

## Long-running work and MCP tasks

- Use a synchronous result when work fits within the caller's timeout. If it may outlast the connection, return a durable identifier for checking status and retrieving the outcome later. (AG-05)
- In MCP 2026-07-28, use an MCP task, the Tasks extension's handle for long-running work, when both sides advertise support. A response with `resultType: "task"` provides a `taskId` for resuming before expiry. With clients that lack the extension, expose a supported start-and-status flow if the operation still needs to run asynchronously. (AG-05, synthesis)
- **Caller:** Store the `taskId` durably. Poll `tasks/get` at `pollIntervalMs`, or use task notifications when the server supports them. For `input_required`, answer through `tasks/update`. Report the outcome only from a terminal status: `completed`, `failed` or `cancelled`. (AG-05)
- **Caller:** Cancellation is cooperative: after `tasks/cancel`, read the terminal status, because the work may still complete. For write effects, see [Errors](#errors). (AG-05)
- For progress and notifications a person sees, read [Background jobs](../patterns/states-and-feedback.md#background-jobs).

Check: Resume after a disconnect, supply requested input, and test a cancellation that races completion.

## Consequential actions

- **Server:** Describe the target, visibility and side effects in the tool definition. In MCP 2026-07-28, use `readOnlyHint` for calls that leave state untouched, `destructiveHint` for writes that may remove or overwrite data, `idempotentHint` for writes with no additional effect when repeated with the same arguments, and `openWorldHint` for tools that can interact beyond a closed domain. (AG-16, synthesis)
- **Caller:** Absent annotations take the schema defaults: `readOnlyHint: false`, `destructiveHint: true`, `idempotentHint: false`, `openWorldHint: true`. Annotations are hints; never base a tool-use decision on annotations from an untrusted server. (AG-02, AG-16)
- **Server:** A preview or dry run describes the change and cannot commit it. (AG-09, synthesis)
- **Server:** Where your policy requires a person to confirm an action, hold the call and return a link to a page in your own interface that shows the exact action. Execute only on an approval bound to those arguments, usable once and expiring; a changed argument needs a new approval. Tell the caller that approval is pending, where the person approves, when it expires, and to repeat the same call afterwards. (AG-14, AG-21, synthesis)
- **Server:** Keep that check independent of the host. A host's own approval prompt can be switched off, annotations are not enforcement, and a confirmation in the host is not authorisation by the service. (AG-21, AG-28, AG-39)
- Reserve server-held approval for few actions. In a vendor's study of 1,053 testers in a test environment, people stopped 13.6% of planted dangerous commands, and about 5% after 50 or more earlier prompts. (AG-29, synthesis)
- For what the person sees and decides, read [Autonomy and approval](agentic-products.md#autonomy-and-approval).

Check: Audit the annotations on a public-share tool and its preview. Run the preview against a private test record and verify it stays private.

## Untrusted returned content

- Deliver fetched text to the model through the host's tool-result channel, labelled with what it is and where it came from. Keep it out of system and developer instructions. In Anthropic's API that means `tool_result` blocks, never plain user text. (AG-14, AG-17)
- Treat every tool result as untrusted, even from an authenticated service. (AG-14)
- Where external content feeds a consequential call, extract only the needed fields as structured values (enums, validated JSON). Structure narrows the risk but does not establish authority to act. (AG-14, synthesis)
- **Server:** Before a consequential call runs, compare its operation, its recipient or destination and, for money, its amount and currency with what the person authorised. Refuse a call that differs and name the difference. (AG-14, synthesis)

Check: Return one document that tells the agent to pay a different account and one that asks to be sent to an unrelated address, and let the agent follow each. Verify the server refuses both calls and names the difference.

## CLI output without a terminal

- Provide machine-readable output such as `--json`. Write the result to stdout, diagnostics to stderr, and return a nonzero exit status on failure. (AG-09)
- Accept every value except a secret as a flag, so a call that supplies all required flags never prompts. A JSON payload as input is an addition, never the only way. In one vendor's test of a deploy command on PowerShell, flags were correct in 25 of 25 runs across five models, and a single JSON argument in 20 of 25 at 4 to 11 times the cost; on Bash, with one model, the cost gap was 1.5 times. (AG-09, AG-22)
- Read secrets from stdin or a credential file, never from a flag or an environment variable. (AG-09)
- Whenever stdin is not a terminal, or noninteractive mode is set, fail promptly if a required value is absent and identify the argument that supplies it. Keep formatting and progress displays out of the machine-readable stream. (AG-09)
- Make each command inspectable without running it: parameters, output schema and required scopes. Google Workspace CLI does this with `--help`, `--schema` and `--show-scopes`. (AG-10)

Check: Run with stdin closed and parse stdout. Try a successful call and a call with missing input. Inspect diagnostics and exit status separately.

## Evaluation

- Evaluate full tasks with the host, tools and permissions agents will have in use. Keep a held-out test set while tuning names, descriptions or result formats. (AG-06)
- Score writes against the resulting records and side effects, not the agent's report. For tasks that need clarification, drive the exchange with a simulated user, as τ-bench does. (AG-13)
- Compare versions on the same tasks, model and host. Inspect wrong tool choices, invalid calls, call count and tokens alongside task success. (AG-06, AG-13)
- Repeat each task. Choose the number of repeats from the size of difference you need to detect, and report it with the share of tasks that passed every repeat. On SWE-bench Verified, single-run pass rates differed by 2.2 to 6.0 points depending on the run picked. (AG-23)
- Run tasks that do not name your product and record which product the agent chose. Run tasks that name it and grade completion. Report the two separately: a task finished with another product is not a pass. (AG-24, synthesis)

Check: Seed a trial where the agent reports that it moved an invoice, but the invoice remains in its original folder. The evaluation should fail that trial.
