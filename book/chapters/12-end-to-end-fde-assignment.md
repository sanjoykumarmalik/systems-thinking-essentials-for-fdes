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

---

[← Previous · Measuring Outcomes and Learning from the System](11-measuring-outcomes.md) · [Table of contents](../README.md) · [Next · The FDE Systems Thinking Quick Reference →](../appendices/a-quick-reference.md)
