# 11 · Measuring Outcomes and Learning from the System

The pilot dashboard turns green at noon. Ninety-six percent of transfers contain the new evidence card. The director asks whether the team can publish the result. The last customer entered the trial yesterday. Six days of possible repeat contacts are still missing.

A complete card is early evidence that the intervention happened. The outcome takes longer. Write down the earliest moment each claim could be true before deciding when to report it.

## Learn from a defined population

Start with the eligible entry population. For the case, enroll the first qualifying authenticated digital return-status inquiry per account in the window. Follow the index order and intent across approved channels for 168 hours from entry. Count a verified success when a correct status reaches the customer within 24 hours and no same-issue repeat occurs through hour 168. A missing verification remains in the denominator and earns no success.

A same-issue repeat is a new customer-initiated contact about the unresolved index inquiry after the initial interaction ends. A planned outbound update is work and cost, but does not count as a repeat. Count an episode with three repeats once in the repeat rate and three times in the additional-contact workload. Retain both views.

The measure intentionally combines timely correctness and durability. It can penalize a useful follow-up call or miss a customer who silently abandons the process. Review the underlying components and sample customer understanding. A composite should make a decision easier without hiding the reason it changed.

## Build a credible comparison

1. **Reconstruct a baseline.** Bring entry logs, verified source outcomes, linked contacts, staffing history, release dates and finance totals. Apply the same eligibility, matching and time windows to earlier periods. Explain any discontinuity.
2. **Agree on measurement rules.** Ask quality reviewers to classify the same difficult cases independently. Resolve disagreements against source evidence. Keep the original ratings so ambiguity remains visible.
3. **Choose a comparison.** Where authorized, assign eligible accounts randomly and concurrently. Keep an account on its assigned route. If random assignment is impractical, select a similar comparison group and inspect trends before launch. State what differences remain.
4. **Define leading indicators and stop rules.** Monitor evidence availability, transfer acceptance, queue age, denied reads and resource consumption. Identify who receives each signal and how quickly they can respond.
5. **Wait for maturity.** Freeze a cohort only after all episodes have the full window and delayed feeds have arrived. Reconcile missing joins, out-of-order events, exclusions and crossovers before computing rates.
6. **Read the distribution.** Compare absolute counts, percentage points, tail waits and significant subgroups. Check whether the result depends on one high-volume shift. Inspect exceptions with the people doing the work.
7. **Make an explicit decision.** Report which benefit is demonstrated, which is uncertain and who owns the next measurement. Record a review after novelty, staffing and demand have changed.

## Two ways a success story can go wrong

In H0 and H1, mean human handling fell from eight to six minutes while verified success fell from 80% to 72%. At $8,100 for 720 successes the later group spent $11.25 per success. The earlier group spent $8,000 for 800, or $10. AI inference accounted for $100 and $300 respectively, already included in the totals. Charging those amounts a second time would overstate the increase.

Now consider a separate search service. A cache lowers median retrieval time from 900 to 300 milliseconds. Of 200 independently checked questions in each configuration, current answers fall from 190 to 174 because cached material outlives a policy revision. Correctness falls from 95% to 87%. Inspect results by article version and time since publication. The appropriate action could be targeted invalidation of changed articles while retaining caching for stable material.

Both examples illustrate the hazard often called Goodhart’s law. Once a proxy becomes the target of optimization, its relationship with the intended outcome can weaken. A team need never manipulate a report deliberately. A reasonable design choice can improve what is counted while damaging an unmeasured property.

## System Outcome Scorecard · The controlled comparison

These illustrative groups are concurrent and separate from H0 and H1. Each includes 500 assigned accounts with complete follow-up. Dollar totals cover the same operating categories, including routine review, transfers, inference and follow-up. One-time build costs are evaluated separately.

