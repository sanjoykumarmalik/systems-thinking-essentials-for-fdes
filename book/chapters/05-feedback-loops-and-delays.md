# 05 · Feedback Loops, Delays, and Dynamic Behavior

The specialist desk receives extra help on Wednesday. Its queue is still growing on Thursday morning. By Friday afternoon several people are waiting for work. The following Monday the supervisor cancels the extra shifts just as a new wave of repeat calls arrives.

Before tuning routing thresholds, ask what information caused each staffing decision, how old it was and when the decision could first affect the queue.

## Diagnose a loop one link at a time

Feedback occurs when a change eventually influences the variable that started the chain. A reinforcing loop amplifies an initial movement. It can amplify improvement or deterioration. A balancing loop opposes movement, often by responding to a gap between an observed condition and a desired one. It can overshoot when information or action takes time.

A positive link means that increasing the cause makes the effect higher than it otherwise would have been, other influences held constant. A negative link makes it lower. A queue can fall while arrivals exert a positive influence on it. It would have fallen further without those arrivals. Polarity concerns a comparison with what would otherwise happen.

Start with a proposed reinforcing loop, R1. Follow the signs around the circuit. More waiting may prompt more repeat inquiries. If a share enters the same queue as new work, additional workload can lengthen waiting. All three links are positive. The decision is whether preserving one open case across channels could break that return path.

```mermaid
flowchart LR
A["Wait time"] -->|"+ after delay"| B["Repeat rate"]
B -->|"+"| C["Work arriving"]
C -->|"+"| A
```

Now trace B1, a proposed balancing response. Longer waiting raises the call for extra coverage. Scheduled coverage increases completions when trained staff and eligible work are available. More completions reduce waiting for a given arrival process. One negative link makes this a balancing loop. Inspect scheduling delay before increasing the response.

```mermaid
flowchart TD
A["Wait above target"] -->|"+"| B["Extra shifts requested"]
B -->|"+ after delay"| C["Staff on duty"]
C -->|"+"| D["Completions per hour"]
D -->|"-"| A
```

Multiply the signs around a closed path. An even number of negative links gives reinforcing feedback. An odd number gives balancing feedback. A delay changes timing without changing the sign. These diagrams are causal hypotheses. Even correct signs say little about strength, timing or which loop dominates at a particular hour.

## Construct and challenge a causal loop diagram

1. **Pick a puzzling trajectory.** Bring a history of queue size, arrivals, completions, repeated work and staffing changes. Ask the shift lead to sketch the shape from memory before showing the chart. Differences can reveal which clock people use.
2. **Use quantities that can move.** Replace “bad handoff” with “fraction of transfers missing evidence.” Replace “management” with “extra shifts approved per week.” Agree on the unit and time interval.
3. **Speak each connection.** Ask what happens to the second quantity if the first increases slightly while other immediate causes stay fixed. If the answer depends on workload, label the operating range or separate the cases.
4. **Close the path.** Find an actual route back. If callers reach a different supplier whose work never returns, the drawn loop may be an open chain inside your chosen boundary.
5. **Assign signs and delays.** Count negative links and name the mechanism. Mark when the signal is observed, when someone responds and when the effect becomes visible. Distinguish a reporting delay from a processing delay.
6. **Seek disconfirming evidence.** Ask a scheduler, an analyst and a receiving specialist to challenge different edges. Compare predicted order of events with timestamped traces. Look for periods when the alleged cause changed without its predicted effect.
7. **Choose a test.** Change one feasible link in a limited setting. Predict which measure should move first and what result would weaken the story. Keep the untested links marked as hypotheses.

## Count stocks and flows before forecasting

A stock is an amount present at a point in time. A flow changes it over an interval. The waiting queue contains accepted cases yet to start service. A broader open-work stock includes cases already being handled. A start leaves the first stock and remains inside the second. Decide which stock you have before using the completion report.

Read the diagram as a conservation rule for open specialist work. Both intake paths add cases. Verified completions remove them. Use this view to decide whether your report accounts for every way work enters or leaves.

```mermaid
flowchart LR
A["New cases"] --> C["Open work"]
B["Reopened cases"] --> C
C --> D["Completed cases"]
```

For the next exercise assume no cancellations, transfers out or duplicate merges. Count each reopened case once on re-entry. End stock equals starting stock plus accepted arrivals minus actual completions. If you have rates per hour, multiply by elapsed hours before adding them to a case count. A capacity estimate is an upper bound on completions.

### A delayed response in numbers

Start with 40 open cases. During each four-hour block, 50 cases arrive including reopens. Normal capacity is 40 completions per block. A supervisor orders two blocks of extra capacity when the first closing count reaches 50. The change becomes available in block four. Assume enough ready work throughout and completions equal to capacity.

