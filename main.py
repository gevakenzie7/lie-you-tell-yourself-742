#!/usr/bin/env python3
"""The Lie You Tell Yourself Every Morning: one-sentence entry for make.fun.

The lie is quoted in the speaker's own voice ("just one minute"), then
the clock exposes it: 7:00 becomes 7:42, three strangers' breakfasts are
known by heart, and the speaker's own toast is still just bread.
"""

import os

ENTRY = (
    '"Just one minute on my phone," I tell myself at 7:00; '
    "by 7:42 I know three strangers' breakfasts by heart, "
    "and my own toast is still just bread."
)

MAX_CHARS = 240


def validate(entry: str) -> None:
    """Hard gate: one sentence, cap, causal clock, sting last."""
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars, cap {MAX_CHARS}"
    assert "\n" not in entry, "entry must be one line"
    assert entry.count(".") == 1 and entry.endswith("."), "one sentence only"
    for key in ("one minute", "7:00", "7:42", "three strangers' breakfasts"):
        assert key in entry, f"missing causal detail: {key}"
    assert entry.index("7:00") < entry.index("7:42"), "clock must expose the lie"
    assert entry.endswith("still just bread."), "sting must be the last words"


def main() -> None:
    validate(ENTRY)
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{len(ENTRY)}/{MAX_CHARS} characters -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
