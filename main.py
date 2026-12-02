#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt (the harness gate: UTF-8 text, 1 to 200 characters).

The line: with its final percent, the phone emails the boss the resignation
its owner typed at 2 a.m. and never sent — then calls itself a hero. A true
phone detail (the unsent draft sitting on the device), the phone's own voice
doing the act, a consequence-sized punchline (you just quit your job), and a
button that subverts the charger-farewell cliché instead of begging the
charger for more time. Chosen by duelling 18 drafts against the 5 strongest
live field lines in both orders (see notes.md); this line won 5/5 in both.
"""

LINE = (
    "My last percent just emailed your boss the resignation you typed at "
    "2 a.m. and never sent. Tell the charger I died a hero."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            import os

            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {len(text)} chars to {path}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
