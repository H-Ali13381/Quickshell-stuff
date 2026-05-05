# linux-widgets convenience commands
#
# This file is the operator console for the widget lab.  Keep it boring:
# targets should be easy to dry-run, easy to interrupt, and safe to invoke
# while iterating on renderer code or local QML examples.
#
# Safety invariant: all launch targets run in the foreground so the caller can
# Ctrl-C to stop them. They do not write to ~/.config/quickshell; they point
# Quickshell at sandbox/example QML files only.

# Use bash so the REQUIRE_QUICKSHELL helper can use a multi-line shell block.
SHELL := /bin/bash

# Running bare `make` should print the command menu, not mutate artifacts.
.DEFAULT_GOAL := help

# Tool overrides.  Example:
#   make validate PYTHON=/path/to/venv/bin/python
#   make launch-sample QUICKSHELL=/absolute/path/to/quickshell
PYTHON ?= python3
QUICKSHELL ?= quickshell

# Static render inputs/outputs. SPEC is the widget contract JSON; OUT is the
# disposable sandbox root that receives generated QML and manifest artifacts.
SPEC ?= samples/simple_clock.json
OUT ?= out/simple-clock

# Derived paths produced by `make render`.  These are intentionally under OUT,
# never under ~/.config/quickshell, so generated artifacts stay sandboxed.
QML := $(OUT)/sandbox/quickshell/shell.qml
MANIFEST := $(OUT)/sandbox/quickshell/manifest.json

# Default standalone QML example used by `make launch-example`. Override it with:
#   make launch-example EXAMPLE=examples/quickshell/standalone/status-osd.qml
EXAMPLE ?= examples/quickshell/standalone/panel-corner-card.qml

# Declare targets as phony so a file named "render" or "test" cannot shadow the
# command. This matters for stable agent-driven runs.
.PHONY: help render test validate validate-knowledge check smoke show-manifest launch launch-sample launch-example launch-corner-card launch-popup-menu launch-status-osd clean-out

# Shared preflight for live Quickshell launches. Static render/test targets do
# not require Quickshell to be installed; only targets that actually display UI do.
define REQUIRE_QUICKSHELL
@command -v "$(QUICKSHELL)" >/dev/null 2>&1 || { \
	printf 'Missing Quickshell command: %s\n' "$(QUICKSHELL)"; \
	printf 'Install Quickshell or run make with QUICKSHELL=/absolute/path/to/quickshell\n'; \
	exit 127; \
}
endef

# Human-readable command index. This is intentionally the default target because
# it is side-effect free and shows the current variable values.
help:
	@printf 'linux-widgets shortcuts\n\n'
	@printf 'Static generation / validation:\n'
	@printf '  make render              Generate sandbox QML from SPEC into OUT\n'
	@printf '  make show-manifest       Render, then pretty-print the generated manifest\n'
	@printf '  make validate-knowledge  Validate local skills/examples inventory\n'
	@printf '  make test                Run the unittest suite\n'
	@printf '  make validate            Run inventory validation and tests\n'
	@printf '  make smoke               Render and validate without launching UI\n\n'
	@printf 'Foreground Quickshell launches (Ctrl-C to stop):\n'
	@printf '  make launch-sample       Render and launch OUT/sandbox/quickshell/shell.qml\n'
	@printf '  make launch-example      Launch EXAMPLE=<path> standalone QML\n'
	@printf '  make launch-corner-card  Launch examples/quickshell/standalone/panel-corner-card.qml\n'
	@printf '  make launch-popup-menu   Launch examples/quickshell/standalone/popup-menu-panel.qml\n'
	@printf '  make launch-status-osd   Launch examples/quickshell/standalone/status-osd.qml\n\n'
	@printf 'Configurable variables:\n'
	@printf '  PYTHON=%s\n' "$(PYTHON)"
	@printf '  QUICKSHELL=%s\n' "$(QUICKSHELL)"
	@printf '  SPEC=%s\n' "$(SPEC)"
	@printf '  OUT=%s\n' "$(OUT)"
	@printf '  EXAMPLE=%s\n' "$(EXAMPLE)"

# Generate the current sandbox artifact from SPEC into OUT. This is the main
# static pipeline entry point and does not launch Quickshell.
render:
	$(PYTHON) scripts/render_sample.py --spec "$(SPEC)" --out "$(OUT)"

# Verify the project-local knowledge library: skills, examples, and research
# inventory used by AI agents before writing widget components.
validate-knowledge:
	$(PYTHON) scripts/validate_knowledge_inventory.py

# Run repository tests. These include renderer contracts and Makefile safety
# checks, but they do not launch live UI.
test:
	$(PYTHON) -m unittest discover -s tests -v

# Full static validation gate: knowledge inventory plus unit tests.
validate: validate-knowledge test

# Conventional alias for tools/agents that expect a `make check` target.
check: validate

# Quick confidence gate for this milestone: validate everything, then render the
# sample artifact. Still no live UI launch.
smoke: validate render

# Regenerate the sample if needed, then print the manifest in a readable form so
# path/hash/stage claims can be checked against the exact generated artifact.
show-manifest: render
	@$(PYTHON) -m json.tool "$(MANIFEST)"

# Short alias for the default live demo: render and launch the generated sample.
launch: launch-sample

# Render the current SPEC, verify the QML exists, then launch that exact generated
# file in the foreground. This is the same artifact that render/manifest checks saw.
launch-sample: render
	$(REQUIRE_QUICKSHELL)
	@test -f "$(QML)" || { printf 'Generated QML not found: %s\n' "$(QML)"; exit 2; }
	@printf 'Launching generated sandbox QML: %s\n' "$(QML)"
	@printf 'Foreground process. Press Ctrl-C to stop. No live config writes are performed by this target.\n'
	$(QUICKSHELL) --path "$(QML)" --no-color

# Launch one hand-written standalone example from examples/quickshell/. This is
# useful for studying a pattern before the renderer can synthesize it.
launch-example:
	$(REQUIRE_QUICKSHELL)
	@test -f "$(EXAMPLE)" || { printf 'Example QML not found: %s\n' "$(EXAMPLE)"; exit 2; }
	@printf 'Launching standalone example QML: %s\n' "$(EXAMPLE)"
	@printf 'Foreground process. Press Ctrl-C to stop. No live config writes are performed by this target.\n'
	$(QUICKSHELL) --path "$(EXAMPLE)" --no-color

# Convenience wrappers around launch-example for common reference surfaces.
# They intentionally recurse through $(MAKE) so the same preflight/safety text and
# EXAMPLE handling stay centralized in launch-example.
launch-corner-card:
	$(MAKE) launch-example EXAMPLE=examples/quickshell/standalone/panel-corner-card.qml

launch-popup-menu:
	$(MAKE) launch-example EXAMPLE=examples/quickshell/standalone/popup-menu-panel.qml

launch-status-osd:
	$(MAKE) launch-example EXAMPLE=examples/quickshell/standalone/status-osd.qml

# Remove only the selected sandbox output directory. This is not a global clean:
# pass OUT=... carefully if you rendered to a custom location.
clean-out:
	rm -rf "$(OUT)"
