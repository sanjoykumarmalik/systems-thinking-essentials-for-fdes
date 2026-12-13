# Systems Thinking Essentials for Forward Deployed Engineers

*A Practical Guide to Understanding Complexity, Solving Customer Problems, and Making Better Engineering Decisions*

**Sanjoy Kumar Malik** · 2026

## Contents

- Preface
- 01 · Why Every Forward Deployed Engineer Needs Systems Thinking
- 02 · Defining the System and Its Boundaries
- 03 · Mapping the Customer Environment
- 04 · Looking Beneath the Symptoms
- 05 · Feedback Loops, Delays, and Dynamic Behavior
- 06 · Recognizing Recurring System Archetypes
- 07 · Finding Constraints and Leverage Points
- 08 · Anticipating Unintended Consequences
- 09 · Making Engineering Decisions Under Uncertainty
- 10 · Designing Effective System Interventions
- 11 · Measuring Outcomes and Learning from the System
- 12 · Systems Thinking in Action: An End-to-End FDE Assignment
- Appendix A · The FDE Systems Thinking Quick Reference
- Appendix B · Questions Every FDE Should Ask
- Appendix C · Systems Thinking Technique Selection Matrix
- Appendix D · Glossary

# Preface

If you have ten minutes before your first meeting, ask for the last case the customer had to explain twice. Ask to see what each person could see at the moment they made a decision. Leave room on the page for the person who does the work after the ticket closes.

A Forward Deployed Engineer (FDE) can often sit with that person, inspect the integration, change a prototype and come back with a question on the same day. That proximity is a privilege. It can also make the first plausible fix unusually easy to ship.

This book follows a team invited to speed up customer service. You will see a short conversation stretch across a week of work. By the end, you should be able to tell a sponsor which change deserves a trial, who could be worse off, what evidence would change your mind and who will act when you leave.

## How to use the case

Every organization, exchange, observation and number in the examples is hypothetical. An observation means something available to the fictional team. A hypothesis explains how it might have happened. A decision records what someone authorized given that uncertainty. Keep those three kinds of statements separate in your own notes.

The recurring unit is a return-status inquiry. A contact is one interaction. An episode gathers the interactions about one issue. A successful episode requires both a timely, verified answer and a follow-up window without a repeat. The distinctions matter whenever a fast response and a solved problem can diverge.

The eight steps and field forms are a practical synthesis for this book. They have no claim to independent validation or status as an industry standard. Use the forms as prompts for conversation. Keep sensitive evidence inside the customer’s approved environment.

## The method on one page

Read the numbered path in order for a first pass. The return arrows show where a discovery should reopen a decision. Use this view to decide which conversation to have next.

```mermaid
flowchart LR
subgraph S["Understand"]
direction TB
A["1 Frame"] --> B["2 Bound"] --> C["3 Map"] --> D["4 Diagnose"]
D -.-> B
end
subgraph T["Act"]
direction TB
E["5 Locate"] --> F["6 Evaluate"] --> G["7 Intervene"] --> H["8 Learn"]
end
S --> T
T -.-> S
```

1. **Frame.** Write what should become easier for whom. Specify how the beneficiary would recognize success.
2. **Bound.** Choose the starting event, observation horizon, affected parties and limits of authority.
3. **Map.** Trace one ordinary journey and one exception. Show who can see and act on each signal.
4. **Diagnose.** Compare behavior over time with rival explanations. Reopen the boundary if work disappears.
5. **Locate.** Find what limits completed outcomes and which rule or information path sustains that limit.
6. **Evaluate.** Compare alternatives with waiting. Follow side effects and specify which uncertainty could reverse the choice.
7. **Intervene.** Change the smallest coherent part of the service under explicit limits. Rehearse recovery.
8. **Learn.** Examine mature outcomes and exceptions with the owner. Retain, revise or retire the change.

A pilot can send you back to Map when a weekend team surfaces. A handover can send you back to Evaluate when nobody can operate the fallback. The engagement lifecycle describes customer commitments. These steps describe the thinking you can repeat inside each commitment.

## Part I · Understanding the Customer System

# 01 · Why Every Forward Deployed Engineer Needs Systems Thinking

At 09:10 on Monday the service director asks for the new assistant in three more regions. The release passed its tests. The average time a human spends handling a contact fell from eight minutes to six. At 09:25 a supervisor asks for an extra person on the returns desk. Customers keep calling to find out what the assistant meant by “received.”

Open one order. The carrier received the parcel on Friday. The warehouse has yet to scan it. The customer wants to know whether the merchant has accepted the return. On three screens the same word describes three different events. Each screen has displayed exactly what its designer intended.

You have until Thursday to advise on expansion. Where do you start?

## Frame the assignment around a promise

A system is a set of elements whose connections produce behavior over time. Here the elements include people, rules, software and records. A supervisor’s choice about which clock to display changes how long advisers investigate. An integration determines which event an adviser can see. A customer decides whether to wait based on the sentence the adviser sends. Together those relationships make this a socio-technical system.

A linear account is useful for one part of the incident. A carrier event entered the pipeline, a mapper dropped the source, a template printed a label. Trace the transformation and you can reproduce the defect. But repair the label and customers may now ask for a warehouse date. If advisers cannot get one, calls could lengthen while repeat contacts fall. Or the clearer label may prompt more calls from customers whose parcel is overdue. Both responses are plausible.

Use expert analysis for a complicated task such as reconstructing a message from six versioned transformations. Use a bounded probe when the relevant behavior depends on how people adapt to a change. This distinction draws on Snowden and Boone’s account of Cynefin. A single assignment can contain both kinds of work. Classifying the entire enterprise as complex gives you little guidance about what to do by Thursday.

## Follow the work that crosses a team boundary

Read this context map from the customer through the digital and human routes. The return path shows how an unanswered question can arrive as fresh demand. Use it to choose whose records to request before accepting the launch figures.

```mermaid
flowchart TD
A["Customer"] --> B["Digital assistant"]
B --> C["Case desk"]
D["Warehouse events"] --> B
D --> C
C --> E["Specialist"]
E --> A
F["Handling target"] --> C
A --> C
```

An individual team can improve its own performance while the service deteriorates. This is local optimization. The resulting pattern can be emergent. Nobody designed a second queue of customers waiting at home for a meaningful answer. It arose from the interaction of a label, a closure rule, a reporting boundary and a decision to try another channel.

The useful test for emergence here is practical. Could you have predicted the size of that queue from the template’s unit tests? To estimate it, you need to know how often the events disagree, what customers understand, when advisers close and how long the next scan takes. Give each question to the person in a position to answer it.

## The first forty minutes

