#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — a make.fun entry.

The program holds a complete omelette recipe as its entry: exact
amounts for three eggs, timed steps with the heat spelled out, two
variations, and three tips. The one that matters most is timing the
pan off the heat — the eggs finish cooking on the plate, so the pan
has to come off just before they look done, while they are still
glossy. It validates the recipe text and writes it to entry.txt.
"""

from pathlib import Path

ENTRY = (
    "The One-Pan Omelette — 10 minutes. 3 eggs, 1 tbsp butter, 2 tbsp milk, "
    "1/4 tsp salt, 30g grated cheese, 1 tbsp chopped chives. 1) Whisk eggs, "
    "milk and salt for 30 seconds. 2) Melt butter over medium heat until "
    "foamy. 3) Pour in eggs, stir 20 seconds, then cook undisturbed for "
    "2 minutes. 4) Add cheese, fold, slide onto a plate. Variations: "
    "mushroom and Swiss; spinach and feta. Tips: room-temperature eggs cook "
    "evenly; pull the pan off the heat just before the eggs look done; "
    "season after cooking to keep the curd tender."
)

MAX_CHARS = 1000


def check_entry(text: str) -> None:
    """Reject anything that would fail the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    text.encode("utf-8")  # raises if the text is not valid UTF-8
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def choose_out() -> Path:
    """Prefer /output when it exists, otherwise a local ./output folder."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def run() -> Path:
    check_entry(ENTRY)
    out = choose_out()
    out.write_text(ENTRY, encoding="utf-8")
    back = out.read_text(encoding="utf-8")
    if back != ENTRY:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")
    # The judge reads bytes, so the bytes on disk — not the string in
    # memory — must pass the gate: reject a trailing newline byte and
    # re-validate the decoded disk bytes against the character limit.
    raw = out.read_bytes()
    if raw.endswith(b"\n"):
        raise ValueError("entry.txt ends with a trailing newline byte")
    check_entry(raw.decode("utf-8"))
    print(f"wrote {out} ({len(ENTRY)} characters, no trailing newline)")
    return out


if __name__ == "__main__":
    run()
