# 09 · Making Engineering Decisions Under Uncertainty

Finance asks for a savings commitment before approving a pilot. Operations wants relief before the next campaign. The data owner can expose the event source this week but cannot certify the historical matching of every voice call. The product owner proposes waiting for perfect data. The sponsor gives you one hour to recommend a course.

Start by separating the decision to learn from the decision to scale. A small experiment can be worth buying even when the business case for rollout remains uncertain.

## Define the decision boundary

An architecture envelope is the set of conditions within which the proposed design may operate for this engagement. Record allowed data, actions, regions, service obligations, cost limits and failure behavior. Identify who can change each condition. The term here is a working definition for the project.

The case envelope permits an authenticated, read-only lookup for one region, a controlled message and a transfer through an existing service. The assistant cannot issue a refund, amend warehouse state or publish knowledge. A human operator retains case authority. A design outside these conditions goes to the relevant owner for a separate decision. A high estimated return cannot offset missing authority.

A decision can also have several degrees of reversibility. Changing a template version affects future replies. An earlier promise remains in the customer’s inbox. A copied record can survive a feature rollback. A supplier commitment may continue after the experiment ends. Ask how much time, money and cooperation it would take to restore an acceptable state.

## Prepare the decision in seven moves

1. **Write the decision as a verb.** “Authorize a limited comparison” makes the requested commitment visible. State the deadline, owner and next larger commitment that remains open.
2. **Classify the evidence.** Bring timestamped traces, approval records, the workload estimate and cost accounts. Separate observations, assumptions, falsifiable explanations and unknowns. Put a confidence reason beside each consequential claim.
3. **Screen options against the envelope.** Include continuing current containment and doing nothing new. Remove options that violate a hard condition. Record what new evidence or approval would make them eligible.
4. **Compare remaining consequences.** Ask finance, operations, engineering and an affected adviser what they would trade and what they cannot accept. Distinguish cash impact, capacity, service quality and organizational burden.
5. **Vary the uncertain inputs.** Calculate the point at which the preferred option changes. Seek better evidence near that point. Avoid spending the meeting refining a number that cannot change the choice.
6. **Price uncertainty and waiting.** Estimate the value of a test, its direct cost, the cost of delay and the best forgone use of the same people. Check that the same loss has not been counted twice.
7. **Record dissent and review conditions.** Name who may stop, who may restart, what maturity means and when the decision expires. Publish the record where the operating team can find it.

## What is known at the meeting?

| Class | Example | How to treat it |
| :--- | :--- | :--- |
| Fact within the case | Two event types map to one visible value. | Attach the versioned mapping and trace. |
| Assumption | Specialist minutes saved can absorb other work. | Ask the scheduler which work would move. |
| Hypothesis | Showing custody separately will reduce repeat questions. | Compare concurrent eligible groups. |
| Unknown | How often callers cannot be linked after transfer. | Audit a permitted sample and bound the effect. |

Confidence belongs to a claim. Confidence in the mapping defect can be high because two owners reproduced it. Confidence in savings can be low because the staffing contract has fixed charges. Averaging those judgments into a single score conceals the reason to test.

## A sensitivity calculation the sponsor can use

Consider an illustrative future month of 10,000 eligible episodes. Assume the new route costs an extra $3,000 per month including support. Suppose the customer can avoid $6 of variable spend for each repeat contact prevented. Assume exactly one avoidable contact per affected episode and no other savings for this calculation.

The route breaks even at 500 avoided contacts, a five percentage point reduction across 10,000 episodes. A three-point reduction avoids 300 contacts, worth $1,800, leaving $1,200 of extra cost. An eight-point reduction avoids 800 contacts, worth $4,800, leaving a $1,800 gain.

If only $3 is avoidable, the threshold doubles to ten points. If the contract is entirely fixed during the quarter, there is no immediate cash saving from fewer calls. The service may still benefit from shorter waits or avoided future hiring. Ask finance to value those separately. The calculation is a prospective scenario, independent of the observed pilot accounts in Chapter 11.

