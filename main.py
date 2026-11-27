#!/usr/bin/env python3
"""Write one short thank-you for the make.fun judge.

The text thanks its reader by making room for them, not by saying so.
A cup turned the right way, a coat left close, a page held open.
"""

import os
from pathlib import Path

OUTPUT_NAME = "entry.txt"

THANK_YOU = """The hall has emptied.
Your coat is on the third chair from the door.

Someone has turned your cup
so the handle waits on the right.
Outside, the street has gone wet.
A bus exhales at the corner,
then takes the whole hill home.

Leave the page open.
It will keep your place.
The cup will keep its warmth a while.
So will the chair.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_NAME).write_text(THANK_YOU, encoding="utf-8")


if __name__ == "__main__":
    main()
