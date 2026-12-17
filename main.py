"""The Funniest One-Line Excuse Your Umbrella Gave for Vanishing in the Rain.

The joke: the umbrella does not apologize for disappearing. It reframes
the vanishing as a romantic elopement with the wind -- the one partner
who actually takes it places -- and lands the accusation that its owner
only remembers it when it rains. Neglect, not weather, is the real storm:
every umbrella knows it is loved conditionally, and this one finally left.
"""

import os

LINE = (
    "I didn't vanish, I eloped with the wind \u2014 he at least takes me "
    "places; you only remember me when it's raining."
)


def write_entry():
    """Write the one-line excuse to /output/entry.txt as UTF-8 text."""
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"

    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return path
        except OSError as error:
            last_error = error
            continue
    raise last_error


def main():
    path = write_entry()
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
