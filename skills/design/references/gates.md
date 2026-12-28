# Quality Gates — checkable criteria

Check relevant criteria on the devices in scope. Record evidence for key findings and flag anything that needs a browser but could not be verified.

Contents: Product · Content · UX · Visual · Interaction & A11y · Implementation · Asset

## Product
- Can state in one sentence: who it is for, what task it serves, why they would use it. (Evidence: the product goal)
- Every stated requirement from the user is addressed or explicitly deferred.

## Content
- Each section maps to a visitor question or the primary action; sections that map to nothing are removed or merged. (Check: list section → question)
- No lorem ipsum, "Feature One", or generic slogans. (Check: search the source for placeholder strings)
- Every number, name, logo or testimonial is real or labeled as sample data. (Check: list all figures and their source)
- Empty, loading and error states exist for each data-driven view.

## UX
- The primary action is easy to locate at supported widths. (A: screenshot. B: element position via DOM)
- The main task can be completed start to finish by clicking through. (A: scripted/manual click path. C: NOT VERIFIED)
- User can tell where they are (active nav state, page title).
- Error path: a failed action tells the user what happened and what to do.

## Visual
- Uses the existing design system, or the chosen visual direction. Colors and fonts come from tokens, not ad-hoc values.
- Visual hierarchy reflects the task priority.
- Type and spacing follow a consistent scale.
- Each item in the "AI look" checklist (`anti-patterns.md`) is either absent or justified.

## Interaction & Accessibility
- Every interactive element has a real handler or is visibly disabled. (Check: grep for empty handlers, `href="#"`, buttons without actions)
- Focus-visible style present; whole main flow reachable by keyboard.
- Body text contrast ≥ 4.5:1, large text/UI components ≥ 3:1. (B: compute from computed styles)
- Touch targets ≥ 44×44px on mobile. Inputs have labels; images have alt (or are decorative).
- `prefers-reduced-motion` respected when animation exists.

## Implementation
- App builds/starts without errors; console has no errors on load and on the main flow.
- No unintended horizontal page scroll at supported widths. (B: `document.documentElement.scrollWidth <= innerWidth`)
- No overlapping or clipped text/elements in screenshots. (A)
- Rendered result matches the stated direction (fonts actually loaded, colors applied).

## Asset (when assets are used)
- Each asset serves a stated purpose; not decoration only.
- Consistent style across assets; no AI image presented as a real photo or factual evidence.
- Images sized/compressed reasonably; layout does not shift on load.
