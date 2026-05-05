# Widget Pipeline Roadmap

## Principle

Do not attempt the whole rice end-to-end. Prove one increasingly capable widget pipeline in small gates.

## Gates

### Gate 0: Static sandbox widget

Generate a simple Quickshell `PanelWindow` from JSON and statically validate it.

Status: implemented in this scaffold.

### Gate 1: Component model

Convert JSON contracts into a framework-neutral component tree with roles, layout constraints, visual states, action contracts, and data bindings.

Example components:

- `HudRoot`
- `PanelFrame`
- `ClockLabel`
- `GameButton`
- `WorkspaceSlot`
- `StatusMeter`
- `PowerGlyph`

### Gate 2: Visual states

Every non-decorative control has explicit default, hover, pressed, active, and disabled states. The generated artifact must contain these states, not just describe them.

### Gate 3: Ornate assets

Generate or ingest sandbox-local assets for parchment, soot, worn metal, thorn borders, inventory slots, and 9-slice frames. Validate that all asset references remain under the sandbox output root.

### Gate 4: Bounded runtime validation

Launch only the generated sandbox QML. Capture screenshots under `out/<run>/screenshots/`. Localize the rendered surface. Fail crashes, blank captures, titlebar drift, and missing surfaces.

### Gate 5: Same-artifact review

Produce a report proving that the exact QML artifact being visually reviewed also contains the dynamic bindings and hitboxes being functionally validated. Record path and SHA-256 everywhere.

### Gate 6: Feature-flagged integration

Integrate into the linux-ricing craft path behind a feature flag, still writing only to session/sandbox output roots.

### Gate 7: Live promotion and rollback

Design dry-run-first promotion manifests with source hashes, destination paths, backups, restore actions, Quickshell restart/liveness checks, and final live screenshot/function gates.
