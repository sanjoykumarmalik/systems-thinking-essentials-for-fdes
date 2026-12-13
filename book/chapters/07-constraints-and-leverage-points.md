# 07 · Finding Constraints and Leverage Points

The platform team can double the number of chats processed each hour. The operations lead can lend one specialist for two afternoons. The CRM team offers a smaller change. It can show the original scan beside the generated summary. Which offer would you accept?

Start at the point where a customer gets a dependable answer. Work backward until you find what limits the number of those answers the service can deliver.

## Locate the constraint in the right unit

Throughput here is the number of correctly resolved episodes per interval. Capacity is the rate a step can sustain under specified conditions. A bottleneck is a step whose effective capacity restricts the flow under consideration. A constraint can also be a rule, missing information, insufficient demand or lack of decision authority.

A long queue deserves attention. It might be the result of a batch arriving just before a scheduled review. A short queue can hide a severe constraint when a booking system blocks entry or a desk sends incomplete cases back immediately. Look upstream for abandoned attempts and downstream for idle time caused by missing inputs.

Use Goldratt’s Theory of Constraints as a focusing discipline. Identify what currently limits the objective. Make better use of that constraint. Align other work with it. Increase its capacity if necessary. Then look again because the limiting factor may have moved. In a service with different routes and fluctuating demand, identify the interval and class of work for which your claim holds.

## Conduct a capacity walk

1. **Choose a slice.** Bring a routing history, roster, service time sample and queue ledger. Ask the operator which hour they would least like to repeat. Compare it with an ordinary hour.
2. **Normalize demand.** Count unique episodes, visits per episode and effort per visit separately. Convert work to minutes per interval when complexity varies. Keep service classes separate until their resource demands are clear.
3. **Calculate effective supply.** Subtract required non-case work from scheduled availability. Account for skill restrictions and whether staff can truly substitute for one another. Ask which approvals require a second person.
4. **Find lost capacity.** Observe a small sample at the suspected constraint. Mark waiting for evidence, repeated verification, avoidable re-entry and essential review. Ask which activities protect the customer before removing any.
5. **Test one change upstream.** Supply a missing input or stagger release. Predict how many minutes should be freed. Verify that the next team can use the released capacity.
6. **Check the whole service.** Compare completed outcomes, queue age, rejected work and customer effort. Name the next likely constraint and the signal that would reveal it.

## Worked example · A busy hour

In one peak-hour scenario, 100 new inquiries arrive. Sixty can be answered on the ordinary route. Forty need specialists. Five specialists each have 48 minutes available for case work after scheduled duties. A visit takes eight minutes on average, including time reconstructing missing context. Assume one visit per referred inquiry for this first calculation.

Follow the branch at triage. Only the lower-capacity specialist route has a growing backlog under these assumptions. The diagram helps decide where to test the CRM team’s proposal.

```mermaid
flowchart TD
A["100 inquiries per hour"] --> B["Triage"]
B --> C["60 routine"]
B --> D["40 referrals"]
D --> E["30 visits per hour"]
E --> F["Verified answers"]
C --> F
```

The desk has 240 specialist minutes. Demand is 320 minutes. It can finish about 30 visits per hour, leaving ten additional visits open each hour if the mix persists. Doubling chat capacity leaves the 80-minute deficit unchanged. One additional specialist supplies 48 minutes and still leaves a deficit of 32.

Review fifteen transfers. In this illustrative sample ten require three minutes to reconstruct an event that the digital route already saw. If a reliable evidence card removed all that work, the mean saving would be two minutes per visit. At six minutes, 240 minutes support 40 visits. That meets average demand exactly. A burst, staff absence or second visit can immediately rebuild the queue.

Now challenge the estimate. If assembling and verifying the card adds half a minute to specialist work, mean effort becomes 6.5 minutes. Forty visits require 260 minutes. The deficit returns at 20 minutes per hour. If the sender performs that work, check capacity at the sending desk instead. Minutes move between budgets more readily than they disappear.

### What would make the change useful?

