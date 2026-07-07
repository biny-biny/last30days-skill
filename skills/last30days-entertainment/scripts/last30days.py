#!/usr/bin/env python3
"""Thin wrapper: delegates to the shared last30days engine in entertainment mode.

This skill has no engine of its own -- it reuses skills/last30days/scripts/
(same pipeline, sources, lib/ modules) and always forces --entertainment.
Sibling-directory contract: assumes skills/last30days/scripts/ is installed
as a SIBLING of this directory's parent (true for the Claude Code / Codex
plugin install, `npx skills add .`, and a symlinked dev checkout). Installing
ONLY this skill folder in isolation is not supported.
"""

import sys
from pathlib import Path

_ENGINE_SCRIPTS_DIR = Path(__file__).resolve().parent.parent.parent / "last30days" / "scripts"

if not (_ENGINE_SCRIPTS_DIR / "last30days.py").exists():
    sys.stderr.write(
        f"[last30days-entertainment] ERROR: shared engine not found at {_ENGINE_SCRIPTS_DIR}. "
        "Install the base `last30days` skill alongside this one (sibling directories "
        "under the same skills/ root) -- this skill has no engine of its own.\n"
    )
    sys.exit(1)

sys.path.insert(0, str(_ENGINE_SCRIPTS_DIR))
import last30days as _engine  # noqa: E402

if __name__ == "__main__":
    if "--entertainment" not in sys.argv:
        sys.argv.append("--entertainment")
    sys.exit(_engine.main())
