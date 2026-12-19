---
name: design-continuity
description: Preserve a single recognizable design system across related native app screens, web pages, mockup sets, and later UI revisions. Use when adding or restyling a surface in a product, generating several screens, or fixing visual drift. Skip non-UI work and unrelated products.
---

# Design continuity

1. **Pin one visual contract before drawing.** Find the project's chosen reference screen and its `DESIGN.md` or `design.md`, theme/token source and shared components. Existing approved source wins; don't rebrand a product just to draw a new screen. On greenfield work, establish one representative screen and one theme before expanding. Record the source paths/version, intended output sizes and list of requested screens. Unapproved concepts are reference candidates, not an approved baseline.
2. **Build the shell once.** Reuse the same navigation, window chrome, mark, type scale, spacing grid, controls, semantic colors, and interaction states. Keep them in the project theme, shell and components; `design.md` describes character and points to their source, not a second set of token values. Change content and hierarchy freely within the shell. Name justified variants such as signed-out or compact before building them; retain identity tokens and document what each variation may change. Do not fork the theme to make a one-off screen.
3. **If pixels are generated, pass the same pinned reference.** Prefer building the complete set from shared components and rendering it, even when an image tool creates artwork. When Nano Banana or another image editor is requested and authorized, feed it the same approved shell image and fixed invariant block for every screen, or edit the same template. Put screen content in a separate variable block. Never rely on repeating a style prompt or a seed; reject outputs that drift, not the reference. If you cannot pass the reference, use a single code-native shell rather than independently generating complete screens. Do not claim use of an image service you did not use.
4. **Verify the set together.** Capture the same size, scale, theme and state for the reference and every matching screen. Inspect a contact sheet across screens and spot-check full-size text, focus states and density. For implemented designs, assert shell component reuse and read computed/native theme values and layout anchors for each screen; flag unauthorized typography/colors, rail/grid geometry and unapproved variants. Probe compact layouts separately against their named contract; do not require wide rails on small screens. Correct drift in the shared source, then re-render affected screens. Review meaningful differences, not perfect pixel equality.
5. **Leave usable evidence.** Name the reference, theme and shell locations, reviewed screens/sizes, deliberate variants, screenshots and exact automated checks. The low-level helper below checks a structured receipt; it cannot extract pixels or validate a hand-filled receipt against a rendered screen. If you couldn't render or inspect the set, say so and don't mark visual verification passed.

## Required project brand gates

**Before visual work:** Select the target product independently of the supplied reference. Pin a versioned, owner-approved design reference and its approval record; no borrowed theme, guessed assets, or silent rebrand. List the changed surfaces and affected states (including loading, empty, error, and approval states where applicable), plus the required viewport or native size, theme, and accessibility variants. Treat each required screen/state/size as its own key. Reuse shared project components, typography, marks, semantic colors, spacing, and motion. For a new product with no approved identity, concept exploration may be explicitly labeled, but do not call it brand-compliant or proceed to a branded handoff before approval.

**Before handoff:** Render the exact candidate. Compare it to the approved reference, inspect relevant state and size variants and accessible interactions, and record the actual capture for each manifest entry and the visual review outcome. A synthetic fixture, hand-filled receipt without inspection, missed screen, altered identity, or unavailable renderer is not a pass. Correct drift in the shared design source, then re-render affected states. If blocked, describe what is missing rather than presenting the result as branded. This complements, not replaces, visual judgment, accessibility, and any separate approval for deployment.

Run from the repository root before design:
```sh
python3 skills/design-continuity/scripts/check_brand_gate.py --product example-project brand-plan.json
```

Before delivery, provide the independent candidate/build identifier:
```sh
python3 skills/design-continuity/scripts/check_brand_gate.py --product example-project brand-plan.json --candidate exact-build-id --evidence rendered-review.json
```

Use the plan schema below plus `product` and `approval_record` (stable reference to existing brand approval). Use the observed schema below plus matching `product` and `approval_record`, `kind: "rendered"`, exact `candidate`, a `capture` reference per screen row, and `visual_review: {"decision":"pass","record":"review reference"}`. Record asset paths and reference/approval identifiers within the target project’s scope. The helper validates the submitted receipt, not the authenticity of approval or pixels; the reviewer must verify those directly. A nonzero exit blocks the gate. Run regression fixtures with `python3 -B -m unittest discover -s skills/design-continuity/scripts -p test_brand_gate.py`.

## Low-level offline receipt check

`python3 scripts/check_receipt.py plan.json observed.json` (paths to inputs come from the project). Plan fields: `reference` (pinned identity); `tokens` (named scalar invariant values such as font, panel radius or accent); `variants` (named objects each with a `shell` ID and pixel `grid` anchors; use rounded observations if needed); `screens` (requested screen names mapped to their declared variants). Observed fields: `reference` and `screens` (same screen names, each records `variant`, `shell`, `grid`, and `tokens`). Populate from the actual browser/native UI probes, or mark the run as a fixture. The command reports missing screens, undeclared variants, or changed tokens/shell/grid. It complements visual and accessibility checks; it does not replace them.