1. **Bring a pair of cases.** Ask the supervisor for one routine closure and one callback with permission to review both. Start from the customer’s words. Write the question in language the customer would recognize.
2. **Replay the promise.** Ask the adviser what was displayed and what they expected to happen next. Capture the event source, wording, time and next responsible team. A current screen can contain facts that arrived after the reply.
3. **Walk past closure.** Ask the analyst to trace the same issue through voice and messaging. Count a second contact even when a new ticket was issued. Mark uncertain matches separately.
4. **Find the trade.** Put minutes saved beside effort transferred to other people. Ask finance which minutes could actually reduce spend and which might free capacity for other work.
5. **Offer a decision.** Give the sponsor a choice between extending the current route and holding expansion while a narrow correction is tested. Name the result that would justify reconsidering the hold.

The output is a short problem statement with a measurement agreement. If you leave with only a list of defects, the director still has to decide whether fixing them would make the expansion worthwhile.

## What the director sees on Thursday

In two historical groups of 1,000 eligible episodes each, the analyst reconstructs whether a correct status reached the customer within 24 hours and whether the customer contacted support again about it during the first seven days. These groups are called H0 and H1. H1 follows the introduction of the faster route.

| Measure | H0 | H1 |
| :--- | :--- | :--- |
| Human minutes per handled contact | 8 | 6 |
| Episodes with a repeat | 150 | 220 |
| Verified successes | 800 | 720 |
| Service spend in dollars | 8,000 | 8,100 |

The handling average fell by one quarter. The service delivered 80 fewer verified successes in an equally sized group. Dividing all included spend by successes gives $10.00 and $11.25. A director who bought faster handling has evidence of progress. A director who bought more resolved issues per dollar has reason to pause.

Avoid multiplying the two minutes by 1,000 to claim a saving. Some episodes never reached a human. Others used several human contacts. The average has a different denominator. Ask for the actual count and total staffed minutes by role before estimating capacity released.

These figures do not isolate the effect of the assistant. A promotion may have changed the mix of returns. A warehouse delay might explain both the surge in calls and the pressure to close. The decision available today is narrower. The service has failed to demonstrate that the faster route merits expansion. The sponsor can commission a comparison that separates explanations.

### How to say it in the room

“I can reproduce the reduction in handling time. We also found that a carrier scan and a warehouse receipt look identical in the reply. We cannot yet say how many callbacks that explains. May we hold the next region for one measurement window and test distinct wording on cases where we know the source?”

This wording preserves the engineering team’s achievement, states a limit on the evidence and makes the cost of waiting discussable. A hold needs an expiry and a decision owner. Otherwise a reasonable request for more evidence can become a way to avoid accountability.

## A second setting

A distribution center installs faster picking software. Picks per hour climb. Trucks still depart late. Walk one order to the dock and you may find that partial orders now occupy every packing station while staff wait for the last item. A useful experiment releases complete batches to one station. Measure dispatches before cutoff and the age of the oldest incomplete order. A perfect dispatch score obtained by abandoning awkward orders would recreate the original mistake.

## Field tool · The promise test

Write a sentence with five blanks. “When ___ happens, ___ needs ___ by ___, and we will check ___ afterward.” For the return desk, the trigger is an authenticated inquiry, the beneficiary is the customer, the need is an accurate status, the deadline is a day and the follow-up is a week of same-issue contacts. Ask a skeptical colleague to construct a case that satisfies the sentence while leaving the customer worse off.

One such case is a customer who receives an accurate but incomprehensible answer and gives up. Add a small comprehension check to the review sample. Retain the original metric so a changing definition cannot manufacture a trend.

## Apply it on your next assignment

Take a success slide from your latest release. Circle the unit in its denominator. Find the person who handles the next exception and ask them to draw their own denominator. Rewrite the slide as a decision with both measures and a date for review.

## Key takeaways

- Start with a promise that survives the end of a session.
- Pair a reproducible technical trace with evidence of how people respond.
- Account for transferred work before claiming savings.
- Give the sponsor a bounded decision when the causal story is incomplete.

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

# 03 · Mapping the Customer Environment

The architecture slide shows a direct line from the order system to the assistant. The warehouse lead says the assistant could not possibly have seen Friday’s acceptance event. The integration owner says the feed was healthy all weekend. Both can be right. A healthy feed may contain only the events selected for publication.

Start with a blank page and one timestamped question. Keep the architecture slide nearby. You will need it when the evidence diverges from the design.

## Map a capability through several views

A business capability describes something the organization must be able to do, independent of the current application. “Explain the current custody of a return” survives a replacement of the tracking system. Break it into identifying the order, interpreting evidence, communicating status and owning exceptions. This gives the meeting a stable vocabulary when three products all claim to handle returns.

A journey shows what the customer experiences. A workflow shows who acts and waits. A data view shows what each participant could know. An authority view shows what they could legitimately do. Build these views around the same episode. If you start each from a different case, apparent contradictions may be differences in product or region.

Use the least detail that can change your decision. A network diagram is useful if connection failure explains missing evidence. A list of every subnet adds little when the deciding question is whether a field survived a transformation.

## Build the first version from incomplete information

1. **Anchor the journey.** Obtain a permitted transcript, event history and case trail. Ask the adviser to reconstruct one question without interpreting the architecture. Put customer actions above a time line and service actions below. Leave visible gaps.
2. **Mark changes of custody.** Draw a box whenever responsibility changes. Ask the receiver to show how they know work arrived. Capture the acknowledgement or its absence. A message sent and a case accepted are separate events.
3. **Trace one decisive fact backward.** Start with the word “received.” Ask which exact value produced it. Continue through the template, retrieval result, case projection, pipeline mapping and source event. Record versions and both occurrence and arrival times.
4. **Overlay access.** Ask the identity owner which principal made each read, what customer scope was applied and whether a missing field means absent, unauthorized or unavailable. Preserve the distinction even when the customer sees the same fallback.
5. **Find informal work.** Ask a specialist to show what happens when the normal queue stalls. Record calls, shared lists and shift notes as activities. Avoid copying their contents into an engineering document.
6. **Label uncertainty.** Mark each connection observed, reported or proposed. Record the supporting reference, its date and its scope. Ask which uncertain edge could reverse the decision to expand.
7. **Replay an exception.** Let the receiving team narrate the map backward from a late case. Revise it until both ends agree where the evidence stops. Record disagreement if different shifts use different routes.

## The first map and its correction

At first the FDE has only a transcript and a case number. The customer asked whether the store had the parcel. The chat replied that the return had been received. The case closed. The first drawing contains just those three events and a question beside the middle one. Where did that assertion come from?

The analyst finds a case snapshot containing a generic receipt code. The pipeline owner retrieves the mapping in force that day. Two distinct inputs produce the same code. The knowledge editor then opens the approved article. It describes what to expect after warehouse receipt. Its text is accurate for that stage. The assistant retrieved it for a carrier scan.

Follow the solid arrows below as observed information or work paths in the reconstructed case. The dotted arrow is an adviser’s report awaiting confirmation. Trace the two paths into the assistant to decide whether editing the article alone can repair the answer.

