# SPDX-License-Identifier: MIT
"""Release Notes From Real Life entry.

Writes one brutally honest changelog line to /output/entry.txt.
The line stays within the 160-character gate and never changes
between runs, so two executions produce identical output.
"""

import os

LINE = (
    "v47.2 — Fixed: nothing. Known issue: the chair-drobe still accepts "
    "new clothes. The 3 a.m. wake-up remains unfixed since 2019."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry line out of gate range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
