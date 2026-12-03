# Research and validation

Answers: which research method should I use?; how many people should I recruit?; how do I write a hypothesis I can test?; what can I tell from a screenshot, analytics, an interview or a test?; how do I run a moderated session or test with assistive technology?

## Choosing a method

| Decision | Method | What to look for |
|---|---|---|
| Which task or need is worth designing for? | Interview people about real examples, not how things should happen. (RE-10) Observe the task where it happens when workarounds or handoffs matter. Use support requests to find cases to investigate. (synthesis) | What triggered the task, what people used and where they needed help. (RE-10, synthesis) |
| How should content be grouped? | Card sort: people group labelled content items. | Candidate groups and disagreement about where an item belongs. (RE-11) |
| Do people know where to look? | Tree test: people find an item in a text-only hierarchy. Test on a running build instead when page layout or search might change the path. | Paths taken and destinations chosen, free of cues from the interface. (RE-11, synthesis) |
| Where does a flow break down? | Moderated usability test on a realistic task. | The step where people stall, take an unintended path or need help. (RE-07) |
| How often does an outcome occur? | Analytics if the outcome is reliably logged; otherwise a quantitative usability study with a defined task and sample. | A rate or time estimate for the measured population and conditions. (RE-05, synthesis) |
| Did the change improve the outcome? | Randomised A/B test: assign eligible users or groups to the current design or the change. | An estimate of the effect for the population and conditions tested. (RE-12) |

Check: Name the decision, the evidence that would change it and the people or traffic the method needs. (RE-09, synthesis)

## Sample size

- **Find usability barriers.** For public services, GOV.UK expects 4 to 8 participants per round for usability tests, contextual research and interviews. When findings are unclear, run another round rather than enlarging one, so you can adjust what you test or whom you recruit. For a broad audience, include disabled people and people who need support in every round. (RE-09)
- **Understand experiences.** Recruit for differences likely to change the answer, such as task experience, digital skills or accessibility needs. Analyse interviews as you go, and keep recruiting while new interviews still change the explanation or a relevant group is missing. (RE-04)
- **Estimate a metric.** Set the confidence level and margin of error (the half-width of the interval around the estimate). NN/g's figures for a binary metric such as success rate at a 15% margin: 39 participants at 95% confidence, 28 at 90%. A continuous measure such as task time also needs its expected variability, from comparable data or a pilot. Size each group that needs its own estimate. (RE-05)
- **Detect an effect.** Before an A/B test, run a power calculation for the smallest change worth acting on, using the baseline rate or variability, the tolerated false-positive rate, the desired chance of detecting the change and the unit you randomise, such as a person or account. The calculation sets the number of units the change actually reaches: enlarge the allocation when most eligible traffic never meets it. (RE-12)

Check: For qualitative work, record planned coverage and what would warrant another round. For quantitative work, record the calculation inputs and the resulting sample. (RE-04, RE-05, RE-12)

## Writing a testable hypothesis

- Name the people, task and starting condition. Predict the observable behaviour the change should affect and state the comparison. Split a complex change into simple ones, each with its own hypothesis. (RE-12)
- Write a plausible competing explanation and an observation that would tell the two apart. (synthesis)
- Before an A/B test, specify the unit that receives each variant and the metric that tests the prediction. For a rate, define success, who is in the denominator and how long they have to succeed. Name any groups you will analyse separately; comparisons added after seeing results are exploratory. (RE-12, synthesis)
- Set the smallest improvement that would change the decision. Pick guardrail metrics, measures that must stay within agreed limits while the task outcome improves, such as duplicate submissions or lost work. When the hypothesis is about completing a task, clicks and time on page are supporting measures only. (RE-12, synthesis)
- Example shape: First-time applicants with a saved draft will submit without help more often when the resume action is on the dashboard, compared with the current dashboard. If people in both versions find the draft and then stall at document upload, investigate the upload step. (synthesis)

Check: Name a result that would count against the prediction and one that would leave the decision open. (RE-12, synthesis)

## What each kind of evidence can show

