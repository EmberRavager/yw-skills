# Mode: Fit (does this product or plan fit?)

Interpretation: judge whether a product idea, plan or PRD fits (1) the stated requirement and goal, (2) real user problems, (3) the market and business reality, (4) feasibility and risk. If the user means something narrower, say which part you checked.

Contents: Checks · Verdict · Output

## Checks (select relevant dimensions and explain the evidence)
1. **Requirement fit**: Does the plan satisfy the stated goal and core scenarios? Trace goal → scenario → requirement → acceptance; list uncovered scenarios and requirements with no goal.
2. **Problem/user fit**: Is the pain real, frequent and costly? Evidence of demand (not opinions of friendly users)? Are alternatives and workarounds understood? Why would users switch?
3. **Market and business fit**: Competitor landscape, differentiation that survives imitation, willingness to pay and who pays, distribution path, unit economics at small scale, timing.
4. **Form and experience fit**: Does the chosen form (chat, workflow, background agent, embedded tool, site, report…) match the job, moment, latency and cost of error? Compare plausible alternatives where they change the decision; check autonomy and approval points when an AI agent acts.
5. **Feasibility and risk fit**: technical and data feasibility, accuracy needed vs achievable, cost per use, legal/compliance/privacy, operational load, dependency on vendors.
For consequential decisions, consider likely failure modes (see `gap-probing.md`).

## Verdict
Recommend a course of action, explain why and state what would change it. Flag gaps in demand or business viability even when execution looks sound.

## Optional output
```
Verdict + confidence
Fit table: check — key evidence (sourced) — gap
Top risks (ranked) with earliest signal and mitigation
Changes that would make it fit
Cheapest next tests
Open decisions that need user input
```
Do not soften a negative verdict to be agreeable; do not manufacture negatives either. Separate what is known from what you could not verify.
