# 06 · Recognizing Recurring System Archetypes

Every quarter the customer funds a new campaign to clear old cases. The queue falls, the campaign ends and the queue returns. One manager sees a staffing problem. Another calls it a dependency on overtime. A third suspects seasonal returns. Each explanation points to a different budget decision.

Systems archetypes are recurring arrangements of feedback described in the systems thinking literature, including the work of Peter Senge and Daniel Kim. Use them as candidate explanations. A familiar curve alone cannot identify its cause. A temporary campaign followed by relapse might simply coincide with the next seasonal peak.

## How to use an archetype in a review

1. Collect a time series long enough to show at least one decision, its immediate effect and a plausible delayed effect. Add a history of rule changes, resource allocations and external events.
2. Ask the people who made the decisions to explain what they expected. Distinguish relief, skill formation, investment, competition and goal changes.
3. Choose two candidate structures. Identify a relationship that must exist for each. Look for evidence that would exclude one of them.
4. Draw only the disputed feedback paths. Mark signs, expected delays and where the mechanism could stop working. Have a second team challenge the drawing.
5. Select a small intervention that tests the difference. Write the warning signal, the owner and a time to revisit the explanation.

## 1 · Fixes That Fail

A corrective action gives immediate relief while a delayed side effect renews the original problem. In the returns desk, closing ambiguous chats clears visible work. Customers who receive a premature answer come back as new cases. Each campaign may appear successful on its own closing report.

Trace the short balancing path from backlog to quick closures and back. The longer route through repeat demand has only positive signs and reinforces pressure. Both paths are hypotheses. Check whether repeated work really re-enters this backlog before changing the closure rule.

```mermaid
flowchart TD
A["Backlog"] -->|"+"| B["Quick closures per hour"]
B -->|"-"| A
B -->|"+ delayed"| C["Repeat arrivals per hour"]
C -->|"+"| A
```

Look for a rising share of recent closures among new arrivals. The common mistake is to make the same cleanup automatic. Keep urgent relief when needed, but retain an owner for ambiguous cases and compare returns after closure. If callers are asking entirely new questions, investigate demand instead.

## 2 · Shifting the Burden

A symptomatic remedy gradually weakens the ability or willingness to apply a more fundamental remedy. Senior specialists rewrite bad answers each evening. Their corrections keep service afloat. The same specialists used to train editors and repair source articles. That work disappears from the calendar.

Initially customers see rapid corrections. Later the number of questions requiring specialists grows and fewer people can explain the policy. Look for canceled review sessions, the same edits made repeatedly and falling independent resolution by advisers. Adding a permanent rewrite queue can institutionalize dependence.

Reserve protected editing time and ask specialists to convert one repeated correction into a tested source change. Track recurrence by article after its publication delay. Distinguish this from Fixes That Fail by looking for erosion of capability. If source repair continues at full strength, the dependency explanation needs revision.

## 3 · Limits to Growth

A reinforcing process drives expansion until it activates a balancing constraint. Good assistant answers attract more use. More use produces more examples for improvement. But the volume of examples eventually exceeds the editors’ review capacity. Corrections age, quality stalls and adoption levels off.

The first clue may be an increasing interval between a confirmed defect and the published correction while usage is still rising. Buying more inference capacity accelerates the wrong part of the cycle. Segment unresolved corrections by impact and fund review for those changing customer decisions. Monitor renewed adoption alongside the oldest high-impact correction.

A flat adoption curve can also mean that nearly everyone eligible already uses the tool. Estimate the remaining eligible population before attributing a plateau to quality.

## 4 · Success to the Successful

Two alternatives compete for a finite resource. Early advantage earns one option more investment, which improves its measured performance and attracts still more investment. A high-volume language receives the best evaluation data and editorial attention. Its scores improve. A second language with sparse labels loses the next funding round.

Watch investment share and measurement coverage alongside the widening quality gap. A ranking based only on observed scores can reward measurement density. Allocate a minimum independent evaluation sample to each language, then compare improvement per additional review hour and the consequences of errors.

To check the mechanism, find two releases with roughly comparable initial quality and different review allocations. Ask whether the allocation preceded the divergence. Persistent differences in policy complexity or available source material could also explain the gap. Equal funding need not produce equal outcomes.

## 5 · Tragedy of the Commons

Several groups benefit individually from consuming a shared resource while the cost of congestion is spread across everyone. The chat agent, voice summarizer and internal search service each increase the number of model calls per request. Each team demonstrates a local quality gain in isolation. During peak hours, combined demand stretches a shared quota and all three services slow down.

Early signals include retries rising across unrelated products and load tests that pass separately. Raising every client’s retry limit increases aggregate pressure. Assign an owner to the shared pool, negotiate priority under scarcity and give clients a bounded fallback. Test them together under realistic traffic.

