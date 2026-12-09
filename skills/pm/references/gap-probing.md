# Mode: Probe (find what the user has not thought of, and ask back)

Goal: expose blind spots early and cheaply, without interrogating the user.

Contents: Lenses · How to ask · Pre-mortem · Output

## Lenses (scan all, report only the consequential ones)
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
- Rank gaps by consequence (what would most change the decision or the scope). Ask only the top ≤3 as questions; list the rest as "I will assume X unless you say otherwise".
- Phrase each as: the gap → why it matters → your default. Example: "Who pays? This decides whether we build for individuals or teams. Default: team leads pay via subscription."
- Frame as "You may not have considered" without judgment. Never dump a questionnaire.
- Do not ask what you can find out yourself; research it instead and bring evidence.

## Pre-mortem (use for Fit and for committed plans)
"Imagine this failed in 12 months. List the 5 most likely causes, ranked by likelihood × impact, and for each the earliest signal and the cheapest mitigation."

## Output
```
Blind spots (ranked): gap — why it matters — evidence or assumption
Questions for you (≤3): question — default
Assumed unless you object: list
Pre-mortem (if relevant): top 5
```
