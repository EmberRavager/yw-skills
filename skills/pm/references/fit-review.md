# Mode: Fit (does this product or plan fit?)

Interpretation: judge whether a product idea, plan or PRD fits (1) the stated requirement and goal, (2) real user problems, (3) the market and business reality, (4) feasibility and risk. If the user means something narrower, say which part you checked.

Contents: Checks · Verdict · Output

## Checks (score each Strong / Mixed / Weak / Unknown, with reasons and evidence strength)
1. **Requirement fit**: Does the plan satisfy the stated goal and core scenarios? Trace goal → scenario → requirement → acceptance; list uncovered scenarios and requirements with no goal.
2. **Problem/user fit**: Is the pain real, frequent and costly? Evidence of demand (not opinions of friendly users)? Are alternatives and workarounds understood? Why would users switch?
3. **Market and business fit**: Competitor landscape, differentiation that survives imitation, willingness to pay and who pays, distribution path, unit economics at small scale, timing.
4. **Form and experience fit**: Does the chosen form (chat, workflow, background agent, embedded tool, site, report…) match the job, moment, latency and cost of error? Compare against at least two alternative forms and say why this one wins; check autonomy and approval points when an AI agent acts.
5. **Feasibility and risk fit**: technical and data feasibility, accuracy needed vs achievable, cost per use, legal/compliance/privacy, operational load, dependency on vendors.
Run a pre-mortem (see `gap-probing.md`) for any plan the user intends to commit to.

## Verdict
Choose one: **Go** · **Go with changes** · **Rework** · **Stop/Reconsider**.
State confidence (High/Med/Low), the 2–3 reasons that decide it, and what evidence would flip it. Weak or Unknown on problem fit or business fit cannot be rescued by strong execution plans; say so.

## Output
```
Verdict + confidence
Fit table: check — rating — key evidence (sourced) — gap
Top risks (ranked) with earliest signal and mitigation
Changes that would make it fit
Cheapest next tests
Questions for you (≤3, with defaults)
```
Do not soften a negative verdict to be agreeable; do not manufacture negatives either. Separate what is known from what you could not verify.