| Evidence | Supports | Needs separate evidence |
|---|---|---|
| Screenshot | Content and controls visible in one state, their relative prominence and visible target size. | A running build for the clickable area, focus movement, announcements and changes after an action. (synthesis) |
| Code or DOM (the browser's representation of the page) | How a control gets its name, which elements it references and which code handles input. | A running build with representative data for what happens when a person activates the control in their browser or assistive technology. (synthesis) |
| Interactive prototype | Behaviour of the paths and states it implements. | A running build for production integrations and real response times. (RE-03, synthesis) |
| Logs and analytics | Sequences and frequencies of recorded events for the measured population. | An instrumentation check for which attempts enter the denominator; observation or interviews for why people stop; a controlled comparison for the effect of a change. (RE-12, synthesis) |
| Interviews | People's accounts of what happened, what mattered and their workarounds. | Task observation for performance; a sample designed for prevalence. (RE-10, RE-04) |
| Usability tests | How participants attempted the task and what stopped or helped them in the tested conditions. | A quantitative study for prevalence beyond the sample; a separate measure for preference. (RE-05, RE-07, synthesis) |
| Expert or agent walkthrough (audit report) | Observed interface behaviour and risks flagged against heuristics or criteria. | Evidence from people for task performance, how often barriers occur and overall usability. (RE-06, synthesis) |
| Simulated participants | Candidate questions and hypotheses to check with people. | Observations or accounts from people for any claim about their behaviour or needs. (RE-06) |

Check: For each conclusion, name the supporting observation and the scope of the evidence. (synthesis)

## Moderated sessions and assistive technology

For AI features people use, see [Testing oversight](agents/agentic-products.md#testing-oversight). For tools that agents call, see [Evaluation](agents/agent-users.md#evaluation).

### Moderated usability testing

- Recruit actual or likely users of the service. A moderator watches them attempt tasks and can probe what happened. (RE-07)
- Give a believable situation and the outcome the participant needs. Leave the answer and hints to the route out of the prompt, including the interface's own labels where they would point the way. (RE-07, synthesis)
- Set the starting state and endpoint in advance. A static mock-up can answer a wording question; a question about a transition or recovery needs those paths working with realistic data. Pilot the tasks before the sessions. (RE-03, RE-07)
- Prefer the participant's own data and documents when the build can process them and you can keep them secure. Otherwise give them a character to play, with dummy data and mock documents in that character's name. (RE-07)
- Ask the participant to think aloud and stay quiet while they work. If they get completely stuck, note it, then help them back on track. (RE-07)
- Score whether the participant reached the endpoint without help. Note where they stopped, asked for help or made an error that blocked the task. (RE-07, synthesis)

Check: The session record gives the participant's setup, the task and starting state, the evidence for completion and any help the moderator gave. Before reporting a delay as a finding, identify the action or wait that took the time. (RE-07, synthesis)

### Testing with assistive technology

- Recruit people who use the relevant assistive technology for comparable tasks, such as screen magnification, a screen reader or speech input. Match their experience to the audience: novice users for a public service, advanced users for a specialist work tool. (A48)
- Let participants use their own device, browser, assistive technology and settings; setups such as trained speech recognition are hard to replicate. Arrange any support they need to join. (RE-07)
- Before the task, check the participant can open the running build and start the flow with their setup. (synthesis)
- When exploring barriers, use think-aloud with more moderator interaction, record errors rather than time on task, and aim tasks at the areas suspected of barriers. (A48)
- At a barrier, record the step, the input, what the interface showed or announced and any workaround. The cause can be the code, the browser, the assistive technology, the participant's familiarity with it, or a usability problem for everyone: reproduce it with the same setup before attributing it. (A48, synthesis)
- Report the tasks, participants and setups covered. Do not generalise from one or two participants to everyone with a similar disability. Evaluate WCAG conformance separately. (A48)

Check: Replay a reported barrier from the recorded setup and task step, or state which detail prevents replay. (A48, synthesis)

For what each criterion requires and how to check it, see [WCAG 2.2 AA](accessibility/wcag.md).
