# 10 · Designing Effective System Interventions

The first prototype shows the carrier and warehouse events separately. It works on every prepared demo order. An adviser opens a case with two parcels on the same return. One is at the warehouse. The other is still moving. The prototype confidently reports that the return has arrived.

The next decision concerns the unit of evidence. A stronger model cannot reliably infer which parcel a customer means from an order-level flag. Choose what the system should do when the distinction is unavailable.

## Intervene at the point where behavior can change

An intervention is a deliberate change to an element, relationship, rule or information flow intended to alter behavior. A minimum viable intervention contains enough of that change to test the mechanism while keeping exposure manageable. A small interface alteration that depends on an unstaffed fallback is incomplete even if its code fits on one screen.

For this trial, restrict entry to orders with one parcel verified at enrollment. Route ambiguous records through the approved service. If a second parcel is discovered after assignment, retain the episode in its original group and use the safe route. Removing difficult cases after seeing outcomes would bias the comparison.

## Choose the kind of change

| Observed obstacle | First candidate | Evidence to seek |
| :--- | :--- | :--- |
| Correct value rendered incorrectly | Software correction | Reproduce with a fixed input. |
| Source lacks parcel identity | Data improvement | Compare source records with physical scans. |
| Source has identity but receiver loses it | Integration change | Trace a known value across versions. |
| Two desks wait for one another | Workflow redesign | Replay acceptance and timeout. |
| Nobody owns weekend corrections | Organizational change | Inspect rota and escalation authority. |
| A rule requires premature closure | Policy change | Review the rule and its original purpose. |
| Free text hides varied customer intent | AI assistance | Compare with a simple rule on reviewed cases. |
| Evidence and ownership both fail | Combined change | Test the fallback as well as the message. |
| Signal may reflect a reporting change | No immediate redesign | Recompute earlier periods and set a review date. |

Waiting can be an active choice. Preserve existing protections, identify what would trigger immediate action and assign someone to watch. Continuing a known harmful behavior while waiting for a cleaner experiment is a different decision and needs explicit attention.

## Design the smallest complete trial

1. **Define the mechanism.** Give the service owner an if-then prediction. If customers see the actual custody event and advisers receive the original question, fewer people should need to repeat the same inquiry.
2. **Set eligibility before assignment.** Use authenticated, single-parcel, supported-region inquiries during staffed hours. Check scope before any account lookup. Document the ordinary route for all other traffic.
3. **Specify authority.** Let software verify source type, freshness and entitlement. Permit the model to suggest wording within approved bounds. Require a person for disputed evidence or commitments outside the informational task.
4. **Build a prototype with no live consequences.** Use synthetic cases including partial returns, missing events, outdated policy, denied access and delayed scans. Compare intended and actual behavior at each handoff.
5. **Rehearse failure with operators.** Exercise a timeout after dispatch, an unavailable reviewer and a correction after closure. Require a named owner to demonstrate the recovery.
6. **Expose gradually.** Begin with replay, proceed to observation without customer-facing action, then a staffed live comparison. Use a separate run-in for tuning. Freeze the measured version and define a maximum exposure.
7. **Review mature results.** Keep assignment, actual exposure and fallback use distinguishable. Decide whether to retain the version, redesign it or end the trial. Require new approval for broader authority.

## Define what the assistant can say

For a fresh, authorized carrier acceptance, an approved rendering might read, “The carrier scanned your parcel at 09:02. We have no confirmed warehouse scan yet.” If the lookup fails, the second sentence must change. “I cannot check warehouse receipt right now” preserves the distinction between a negative result and an unavailable check.

Separate event age from evidence freshness. A parcel can legitimately have a three-day-old last event in a view refreshed seconds ago. A three-minute-old event copied into a disconnected projection may already be superseded. In the pilot, require a successful source check within five minutes of the reply and show the separate event time. The five minutes are an illustrative operational choice for this service.

The model may classify a paraphrased question. A deterministic renderer selects the factual status clause from validated fields. If the classification is ambiguous, ask one clarifying question or offer a person. Evaluate the classifier on questions that mention several intents. A good answer to a wrongly selected intent still fails the episode.

