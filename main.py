"""Write the 3-ingredient recipe line to entry.txt.

Honors MAKEFUN_OUTPUT_DIR when set; otherwise writes to /output.
Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "Blister cherry tomatoes 8 min in a dry scorching pan till "
    "jammy-charred; toss with hot spaghetti and torn burrata off-heat "
    "\u2014 it melts into creamy, smoky sauce."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
