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

---

[← Previous · Defining the System and Its Boundaries](02-system-boundaries.md) · [Table of contents](../README.md) · [Next · Looking Beneath the Symptoms →](04-beneath-the-symptoms.md)
