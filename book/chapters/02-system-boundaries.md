# 02 · Defining the System and Its Boundaries

“Voice belongs to another supplier.” The digital product owner draws a line around chat and puts the phone desk outside it. Procurement agrees. The analyst points out that a caller receives a fresh identifier. If the line stands, a transfer to voice can count as a successful digital resolution even when the caller spends an hour repeating the story.

There are two legitimate questions here. Which service can the supplier change? Which outcomes must the customer observe to judge that change? Draw a separate line for each.

## Bound the question before bounding the technology

A subsystem has connections and a purpose of its own within a larger arrangement. The assistant can provide a quick explanation. The returns service must give a dependable account of an order. The broader business must manage the return itself. Moving upward one level changes which failures are visible. Moving downward reveals what can actually be altered.

A boundary is a choice about what to include in a particular inquiry. The environment contains influences you will treat as given for that decision. A carrier outage can be external while the service’s response to missing scans remains internal. If you later negotiate the carrier contract, the outage reporting process may move inside.

Meadows emphasizes the behavior a system produces. Checkland’s work on different perspectives helps explain why competent participants can disagree about the system of interest. Ask each participant to finish “This service exists to…” and then inspect what gets rewarded on a busy afternoon. A dashboard weighted toward closed conversations can coexist with a sincere commitment to resolution. It tells you which result is easiest to act on under pressure.

## Make authority visible

The inner box contains the proposed changes. The outer box adds work the team needs to observe through approved reports. The carrier supplies evidence from outside both. Follow the arrows that cross a line and put an owner beside each crossing before approving the pilot.

```mermaid
flowchart TD
X["Carrier"]
subgraph O["Observe with permission"]
subgraph I["Change under pilot approval"]
A["Status label"] --> B["Handoff card"]
end
B --> C["Specialist queue"]
C --> D["Repeat report"]
end
X --> A
```

An observation boundary grants no entitlement to data. The voice supplier might provide aggregate callback counts through an approved analyst. The FDE may receive only counts and a quality assessment. If the proposed linkage is disallowed, revise the evaluation or narrow its claim. Silently treating invisible callers as satisfied customers would defeat the purpose of the wider boundary.

## Run a boundary workshop

1. **Choose a decision and a clock.** Invite the sponsor, service owner, supplier representative, analyst, privacy reviewer and a frontline adviser. Bring the service promise, escalation agreement, sample journey and data inventory. Ask which decision is due and when it becomes expensive to reverse.
2. **Specify the unit.** Agree on the first qualifying event and define when the same issue becomes a new one. Write down how you will handle an account with multiple orders. Test the rule on a genuinely awkward example.
3. **Draw the operational line.** Follow work from first inquiry through late corrections. Mark each place that can send work back or absorb a failure. Include work done outside the case application.
4. **Draw the technical line.** Mark the systems whose state or availability can change the answer. For each external interface record the promise you rely on and the signal that would reveal a breach.
5. **Draw the organizational line.** Separate the person who operates a process from the person who can amend it. Ask who may pause exposure on a weekend and who can authorize a restart.
6. **Test the time horizon.** Compare a day, a week and a full return cycle. Ask which harm becomes invisible at each cutoff. Assign a later sample for slow effects.
7. **Negotiate exclusions.** Give each exclusion a rationale and a trigger for reopening it. Leave with a signed scope note or an explicit list of approvals still outstanding.

## A completed System Context Canvas

| Dimension | Working agreement |
| :--- | :--- |
| Decision | Should one region test a clearer status and a structured transfer? |
| Purpose | Give a timely, correct answer that holds up through follow-up. |
| Entry | First authenticated digital return-status inquiry for each enrolled account. |
| Unit | One account, its index order and that intent. Retain one episode per account. |
| Observation | Chat, linked voice, specialist work and status evidence through 168 hours from entry. |
| Control | Approved wording, handoff fields and routing for eligible traffic. |
| Outside | Carrier operations, refund execution and supplier staffing contracts. |
| Authority | Service owner decides exposure. Data owner approves linkage. Duty lead can pause. |
| Uncertainty | Guest callers may evade matching. Audit linkage coverage by route. |
| Reopen | Investigate later contacts if the day-eight sample shows a displaced peak. |

The canvas excludes a second order from the primary count even if its question resembles the first. That choice reduces confusion about which event the reply described. It also limits what you can say about heavy users. Keep a count of excluded orders. If they absorb much of the workload, the pilot cannot support a full staffing forecast.

### Test three awkward journeys

A customer starts chat at 23:55 and calls at 00:05. A calendar-day join misses the callback. Measure elapsed time from entry using a common time standard. Preserve local dates separately for staffing and holiday analysis.

A customer asks about a return and later about a refund on the same order. The wording changes because the first reply implied the money was on its way. Have reviewers distinguish a new request from a continuation of the original uncertainty. Retain disputed cases for a sensitivity check. A simple exact match on intent codes can hide a change in language caused by your intervention.

A family shares a phone. Matching on the phone alone could connect unrelated cases. Ask the approved linkage service to return an unresolved match category. A narrower defensible measure is preferable to a wide measure that merges different customers. Record how much of each channel remains unobservable.

## Sort commitments from guesses

An external dependency can be inconvenient without being fixed. In the case, the assistant has no authority to issue refunds. That is a constraint under the current approval. “The voice supplier cannot help” is an assumption until someone checks the agreement. “We do not know how many guest calls relate to a chat” is an unknown. These statements require different actions.

For a constraint, record who set it, where it applies and when it is reviewed. For an assumption, identify a cheap check and the decision it could change. For an unknown, first ask whether the decision would differ at either plausible extreme. If it would, assign an investigation or reduce exposure. If it would not, retain it as a limitation and move on.

### When the line is too wide

A group trying to settle warehouse modernization, carrier performance and call routing in one pilot will struggle to learn which change mattered. Include a dependency in the map when its failure changes the decision. Include it in the intervention only if leaving it unchanged makes the trial unsafe or uninterpretable.

Consider an internal payroll inquiry. An employee asks whether an address update was accepted. The portal team can change the confirmation message. The payroll team owns the cutoff. The bank controls settlement. For the confirmation decision you need the accepted timestamp and the next applicable payroll run. Redesigning settlement adds little. If the message promises a payment date, settlement reliability immediately matters. A single verb can widen a system boundary.

## Field tool · The empty chair

At the end of the workshop, name someone affected who was absent. Write the most credible objection they would raise. The overnight lead might ask who will clear transfers when the daytime specialist logs out. Give that lead the draft and a chance to correct the objection. Until then, mark it as a hypothesis. Never convert imagined consent into a release approval.

## Apply it on your next assignment

Draw the smallest box your contract allows you to change. Around it draw a second box that includes whoever pays for failure. Find one arrow crossing both. Record its owner, evidence, permitted use and what you will do if the evidence is unavailable.

## Key takeaways

- Separate what you can change, what you can observe and what you assume.
- Test the episode definition on midnight, mixed-intent and ambiguous-identity cases.
- Give each material exclusion a trigger for reconsideration.
- Obtain actual agreement from the people carrying residual work.

---

[← Previous · Why Every Forward Deployed Engineer Needs Systems Thinking](01-why-systems-thinking.md) · [Table of contents](../README.md) · [Next · Mapping the Customer Environment →](03-mapping-customer-environments.md)
