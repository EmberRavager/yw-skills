# Mode: Breakdown

Goal: turn a vague idea, large request, feedback pile or draft PRD into a traceable, testable, prioritized breakdown. Templates in `templates.md`; coverage and prioritization in `checklists.md`.

Contents: Size · Steps · Quality checks · Output

## Size and input type
S (one small feature): mini breakdown (problem, 1–3 scenarios, requirement table with acceptance, questions). M (one feature area): all steps. L (multiple roles/systems/phases): all steps plus epics, phasing, dependency map. For a feedback pile, cluster items by underlying need first.

## Steps
1. **Goal**: who asked, why now, desired outcome, success measure (mark assumption if not given). No solution words in the goal.
2. **Real problem**: list `Request → underlying need → evidence`. Challenge requests with no evidence. Write the problem statement (1–2 sentences) and the key assumption it depends on.
3. **Users and scenarios**: roles (user, approver, affected, operator). For each scenario: trigger → steps → outcome, plus main failure path. Mark core vs supporting.
4. **Requirements**: group into capabilities; IDs R1…; "Role needs X so that Y"; one behavior each; trace to scenario and goal. Run the coverage check in `checklists.md` (use the agent-specific list when an AI agent is involved).
5. **Rules and edge cases**: business rules, valid/invalid input, state changes, exceptions, empty/loading/error states, limits (volume, size, time, cost), partial failure.
6. **Acceptance**: each Must/Should gets a runnable criterion (Given/When/Then or measurable threshold). For AI behavior define sample inputs, rubric, pass threshold, reviewer.
7. **Prioritize and phase**: Must/Should/Could/Won't with reasons tied to the goal; MVP = smallest set that makes core scenarios work end to end including failure paths; dependencies; riskiest assumptions with cheapest tests; "not doing" list.
8. **Open questions**: question → why it matters → blocking? → default → owner. Blocking ones go to the user first.

## Quality checks (pass/fail with one line of evidence)
Problem statement has no solution words · no orphan requirements · every scenario has a failure path · every Must has runnable acceptance · specific "not doing" list · assumptions labeled · MVP explainable as one end-to-end session.

## Output order
Problem and goal → users and core scenarios → requirement table (ID, requirement, trace, priority, acceptance) → rules/edge cases/non-functional → MVP and not-doing → dependencies and risky assumptions → open questions → quality check → handoff.
