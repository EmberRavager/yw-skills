# Assets, interaction and motion

## Choosing assets by purpose
- Photography/raster: real scenes, products, people, emotional storytelling. Needs user-provided or openly licensed sources (Wikimedia Commons, Unsplash, Pexels). Download locally rather than hotlinking, record source/author/license in a credits list, and open each image to confirm it matches its subject. Never use watermarked or scraped images; do not pass off generated images as real photos or evidence.
- SVG/vector: icons, diagrams, maps, simple illustration; inline when styled by tokens.
- Charts: when comparing, trending or showing distribution; label axes and units; do not use for decoration.
- 3D/WebGL: only when spatial understanding or product visualization is the point; provide a non-3D fallback and check performance on target devices.
- Video/motion graphics: demonstrations and storytelling; provide controls, captions, no autoplay with sound.

For each asset: purpose, style consistency, file size/performance, accessibility (alt/caption), responsive behavior.

## Interaction states (define for every interactive element)
default, hover, focus-visible, active, disabled, loading, success, error.
Also define for: menus/dropdowns (open/close, Esc), modals (focus trap, close paths), forms (inline validation, preserved input on error), filters/sorting (empty result state).

## Motion
- Purpose first: confirm an action, show a state change, guide attention.
- Typical durations: micro 100–200ms, transitions 200–300ms; ease-out for entering, ease-in for leaving.
- Provide a reduced-motion alternative (no movement, or opacity only).
- No motion that blocks the user from acting.
