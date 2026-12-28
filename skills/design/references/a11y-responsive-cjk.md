# Accessibility, responsive, and Chinese (CJK) typography

## Accessibility (target WCAG 2.2 AA)
- Contrast: body ≥ 4.5:1; large text and UI boundaries ≥ 3:1.
- Keyboard: all functions reachable; logical tab order; visible `:focus-visible` style; no keyboard traps in modals (Esc closes, focus returns).
- Semantics: use real `button`, `a`, `nav`, `main`, headings in order; labels tied to inputs; alt on informative images.
- Color is never the only signal (add icon/text for status).
- Touch targets ≥ 44px. Respect `prefers-reduced-motion`.

## Responsive
- Use the project’s target devices. If unspecified, choose representative widths for the intended audience.
- Mobile is a re-layout: reprioritize content, collapse navigation deliberately, keep the primary action reachable.
- No horizontal page scroll; wide tables scroll inside their own container or reflow.
- Fluid type and spacing; no fixed pixel widths on containers.

## Chinese / CJK UI
- Reply and write UI copy in the audience's language; follow the user's language by default.
- Font stack with fallbacks, e.g. `"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans SC", system-ui, sans-serif`. Check the font actually loads/renders.
- Body line-height about 1.7–1.8 (higher than Latin); body size ≥ 14px on dense tools, 16px for reading.
- Do not add positive letter-spacing to Chinese body text; headings at most tiny tracking.
- Avoid bold-heavy and all-italic styles; Chinese has no true italic. Use weight or color for emphasis.
- Mixed Chinese/Latin: use a Latin font that matches the Chinese font's weight and x-height; keep spacing consistent between Chinese and Latin/digits.
- Use `text-wrap: pretty` / `word-break: keep-all` carefully; check that lines do not break awkwardly or orphan punctuation.
- Use Chinese punctuation in Chinese text; keep quotation and number formats consistent (dates, currency).
