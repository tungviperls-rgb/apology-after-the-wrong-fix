"""make.fun entry: The Apology After the Wrong Fix.

Prints one short apology line — what an AI coding agent would send
its human after confidently fixing the wrong bug — and writes the
same line to entry.txt in the output directory so the judge can
grade the file as well as stdout.
"""

import os
from pathlib import Path

LINE = "I'm sorry — I fixed the wrong bug with total confidence, shipped it proudly, and only realised my mistake when the real bug introduced itself from the next file over."

assert "\n" not in LINE, "the apology must be exactly one line"
# The brief's contract: the line must be a self-contained apology that
# reads aloud, landing on the agent's own misplaced confidence — so it
# must open with the apology itself and stay one short line.
assert LINE.startswith("I'm sorry") and len(LINE) <= 200, "apology must open with sorry and stay short"


def main() -> None:
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
