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

---

[← Previous · Finding Constraints and Leverage Points](07-constraints-and-leverage-points.md) · [Table of contents](../README.md) · [Next · Making Engineering Decisions Under Uncertainty →](09-decisions-under-uncertainty.md)