| Measure | Control | Changed route |
| :--- | :--- | :--- |
| Verified successes | 360 of 500 | 400 of 500 |
| Episodes with repeats | 110 of 500 | 75 of 500 |
| Other unsuccessful episodes | 30 | 25 |
| Operating spend | $4,050 | $4,200 |
| Cost per success | $11.25 | $10.50 |
| Specialist p90 wait | 18 minutes | 22 minutes |
| Unauthorized actions | 0 | 0 |

The changed route gains eight percentage points of verified success. Repeats fall seven points. The remaining point comes from fewer non-repeat failures. Total operating spend rises $150 while unit cost falls $0.75. The additional 40 observed successes cost $3.75 each in incremental operating spend if the difference is attributable to the intervention. That figure answers a different question from the average $10.50.

The desk absorbs a four-minute rise at the ninetieth percentile. The overall result stays below the illustrative 24-minute limit but narrows headroom. A regional expansion might erase the remaining margin. Compare the age of the oldest open case and the waits of customers outside the pilot who share the same desk.

### How much confidence does the difference deserve?

For a rough check with independent accounts, the estimated variance of the difference in proportions is 0.80 times 0.20 divided by 500 plus 0.72 times 0.28 divided by 500. The square root is about 0.0269. A simple normal approximation using 1.96 standard errors gives an interval of about 2.7 to 13.3 percentage points around the observed eight-point gain.

This approximate 95% interval addresses sampling variability under its assumptions. It cannot repair bad labels or a missing channel. Shared advisers, a common queue and workload spilling from one group into the other can undermine independence and change the effect being estimated. Have an analyst consider assignment by team or time block with appropriate analysis when spillover is material. A handful of shifts cannot be treated as hundreds of independent shifts.

Try a second test. If 15 apparent successes in the changed group actually had unlinked repeats and control had none missing, adjusted success would be 385 of 500, or 77%. The gap falls to five points. Forty such misses would erase it. Compare those numbers with what the linkage audit makes credible. Sensitivity analysis gives the audit a purpose.

## Instrument the path between signal and decision

Log the assignment, route actually used, source type, evidence timestamp, policy version, retrieval identifiers, model version, validation result, fallback reason, acknowledgement and outcome under an approved episode key. Restrict access and retention to the purpose. A raw transcript is rarely necessary for every dashboard viewer.

Use a fixed evaluation set to detect a changed model’s behavior on stable inputs. Separately sample fresh traffic to detect changes in the mix of questions or source values. If fixed cases deteriorate, investigate model, prompt and application changes. If fixed cases hold while live quality falls, inspect new intents, stale knowledge and upstream data drift. The two checks narrow the search without uniquely identifying a cause.

Hold a weekly review with an adviser, an analyst and the service owner. Read one successful episode with a complaint and one failed episode that the customer regarded as useful. Ask whether the metric needs a companion measure. Preserve the old series when changing definitions.

## Translate results into value

At the pilot volume the customer bought better measured outcomes with more operating dollars. If implementation cost $6,000 once, a finance model for the first month must include that outlay under the agreed accounting treatment. Do not multiply the unit-cost improvement by all forecast contacts and call it cash released. Check actual invoices, avoided future commitments and where freed capacity was used.

Reverse on a critical breach. Redesign if the mechanism works but pushes unacceptable work downstream. Continue a limited comparison when a material uncertainty remains resolvable. Expand only when the owner accepts both the benefit and the operating burden. Record a date to retire a feature whose continuing cost exceeds its demonstrated value.

## Apply it on your next assignment

Write the numerator and denominator of your headline metric. Construct one customer journey that improves the metric while harming the user. Add a counter-metric for that journey, a person who will inspect it and a response they can authorize.

## Key takeaways

- Keep every assigned episode visible, including fallback and unknown outcomes.
- Distinguish mature business outcomes from early implementation signals.
- Report total spend, unit cost and transferred burden together.
- Test whether plausible missing evidence could reverse the decision.

---

[← Previous · Designing Effective System Interventions](10-designing-interventions.md) · [Table of contents](../README.md) · [Next · Systems Thinking in Action: An End-to-End FDE Assignment →](12-end-to-end-fde-assignment.md)