```mermaid
flowchart TD
A["Carrier scan"] --> C["Event mapper"]
B["Warehouse scan"] --> C
C --> D["CRM snapshot"]
D --> E["Assistant"]
F["Policy index"] --> E
G["Access decision"] --> E
E --> H["Adviser"]
H -.-> I["Shift list"]
H --> J["Specialist queue"]
```

CRM means customer relationship management. The snapshot is a projection, a view assembled for a particular use. It can be fresh and still omit the distinction that matters. Retrieval-augmented generation (RAG) gives a model selected source passages to help it answer. A well-supported sentence can still be wrong for the order when the application retrieves the right instruction for the wrong stage.

### Reconstruct the information available at reply time

| Time | Trace evidence | Implication |
| :--- | :--- | :--- |
| 09:02 | Carrier accepts parcel | Custody is with carrier. |
| 09:04 | Mapper emits generic receipt | Source distinction disappears here. |
| 09:06 | CRM projection refreshed | Freshness check passes. |
| 09:08 | Article about warehouse receipt retrieved | Evidence concerns another stage. |
| 09:09 | Chat ends | No specialist owns a follow-up. |
| 14:30 | Warehouse accepts return | Later truth cannot validate the earlier reply. |

Check the clock behind each time. A warehouse device can upload scans in batches. If the recorded 14:30 is ingestion time, the actual acceptance might predate the chat. Ask for the event timestamp and its reliability before calling the earlier reply false. In this reconstruction the warehouse owner confirms 14:30 as occurrence time. That confirmation changes the classification from unsupported to incorrect.

### Add the human route

A specialist shows a second problem. When the case changes queues, the receiving screen displays the generated summary but drops the original question. “Return received” becomes the starting premise for the next adviser. The caller must first persuade the adviser that the premise is disputed.

Ask for the transfer contract. Which fields are mandatory? Who sets them? Which fields does the receiver display? A field can survive the API and disappear in the user interface. Test a synthetic transfer with a distinctive harmless phrase and inspect both ends. Count the transfer as complete only when the receiver can identify the question, evidence and next action.

Now examine the reported shift list. The night adviser explains that specialists sometimes accept urgent cases by phone. The list records who agreed to call back. If the pilot removes that workaround before the queue supports an equivalent acknowledgement, an apparently cleaner workflow may strand customers. Confirm the practice with a second shift and the process owner. Preserve the function through an approved mechanism.

## Minimum useful Customer System Mapping Template

| Connection | Evidence to capture | Failure decision |
| :--- | :--- | :--- |
| Event to projection | Source, event time, mapping version | Withhold specific custody claim if ambiguous. |
| Projection to assistant | Read scope, snapshot age, missing reason | Use approved fallback on denied or stale reads. |
| Article to answer | Effective period, region, cited passage | Reject advice for a different stage. |
| Desk to specialist | Question, evidence pointer, acceptance time | Retain sender ownership until accepted. |
| Specialist to reporting | Outcome, correction, episode key | Investigate unmatched outcomes. |

A useful map lets a stranger predict what happens when one connection fails. Ask what happens if the knowledge index is current but the transactional read times out. The correct response depends on the promise. The assistant may explain the general process while clearly saying that it cannot confirm this parcel. The authorized adviser can then determine whether a case is necessary.

## Run a validation meeting without losing the gaps

Give participants three colors or three text labels. Ask them to mark a connection they can demonstrate, one they only believe and one they wish existed. Start with the receiver. A sender often knows the payload better than the downstream decision. The receiver knows what is missing when the phone rings.

Ask platform operations to trace a degraded path. A cache can continue serving an earlier projection while the live system is unavailable. Capture the maximum age the service accepts and how the screen distinguishes a stale value from a live one. If neither is known, the map has exposed a decision for the service owner.

End the meeting by removing a box. If removing it changes no decision, exception or measurement, keep it in the detailed engineering inventory. If deleting it makes a failure inexplicable, restore it. Date the map and assign the team that must update it when an interface changes.

## Where maps mislead

One arrow can hide incompatible meanings. Label it with a verb and an object. “Publishes carrier acceptance” permits a test that “integrates with” does not. One box called “AI” can hide the distinction between retrieving evidence, drafting language and executing an action. Separate those responsibilities when they carry different authority.

In manufacturing, a quality dashboard might show a part passing inspection even though its batch remains quarantined. Trace the inspection fact and the release decision separately. A map that connects inspection directly to dispatch would invite the team to automate an action nobody authorized. The same distinction protects a return inquiry from turning into an accidental promise of a refund.

## Apply it on your next assignment

Choose one consequential noun on a customer screen. Trace it through three transformations. At each step ask what distinction was lost, whose decision relied on it and how you could reconstruct it. Return with one test fixture and one unresolved question for the owner.

## Key takeaways

- Anchor journey, workflow, information and authority views to one episode.
- Separate event time from the time a fact became visible.
- Verify receipt and usability at the destination.
- Preserve the purpose of a workaround when replacing its mechanism.

## Part II · Understanding System Behavior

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

## Part III · Solving Problems and Making Decisions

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

# 08 · Anticipating Unintended Consequences

The demonstration takes twelve seconds. A specialist opens a transfer and sees the customer’s question, a generated summary and a link to the latest scan. The supervisor asks for the same card in every queue. A night adviser asks what happens when a callback is reassigned to another region.

That question changes the design review. A card that saves time for the first reader can create a persistent copy of information in places the original system would never display it.

## Evaluate consequences by following what changes hands

A first-order effect follows directly from the change. A second-order effect follows from the first, often because another actor responds. Higher orders extend the chain. Order counts causal steps, not elapsed time or importance. A copied field can propagate to a secondary index in milliseconds. A first-order reduction in training effort may take months to observe.

Blast radius describes the people, records, services and commitments exposed to a failure. Technical scope includes caches, replicas, queues and consumers. Organizational scope includes the teams expected to correct a mistake and the people whose targets or workload change. A small traffic allocation can still have a broad effect if it writes to a shared knowledge source.

Read outward from the card. The upper branches capture useful and harmful possibilities. The dotted return to future answers is conditional on a knowledge ingestion policy. Trace it before permitting generated text into a reusable corpus.

```mermaid
flowchart TD
A["Evidence card"] --> B["Faster review"]
A --> C["Copied summary"]
B --> D["More referrals"]
C --> E["Case export"]
E -.-> F["Knowledge index"]
F -.-> G["Future answers"]
D --> H["Specialist load"]
```

## Run a consequence review

