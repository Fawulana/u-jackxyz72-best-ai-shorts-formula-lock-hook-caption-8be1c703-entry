# SPDX-License-Identifier: MIT
"""Best AI Shorts Formula entry.

Writes the 278-character formula text to /output/entry.txt.
Deterministic, offline, standard library only.

The formula is a single dense text (the gate caps entries at 280 chars)
for 30-second faceless AI Shorts, applied beat by beat to the example
"I Let My AI Farm a Testnet While I Slept":

* HOOK 0-2s: exact opening frame (06:00 alarm + wallet balance
  $0 -> $12.40), first spoken line, and the open loop it plants.
* CAPS: word-by-word captions, Montserrat, numbers highlighted yellow
  because the numbers are the proof, lower-third placement.
* BEATS: second-by-second map (agent moves at 02:00/03:30/05:00),
  re-hook 'it broke', the failure, balance now, ending question that
  loops back to the alarm frame.
* TOOLS: Runway (generate), CapCut (caption/cut), ElevenLabs Adam
  (voice), 1080x1920.
* SERIES: same alarm frame, new question each night — the three locks
  (hook, caption, retention) carried from one Short to the next.
"""

import os

TEXT = (
    "HOOK 0-2s: 6:00 alarm+bal. $0->$12.40; VO 'I slept-my AI earned' "
    "Loop: how? CAPS word-by-word Montserrat, yellow=nums=proof, low3rd. "
    "2-8: 2/3:30/5; 8-14 'it broke'; 14-22 fail; 22-28 balance; "
    "28-30 'withdraw?'->alarm. Runway/CapCut/11Labs Adam/1080x1920. "
    "SERIES same alarm,new Q"
)


def main() -> None:
    # Gate self-check: entry must be 1-280 characters, not only whitespace.
    # ASCII-only by construction, so byte length equals character length.
    assert 1 <= len(TEXT) <= 280 and TEXT.strip(), len(TEXT)
    assert TEXT == TEXT.strip() and "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: write exactly TEXT so the character count holds.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
