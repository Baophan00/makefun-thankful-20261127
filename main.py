#!/usr/bin/env python3
"""Write one short thank-you for the make.fun judge.

The text thanks its reader by making room for them, not by saying so.
A cup turned the right way, a coat left close, a page held open.
"""

import os
from pathlib import Path

OUTPUT_NAME = "entry.txt"

THANK_YOU = """The last pair is done.
Someone left your side of the table as it was:
the cup turned, the chair pulled out,
a clean place where your hand had been.

In the yard the hose has stopped.
The grass keeps what it was given
and gives it back by morning.

Nothing here needs an answer.
The house is keeping your place.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_NAME).write_text(THANK_YOU, encoding="utf-8")


if __name__ == "__main__":
    main()
