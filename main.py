#!/usr/bin/env python3
"""Write the houseplant's excuse to the make.fun output file.

The entry is a single sentence of 1-200 characters, written as UTF-8
with one trailing newline to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR``
(default ``/output``).
"""

import os
from pathlib import Path

# Why it works: the sentence reverses the expected cause of death.
# The reader anticipates the standard neglect excuse -- the owner
# forgot to water the plant -- so the opening denial ("didn't die of
# thirst") sets up a twist, and "drowned politely" is the turn of
# phrase: death by excessive kindness, accepted with the manners of a
# plant that cannot refuse. The concrete details make it a tiny
# complete scene rather than a stock pun: a second culprit (the
# neighbor), a specific count ("nine times"), and the neighbor's own
# quoted motive ("a bit sad") -- which is funny because the drooping
# that looked like sadness was itself caused by too much water, so
# every rescue attempt made it worse. "while you were on holiday"
# keeps it squarely on-subject, the voice is wry and quietly accusing
# rather than generically guilty, and the sentence stops at the laugh
# with no second joke diluting it.
ENTRY = "I didn't die of thirst while you were on holiday — I drowned politely after your neighbor watered me nine times because I looked 'a bit sad.'"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    assert ENTRY.endswith(".'"), "entry must end with the quoted excuse"

    # The grader reads the output as a different user, so keep the file
    # world-readable regardless of the caller's umask. Do not chmod the
    # output directory itself: /output may be root-owned, and chmod-ing
    # it raises EPERM and fails the run.
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    output_path.chmod(0o644)


if __name__ == "__main__":
    main()
