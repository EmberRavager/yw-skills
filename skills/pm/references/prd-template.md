# Mode: Document (PRD / one-pager)

Use the available product context. Mark material gaps as open. Follow the requested format and save a file only when requested or required by the project.

Contents: Choose the size · One-pager · Full PRD · Design handoff block · Writing rules

## Choose the size
- One-pager: early idea or small feature; to align quickly.
- Full PRD: committed product or feature that design and development will build from.
Ask only if unclear; default to one-pager for ideas and full PRD for committed scope.

## One-pager
1. Who faces the problem, what they do today and why they would switch (evidence)
2. Goal and success measure
3. Proposed solution (one paragraph) and chosen form
4. Core scenario (trigger → steps → outcome)
5. MVP scope and not-doing
6. Key risks and riskiest assumption with the test
7. Open questions

## Full PRD
1. Overview: background, goal, success metrics, status, owners (placeholders marked)
2. Problem statement and evidence (sources)
3. First users by observable behavior, trigger, workaround, switching cost, non-users, buyer and adoption path. Separate observed evidence from recruitment hypotheses.
4. What would users choose for this task and why? Compare the strongest competing workflow, current habits and doing nothing. Cite dated sources and mark untested claims.
5. Scenarios (core, supporting, failure paths)
6. Product form and flow: chosen form and why, relevant alternatives and tradeoffs, autonomy/approval points if an agent acts, and one end-to-end session storyboard (user action → system response → what the user now has)
7. Requirements table: ID, requirement, trace, priority, acceptance
8. Rules, edge cases, states
9. Non-functional: performance, security, privacy/compliance, accessibility, localization, cost
10. Data and analytics: events, metrics, evaluation set for AI behavior
11. Dependencies, integrations, rollout and rollback plan
12. Risks, assumptions and mitigations
13. Release scope: MVP, later, not doing
14. Open questions and decisions log
15. Appendix: research sources and notes

## Design handoff block (include for interface work)
For a standalone design brief or an optional `$design` handoff, provide the completed block or the path to this PRD:
```
Primary goal (one conversion/task):
Audience and context of use (devices, language, market):
Product form chosen:
Pages/screens: name — role — questions it answers — primary action — content it needs
Lead content per page (the one thing worth the biggest space):
Running example / thread asset (if any):
Name, subject and any native visual metaphor:
Tone (3 adjectives + what to avoid):
Brand/system constraints (existing design system, colors, fonts):
Real content and sources (with dates) vs sample data to be labeled:
Required interactions and states:
Constraints (tech stack, performance, accessibility, deadlines):
Open questions that affect design:
```
Keep the handoff in the requested deliverable. If a prototype is requested, let the reader try the critical decision, a failure and recovery. Link these states to requirement IDs. State exactly what runs live, what is replayed, and what is simulated. A design review does not authorize product acceptance.

## Writing rules
- Plain, specific language; one behavior per requirement; measurable acceptance.
- Every number, claim or quote is sourced or labeled assumption.
- Keep decisions and their reasons; keep rejected options in one line each.
- Do not pad. A short accurate document beats a long vague one.
- Include relevant design or development handoffs when needed.