1. **State the delta.** Give participants a before-and-after example. Include a failed read and a reassignment. Bring the data inventory, interface contracts, incentives, support rota and existing incident process.
2. **Trace what persists.** Ask the application owner where each field is stored, copied, displayed, exported and eventually removed. Mark the first boundary beyond which reversal requires another team.
3. **Ask who adapts.** Have senders, receivers and customers’ representatives describe what becomes easier, harder or newly rewarded. Predict how volume and case mix might change.
4. **Follow each material effect two more steps.** For each branch, state the mechanism, likely delay and exposed population. Mark observed links separately from conjecture. Look for a return path that amplifies the original change.
5. **Construct three scenarios.** Test ordinary operation, a credible peak and a partial failure. Ask which control remains effective if a dependency is unavailable. Identify any simultaneous failures that render your fallback unusable.
6. **Run a pre-mortem.** Imagine the pilot was withdrawn a month later. Let each participant privately write the reason and the earliest signal they would have seen. Compare answers before the sponsor gives an opinion.
7. **Make a release decision.** Assign each unacceptable branch a prevention measure, detection method, response owner and residual risk decision. If a critical branch has no credible control, remove that capability from the trial.

## Worked example · How relief turns into extra demand

A transfer takes eight specialist minutes. With the new card it might take six. Forty transfers previously required 320 minutes. If advisers respond to easier transfers by sending 55, the desk now needs 330 minutes. The unit cost fell by a quarter while total effort rose by ten minutes.

The break-even volume at six minutes is 320 divided by six, or about 53.3 visits. The fifty-fourth visit takes demand above the old workload. This is a rebound effect. Lower effort per use can encourage enough additional use to offset the saving. The calculation compares workloads. It does not establish whether the new visits were valuable.

Review a sample of the extra transfers. If they are customers previously discouraged from seeking legitimate help, the higher volume may reveal unmet need. A hard referral quota would protect the queue by recreating that barrier. If many cases simply lack an available source label, fix the information path and preserve access for real exceptions.

### Follow the information branch

A generated summary says “warehouse confirmed” even though the source only shows carrier acceptance. The receiving adviser trusts the card and repeats the statement. The case closes as successful. A nightly job later includes the resolution in a retrieval index. Future assistants find several apparently consistent examples derived from that one unsupported claim.

This chain combines automation bias with dependent evidence. Three copies of a model’s sentence supply one origin. Require provenance for factual claims. Keep generated narrative distinct from source observations. Exclude unreviewed case text from the publication path and verify that exclusion with a synthetic marker. A corrected live record may leave older derived copies behind.

The team chooses a card with a source type, an event time and a scoped reference. The receiver resolves the reference under current permissions. If the receiver lacks access, the card explains that verification is unavailable and keeps an accountable route open. This reduces duplication but adds a live dependency. Test the degraded path before calling it a safer design.

## Consequence and Impact Assessment

| Scenario | Possible propagation | Signal and action |
| :--- | :--- | :--- |
| Ordinary shift | Faster transfers attract routine work | Sample referral reasons. Coach senders on available evidence. |
| Campaign peak | Shared lookup saturates and cards arrive blank | Track failed reads and oldest waits. Limit new exposure. |
| Reassignment | A new reader lacks access to the event | Check denied reads. Route verification to an authorized owner. |
| Export | Generated claims enter the knowledge index | Trace synthetic marker. Stop publication and reconcile copies. |
| Overnight outage | Card and fallback use one unavailable source | Display uncertainty and retain a named callback owner. |

A fallback can fail for the same reason as the primary path. If both the live card and the adviser screen use the same projection, escalation creates a person with precisely the same information gap. The fallback can still be useful if that person can own a callback. Describe that narrower promise explicitly.

## Policy resistance in practice

Suppose a manager responds to referral growth by asking for approval on every transfer. Advisers begin classifying difficult cases as routine follow-ups so the customer can move forward. The approval dashboard improves, the follow-up queue grows and the original reason for referral disappears. People have adapted to preserve a function the policy obstructed.

Inspect the work that bypasses the new rule before concluding that staff require stricter enforcement. Ask advisers to demonstrate a case the policy cannot express. A small addition such as an authorized “evidence unavailable” route may restore visibility. Keep the original and new route counts together during the transition.

### Another setting · Faster software delivery

A platform group shortens builds with a shared cache. Developers run more builds and the cache consumes more storage. A rarely used dependency becomes unavailable upstream, but warm builds continue passing. New teams encounter failures only when they start cold. The risk has migrated from daily development to onboarding and disaster recovery.

Schedule a periodic clean build and compare its result with cached builds. Track queue time, storage growth and the ability to rebuild a selected release from approved inputs. A faster median build is valuable only within a service that can still recover.

## When to stop following branches

Stop when the next effect cannot materially change the decision within the chosen horizon, or when a named owner has explicitly accepted and can observe the remaining exposure. Record the reason. Rare, serious consequences deserve attention even when their frequency is unknown. Resist converting uncertain likelihoods into precise scores merely to make a ranking easy.

Do not let the longest speculative chain crowd out an immediate, demonstrable defect. In the card review, a missing question on every transfer merits correction even if the knowledge ingestion path turns out to be disabled. Prioritize by consequence, evidence and recoverability.

## Apply it on your next assignment

Take the field your design proposes to copy. Find its second reader, its longest-lived copy and the first team that cannot correct it directly. Ask that team to explain how it would discover a mistake. Use the answer to choose between a copy, a reference and omitting the field.

## Key takeaways

- Track information, workload and responsibility beyond the first recipient.
- Compare total demand with the saving per use.
- Test whether a fallback depends on the same failing service.
- Give every material residual effect an owner and an observable signal.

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

## Part IV · Designing and Validating Interventions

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

# 12 · Systems Thinking in Action: An End-to-End FDE Assignment

The sponsor opens the kickoff with a procurement deadline. A contract for more digital traffic is on the table. The supplier can hold its price for four weeks. Operations has already announced a drive to reduce handling time. The engineering team expects to spend the engagement improving prompts.

The first customer trace changes the meeting. A carrier accepted a parcel on Friday. The customer read “received” and assumed the warehouse had it. On Monday a telephone adviser created a second case and asked for the tracking number again. Neither case contains a record of the other.

This chapter reconstructs the fictional engagement from intake to handover. The twenty decisions below use the same episode definition and illustrative figures as the earlier chapters. The pilot clock begins after discovery and readiness. A commercial deadline will arrive before every possible question has an answer.

## Discovery · Frame and Bound

### 1. Receive the request without promising the mechanism

Write the request in the sponsor’s language. Increase automation, reduce average handling time and decide whether to buy the next traffic tier. Ask what happens if the contract is declined. The current allocation can continue for one region. The discounted expansion price may expire.

That answer creates room for a trial. The FDE asks for the offer terms, service commitments, current reporting definitions and permission to review masked journeys. The procurement owner agrees to seek an extension. Nobody assumes the extension will be granted.

### 2. Convert the ambition into an acceptance agreement

The service director wants a dependable answer at sustainable cost. Finance wants an immediate reduction in supplier invoices. The current agreement charges a fixed minimum. A reduction in calls may release capacity without changing this quarter’s invoice.

The owners agree to evaluate verified success first, then operating cost per success and absolute spend. A gain of at least five percentage points on the observed comparison and no increase in cost per success qualify the package for a further capacity review. Those are screening criteria. They confer no automatic right to expand. The budget owner reserves any increase in total spend for explicit approval.

