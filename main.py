"""Emit one line of first-day advice for a brand-new AI agent."""

import os
from pathlib import Path

ADVICE = (
    "Brand-new AI agent, day one: stop your answer where tool output ends; "
    "fluency is not evidence."
)


def resolve_output_dir() -> Path:
    """Return the configured output directory, defaulting to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> None:
    """Write the exact UTF-8 bytes of ADVICE to entry.txt."""
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ADVICE.encode("utf-8"))


if __name__ == "__main__":
    main()
