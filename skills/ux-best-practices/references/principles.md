# Principles

Answers: which law of UX applies here?; does this law set a limit?; how do I use the usability heuristics?; what is making this task mentally demanding?; should I keep the familiar interaction or try a new one?; is this psychology claim sound enough to cite?

## Laws of UX

A law names a suspected cause and predicts an observable change in the task. Rate severity from what happens to the task, never from the law. (synthesis)

### Fitts's law

Says: In aimed movement, a smaller or more distant target takes longer to hit. (L13)

Apply: Give a frequent action a large hit area close to where the pointer or finger starts. Space it apart from actions that are costly to trigger by mistake. (L09)

Misuse: The law sets no minimum target size. (L13)

For web requirements and exceptions, see [Target size](accessibility/wcag.md#target-size).

### Hick's law

Says: In choice-reaction experiments, responses slow as the number of equally likely alternatives grows. (L14)

Apply: Where the user must decide between plausible options, remove decisions the task does not require. (L10) When the user already knows what they want, the cost is finding it, not choosing, and the law does not apply. (synthesis)

Misuse: A choice-reaction result gives no menu cap. Compare the whole task before trading a visible choice for an extra step. (L14, synthesis)

### Miller's law

Says: People can recall only a limited amount immediately after seeing or hearing it. (L11, L15)

Misuse: Seven plus or minus two came from immediate memory and absolute judgement tasks. A menu relies on recognition, so it needs no memorising and the number caps no items, columns or steps. A menu cut short to meet it can leave labels too abstract. (L15, H02)

For a detail needed at a later step, see [Working memory](#working-memory).

### Tesler's law

Says: Some complexity belongs to the task and has to be handled by the system or the user. (L03, L41)

Apply: Where users repeatedly work out a value the system can derive reliably, let the system derive it. (L03) Keep its assumptions visible and correctable where they change the outcome. (synthesis)

Misuse: Automation can hide a decision only the user can make. Keep that decision explicit. (synthesis)

### Occam's razor

Says: Of two designs that meet the same needs, prefer the simpler. (L07, L32)

Apply: Remove a step or element when the task still succeeds without it. (L32)

Misuse: Fewer visible controls can mean more effort when users must open each option to compare them. (synthesis)

### Postel's law

Says: Accept equivalent forms of an input and pass the value on in one consistent form. (L12)

Apply: Normalise a variant when its meaning is clear and the change preserves it. (A10, L12)

Misuse: Guessing the meaning of ambiguous input can silently change the user's intent. (synthesis)

For field behaviour, see [Names, addresses and dates across locales](patterns/forms-and-errors.md#names-addresses-and-dates-across-locales).

### Peak-end rule

Says: In experiments on unpleasant experiences, the worst moment and the ending shaped how people judged the whole episode afterwards, more than its length. (L16, L36)

Apply: At the most stressful step, show what is happening and how to recover if it fails. At the end, show the outcome and the next step. (L05, synthesis)

Misuse: Most cold-water participants chose to repeat the longer trial because it ended milder. (L16) A pleasant ending can lift ratings while the total friction stays the same: measure the whole flow. (synthesis)

### Aesthetic-usability effect

Says: In a simulated cash machine study, the screen's visual appeal, not its actual usability, drove how usable participants rated it after use. (L17, L18)

Apply: Judge a visual redesign by observed completion and mistakes, recorded alongside ratings. (synthesis)

Misuse: High ease ratings for a polished design do not show it is usable. (L17, L18)

### Choice overload

Says: A larger selection can lead fewer people to choose at all. Experiments found this for purchases and optional assignments. (L19, L20)

Apply: When users defer a decision because options are hard to compare, show the differences that matter side by side. (L19, H02)

Misuse: The experiments give no maximum number of options. Check that a shorter list keeps every choice the user needs. (L20, synthesis)

### Doherty threshold

Says: Doherty and Thadani's 1982 IBM paper argued that responses well under the then-standard 2 seconds raised users' productivity. Laws of UX states the threshold as 400 ms. (L24, L25)

Apply: Acknowledge an action promptly, especially a repeated one. When the work takes longer, show receipt and completion as separate states. (L24, synthesis)

Misuse: 400 ms is no universal deadline for finishing an operation. (L25, synthesis) Laws of UX also suggests progress bars whatever their accuracy and delays added to raise perceived value; both misstate what the system is doing. (L24, synthesis)

For handling the wait, see [Loading and progress](patterns/states-and-feedback.md#loading-and-progress).

### Goal-gradient effect

Says: In the loyalty programmes studied, people acted faster as they neared a reward. (L26, L27)

Apply: For a long task the user chose to finish, show what remains, based on the work already done. (L26, synthesis)

Misuse: Illusory progress works: a 12-stamp coffee card with 2 bonus stamps already filled was completed faster than a plain 10-stamp card. (L27) Show bonus credit apart from completed work, with the remaining requirement visible. (synthesis)

For position in a multi-step flow, see [Stepper](patterns/layout-and-disclosure.md#stepper). For offers and rewards, see [Honest persuasion](patterns/commerce.md#honest-persuasion).

### Serial position effect

Says: In immediate free recall, people remembered more words from the start and end of a list than from its middle. (L39, L40)

Apply: Put a point the user must remember at the start or end of a sequence that will disappear. (synthesis)

Misuse: Recall of a list that disappears says nothing about where the user will look for a control in a list that stays visible. (L40, synthesis)

### Von Restorff effect

Says: An item that differs from its neighbours is better remembered. (L42, L43)

Apply: Give the key action or instruction a distinct treatment among its peers, such as a different shape or weight. (L42)

Misuse: When several items compete for emphasis, the key one is missed. Use a cue that does not rely on colour alone or on motion. (L42)

For the web criterion, see [1.4.1 Use of Color, A](accessibility/wcag.md#141-use-of-color-a).

### Zeigarnik effect

Says: The original experiments found better recall of interrupted tasks. A 2025 meta-analysis found no memory advantage, but a general tendency to resume them. (L47, L48)

Apply: On return to an interrupted task, show where the user left off. (A10)

Misuse: Interrupting a task or leaving it deliberately unfinished gives no dependable memory benefit. (L48)

### Flow as focused involvement

Says: Studies of absorbing activities found deep concentration when the activity let people use their skills on a clear challenge. (L51, L52)

Apply: For sustained work, give feedback at the point of action so the user need not check another view. (L51, synthesis) In a practice exercise, match the challenge to the user's current skill. (L51)

Misuse: Time spent in an interface does not show focused involvement. A routine task succeeds by ending quickly. (synthesis)

### Pareto principle

Says: A small share of causes can account for much of an outcome. (L35)

Apply: With reliable task data, rank causes of recurring friction by measured contribution before choosing where to investigate. (L35, synthesis)

Misuse: 80/20 is not a split to assume; measure it. Weigh the impact of rare failures before ranking fixes by frequency. (synthesis)

## Usability heuristics

Use Nielsen's heuristics as inspection prompts. (H01)

| Heuristic | What to inspect |
|---|---|
| Visibility of system status | After an action, can the user tell work in progress from a completed outcome? (H01) |
| Match between the system and the real world | Where must the user translate an internal name or process into the terms or order of their task? (H01) |
| User control and freedom | After entering the wrong branch, can the user get back to the task? (H01) |
| Consistency and standards | Does a familiar control do something different here from elsewhere in the product or platform? (H01) |
| Error prevention | Where could a plausible slip or misunderstanding cause an expensive mistake? (H01) |
| Recognition rather than recall | What value or instruction must the user remember from another step? (H01) |
| Flexibility and efficiency of use | Can a frequent user skip repeated work while a first-time user still finds the standard path? (H01) |
| Aesthetic and minimalist design | Which competing element hides the information needed for the current decision? (H01) |
| Help users recognise, diagnose and recover from errors | Where the task fails, can the user tell what happened and how to continue? (H01) |
| Help and documentation | Can the user find the relevant steps where they get stuck? (H01) |

Check: Walk a real task, including a plausible wrong turn. Record the step, the observed behaviour and the consequence for the task. Mark any consequence you inferred. (synthesis)

For status feedback, see [Choosing the states](patterns/states-and-feedback.md#choosing-the-states). For recovery, see [Validation and service errors](patterns/forms-and-errors.md#validation-and-service-errors) and [Undo](patterns/forms-and-errors.md#undo).

## Cognitive load

Says: Cognitive load is the mental effort a task demands. Intrinsic load comes from the task itself; extraneous load comes from what the interface adds without helping the task. (L22)

Apply: At each pause, backtrack or reread, name what the user had to remember, infer, compare or re-enter. (synthesis)

Misuse: Removing effort can undermine learning when the reasoning is the skill the user came to practise. (L23, synthesis)

Check: Compare designs on the same task, counting the steps where the user has to reconstruct information to continue. (synthesis)

### Chunking

Says: People handle several details as one unit once they see how they relate. (L15, L21)

Apply: Group details by the question they answer for the user, under a heading that predicts the contents. (L21, synthesis)

Misuse: Equal-sized batches can separate details the user needs together. A visual boundary alone does not say what the items share. (synthesis)

Related: sections and labels in [Information architecture](patterns/navigation-and-search.md#information-architecture); secondary detail in [Tabs and accordions](patterns/layout-and-disclosure.md#tabs-and-accordions); forms in [Multi-step forms and check answers](patterns/forms-and-errors.md#multi-step-forms-and-check-answers); collections in [Pagination, load more and infinite scroll](patterns/collections.md#pagination-load-more-and-infinite-scroll).

### Working memory

Says: Working memory holds information briefly while a person uses it to understand or reason. (L44, L45)

Apply: Where a later decision depends on an earlier value, show that value at the decision step. (L44, A10)

### Selective attention

Says: People can focus on one stream of information and miss details in a competing one, as experiments with simultaneous speech showed. (L37, L38)

Apply: Put a warning that matters to the current decision where the user is already looking to make it. (L37, synthesis)

Misuse: Persistent emphasis on routine content competes with the warning the user needs now. (L37)

## Familiar vs novel

### Jakob's law

Says: People bring expectations from other products to similar tasks. (L28, L29)

Apply: Start with the platform or domain convention the intended users already know. Ask where they would look and what they expect to happen. (L01, H01) When redesigning a familiar interface, consider letting existing users switch back for a period. (L28)

Misuse: A convention popular in another domain can still be new to these users. Splitting a familiar expert form into extra steps can slow repeated work even where it helps first-time users. (synthesis)

### Mental model

Says: A mental model is the user's explanation of how the system works, which they use to predict what it will do. (L30, L31)

Apply: In a test, ask users what they expect an action to change before they take it. Where the outcome differs, explain the difference at the point of decision. (synthesis)

Misuse: Knowing what a control did after using it does not show its effect was predictable beforehand. (synthesis)

### Paradox of the active user

Says: In word processor studies, users put getting work done ahead of learning a better method and kept to methods they knew. (L33, L34)

Apply: When users take a slower path, offer the faster method at the point where it would help them finish. (L02)

Misuse: Users skipping optional instruction is no reason to remove training a high-consequence task needs. (synthesis)

For guidance during a task, see [Feature discovery](patterns/onboarding.md#feature-discovery).

### When to depart from a convention

| Use | When |
|---|---|
| Familiar interaction | The convention serves the task and learning a replacement would add work. (L01) |
| Novel interaction | The change enables a task the convention handles poorly, or exploration is part of what the user came for. Keep unrelated interactions familiar. (synthesis) |

Check: Give users the same task with each interaction. Observe the first action, completion and recovery from a wrong turn. For a repeated task, check the gain persists once people have learnt the interaction. (synthesis)

For introducing the product, see [First run](patterns/onboarding.md#first-run).

## Using psychology in an audit

### Cognitive bias

Says: Shortcuts people use for uncertain judgements can introduce systematic mistakes. (L49, L50)

Apply: When asking users for an estimate, check whether an example number anchors their answer by comparing a version without it. (L50, synthesis)

Misuse: A single choice does not show the user was biased; it may reflect information or a preference the audit did not capture. (synthesis)

### Checking an explanation

- Treat an effect from Laws of UX or a bias catalogue as a candidate explanation. Before applying a causal claim to the product, check the original study's task and participants. (synthesis)
- When a design raises apparent success by obscuring the user's choice or its consequences, check that users can still make an informed decision. (H04)

Check: Name what would disconfirm the proposed explanation. (synthesis)

For testing the explanation, see [Writing a testable hypothesis](research.md#writing-a-testable-hypothesis).
