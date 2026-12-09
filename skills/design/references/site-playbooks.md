# Site playbooks

Pick the playbook matching the product, then adapt. Contents: A. Promotional / content sites · B. Tool / admin UIs · Worked example: Hangzhou travel site.

## A. Promotional / content sites (travel, brand, event, portfolio)
Goal: create feeling and trust fast, then lead to one action.

**Direction**
- Derive the concept from the subject's own culture, place and materials, not from a generic palette. Write the concept as one sentence ("misty ink-wash lake, tea-green on rice-paper").
- Visual strength comes from: large typographic hero, a restrained 3–4 color palette with one sharp accent, generous whitespace, strong imagery, and varied composition per section.
- Give each screen a different composition (full-bleed, asymmetric, horizontal scroll, timeline, list). Avoid repeating one card grid.

**Craft**: apply the three principles in `award-craft.md` (lead item gets the biggest space; usage process sets the scroll rhythm; visual language comes from the subject).

**Narrative rhythm** (adapt order): emotional opening → one-line positioning → the main attractions/products (editorial, not equal cards) → a concrete plan/route/package → practical info → clear final action.

**Content depth**
- Each section carries real, specific information (names, reasons, how long, when best, what to eat/do). Search to confirm; keep sources.
- Time-sensitive facts (prices, opening hours, reservation rules, events): fetch from an official source, show "as of <date>, source", or say "check the official site before you go". Never state them from memory.

**Imagery (you are online, but be careful)**
Priority order:
1. User-provided assets.
2. Openly licensed images (Wikimedia Commons, Unsplash, Pexels): download into the project's `assets/`, do not hotlink; keep a `credits` list (source, author, license) and show attribution where the license requires it. If you cannot download, hotlink only from a stable image CDN and add `onerror` fallbacks.
3. Original SVG/CSS art (ink-wash mountains, mist gradients, silhouettes, patterns) built to the chosen concept.
Always open the image and confirm it shows the stated subject. Never use images from unknown scraping sources, watermarked images, or generated images presented as real places. Reserve aspect ratios so layout does not jump.

**Fonts**: self-host or use a system fallback stack; do not rely on a font CDN that may be slow or blocked for the audience. Chinese web fonts are large; subset or limit to headings.

**Motion**: slow, purposeful (parallax mist, staggered reveals on scroll, route line drawing). Respect reduced motion.

**Primary action examples**: save the route, download the itinerary, book, contact. Make it reachable from every screen (sticky bar on mobile).

## B. Tool / admin UIs (dashboards, agent consoles, workspaces)
Goal: speed and clarity for repeated use.
- Start from the existing design system. Density over decoration; consistent components; predictable layout (sidebar + list + detail, tabs, toolbar).
- Design all data states first (empty, loading, error, long text, many rows, permissions).
- Keyboard flows, filters, bulk actions and status feedback matter more than imagery.
- Expressive visuals only at the edges (empty states, onboarding, brand accent).

## Worked example: "做一个杭州旅游宣传网站"
Brief (assumptions): audience = domestic first-time free travelers, 25–40; goal = plan a trip (save/share a 3-day route); tone = elegant, calm, poetic but practical.
Concept: "烟雨西湖" — rice-paper background, ink-black text, Longjing tea-green secondary, cinnabar-red seal accent.
Pages (single long page + route detail is enough for M):
1. Hero: full-screen misty West Lake SVG/photo, large vertical or oversized title, seal-style tag, scroll cue.
2. Positioning: one line on what makes Hangzhou worth a trip + 3 quick facts (sourced).
3. Four seasons at the lake: horizontal scroller or tabs, one mood per season, best viewing spots.
4. Must-see places (West Lake, Lingyin Temple, Xixi Wetland, Longjing tea villages, Hefang Street…): editorial asymmetric layout; each with why go, how long, best time.
5. 3-day routes: timeline with map-like route line; day tabs; times and transport hints (verify via search).
6. Food & tea: short list with what to try and where, no invented prices.
7. Practical info: transport, best seasons, reservation/ticket notes with source + "as of" date.
8. Final action: "save / share this route" plus footer with credits and sources.
Verification scenarios: (1) first-time visitor understands the offer in 5 seconds and finds the 3-day route; (2) mobile user switches day tabs and reaches practical info; (3) all image sources load and have credits.