### 3. Interview the people who experience the transitions

The FDE speaks to the digital owner, a voice adviser, a warehouse supervisor, the knowledge editor, the reporting analyst and the duty lead. Each brings a different piece of the same case. The adviser is asked to recreate the screen available at answer time. The editor is asked which user the article was written for. The analyst demonstrates the join used for repeat contacts.

The warehouse supervisor asks a question nobody on the digital team had raised. Was there more than one parcel? The answer is no for the index case, but the question exposes a limitation of order-level evidence. It later becomes a pilot eligibility rule.

### 4. Make competing incentives discussable

| Participant | What earns credit | What may be missed |
| :--- | :--- | :--- |
| Digital owner | Sessions ending without transfer | A caller reappearing on voice. |
| Voice supplier | Short calls and quick dispositions | Time spent rebuilding context elsewhere. |
| Specialist lead | Completed reviews | Rejected work and interrupted coaching. |
| Knowledge editor | Published corrections | Defects never submitted by advisers. |
| Finance owner | Invoice reduction | Service improvement within fixed spend. |

The director agrees to review pilot outcomes at team level and to suspend individual handling comparisons for designated trial work. This applies across both comparison arms. It reduces pressure to rush the new workflow but also limits the ability to predict behavior after normal targets return. Record that limitation now.

### 5. Approve the System Context Canvas

The unit is the first eligible authenticated digital inquiry for an account, its index order and return-status intent. Follow related activity across chat, voice and the specialist desk for 168 hours from entry. Verify a correct response within 24 hours against the evidence applicable when it was sent.

The data owner authorizes the analyst to link permitted records inside the reporting environment. The FDE receives aggregate results and approved masked traces. Guest traffic, unsupported regions and known multiple-parcel orders remain outside enrollment. The service owner retains responsibility for their ordinary route. A sample after day seven will check whether repeat demand moves beyond the main window.

## Architecture and readiness · Map and Diagnose

### 6. Reconstruct the current service

The design drawing suggests the assistant reads live warehouse state. The trace reveals an intermediate case projection refreshed from a pipeline. Both carrier and warehouse inputs become a generic receipt. The retrieval query uses that label to select an article. The agent drafts an explanation. A transfer preserves its summary but drops the customer’s question from the receiving screen.

Read the top path as information and the lower branches as possible destinations. The dotted link is the missing continuity the team proposes to restore. Use the map to allocate checks to the pipeline owner, adviser and reporting analyst.

```mermaid
flowchart TD
A["Source events"] --> B["Merged receipt"]
B --> C["Article selection"]
C --> D["Digital reply"]
D --> E["Closed session"]
D --> F["Desk transfer"]
E -.-> G["Later voice case"]
F --> H["Specialist"]
G --> H
```

The team traces a synthetic transfer through a staging environment using the intended receiver role. A persisted question exists in the payload. A display rule suppresses it when the sender is the digital channel. That discovery removes a proposed new messaging service from scope. The receiver needs an authorized view of an existing field.

### 7. Read the history before assigning blame

Two mature historical groups each contain 1,000 qualifying episodes. H0 shows 800 successes and 150 repeat episodes. H1 shows 720 and 220. Mean human handling falls from eight minutes to six. Inference spend rises from $100 to $300 as more conversations invoke retrieval and drafting. The analyst separates call volume from cost per invocation before suggesting a model change.

The share entering before warehouse acceptance rises from 20% to 50%. At earlier stage-specific rates, the later mix would produce about 206 repeats per thousand. The observed 220 still deserve investigation. The head of marketing confirms that the carrier email acquired a tracking link during the interval. The team keeps notification timing on the map without claiming it caused the entire shift.

### 8. Reject a plausible explanation

The initial hypothesis is specific. Only the new model produces false warehouse claims. Archived replay shows the previous version also making them on the same ambiguous inputs. That finding rules out the word “only.” It does not establish equal error rates.

A second replay supplies distinct custody values and a matching article. The first pass produces no unsupported claims in the twenty selected cases. The knowledge editor then finds an old regional article whose effective date was lost during indexing. The team adds a version check and excludes the obsolete article for both arms. Known defects receive common protection before comparison.

The corrected diagnosis has three parts. The input loses a distinction, the article path can supply advice for the wrong stage and the receiving adviser cannot see the original doubt. Their relative contributions to live repeats remain uncertain.

### 9. Inspect the feedback paths

The FDE follows five repeated inquiries under approved review. Some create new specialist work while an existing case remains open. This establishes that a return path exists for at least some episodes. The strength of the proposed reinforcing loop between waiting, repeats and workload remains unknown.

A balancing response also exists. The duty lead borrows staff when the queue crosses a threshold. By the time the request becomes a staffed shift, the peak can have passed. The lead agrees to record request and arrival times separately. The trial dashboard adds pending coverage so supervisors can see help already on its way.

### 10. Test two archetypes against the record

Campaign closures followed by new cases fit Fixes That Fail. The team finds some linked repeats after fast closures. Shifting the Burden would additionally require evidence that repeated rescue displaced lasting repair. The editor’s calendar shows two review blocks canceled for queue work. That is suggestive. Seasonal absence could also explain the cancellations.

The service owner protects one editing block and asks for a record of postponed corrections. The team avoids declaring long-term underinvestment from two canceled meetings. The useful consequence of the archetype discussion is a new observation and a low-cost protection.

## Design review · Locate and Evaluate

### 11. Find the scarce resource

At the busiest observed slice, forty visits compete for 240 specialist minutes per hour. At eight minutes each the demand is 320. A small time study suggests that reconstructing evidence consumes about two minutes per visit on average. The FDE asks the specialist to demonstrate the quickest and slowest reconstructions.

The fastest is a direct lookup. The slowest involves a customer disputing the event itself. That distinction matters. A card can remove a lookup. It cannot resolve a dispute. The team abandons the assumption that every visit can be shortened by the same amount and asks analysts to separate routine and disputed referrals.

### 12. Put credible alternatives on one page

| Option | What it would teach | What remains exposed |
| :--- | :--- | :--- |
| Keep common protections | Whether the immediate correction is enough | Unclear handoff persists. |
| Change model | Sensitivity to generation behavior | Both models receive ambiguous evidence. |
| Show source only | Effect of clearer wording | Receiver may still reconstruct the question. |
| Show source and transfer evidence | Whether continuity improves the whole journey | Individual contributions remain mixed. |
| Add capacity only | Effect of reducing peak wait | Source confusion persists and staffing costs rise. |

The supplier proposes a sixth option, automatic refunds after a carrier scan. It exceeds the approved envelope and changes the customer promise. The service owner records it as a separate business proposal. It never enters the pilot backlog.

### 13. Run a pre-mortem with the night shift

The imagined failure is a customer receiving a promised callback that never occurs. The daytime designer expects a specialist to accept the card. The night lead explains that the queue remains visible after specialist coverage ends. An apparently successful submission can therefore sit unowned overnight.

