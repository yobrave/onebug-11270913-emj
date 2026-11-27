# Vacation emoji handler. One emoji in, one emoji staged.

import json
import os
import pathlib

SPAN = (1, 8)  # one emoji, no words — the scorer counts code points

glyph = (pathlib.Path(__file__).resolve().parent / "entry.txt").read_text(
    encoding="utf-8"
).strip()

units = len(glyph)
stands = SPAN[0] <= units <= SPAN[1] and glyph != ""

if stands:
    hold = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    hold.mkdir(parents=True, exist_ok=True)
    (hold / "entry.txt").write_text(glyph, encoding="utf-8")

print(json.dumps({"emoji": glyph, "units": units, "stands": stands}))