Check whether one noisy client accounts for nearly all demand. A single faulty loop may call for a targeted correction. A shared governance change becomes more persuasive when individually reasonable decisions jointly exhaust capacity.

## 6 · Escalation

Two actors treat their position relative to one another as a problem. Each defensive adjustment invites a counteradjustment. The digital team transfers cases earlier to protect its handling score. The receiving desk tightens acceptance requirements to protect its own score. Digital responds by labeling more transfers urgent.

Watch the sequence of rule changes, rejected transfers and priority inflation. The teams may each be meeting their own goals while customers wait longer. Building a faster priority override gives one side a temporary advantage and invites another response.

Have both owners review the same rejected cases against an end-to-end promise. Agree on a minimum evidence contract and an escalation path for genuine exceptions. Follow rejection rates and time to accepted ownership together. A unilateral change without a response from the other team is weak evidence of escalation.

## 7 · Growth and Underinvestment

A service needs capacity investment to sustain growth. Investment arrives slowly. Performance deteriorates, demand weakens and the weaker demand undermines the case for new capacity. A team bases specialist hiring on completed appointments. As available slots vanish, customers abandon booking. Completed volume appears stable.

The warning is unmet demand hiding behind stable output. Inspect unsuccessful booking attempts, time to the next available slot and departures before booking. Forecasting from completed appointments alone makes a constrained service look adequately staffed.

Reserve a small block of additional appointments and observe whether unmet demand converts into completed work. Account for training lead time before promising a permanent increase. This pattern adds a specific investment decision to Limits to Growth. Find evidence that suppressed demand actually influences the funding decision.

## 8 · Drifting Goals

A gap can shrink because performance improves or because the target moves toward current performance. After several difficult months the desk changes its definition of a timely transfer from acceptance within an hour to first notification within an hour. Reported attainment rebounds. Customers still wait for someone to take ownership.

Trace both balancing routes around the gap, defined as desired attainment minus actual attainment. Corrective effort raises actual performance after a delay. Pressure to relax the goal lowers desired attainment. Each circuit has one negative link. The figure helps reviewers ask which quantity moved.

```mermaid
flowchart TD
A["Attainment gap"] -->|"+"| B["Corrective effort"]
B -->|"+ delayed"| C["Actual attainment"]
C -->|"-"| A
A -->|"+"| D["Pressure to relax"]
D -->|"-"| E["Desired attainment"]
E -->|"+"| A
```

A changed event definition is another way to make a gap disappear. Track both definitions during transition and retain the original customer promise. Treat a deliberate renegotiation as a decision requiring explicit authority. The mistake is allowing a dashboard edit to make that decision implicitly.

## System Archetype Recognition Matrix

| Observed behavior | Look for | First test |
| :--- | :--- | :--- |
| Relief then relapse | Fixes That Fail | Link returning work to prior closures. |
| Growing reliance on rescue | Shifting the Burden | Inspect displaced repair time. |
| Growth levels off | Limits to Growth | Measure the suspected limiting resource. |
| Widening performance gap | Success to the Successful | Trace allocation before divergence. |
| Shared slowdown | Tragedy of the Commons | Load all clients together. |
| Alternating defensive moves | Escalation | Order policy changes by date. |
| Flat output amid lost demand | Growth and Underinvestment | Offer limited extra capacity. |
| Improved reports, same wait | Drifting Goals | Recalculate using the old definition. |

## Resolve the opening dispute

Separate the campaign hours spent closing cases from the hours specialists would otherwise spend correcting articles. Compare the dates of subsequent returns with both the campaign and the next seasonal shipment peak. If repeats cluster around prematurely closed cases, test a closure rule. If unresolved article defects accumulate during each campaign, protect repair time as well.

The same desk can exhibit both patterns. Sequence the changes so you can learn. Preserve necessary relief while reserving a small repair block. Then change one closure criterion in a comparable queue. Record which customers switch queues, since apparent improvement can come from exporting work.

## Apply it on your next assignment

Choose a recurring intervention everyone calls temporary. Ask what would have to remain true for it to disappear next month. Find one resource or skill the intervention consumes that would help end the dependency. Put its trend beside the relief metric.

## Key takeaways

- Require evidence for a feedback path before naming a pattern.
- Distinguish delayed side effects from loss of capability.
- Look for missing demand and changing goals behind stable reports.
- Choose a test that separates plausible alternatives.

---

[← Previous · Feedback Loops, Delays, and Dynamic Behavior](05-feedback-loops-and-delays.md) · [Table of contents](../README.md) · [Next · Finding Constraints and Leverage Points →](07-constraints-and-leverage-points.md)
