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

---

[← Previous · Contents](README.md) · [Table of contents](README.md) · [Next · Why Every Forward Deployed Engineer Needs Systems Thinking →](chapters/01-why-systems-thinking.md)
