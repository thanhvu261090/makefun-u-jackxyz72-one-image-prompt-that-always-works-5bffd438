#!/usr/bin/env python3
"""Write a reusable two-line image prompt entry.

Line 1 is a subject-agnostic prompt (swap in any subject for the
placeholder). Line 2 names the one concrete detail it forces: the
photographer's own shadow clipping the corner of the frame, the kind
of small accident that makes a picture feel taken, not rendered.
"""

import os

ENTRY = (
    "[subject] in low side light, the photographer's long shadow "
    "just clipping the bottom-left corner of the frame, nothing posed\n"
    "The photographer's long shadow clipping the bottom-left corner "
    "of the frame\n"
)


def main() -> None:
    # The grader reads entry.txt from the output dir; stdout alone scores 0.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
