"""Your Fridge Writes Your Dating Profile — one line, fridge as narrator.

The fridge has watched this man for years: the condiments multiply, the
yogurt ages, and one sealed container at the back has become a member
of the household. It writes his profile the only honest way it can.
"""

import os

LINE = (
    "I'm his fridge: he's single, loyal, and delusionally optimistic — "
    "three open mustards, a yogurt older than his last relationship, and "
    "a mystery container he still calls 'probably fine'; swipe right, "
    "bring a trash bag, and he's yours."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
