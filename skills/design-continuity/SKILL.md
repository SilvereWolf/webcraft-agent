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

## Render the whole affected flow before wiring it

For a new or redesigned user-facing flow, **screen-first** means a navigable prototype of the entire affected journey, not a polished first screen plus a backlog. Start from the approved sequence/flow, including alternate exits and recovery, **independently** of what the implementation already contains. Freeze a normalized inventory before comparing it to the brand plan. Keep a versioned source and its approval reference. An independent reviewer reconciles every inventory row with the original flow; the checker cannot discover an omitted requirement in the source inventory itself.

1. For each step list its screen, meaningful state (including applicable loading, empty, stale, denied, error/retry and success), relevant size and role. Include accessibility, theme or motion modes as named state/size variants where they alter the view. Enumerate real combinations, not a Cartesian product. Record rationales for non-applicable branches alongside the source.
2. Build the *whole navigable shell* with fixtures. Use one pinned theme and component source, not a second theme per page. Compact layouts, role-specific actions, content and native/browser conventions may differ within the contract. Do not connect real services, persistence or side effects yet. Visit each row through the prototype or documented fixture controls; save each capture, route trace and the side-by-side visual review. **Stop before behavior wiring** if coverage, navigation or visual review fails. If the flow changes, update the approved inventory, refresh the prototype and pass again.
3. After behavior wiring, navigate the exact integrated candidate, take fresh captures and a separate review. Recheck failures, compact layouts and accessible interactions. A prewire capture is not final evidence even when visuals are intentionally unchanged. Nonvisual maintenance does not require drawing screens. A narrowly scoped copy or visual fix that neither adds nor redesigns a flow retains the existing affected-state brand checks; don't rebuild the whole product.

Use this in addition to the brand preflight:
```sh
python3 skills/design-continuity/scripts/check_screen_set.py --product example-project \
  --inventory approved-flow.json --plan brand-plan.json \
  --prewire-id prototype-418 --prewire prototype/review.json
# Before handoff, rerun the same command with:
#   --final-id build-460 --final final/review.json
```

**Input contract.** The independent inventory has `product`, versioned flow `source`, `approval_record`, shared `theme` and `components` IDs, and a `rows` list, e.g. `{"screen":"results","state":"empty","size":"compact","role":"reader"}`. Use lowercase identifiers; use `all` for one common role. In the regular brand plan and receipts, this row's key is `results/empty/compact/reader`. These internal keys are not UI labels. Supply candidate IDs independently from the file being reviewed.

Extend each rendered brand receipt with `phase` (`prewire` or `final`), `flow_source`, `flow_approval`, a nonempty local `navigation_trace` path, and the brand review record. Each screen row adds the observed `theme`, `components`, `reached: true`, `render_status: "pass"` and its own PNG/JPEG capture. Keep evidence paths relative to their receipt directory. Create a fresh bundle and review record for the exact final build. Reviewers inspect the actual trace, images, approvals and accessible interactions: identifiers, file headers and passing fixtures don't establish visual quality, navigation or authenticity. Run both regression suites: `python3 -B -m unittest discover -s skills/design-continuity/scripts -p 'test_*.py'`.

## Low-level offline receipt check

`python3 scripts/check_receipt.py plan.json observed.json` (paths to inputs come from the project). Plan fields: `reference` (pinned identity); `tokens` (named scalar invariant values such as font, panel radius or accent); `variants` (named objects each with a `shell` ID and pixel `grid` anchors; use rounded observations if needed); `screens` (requested screen names mapped to their declared variants). Observed fields: `reference` and `screens` (same screen names, each records `variant`, `shell`, `grid`, and `tokens`). Populate from the actual browser/native UI probes, or mark the run as a fixture. The command reports missing screens, undeclared variants, or changed tokens/shell/grid. It complements visual and accessibility checks; it does not replace them.
