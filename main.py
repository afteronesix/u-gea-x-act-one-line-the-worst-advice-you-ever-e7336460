"""Write the worst-advice confession line to entry.txt.

Voice choice: quote the advice, then pay it off with one concrete,
expensive disaster. "Fake it till you make it" is advice everyone has
heard; flooding a wedding while impersonating a plumber is the specific
cost that makes the confession funny instead of generic.
"""

import os

LINE = (
    "'Fake it till you make it' — so I faked being a plumber for one "
    "afternoon and flooded a wedding."
)


def main():
    # Guard the gate: one line, 1-140 characters, not only white space.
    assert 0 < len(LINE) <= 140 and "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