The design changes. New exposure is limited to staffed intake with a confirmed fallback. The sending desk retains responsibility until the receiver acknowledges. The duty lead receives a list of pending handoffs at shift change and can route an unresolved case to an authorized callback owner. The card holds a scoped reference instead of copied account history.

### 14. Sign the decision record

ADR 01 authorizes a source-aware message plus a structured handoff in one region. The service owner accepts the inability to isolate the two components. The data owner approves the scoped view and linkage. Finance accepts a capped learning exercise and withholds commitment to recurring higher spend.

The service owner signs on pilot day zero. Review is due on day 22, after fourteen enrollment days, seven days of follow-up and a feed check. A missing feed postpones the decision. The duty lead can stop immediately. Only the service owner can resume after the relevant data or operational owner clears the cause.

## Prototype and pilot · Intervene

### 15. Design the comparison

The analyst prepares a shuffled allocation of 500 control and 500 changed assignments, consumed in order by the first 1,000 eligible accounts during the fourteen-day window. Eligibility is checked before allocation. Assignment persists on return. Enrollment stops at the cap or at the time limit. In this illustration the full cap is reached.

Both arms receive the same mandatory correction against unsupported claims, updated article eligibility and access checks. Control uses the existing approved generic response and transfer. The changed arm names the verified custody event and shows the question, source time and reference to the receiver. A fallback stays in its assigned arm for analysis.

A separate rehearsal uses synthetic cases and a short staffed run-in excluded before measured enrollment begins. The team locks versions afterward. A safety correction during measurement would trigger a pause, a version break and a decision about restarting the comparison.

### 16. Implement the route and prove recovery

The integration owner preserves event type and time in a read-only view. The assistant may classify intent. A deterministic rule selects the permitted factual clause. A source check older than five minutes prompts revalidation. An unresolved conflict routes to a person. Only an authorized operator can initiate a transfer through the case service.

The run-in exposes an unexpected failure. A timed-out submission appears again on refresh. The receiver already has the case. The team adds a lookup by the existing request key and a visible pending state. During a second rehearsal the operator finds the original acknowledgement and avoids a duplicate.

The duty lead tests the exposure switch. New inquiries return to the approved baseline. Existing cards remain readable by authorized staff. The team checks pending transfers one by one. The operations owner requires evidence of that reconciliation before allowing measured enrollment.

### 17. Measure the result and the cost of obtaining it

The analyst reconciles all 1,000 assignments with mature outcome records. Of 500 controls, 360 meet the success definition, 110 have repeats and 30 fail for other reasons. Of 500 changed episodes, the corresponding counts are 400, 75 and 25. The observed gain is eight percentage points, above the five-point screening threshold.

Operating spend rises from $4,050 to $4,200. Cost per verified success falls from $11.25 to $10.50. The analyst reports the rough interval from Chapter 11 and the possibility of spillover through the shared desk. A gain smaller than five points remains plausible. The finance lead declines to treat the point estimate as a guaranteed return.

The specialist p90 rises from 18 to 22 minutes. Neither arm crosses the pre-agreed monitored limit in this illustration. No unauthorized action is recorded. A reviewer finds that some advisers read the card aloud even when the customer already understands the status. The extra conversation may be useful confirmation or avoidable burden. Listen to the customer’s response before shortening it.

### 18. Change the rollout decision

The owner approves a follow-on capacity test and declines immediate expansion to three regions. The first test will simplify the receiver view for routine cases while keeping full evidence available. The second will replay campaign arrivals against the intended staffing plan. The two tests answer different questions and will be reviewed separately.

For production hardening, require a versioned event contract, peak-load evidence, a tested degraded route, access review, a staffed escalation path and a rollback drill with the normal team. Expand one staffed interval at a time after approval. Each expansion requires a mature comparison and a review of the unaffected queues. An approaching supplier deadline cannot satisfy those conditions.

Follow the decision cycle below. A breach goes directly to recovery. A mature result can reopen design even when the primary metric improves. Use the branches to determine who needs to be present at the release meeting.

```mermaid
flowchart TD
A["Limited exposure"] --> B["Live checks"]
B -->|"Breach"| C["Pause and reconcile"]
B -->|"Within limits"| D["Mature outcomes"]
D -->|"Burden shifts"| E["Revise design"]
C --> E
E --> F["Owner review"]
F -->|"Approved"| A
D -->|"Benefit sustained"| G["Scale review"]
```

## Transition and value · Learn

### 19. Transfer ownership through a demonstration

The FDE hands the duty lead a synthetic case with a missing acknowledgement and an inaccessible reference. The lead locates the approved lookup, keeps the case assigned, routes verification to an authorized colleague and records the next customer update. The knowledge editor demonstrates removal of an expired article from the index and checks the active version. The analyst reproduces the scorecard from the frozen extract.

The service owner accepts responsibility for the limited configuration and the ordinary fallback. The unresolved risks are weekend behavior, multiple parcels, unlinked callers and peak capacity. Each has a named role and a review trigger. A signed handover covers only the tested scope. Until new exposure is authorized, the team operates the approved baseline for new inquiries.

### 20. Capture field intelligence without carrying customer data

The product team receives a synthetic example in which two events map to the same display value. The proposed platform change requires event provenance wherever a factual customer promise depends on a projection. The receiving application team gets a contract test that checks what an authorized reader actually sees. The practice lead adds an overnight transfer to future discovery exercises.

At the next monthly review finance will compare actual invoices and capacity use with the original hypothesis. Operations will inspect cases appearing after day seven and the oldest pending transfer. If benefits disappear once normal incentives return, reopen the incentive map before tuning the assistant again.

## Field tool · The closing decision memo

**Decision.** Keep the broader rollout on hold. Retain the approved corrections and authorize only the next bounded study.

**Evidence.** The combined route improved observed success and unit cost. Total spend and specialist tail wait rose. The historical model-only explanation failed replay.

**Residual uncertainty.** The study cannot isolate the card from the wording, predict unstaffed-hour behavior or establish cash savings at scale. Shared queue effects may change the estimate.

**Next commitment.** Operations owns the peak replay. Finance owns the invoice check. The service owner reconvenes the decision after mature evidence and does not delegate expansion to the release pipeline.

## Apply it on your next assignment

Read this memo aloud as if you were the supplier, the adviser and the budget owner. For each role write the strongest objection and the smallest piece of evidence that could resolve it. If the answer requires a new permission, add the permission owner to your next meeting.

## Key takeaways

- Replace a traffic purchase decision with an explicit test of the customer promise.
- Reject a narrow causal claim without discarding useful uncertainty.
- Carry operational burden into the same decision as customer benefit.
- Hand over a demonstrated recovery path and a decision that can be reopened.

# Appendix A · The FDE Systems Thinking Quick Reference

## Choose the next conversation

