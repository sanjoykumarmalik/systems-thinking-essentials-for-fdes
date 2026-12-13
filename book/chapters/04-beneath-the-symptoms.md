# 04 · Looking Beneath the Symptoms

The incident review has a proposed cause before anyone opens the traces. A new model went live in the week callbacks rose. The team can restore the previous version tonight. One specialist remembers the same confusing answers from before the release. The release manager wants to know whether that memory is enough to delay a rollback.

A reversible rollback can be sensible containment if harm is ongoing. It is also possible to preserve evidence, restrict ambiguous replies immediately and investigate the role of the model separately. Agree which decision you are making.

## Use the Iceberg Model to change the question

The Iceberg Model groups inquiry by depth. An event asks what happened. A pattern asks how behavior varies across time and cases. Structure asks what arrangement repeatedly makes the behavior possible. Mental models are the beliefs people use to interpret the arrangement and choose an action.

Read downward to form hypotheses. Read upward to predict what you should see if an explanation holds. These are levels of inquiry. The drawing establishes no causal direction.

```mermaid
flowchart TD
A["Event / one callback"] --> B["Pattern / repeats after scans"]
B --> C["Structure / event codes merged"]
C --> D["Belief / receipt means completion"]
```

The last line is especially easy to misuse. A supervisor may fully understand that receipt has several meanings. They might still close the chat because the interface offers only “received” and “lost.” Changing a belief would do little for that person. Ask them to demonstrate their options before attributing a mental model to them.

## Build a diagnosis that can lose

1. **Establish the event.** Ask the incident lead for a dated trace, actual customer impact, immediate containment and the earliest known divergence between expected and observed behavior. Preserve the configuration that produced it.
2. **Construct a pattern.** Ask analytics for counts and denominators by week, order stage, region and channel. Look for a change in classification or missing records before treating a jump as new behavior.
3. **Find a contrast.** Select a similar case where the problem did not occur. Ask a frontline reviewer which facts differed at decision time. Seek a difference that could plausibly alter the action.
4. **Propose rivals.** Write at least two mechanisms with distinct predictions. Include one explanation in which the measured rise is an artifact. Name the observation that would weaken each.
5. **Test in order of decision value.** Start with a check whose result could prevent an expensive or risky change. Compare like cases, vary one input where possible and preserve an unresolved category.
6. **Return to the people doing the work.** Present a specific sequence and ask when their choice made sense. Find the rule, constraint or expectation behind it.
7. **Issue a bounded diagnosis.** Separate the mechanism demonstrated in a trace from its contribution to the wider trend. Recommend containment, a discriminating trial or further observation.

## A comparison that changes the release meeting

The analyst separates the historical groups by the stage known to the source at entry. Early means carrier custody without warehouse acceptance. Later means warehouse acceptance is already recorded.

| Group | Early repeats | Later repeats | All repeats |
| :--- | :--- | :--- | :--- |
| H0 | 60 of 200 | 90 of 800 | 150 of 1,000 |
| H1 | 150 of 500 | 70 of 500 | 220 of 1,000 |

The early repeat rate is 30% in both periods. The later rate moves from 11.25% to 14%. Far more customers now ask while the parcel is with the carrier. Apply the old rates to the new mix. Five hundred early inquiries predict 150 repeats. Five hundred later inquiries predict 56.25. Together they predict 206.25 repeats per thousand.

That fractional value is an expectation. The shift from 150 to 206.25 under the old rates accounts arithmetically for 56.25 of the 70 additional repeats. The remaining 13.75 reflects the change in rates under this particular decomposition. A different reference mix gives a different allocation. Neither number establishes what caused customers to ask earlier.

The model release is a weak sole explanation for a rise concentrated in the size of an existing high-repeat group. It might still affect the later group. Inspect the notification calendar. A new “track your return” link now appears in the carrier acceptance email. That gives the team a credible reason to add the notification owner to the map and examine entry times.

### The replay test

Take twenty authorized, de-identified early cases with an ambiguous projection. Run the archived response pipeline with each model against the identical stored input. Freeze the article set, prompt and tool responses. Repeat each configuration to expose variability. Have reviewers classify unsupported warehouse claims without knowing which version produced them.

Suppose both versions make unsupported claims on the same twelve cases in the first pass. On a second pass one case changes sides. Now replace the ambiguous input with an explicit carrier event and the matching article. Unsupported claims disappear in the first pass for both models. The test refutes the narrow claim that only the new model can produce this error. It leaves open whether the new version changes its frequency in live traffic.

The second manipulation changed evidence and article together. To separate their contributions, cross the two versions of the field with the two article choices. Keep an invalid combination in the offline test to see whether the application notices a conflict. Never send a deliberately conflicting answer to a customer. The result you want from that cell is a refusal to assert a stage the evidence cannot support.

## Systemic Problem Diagnosis Worksheet

| Explanation | Distinct prediction | Next check |
| :--- | :--- | :--- |
| Model change alone | Old pipeline never makes this claim | Archived replay contradicts it. |
| Entry mix | Earlier inquiries become more common | Compare invitation timing with stage counts. |
| Lost distinction | Both models fail on merged inputs | Cross event source and article in replay. |
| Improved matching | More callbacks become linkable | Recompute both periods under one join rule. |
| Closure pressure | Similar cases transfer less near target breaches | Compare shift conditions and available choices. |

The worksheet earns its space when it changes the next action. The release manager keeps the current model under restricted use, the data owner tests a source-preserving projection and the analyst audits matching. One person owns the decision to lift containment. A pile of parallel investigations without a decision owner can leave a temporary restriction running indefinitely.

## Beyond a single root cause

Asking why a field was lost may lead to a mapping specification written when the only use was displaying progress. The same mapping became hazardous when a later application used it to assert custody. Neither team had to make an unreasonable decision for the combination to fail. A review focused on the last person to edit the mapper would miss the new consumer’s stronger requirement.

Dekker’s work on human error suggests reconstructing why an action made sense locally. Leveson’s systems approach invites scrutiny of the constraints and feedback controlling the action. Combine them here. What told a designer that the field was suitable for a customer promise? What evidence of wrong promises reached the designer afterward? A consumer contract and a correction feed address different parts of that failure.

### Common traps

A dramatic incident is a good source of mechanisms and a poor estimate of prevalence. Sample quiet cases as well. A transcript labeled successful may contain a customer saying they will try the phone instead. Conversely, some callers repeat because a second scan changes the situation. Preserve those distinctions when interpreting the count.

A second trap is conditioning on a downstream action. Looking only at escalated cases excludes customers the assistant confidently misdirected. Sample from the eligible entry population, then examine the paths they took. A change in who reaches specialists can make a stable team look less effective.

## Apply it on your next assignment

Take the most confident sentence in your incident report. Write a rival that fits the same event and one observation each explanation would struggle to explain. Ask which evidence would survive a rollback. Preserve it before the configuration changes.

## Key takeaways

- Use depth to generate testable explanations, then return to observable predictions.
- Check changes in case mix and measurement before attributing a trend.
- Distinguish reproducing a failure from estimating its prevalence.
- Separate urgent containment from the longer decision about causation.

---

[← Previous · Mapping the Customer Environment](03-mapping-customer-environments.md) · [Table of contents](../README.md) · [Next · Feedback Loops, Delays, and Dynamic Behavior →](05-feedback-loops-and-delays.md)
