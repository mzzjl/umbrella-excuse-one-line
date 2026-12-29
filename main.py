"""Write the umbrella's one-sentence excuse to /output/entry.txt.

Picked from 30 drafted candidates scored against the judging criteria
in order: the umbrella's own excuse for giving up in a downpour, a
shameless premise that sounds almost reasonable, a specific everyday
detail, and a punchline that lands in one line.  The winner stacks
three concrete jobs (wind, sideways rain, the 9 a.m. presentation)
against one umbrella, which is the excuse and the punchline at once.
At 132 characters it stays well inside the 200-character gate, with
no title, list, or explanation after it.
"""

import os

LINE = (
    "I gave up at the crosswalk because the wind, the sideways rain, "
    "and your 9 a.m. presentation were three jobs, and I am one umbrella."
)


def main():
    # The gate: UTF-8 text of 1 to 200 characters on one line.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