When a sponsor asks for a component, ask what the beneficiary can do after it works. When the answer names another component, keep going until you reach an observable change in the beneficiary’s situation. Stop there long enough to define a unit, a clock and a way to detect harm.

When two owners disagree about success, have them score the same three journeys independently. One should be routine, one should cross a team boundary and one should end without confirmation. Compare the reasons for disagreement. A missing fact calls for evidence. A disagreement over whose time counts calls for a decision.

When an improvement appears immediately, look for a stock that has yet to respond. When performance oscillates, put decisions and their effective dates on the same chart. When one group benefits consistently, inspect the allocation rule that precedes the result.

## The eight checks before commitment

1. **Frame.** Can a frontline colleague recognize the intended outcome from a real case? If the proposed measure rewards an abandoned journey, add evidence of completion.
2. **Bound.** Can you name someone outside delivery scope who could absorb additional work? Arrange a permitted way to observe that burden.
3. **Map.** Can you trace a consequential assertion back to what was known at the time? If the trail ends at a generated summary, find the source.
4. **Diagnose.** Can a rival explanation account for the same event? Give the rival a fair chance by choosing a test with different predicted results.
5. **Locate.** Can you state the limiting resource in units per interval? Check whether a rule or information gap consumes that resource unnecessarily.
6. **Evaluate.** Can you identify the first consequence you cannot readily undo? Put the decision with the person who can accept that exposure.
7. **Intervene.** Can the intended operator pause new work and reconcile work already accepted? Require a demonstration before increasing exposure.
8. **Learn.** Can someone reproduce the outcome after you leave? Transfer the calculation, evidence limitations, review date and decision rights together.

## The engagement lifecycle

Use the stage numbers in the next table to read across both halves of the matrix. The companion version keeps all columns together for a workshop. A later stage can reopen an earlier decision. For example, a missing source during readiness may invalidate the architecture’s planned promise.

| Stage and objective | Question | Technique |
| :--- | :--- | :--- |
| 1 · Problem Framing & Value Discovery | Which result would justify investment? | Promise test and baseline. |
| 2 · Solution Architecture & Compliance Design | What may each actor know and do? | Boundary map and authority review. |
| 3 · Environment & Data Readiness | Can the team reproduce an exception safely? | Source trace and role rehearsal. |
| 4 · Hypothesis Validation & Prototyping | Which explanation survives comparison? | Rival predictions and replay. |
| 5 · Controlled Operational Pilot | Does the mechanism work under real demand? | Limited comparison and live monitors. |
| 6 · Production Hardening & Controlled Rollout | What breaks at peak or during recovery? | Capacity walk and rollback drill. |
| 7 · Operational Transition & Service Handover | Who can recognize and correct a failure? | Reverse demonstration by the operator. |
| 8 · Value Realization & Field Intelligence Loop | Did benefits persist and where did cost move? | Mature scorecard and variance review. |

| Stage | Evidence and decision | Risk if missed |
| :--- | :--- | :--- |
| 1 | Discovery brief. Accept the problem and baseline. | An output becomes the goal. |
| 2 | Decision record and approvals. Authorize scope. | A technical capability exceeds delegated authority. |
| 3 | Test data and readiness record. Permit replay. | The prototype relies on unavailable facts. |
| 4 | Evaluation results. Choose a pilot candidate. | A demo is mistaken for a reliable service. |
| 5 | Pilot log. Continue, pause or redesign. | Delayed harm is hidden by early success. |
| 6 | Service objectives and recovery evidence. Release in stages. | Shared infrastructure fails under combined load. |
| 7 | Runbook and accepted risks. Transfer ownership. | An exception depends on the departing engineer. |
| 8 | Benefits review and reusable test. Retain or retire. | A local improvement becomes permanent overhead. |

## When a meeting is cut short

Protect the decision, its limits and the next observation. Ask the owner to finish this sentence in their own words. “We are willing to expose this group to this change until this signal tells us to stop, and this person can restore service.” If they cannot complete it, use the remaining time to resolve the missing part. Save the rest of the workshop for later.

# Appendix B · Questions Every FDE Should Ask

Choose one question from each relevant group. Ask for a demonstration after the first answer. Record the date, role and evidence behind the answer, especially when two owners describe different versions of the same process.

## Business objectives

1. What should the customer be able to do after a successful interaction that they cannot do today?
2. Which business decision will change if the proposed technical measure improves by half?
3. Where would a reduction in effort appear in an invoice, a staffing plan or an avoided commitment?
4. Which service promise would you protect even if keeping it made the project more expensive?

## System boundaries

5. Which event starts the customer’s clock, and how much earlier is that than the first recorded ticket?
6. Where can an unresolved issue reappear under a different identifier or a different supplier?
7. Which excluded group could experience the largest change in workload or access to help?
8. What might we discover a month later that would make this week’s conclusion misleading?

## People and incentives

9. Who gets credit when this work leaves the queue, and who inherits responsibility for finishing it?
10. What does a competent operator do differently in the last fifteen minutes of a shift?
11. Which decision can an adviser technically make but would have to defend in a performance review?
12. Whose cooperation is essential even though they receive no direct benefit from this proposal?

## Workflows

13. Can you show the last case where the normal procedure would have missed the customer’s deadline?
14. How does the sender know the receiver has accepted responsibility rather than merely received a message?
15. What happens when the receiving team leaves for the day while a transfer is still pending?
16. Which manual step should we preserve until we understand the exception it catches?

## Data and knowledge

17. Which fact must be true for this answer to apply to this particular customer?
18. Can we reconstruct the exact source version visible when the decision was made?
19. What business distinction disappears when these two source values become one display label?
20. Who learns that a published instruction was wrong, and when does the corrected version reach every reader?

## Technology dependencies

21. Which dependency do both the primary route and the fallback need at the same time?
22. How can an operator distinguish a rejected request from a successful action whose response was lost?
23. What gets slower when all teams use this shared service at their individually approved peaks?
24. Which downstream consumer interprets this field more strongly than the producer intended?

## Security and governance

25. Whose authority is used when an agent reads a record or proposes a state change?
26. What happens to an existing reference after the receiving person changes role or region?
27. Which decision needs a separate approval even if the software already supports it?
28. Who can pause live use overnight, and what evidence must be preserved for the restart decision?

## Feedback loops

29. Where does a quick local fix create future work for the team that applied it?
30. How long after a decision can its first effect appear in the report used to make the next decision?
31. Which examples disappear from future training or review once automation becomes confident?
32. What response is already in progress but invisible to the person deciding whether to act again?

## Constraints

33. Which resource would actually produce more completed outcomes if it were available for one additional hour?
34. How much time at the busiest step is spent reconstructing information someone upstream already had?
35. Where does demand disappear before it can enter the official waiting list?
36. Which skill, approval or opening hour prevents nominal capacity from becoming usable capacity?

## Unintended consequences

