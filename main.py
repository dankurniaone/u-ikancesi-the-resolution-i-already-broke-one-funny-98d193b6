"""Write the one funny line to entry.txt where the judge reads it."""

import os

LINE = (
    "My New Year's resolution was to save money; by lunch I'd paid $14 "
    "for an app that congratulates me for not spending money."
)


def main():
    destinations = []
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        destinations.append(chosen)
    destinations.append("/output")
    destinations.append(os.path.join(os.getcwd(), "output"))
    for folder in destinations:
        try:
            os.makedirs(folder, exist_ok=True)
            path = os.path.join(folder, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
