"""A dying laptop's last words, written to /output/entry.txt.

The joke I settled on is built from the owner's worst possible
response to a 1% warning: instead of hunting for a charger, they
spend the laptop's final seconds asking the internet how long
those final seconds might last. The laptop, flickering, notices.
That incredulity is the whole voice of the piece -- no pleading,
no tunnel of light, just a machine watching its owner waste the
last of it on a search query.
"""

import os

# The line is assembled from its beats so each one can be checked
# on its own: the battery state, the flickering screen, and then
# the owner's absurd final act as the punchline.
# First draft spelled out "percent" twice and said "my screen is
# flickering" in full; at 100 characters it explained itself. The
# % signs read like the battery icon itself, and the bare
# "flickering" lands as a gasp between commas, so the search-query
# punchline arrives sooner and the exasperation stays intact.
BATTERY_BEAT = "I'm at 1%"
SCREEN_BEAT = "flickering"
PUNCHLINE = "and you're still Googling 'how long does 1% last'?"


def build_line() -> str:
    """Join the beats into one spoken line, commas doing the pacing."""
    beats = [BATTERY_BEAT, SCREEN_BEAT, PUNCHLINE]
    return ", ".join(beats)


def check_line(line: str) -> None:
    """Guard the competition gate: one English line, 1-120 characters."""
    if not line.strip():
        raise ValueError("the laptop has to actually say something")
    if "\n" in line or "\r" in line:
        raise ValueError("last words, plural lines, no: keep it to one")
    if len(line) > 120:
        raise ValueError(f"line is {len(line)} characters, over the 120 cap")
    if not line.isascii():
        raise ValueError("keep it plain English text the gate can read")


def write_entry(line: str) -> str:
    """Write the line where the grader looks, with a local fallback.

    In the grading sandbox /output is writable. On a dev machine it
    may not be, so fall back to ./output/entry.txt rather than crash;
    either way the printed line is exactly what was written.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
        return path


def main() -> None:
    line = build_line()
    check_line(line)
    written_to = write_entry(line)
    print(line)
    print(f"({len(line)} characters, written to {written_to})")


if __name__ == "__main__":
    main()
