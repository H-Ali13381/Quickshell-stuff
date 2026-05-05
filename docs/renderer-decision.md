# Renderer Decision: Quickshell First

## Decision

Use Quickshell as the first render engine for the linux-widgets pipeline.

## Context

The target desktop is KDE on Wayland. The linux-ricing workflow has repeatedly found that EWW can work for simple overlays, but KDE/Wayland shell chrome needs stronger integration and stricter validation. Quickshell gives us QML, shell-oriented windows, Wayland/KDE viability, and real interaction/state machinery.

## Alternatives considered

### EWW

Pros: familiar widget DSL, simple for status bars.

Cons: repeated syntax/runtime friction, weaker KDE/Wayland shell-surface fit, easier to drift into Hyprland assumptions.

### AGS / Astal

Pros: powerful, GNOME/GTK ecosystem, good for JavaScript-heavy shells.

Cons: larger dependency surface for this first milestone, not the clearest KDE Wayland first target.

### Browser/Electron overlay

Pros: easy HTML/CSS iteration.

Cons: not real shell chrome, poor final-promotion story, too easy to validate a web mock instead of the real desktop artifact.

## Consequences

The pipeline optimizes for QML generation and Quickshell static/runtime validation. Later framework adapters can be added behind the same normalized widget contract, but Quickshell is the reference implementation.
