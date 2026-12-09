# Templates

Contents: Problem statement · Scenario · Requirement table · Acceptance patterns · Not-doing list · Open questions

## Problem statement
```
[Role] needs to [job] when [trigger], but today [pain/consequence]. Success means [measurable outcome]. Depends on assumption: [assumption].
```
No solution words (app, bot, button, dashboard) in this sentence.

## Scenario
```
S1 (core) — name
Role:
Trigger:
Steps: 1) … 2) … 3) …
Outcome (what the role now has/knows):
Failure path: when … then …
Frequency / volume (evidence or assumption):
```

## Requirement table
| ID | Requirement | Trace (scenario / goal) | Priority | Acceptance |
|---|---|---|---|---|
| R1 | [Role] needs to … so that … | S1 / G1 | Must | Given … When … Then … |
One behavior per row. Group rows under capability headings.

## Acceptance patterns
- Behavior: Given [state], When [action], Then [observable result].
- Threshold: [metric] ≥/≤ [value] measured on [sample/condition].
- Negative: Given [invalid input/permission], When …, Then [error shown + nothing changed].
- Non-functional: p95 latency ≤ X on Y load; availability; data retention period; accessibility level.
- AI/agent output: on [N] sample inputs, [rate]% meet [rubric]; named reviewer; defined handling for low-confidence cases.
Avoid "intuitive", "fast", "robust" unless defined by a measure.

## Not-doing list
```
Not in this release: item — reason (out of scope / later / needs decision)
Explicitly rejected: item — reason
```

## Open questions
| Question | Why it matters | Blocking? | Default if unanswered | Owner |
|---|---|---|---|---|

## Worked mini-example (agent product)
Raw request: "We need a bot that organizes customer feedback."
Problem: Support leads need to turn scattered customer feedback into an action list each week, but today it is read manually and issues get lost.
Scenarios: S1 weekly review (core): feedback arrives → grouped by issue → each group shows source quotes → lead approves → actionable checklist exported. Failure: low-confidence grouping flagged for manual review.
R1 Lead needs to see feedback grouped by underlying issue so that duplicates are not handled separately. Must. Acceptance: on 100 labeled samples, ≥85% of items placed in the reviewer-agreed group.
R2 Lead needs every group to link to the original messages so that claims can be checked. Must. Acceptance: each group item opens its source; no group without ≥1 source.
Not doing (v1): auto-reply to customers; sentiment dashboards.
