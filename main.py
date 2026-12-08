# SPDX-License-Identifier: MIT
"""Best AI Shorts Formula entry.

Writes the 278-character formula text to /output/entry.txt.
Deterministic, offline, standard library only.
"""

import os

TEXT = (
    "0-2s: alarm 06:00, balance up—'My AI farmed while I slept' "
    "Caps: word-by-word Anton bold white low; $/times yellow=proof. "
    "Beats: 2-12 agent 2:00/3:30/5:00, 12-20 fail, rehook 12/20, "
    "20-30 balance+next Q. Tools: Runway, ElevenLabs 1.15x, CapCut, "
    "1080p30. Series: same locks daily"
)


def main() -> None:
    # Gate self-check: entry must be 1-280 characters, not only whitespace.
    assert 1 <= len(TEXT) <= 280 and TEXT.strip(), len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