37. If the new route became twice as easy to use, who would receive the additional demand?
38. What would remain in a customer’s possession after we reversed the software change?
39. Which neighboring team could improve its own figures by bypassing the new rule?
40. Where might an incorrect generated statement be copied and later mistaken for independent evidence?

## Outcome measurement

41. Which eligible failures have no chance of appearing in our current success report?
42. How would the result change if we applied the earlier definition to both periods?
43. How many missing or misclassified cases would be enough to reverse the proposed decision?
44. Who will compare the forecast with actual spending and customer outcomes after the project team leaves?

# Appendix C · Systems Thinking Technique Selection Matrix

The time boxes below are suggested starting points for a facilitated session with evidence already available. They exclude the time required to obtain permission, collect a full history or wait for outcomes. Choose the cheapest technique that can genuinely change the pending decision.

| Situation and evidence | Time and technique | Decision supported |
| :--- | :--- | :--- |
| A solution request and a sponsor’s target | 15 minutes, promise test | Agree on the beneficiary and the outcome to baseline. |
| Conflicting definitions across two teams | 30 minutes, context canvas | Set the episode boundary and identify approval owners. |
| Incomplete diagrams but one traceable case | 45 minutes, journey replay | Choose the first interface to verify. |
| A workaround described by one shift | 30 minutes, incentive map | Decide who must validate the replacement workflow. |
| A recurring incident with dated records | 60 minutes, Iceberg Model | Select a structural explanation to investigate. |
| A release coincides with a metric jump | 45 minutes, mix comparison | Decide whether a rollback alone is credible. |
| A queue with opening and closing counts | 20 minutes, stock reconciliation | Locate missing arrivals, exits or reclassification. |
| A repeated surge after staffing changes | 60 minutes, causal loop diagram | Test a delay or adjust the response interval. |
| Repeated temporary fixes and allocation history | 45 minutes, archetype comparison | Protect repair work or revise a feedback rule. |
| Peak demand and a service time sample | 30 minutes, capacity walk | Choose between removing work and adding capacity. |
| A proposed write across several systems | 60 minutes, impact review | Limit exposure and define reconciliation. |
| A costly commitment with uncertain returns | 40 minutes, threshold analysis | Buy information, proceed or defer. |
| A prototype with known failure paths | 60 minutes, intervention canvas | Decide whether an operational trial is supportable. |
| Mature outcomes and finance totals | 45 minutes, scorecard | Continue, redesign, expand or retire. |
| An operator and a recovery runbook | 30 minutes, reverse demonstration | Accept handover or close a specific capability gap. |

## Combining techniques when evidence is thin

**You have interviews and no event history.** Start with a map and mark every unverified connection. Pick the connection whose absence would change the design. Ask for one permitted demonstration or a synthetic replay. A feedback diagram at this point can organize questions, but it cannot establish the historical pattern.

**You have a detailed dashboard and no access to operators.** Reconcile counts, inspect denominators and segment the trend. Mark every explanation of human behavior as unverified. Present the analyst with the exact decision that needs a frontline account. Ask for an approved review through a supervisor if direct observation is unavailable.

**You have a reversible change and a long outcome delay.** Rehearse failure and identify leading indicators before exposure. Use them to stop early for harm. Wait for the lagging measure to support expansion. A leading indicator can be a useful alarm even when it is a poor substitute for the final result.

**You have a serious active incident.** Use the customer’s incident process and the authority already assigned. Preserve relevant evidence while containing harm. Schedule the broader structural review once the immediate service is stable. A workshop should never be the reason an authorized operator delays a necessary response.

## A stopping rule for discovery

For each proposed analysis, complete the sentence “If the result is different from what we expect, we will change…” If the group cannot name a decision, defer the analysis unless it is required for an existing obligation. If the result could change an irreversible commitment, ask whether the decision can be staged to obtain the evidence sooner.

# Appendix D · Glossary

## Working vocabulary

**Actor.** A person, team or service that takes an action. The actor executing a decision may have less authority than the owner accountable for it.

**Architecture envelope.** The approved range of design and operating choices in an engagement. The case uses action permissions, data scope, service limits and fallback requirements to describe it.

**Archetype.** A recurring feedback structure that suggests a possible explanation for behavior. Similar histories can arise from different structures.

**Attribution.** The judgment about how much of an observed change can reasonably be assigned to an intervention. A before-and-after difference alone leaves competing causes open.

**Balancing loop.** A closed causal path that counteracts an initial change. Delays can make a balancing process oscillate around its goal.

**Baseline.** A documented reference condition with a population, period, definitions and operating context. A concurrent control can supplement a historical baseline.

**Boundary.** A deliberate choice of which activities, people, influences and time intervals to include in a question. It may differ from the boundary of operational authority.

**Capacity.** Work a resource can sustain per interval under stated conditions. Nominal staffing can overstate capacity when skills or approvals restrict who can act.

**Causal link.** A claim about how changing one quantity influences another, holding other immediate influences constant. The sign gives direction, not size.

**Cohort.** A group sharing an entry rule and period. A mature cohort has had the full opportunity to produce the outcomes being counted.

**Constraint.** A condition currently limiting progress toward the chosen objective. Its identity can change with demand, routing or the objective itself.

**Counter-metric.** A measure chosen to reveal a cost or harm an attractive headline metric might conceal. It may inform judgment without triggering an automatic stop.

**Delay.** Time between a change and its observation, response or effect. Different delays can accumulate along the same feedback path.

**Emergence.** A property of interacting elements that becomes visible at the level of their collective behavior. It can be useful, harmful or both for different participants.

**Episode.** The operational unit used to group interactions concerning a particular customer issue. Its definition must specify identifiers, intent and time.

**Flow.** A rate of addition to or removal from a stock. Integrating the rate over an interval gives the amount moved during that interval.

**Guardrail.** A limit paired with a defined response, such as pausing exposure when a service threshold is breached. A chart without an action owner provides weaker protection.

**Intervention.** A deliberate change intended to alter system behavior. A change in access to information can be an intervention even when the workflow diagram stays the same.

**Leverage point.** A place where a feasible change could produce a significant shift in the outcome. Its effect depends on context and the surrounding responses.

**Mental model.** An internal account of how something works that guides interpretation and action. Infer cautiously and confirm with the people concerned.

**Nonlinearity.** A relationship in which equal changes in an input need not produce equal changes in the output. Thresholds and saturation are common reasons.

**Provenance.** The origin and transformation history of a claim or record. Independent-looking copies may share the same underlying source.

**Reinforcing loop.** A closed causal path that amplifies movement in its original direction. Declining use and declining investment can reinforce each other.

**Reversibility.** The extent to which an acceptable prior state can be restored within available time, authority and resources. Some effects require compensation.

**Spillover.** A change experienced by one group because another group received an intervention. A shared service queue is a common route.

**Stock.** An accumulated amount measured at a point in time. Its current value reflects past flows and the starting amount.

**Throughput.** Completed units per interval at a defined boundary. Count the unit relevant to the objective and keep rework visible.
