# SPDX-License-Identifier: MIT
"""Write the pillow's midnight text to its owner."""

import os

ENTRY = (
    "You tell your phone everything at midnight, then drool your real "
    "secrets into me and call that intimacy."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
