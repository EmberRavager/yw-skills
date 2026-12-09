# Checklists

Contents: Coverage · Agent-specific · Prioritization · Common mistakes

## Coverage (scan each; note "n/a" with reason)
- Roles and permissions: who can view/create/edit/approve/delete; admin and operator needs.
- Scenarios × states: first use, normal, repeat, empty, partial, error, recovery.
- Data: sources, ownership, format, volume, freshness, retention, deletion, privacy/consent.
- Integrations: systems in/out, auth, rate limits, failure behavior, versioning.
- Rules: calculations, thresholds, validations, conflicts, ordering, duplicates.
- Notifications and handoffs: who is told what and when.
- Non-functional: performance, scale, availability, security, compliance, accessibility, localization, cost per use.
- Operations: monitoring, logs, support path, rollout, rollback, migration from the current way.
- Measurement: events or metrics that show the goal is met.

## Agent-specific (when an AI agent is involved)
- Task boundary: what it must do, may do, must never do.
- Autonomy: what runs automatically vs needs approval; escalation triggers (low confidence, money, external messages, deletion); undo.
- Inputs: source, quality, format variety, missing data behavior.
- Output: artifact format, fidelity, uncertainty display, citations/sources.
- Evaluation: test set, rubric, pass threshold, regression process, who reviews.
- Failure modes: wrong, partial, slow, refused, tool/API failure; fallback to human.
- Trace and audit: what is recorded, who can see it, how a user finds why it acted.
- Cost and latency: budget per run, timeout, retry limits.
- Safety and privacy: data it may access, retention, prompt-injection exposure from external content.

## Prioritization
1. Tie every item to a goal; items with no goal are Won't or questions.
2. MoSCoW: Must = product has no value or is unusable without it; Should = important, workaround exists; Could = nice if cheap; Won't = explicit for this release.
3. Break ties with three qualitative reads (High/Med/Low, with a reason): value to the core scenario, effort/complexity, risk or uncertainty. Do high value + low effort first; handle high risk early by testing assumptions.
4. MVP = the minimum set that makes core scenarios work end to end, including their failure paths. A feature that only improves a non-core scenario is not MVP.
5. Respect dependencies: schedule blocking decisions and data access first.
Do not use fake precision scores; use ordered tiers with reasons.

## Common mistakes
- Writing a feature list instead of scenarios.
- Requirements that describe the UI instead of the need.
- "Must" everywhere; nothing can be cut.
- Only the happy path; no failure, empty, permission or volume cases.
- Acceptance criteria nobody can test.
- Silent assumptions presented as facts.
- Questions dumped on the user all at once without defaults.
