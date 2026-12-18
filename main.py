#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun weather-forecast bounty.

The forecast stays in calm presenter language — clear skies, a low,
no rain until dawn — so the menace arrives only in what the dry
night rules out: whatever is heard on the gravel is not weather.
"""

import os

LINE = (
    "Clear tonight, low of 54, no rain until dawn — "
    "so anything you hear on the gravel before then won't be the weather."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