| Block | Start | In | Out | End |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 40 | 50 | 40 | 50 |
| 2 | 50 | 50 | 40 | 60 |
| 3 | 60 | 50 | 40 | 70 |
| 4 | 70 | 50 | 70 | 50 |
| 5 | 50 | 50 | 70 | 30 |
| 6 | 30 | 50 | 40 | 40 |

After block three, 40 plus 150 minus 120 leaves 70. The corrective action then drains 20 per block. The target was 40. The second block of help carries work ten below target. Once help expires the stock rises again. Over all six blocks 300 arrivals equal 300 completions. The daily totals hide the peak and the overshoot.

The chart plots the opening count followed by the six closing counts. Follow the climb while help is pending and the fall after it arrives. A staffing review should inspect the peak and the timing of coverage alongside the final balance.

```mermaid
xychart-beta
    title "Open specialist cases"
    x-axis "Block" [0, 1, 2, 3, 4, 5, 6]
    y-axis "Cases" 0 --> 80
    line [40, 50, 60, 70, 50, 30, 40]
```

Try a different response with the same total extra capacity. Add 20 completions per block in blocks four through six. The last three closing counts become 60, 50 and 40. You remove the undershoot but carry more work longer. Compare the sum of all six closing counts, 300 for the original plan and 330 for the smoother plan. This rough exposure measure favors the original plan if customer waiting dominates. It cannot tell you individual waiting times or fairness.

An earlier signal might beat both schedules. If planners can see a carrier campaign before it starts, they could place ten extra completions in every block and hold the count at 40 under these assumptions. Ask what advance notice costs and how often the forecast is wrong. This is a decision about information sharing as much as staff volume.

## Thresholds and oscillation

A small increase in demand can matter disproportionately near capacity. At 49 arrivals and capacity of 50 per hour, a persistent backlog can shrink by one each hour. At 51 it grows by one. A two-case shift reverses the direction of accumulation. With variable arrivals and finite shifts, even an average below capacity can leave long waits.

In a cloud service, replicas take time to become ready. A controller that repeatedly reacts to the same stale load signal can request surplus replicas. If it then removes them all during a quiet interval, the next burst may repeat the cycle. Track capacity already requested, readiness delay and pending demand. Test a slower removal rule against burst traces and compare latency with unused capacity costs. A single overshoot is insufficient evidence of sustained oscillation.

## Four loops worth checking in the field

**Incident management.** More alerts can prompt more interruptions, leaving less time for remediation. Less remediation can leave more defects producing alerts. The two negative relationships, interruptions reducing repair and repair reducing defects, reinforce the original increase. Protect one repair rotation and check whether repeat incidents decline after the expected repair interval. Preserve visibility of distinct high-impact events.

**AI adoption.** More use may generate more reviewed corrections, improving answers and encouraging further use. Review capacity can saturate. Track the fraction reviewed and the age of unprocessed corrections. Raw usage can rise while the useful feedback path collapses. Reserve a sample of low-volume intents so coverage does not follow popularity alone.

**Technical debt.** Schedule pressure invites shortcuts. Shortcuts add maintenance work that consumes delivery time and intensifies pressure. A short release freeze can temporarily ease the symptom. Track the stock of known debt items by expected effort, new items accepted and verified removals. A team closing ten trivial items while adding one expensive coupling may still lose capacity.

**Automated decisions.** An agent routes apparently simple cases away from review. The quality team labels only escalations. A later classifier trained on those labels inherits a distorted picture of the original population. Sample across all decisions, including automatic approvals and silent exits. Maintain a separate evaluation set with independently verified outcomes. Otherwise agreement with earlier automation can masquerade as learning.

## Field tool · Evidence for a single link

Record the proposed change, comparison, delay, confounder and falsifier. For R1, compare similar waiting cases with and without an accurate next-update time. Predict fewer same-issue contacts before that time. A warehouse recovery could reduce both waiting and calls, so compare concurrent groups. If calls simply bunch immediately after the promised time, the apparent relief may be displacement.

A diagram cannot give you staffing numbers without a model of rates, delays and variability. Conversely, a balanced ledger cannot tell you why customers return. Use one to check the plausibility of the other.

## Apply it on your next assignment

Reconcile one shift from opening stock to closing stock. Investigate the residual before drawing a loop. Then ask the person who responded to the peak what they knew when they acted. Place their decision and its first possible effect on the chart.

## Key takeaways

- Use signs to describe direction and a separate mark for delay.
- Check that the return path carries real work or information.
- Reconcile counts over consistent intervals before tuning a response.
- Compare peaks, exposure and individual waiting alongside end totals.

---

[← Previous · Looking Beneath the Symptoms](04-beneath-the-symptoms.md) · [Table of contents](../README.md) · [Next · Recognizing Recurring System Archetypes →](06-system-archetypes.md)
