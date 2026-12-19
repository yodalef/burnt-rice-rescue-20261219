"""A tiny rescue note for a scorched pot of rice.

The program holds one short entry text, checks it against the
competition's character ceiling, and drops it into the output
folder the scorer reads from.
"""

import os
from pathlib import Path

# Three steps, no more: stop the cooking, lift only the clean
# top layer, then let steam carry the smoke away. The wet towel
# under the pot matters most; it halts the scorch where it is.
RESCUE_STEPS = (
    "1. Off the heat, rest the pot on a cold wet towel two minutes; "
    "never stir, so the crust stays below. "
    "2. Spoon only the pale top rice into a bowl, stopping above "
    "the dark layer; never scrape. "
    "3. Cover with a damp towel five minutes to steam off the smoke, "
    "then fluff with a fork."
)

CEILING = 280


def emit_entry() -> Path:
    """Validate the text and write it where the gate expects it."""
    if not RESCUE_STEPS.strip():
        raise ValueError("entry text is empty")
    if len(RESCUE_STEPS) > CEILING:
        raise ValueError(
            f"entry runs {len(RESCUE_STEPS)} characters, ceiling is {CEILING}"
        )
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(RESCUE_STEPS, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = emit_entry()
    print(f"wrote {len(RESCUE_STEPS)} characters to {written}")