### When several agents share a task

Imagine an intake agent and a policy agent both recommend escalation. If each can independently create a ticket, a single conversation can produce two callbacks. Give the existing case service sole responsibility for creation. Bind the request to the episode and action, and require repeated submissions with the same key to return the existing outcome under the agreed contract.

A timeout leaves the result uncertain. Query the case service for the recorded outcome before retrying. If the service cannot establish it, route the uncertainty to the duty lead. A generated statement that a ticket was created is insufficient evidence. In this pilot neither agent holds write authority. An authorized adviser initiates the ordinary transfer and checks acknowledgement.

## Design human oversight as real work

A useful reviewer needs time, relevant evidence, authority to disagree and a route to act. Show the customer question and source before the generated suggestion when testing for anchoring. Ask reviewers to classify a small independent sample without the suggestion. Compare missed errors and time spent. A high acceptance rate alone cannot distinguish quality from deference.

An operator who declines a suggestion should record a short reason such as wrong stage, stale evidence or unsupported promise. Do not force a long narrative during a peak. Have the quality team inspect a sample of both accepted and declined suggestions. Otherwise the learning process sees only errors the user caught.

## Intervention Design Canvas

| Commitment | Trial specification |
| :--- | :--- |
| Mechanism | Preserve custody meaning and continuity across transfer. |
| Exposure | One staffed region, one eligible episode per account, at most 500 assigned to the change. |
| Control | Approved existing service with the same mandatory protections. |
| Containment | Read-only assistance, scoped reference, ordinary human fallback. |
| Live stop | Any unauthorized action or confirmed cross-account disclosure. Pause if monitored specialist p90 exceeds 24 minutes. |
| Recovery | Duty lead routes new traffic to control and reconciles outstanding transfers. |
| Review | Day 22 if follow-up is complete. No automatic expansion. |

The p90 is the wait at or below which at least 90% of measured waits fall using the agreed rank rule. Define the start and end events before launch. Include open work in a separate age monitor so a case that never gets accepted cannot disappear from the protection.

### Recovery is more than switching a flag

At pause, freeze assignment to the changed route and record the last affected episode. Keep in-flight transfers visible. Compare requests with receiver acknowledgements. Ask an authorized operator to correct unsupported promises and contact affected customers through the approved process. Preserve evidence for review under the customer’s retention rules. Reconcile pending work before restarting.

Rehearse one rollback while a transfer is halfway through. If the old screen cannot display the new transfer reference, the operator needs a compatible reader or a controlled manual reconciliation. Removing the new software first can remove the only route to recovery.

## A useful sequence outside customer service

An accounts team wants AI to chase missing invoices. First expose whether a purchase order is awaiting approval. Next assign ownership for the overdue approval. Only then test a draft reminder for genuine missing documents. A premature reminder can send suppliers looking for invoices already submitted. Track duplicate submissions and time to payable status. If the first two changes remove most demand, the drafting feature may no longer justify its operating cost.

## Common failure modes

Shadow operation still consumes capacity and can create records. Verify that comparison calls cannot send messages or alter downstream state. Keep shadow resource use visible to operations. A pilot staffed by the designers around the clock can also hide a costly service dependency. Record intervention hours and repeat a shift with the intended operating team.

## Apply it on your next assignment

Choose one action a proposed assistant can take. Write what must be true before it acts, how a person can tell whether it succeeded and what happens after an uncertain result. Rehearse the uncertain path with the receiving operator before the happy-path demo.

## Key takeaways

- Match the intervention to the demonstrated obstacle.
- Keep factual authority and state changes explicit.
- Test human capacity and fallback compatibility under failure.
- Reconcile past effects before declaring recovery complete.

---

[← Previous · Making Engineering Decisions Under Uncertainty](09-decisions-under-uncertainty.md) · [Table of contents](../README.md) · [Next · Measuring Outcomes and Learning from the System →](11-measuring-outcomes.md)
