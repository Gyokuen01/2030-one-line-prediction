"""One funny, realistic prediction about the world in 2030.

Deterministic program entry for the make.fun one-line prediction bounty.
It writes exactly one wholesome line to entry.txt inside the output
directory: /output in the grader, or OUTPUT_DIR when set for local tests.
The output directory itself is created if missing and never removed.
"""

import os

# The prediction: ordinary office life in 2030, where everyone's AI
# assistant politely takes the blame for a delay nobody actually caused.
LINE = (
    "In 2030, every meeting will begin with everyone's AI assistant "
    "apologizing to everyone else's for a delay nobody caused."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
