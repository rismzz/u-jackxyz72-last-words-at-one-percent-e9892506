#!/usr/bin/env python3
"""Last Words at One Percent — the single line a phone battery says at 1%.

The line: "You ignored me at 20%, at 10%, at 5%. Now look at us."
Why it works against the brief: it is unmistakably a dying battery's
last words, spoken to its owner — the countdown of ignored warnings
(20%, 10%, 5%) is the battery's own history, and the closing "Now look
at us" is the petty, dramatic turn that lands the laugh. It is also
painfully true: everyone has watched the warnings slide by and kept
scrolling. Gate: 53 characters, 13 words, one line, no trailing newline
— inside the 1-200 character gate. The line needs no setup, no
explanation, and no second sentence: one breath, one accusation, one
goodbye.
"""
import os
from pathlib import Path

LINE = "You ignored me at 20%, at 10%, at 5%. Now look at us."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")

if __name__ == "__main__":
    main()
