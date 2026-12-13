# Return-status automation · Case record

All data are synthetic. The business decision concerns a traffic expansion. The observed service outcome concerns one customer issue. The team authorizes a trial and withholds the broader release.

## Reproduce the case

Run `python3 verify.py` here with Python 3. The [cohort ledger](cohorts.csv) contains independent groups. H0 and H1 are historical. Control and Changed are concurrent pilot arms. The [queue ledger](queue.csv) is a separate six-block exercise. The script checks totals, unit costs, uncertainty, mix adjustment and queue balances. These are aggregate examples. Raw traces, individual randomization and wait distributions cannot be reconstructed from the totals.

Each eligible account contributes its first authenticated single-parcel return-status inquiry in the supported staffed scope. Count a correct answer delivered within 24 hours and no repeat through 168 hours from entry as success. An episode with a repeat goes into the repeat bucket. Other failures include missing or late verification. These buckets partition assignments. Operating dollars include ordinary human effort, review, inference and follow-up. Setup is excluded.

## Observation log

- H0 has 60 early repeats among 200 early entries and 90 later repeats among 800. H1 has 150 among 500 and 70 among 500. The old rates applied to the later mix yield 206.25 expected repeats.
- A masked example has carrier acceptance at 09:02, merged receipt at 09:04, CRM refresh at 09:06, article retrieval at 09:08, closure at 09:09 and warehouse acceptance at 14:30. The replay refutes a failure exclusive to the new model.
- Before enrollment, both routes receive common protections. The trial adds a custody-specific clause and an evidence card. Day zero is authorization. Days 1–14 allow enrollment of 1,000 accounts. Day 22 is the first planned decision after full follow-up and reconciliation.
- For this exercise define an accepted wait from request to acknowledgement. Sort waits and use rank rounded up from 0.90 times the count. At each staffed hour examine the latest 50 accepted waits per route, using all available if fewer. When none are accepted the percentile is unavailable. Independently escalate any pending age above 24 minutes to the duty lead for immediate containment review. The aggregate p90 figures are supplied observations.
- The duty lead pauses on a monitored p90 above 24 minutes, an unauthorized action or confirmed cross-account disclosure. The service owner controls restart. Finance and operations review total cost and peak capacity before another exposure decision.

## Paired artifacts

| Chapter | Editable tool | Worked example |
| :--- | :--- | :--- |
| 2 | [System Context Canvas](../../field-toolkit/system-context-canvas.md) | [Completed](../../worked-examples/customer-service-automation/system-context-canvas.md) |
| 3 | [Customer System Mapping Template](../../field-toolkit/customer-system-map.md) | [Completed](../../worked-examples/customer-service-automation/customer-system-map.md) |
| 2 | [Stakeholder and Incentive Map](../../field-toolkit/stakeholder-incentive-map.md) | [Completed](../../worked-examples/customer-service-automation/stakeholder-incentive-map.md) |
| 4 | [Systemic Problem Diagnosis Worksheet](../../field-toolkit/systemic-problem-diagnosis.md) | [Completed](../../worked-examples/customer-service-automation/systemic-problem-diagnosis.md) |
| 5 | [Causal Loop Worksheet](../../field-toolkit/causal-loop-worksheet.md) | [Completed](../../worked-examples/customer-service-automation/causal-loop-worksheet.md) |
| 6 | [System Archetype Recognition Matrix](../../field-toolkit/archetype-recognition-matrix.md) | [Completed](../../worked-examples/customer-service-automation/archetype-recognition-matrix.md) |
| 7 | [Leverage Point Assessment Matrix](../../field-toolkit/leverage-point-assessment.md) | [Completed](../../worked-examples/customer-service-automation/leverage-point-assessment.md) |
| 8 | [Consequence and Impact Assessment](../../field-toolkit/consequence-impact-assessment.md) | [Completed](../../worked-examples/customer-service-automation/consequence-impact-assessment.md) |
| 9 | [System-Aware Decision Record](../../field-toolkit/system-aware-decision-record.md) | [Completed](../../worked-examples/customer-service-automation/system-aware-decision-record.md) |
| 10 | [Intervention Design Canvas](../../field-toolkit/intervention-design-canvas.md) | [Completed](../../worked-examples/customer-service-automation/intervention-design-canvas.md) |
| 11 | [System Outcome Scorecard](../../field-toolkit/system-outcome-scorecard.md) | [Completed](../../worked-examples/customer-service-automation/system-outcome-scorecard.md) |
| 12 | [Engagement Lifecycle Matrix](../../field-toolkit/engagement-lifecycle-matrix.md) | [Completed](../../worked-examples/customer-service-automation/engagement-lifecycle-matrix.md) |
| 1 | [Systems Thinking Checklist](../../field-toolkit/systems-thinking-checklist.md) | [Completed](../../worked-examples/customer-service-automation/systems-thinking-checklist.md) |
