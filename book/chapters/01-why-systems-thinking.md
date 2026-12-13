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

---

[← Previous · Preface](../preface.md) · [Table of contents](../README.md) · [Next · Defining the System and Its Boundaries →](02-system-boundaries.md)
