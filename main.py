#!/usr/bin/env python3
"""The Dinner Table Argument Line — entry writer.

Writes one sharp, funny sentence stating an unpopular food opinion to
entry.txt. Fully deterministic: no network, no randomness, no clock.
"""
import os

# The line, chosen from three candidates in CANDIDATES.md: it flips the
# classic pineapple-on-pizza debate (defends it) and attacks a more
# concrete crime instead — ketchup on rendang called "fusion".
LINE = (
    "Pineapple on pizza is fine \u2014 the real crime is putting "
    "ketchup on rendang and calling it fusion."
)


def pick_output_dir():
    """Return the first writable output directory, in priority order."""
    for candidate in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("probe")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return None


def main():
    out_dir = pick_output_dir()
    if out_dir is None:
        raise SystemExit("no writable output directory found")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
