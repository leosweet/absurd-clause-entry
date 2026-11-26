#!/usr/bin/env python3
"""The Absurd Clause Contest entry.

Writes one absurd terms-of-service clause to /output/entry.txt.
Standard library only; no network access.
"""

import os

SENTENCE = "By using the Service, you consent to us harvesting your sighs for quality-assurance purposes and reselling them as ambient audio to meditation apps."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
