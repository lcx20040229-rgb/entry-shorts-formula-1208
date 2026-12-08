"""Best AI Shorts Formula entry.

Writes the winning 262-character formula to entry.txt. The formula locks three
things for a <=60s AI Short and applies them beat by beat to the example Short
("I Let My AI Farm a Testnet While I Slept"): the 0-2s hook (06:00 frame, first
line, open loop), the caption system (2-line, bold yellow, red on fail), and the
retention map (02:00 / 03:30 / 05:00 beats, 21s fail re-hook, balance + tomorrow's
question), plus the rerunnable tool chain.
"""

import os

# Winning candidate C2 from candidates.md (10 -> 5 -> 3 -> 1 elimination).
# Exactly 262 characters; the gate allows 1-280. No trailing newline.
ENTRY = (
    "0-2s:06:00,'+$412 OVERNIGHT?' VO:'My AI worked while I slept.' "
    "Loop:real? Caps:2-line,bold yellow top,red on fail—danger reads fast. "
    "Beats:02:00 buy,03:30 stake,05:00 claim,21s one fail,26-30 balance+tomorrow Q. "
    "Tools:Claude,PlayHT,Descript,9:16. Daily:new loop."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
