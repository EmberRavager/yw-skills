# Award-level craft

Use for promotional and showcase pages (landing, product site, template/marketplace, campaign, portfolio, travel/brand sites) and for the "moment" screens of tool UIs (home, empty states, run/overview pages). Dense admin screens stay with playbook B.

Contents: Three principles · Reference breakdown · Ambition ladder · Craft gate · Boundaries

Reference cases below come from the user's research on Awwwards winners. Learn the method; never copy layouts, assets, copy or code.

## Principle 1 — Give the most valuable content the biggest space
Rule: decide which single piece of content is most worth seeing, give it the dominant area, and organize everything else as an index around it. Lead with scale, weight and position, not equal cards.
- Reference: The Paper Portfolio uses newspaper masthead, columns and size contrast so a lead story and an index are obvious at a glance.
- How:
  1. List the page's content and rank it. Name the ONE lead item.
  2. The lead item takes the primary position and at least ~half the first viewport; everything else is visibly smaller and grouped (by task, topic, time).
  3. Show a worked outcome before a catalogue: visitors first see something worth using, then browse.
- Example (agent template market): one representative template in the hero as "user's problem → agent's delivered result"; remaining templates as an index organized by task.
- Example (Hangzhou site): one signature route or place (e.g. West Lake at dawn) as the lead story; other places and routes as an index by time available.

## Principle 2 — Let the usage process set the page's rhythm
Rule: choose one real piece of material and carry it through the whole page, so each screen shows one more step of how the product works. Scrolling = progress through the use.
- Reference: Shaga Odyssey turns scrolling into a simulated unboxing, revealing the controller's functions step by step.
- How:
  1. Write a scroll storyboard before building: screen → what new thing the visitor understands → what changes on screen. Any screen without a new understanding is cut or merged.
  2. Use the same asset throughout (same data, object or example), transforming it from screen to screen rather than switching to unrelated illustrations.
  3. Motion serves the storyboard: elements reveal, sort, connect in the order the product does.
- Example (agent product site): start with scattered customer feedback; scroll to see it grouped, then linked to original sources, then turned into an actionable checklist.
- Example (Hangzhou site): a single route line runs down the page and each stop opens as you reach it.

## Principle 3 — Take the visual language from the business itself
Rule: find the product's native structure (grid, timeline, ledger, route, map, newspaper) and make it the signature visual, so the most recognizable element is also a functional one.
- Reference: Terminal Industries uses visible grids, wireframes and 3D to explain yard logistics.
- How:
  1. Name the domain structure in one phrase ("a timeline of nodes", "a route line", "a cutting-room grid").
  2. Use it for layout, dividers, icons, motion and data display consistently, not as decoration.
  3. Test: removing it must also remove information or usability.
- Example (agent run page): time, nodes and execution status aligned on one timeline; expanding a failed node shows its input and retry entry. The distinctive element is also what users use to debug.
- Example (Hangzhou site): ink-wash line work and the lake's causeway/route as the structural spine.

## Reference breakdown (do before Step 5 for expressive sites)
When browsing is unavailable, use supplied references and mark missing comparisons unverified. Otherwise open 2–3 reference sites (user-supplied, or chosen from Awwwards Site of the Day/Nominees in a similar category) and write a spec, not an impression:
- Type: families, sizes (hero/heading/body/caption), weights, line-height, tracking
- Color: background/surface/text tiers, the single accent and where it appears
- Space: base unit, section padding, grid columns, margins
- Composition: how each screen's layout differs; what the lead item is
- Motion: durations, easing, what triggers it, what it reveals
- Which of the three principles above each site uses, and how
Record the spec (≤30 lines) in your reply or `docs/style-reference.md` for L/XL. After building, screenshot your result next to the references and list the 3 largest gaps; fix them in one pass.

## Ambition ladder (choose by what the product needs, not by effort)
1. Typography + asymmetric grid + scroll reveals + consistent easing: default for most pages.
2. Add scroll-driven storytelling and choreographed motion (e.g. GSAP / ScrollTrigger, smooth scroll libraries). Use for process/story pages (Principle 2).
3. Add WebGL/3D only when spatial understanding is the point (product object, map, physical space). Needs a non-3D fallback and a loading plan.

## Craft gate (add to Step 7 for expressive pages)
| Criterion | How to check |
|---|---|
| One lead item is unmistakable | Screenshot first viewport: lead item occupies the largest area; name it |
| Every screen adds one new understanding | Scroll storyboard table matches the real screens |
| One thread asset runs through the page | Name it; list the screens where it appears |
| Visual signature comes from the business and is functional | State the domain structure; show where it carries information |
| Subtraction pass done | List ≥3 decorative items removed or simplified |
| Side-by-side with references done | Screenshot pair + 3 gaps listed and fixed |

## Boundaries (these weigh most in awards scoring too)
- Usability and fundamentals first: keep contrast, focus states, `prefers-reduced-motion`, 375px layout, and fast first load. Heavy effects that hurt these are failures, not craft.
- Real content, no placeholders or stock-feeling imagery.
- Keep one idea per page; two competing signature concepts weaken both.