Suppose a clearer status allows five of the forty referrals to be resolved correctly upstream. With 35 visits at 6.5 minutes, the desk needs 227.5 minutes, leaving 12.5 minutes before unexpected work. Confirm that the five truly had a verifiable answer and could still request help. A rule that merely blocks five transfers creates the same capacity arithmetic and a different customer outcome.

A reasonable decision is to prototype the card and the source distinction, reserve temporary coverage for the first busy interval and measure actual visits and service times. Keep the temporary coverage visible in the comparison. Otherwise the team may attribute its benefit to the card and remove it too soon.

## Choose the depth of intervention

Meadows describes leverage points ranging from numerical settings to the assumptions and purposes that organize a system. The following selection adapts that idea to a delivery meeting. Depth is one consideration. Timing, evidence, authority and potential harm determine which option is useful today.

| Level | Return desk example | What might prevent it |
| :--- | :--- | :--- |
| Parameter | Add one shift | Training lead time and cost. |
| Information flow | Show event source before a reply | The projection drops the source. |
| Rule | Keep ownership until acceptance | Two suppliers use separate clocks. |
| Goal | Reward durable resolution | Repeat data arrive a week later. |
| Paradigm | Treat the desk as responsible for continuity across channels | Budgets and contracts assume channel independence. |

A paradigm is a shared assumption about what kind of service this is. If leaders believe every contact is an independent transaction, a callback is new demand. If they view service as continuity of responsibility, that same callback becomes evidence about prior work. The second view can change funding, measurement and interface design. An FDE cannot install it through a configuration flag.

## Leverage Point Assessment Matrix

| Candidate | Mechanism and evidence | Decision |
| :--- | :--- | :--- |
| More chat workers | No observed chat limit in the peak slice | Defer until intake constrains outcomes. |
| Extra specialist | Known shortfall, relief during staffed hours | Use as temporary containment if authorized. |
| Source and card | Time sample suggests avoidable reconstruction | Prototype and measure net effort. |
| Shared outcome contract | Could align both suppliers over time | Sponsor to explore at renewal. |

Ask each affected group what it would give up. A supplier paid per handled contact may lose revenue under an outcome contract. A specialist worried about losing discretion may reject an automatically populated field. Give them a way to identify bad evidence and retain override authority. An objection can reveal a missing control or a cost your analysis failed to include.

### A transfer to data engineering

A reporting pipeline misses a morning deadline. The compute stage is expensive and attracts attention. Trace the critical path. Files arrive early, transformation takes twelve minutes and the result waits ninety minutes for manual release. Buying compute that halves transformation saves six minutes at most, and none if the release meeting remains fixed.

Ask what the reviewer actually needs. If the reviewer waits for a reconciliation total, delivering that total earlier may bring the decision forward without removing review. Test a parallel reconciliation on archived batches, then compare release time and missed discrepancies. If the reviewer is unavailable before the meeting, the scheduling rule remains the constraint.

## Mistakes that distort a capacity estimate

Averages hide the relationship between load and case difficulty. When automated handling absorbs routine inquiries, the remaining visits may become longer. Re-estimate effort after routing changes. Do not reuse the old average simply because headcount is unchanged.

A second mistake is to treat all idle time as waste. A specialist reserved for urgent exceptions can protect a commitment that a fully occupied desk cannot meet. Ask the service owner to specify acceptable waits by class and replay demand against the proposed allocation. Capacity that looks unused in a quiet sample may be the reason a rare case gets timely attention.

## Apply it on your next assignment

Take one busy hour and express the shortfall in the unit the limiting team actually spends. Calculate the minimum time saving needed per visit. Ask the receiver to demonstrate one activity you counted as removable. Revise the estimate after seeing what that activity protects.

## Key takeaways

- Measure work per episode before comparing demand with staff capacity.
- Use a peak interval to challenge comfortable daily averages.
- Verify that removed work disappears or is funded elsewhere.
- Recheck the constraint after every material routing change.

---

[← Previous · Recognizing Recurring System Archetypes](06-system-archetypes.md) · [Table of contents](../README.md) · [Next · Anticipating Unintended Consequences →](08-unintended-consequences.md)