### What would a better forecast be worth?

For a small planning exercise, assign equal subjective probability to the three-point and eight-point outcomes under the $6 assumption. The expected monthly gain from committing now is half of negative $1,200 plus half of positive $1,800, or $300. Declining gives zero in this simplified comparison.

Perfect advance information would let the owner decline in the weak state and proceed in the strong one. Expected gain becomes $900. The maximum value of perfect information for this one-month choice is therefore $600. A real study with imperfect information can be worth less. A $700 study cannot be justified solely by improving this particular one-month choice under these assumptions.

Now change the horizon. If a single irreversible decision commits the customer for twelve identical months under one persistent state, the corresponding upper bound becomes $7,200 before discounting. If the service can reverse after a week, the exposure may be much smaller. The value of learning depends on what the answer lets someone do.

A week of delay also matters. With a four-week planning month and proportional gains, postponing the favorable outcome costs $450 in that state. In the unfavorable state waiting avoids $300 of loss. Compare policies over the same remaining weeks. Do not subtract a full month of losses from a study that only delays one week.

### Opportunity cost in engineering time

The integration owner has two days available. Using both for the handoff card defers a billing export repair that would save four hours of reconciliation this month. If the pilot can use a read-only view already available to authorized staff, it may buy much of the learning in one day. Record which uncertainty remains about the final integration. A cheaper test earns its place only if it informs the actual decision.

## A System-Aware Decision Record

An Architecture Decision Record (ADR) captures a significant choice and its consequences. Extend it with the affected feedback paths, observation window and reversal rules. Preserve the original reasoning when a later record supersedes it.

| Field | ADR 01 · Proposed pilot |
| :--- | :--- |
| Context and objective | Faster handling alongside more repeats. Improve verified resolution at sustainable cost. |
| Boundary and stakeholders | One region, authenticated return status, seven days. Sponsor, advisers, supplier, data and finance owners. |
| Evidence and assumptions | Merged source reproduced. Assumes receiver can use a scoped reference. |
| Options and dependencies | Hold, label only, label plus transfer. Requires source access and staffed fallback. |
| Trade-offs and feedback | Extra reading time may reduce reconstruction. Easier referral may increase demand. |
| Consequences and uncertainty | More accurate wording, possible queue growth, incomplete voice matching. |
| Choice and owner | Service owner authorizes the combined pilot after readiness checks. Finance defers savings commitment. |
| Validation | Compare verified success, repeats, cost per success and specialist wait. |
| Reversal and review | Pause on unauthorized action or wait breach. Review mature groups on day 22. |

The label-only option deserves a fair hearing. It would isolate wording at lower cost. The receiver still lacks the disputed question, which could make a transfer unsafe to interpret. The owner chooses the pair because continuity matters more than isolating component effects in the first trial. Record the consequence. A positive result supports the package and cannot identify which part earned the gain.

## What to escalate

If the data owner cannot approve the proposed join, present the sponsor with a smaller claim based on permitted evidence or a later decision after a different design. If the supplier refuses to accept responsibility while the reference is unavailable, return to workflow design. If the sponsor wants to accept a higher operating cost for better service, present that choice explicitly to the budget owner.

A common failure is to present a weighted matrix in which low cost compensates for an unauthorized action. Another is to record every technical detail while omitting who can stop the trial. Ask the duty lead to locate the stop condition without your help. If they cannot, revise the record before launch.

## Apply it on your next assignment

Find one assumption in a pending ADR and calculate the value at which you would choose differently. Ask the person who owns that input for a plausible range. If it straddles the threshold, design the cheapest test that could narrow it before the commitment expires.

## Key takeaways

- Separate permission to experiment from permission to scale.
- Test hard constraints before comparing preferences.
- Put a switching threshold beside each material estimate.
- Preserve the owner, dissent, reversal conditions and review date.

---

[← Previous · Anticipating Unintended Consequences](08-unintended-consequences.md) · [Table of contents](../README.md) · [Next · Designing Effective System Interventions →](10-designing-interventions.md)
