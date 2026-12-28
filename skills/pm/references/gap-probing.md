# Mode: Probe (find what the user has not thought of, and ask back)

Goal: expose blind spots early and cheaply, without interrogating the user.

Contents: Lenses · How to ask · Pre-mortem

## Lenses (select by decision risk)
- Job and user: Who exactly has this problem, how often, how painful? Who is the buyer vs the user vs the affected person?
- Alternatives: What do people do today, including "do nothing", spreadsheets, existing tools, services? Why would they switch?
- Business: Who pays, how much, why? Unit economics at small scale? What does one run/use cost?
- Distribution: How do the first 10 and first 1,000 users find and adopt it?
- Supply/data: Where do data, content, inventory or partners come from, and who controls access?
- Legal/compliance/privacy/platform rules: licensing, personal data, advertising claims, platform terms, sector regulation (region-specific).
- Risk and abuse: How could it be misused, gamed, or harm someone? What if it is wrong?
- Operations: Support, moderation, monitoring, rollout, rollback, migration from today's way.
- Measurement: What number would show it works, and how is it collected?
- Timing and team: Why now, what the team can actually build/run, dependencies on other teams.
- Failure modes: What happens on error, empty data, scale, partial success, user disagreement.
- AI-specific: accuracy needed vs achievable, cost of a wrong output, autonomy and approval points, evaluation, data access, prompt-injection exposure, vendor/model dependence.

## How to ask

Use available evidence first. Ask about unresolved choices that materially change the decision, explaining the impact. Group independent questions. State consequential assumptions and never infer authorization from silence.

## Pre-mortem

For high-impact bets, identify plausible causes of failure, early warning signs and affordable mitigations. Prioritize risks that could change the decision.
