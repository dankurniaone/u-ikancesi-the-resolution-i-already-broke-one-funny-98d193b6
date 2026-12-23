"""Round 2: past-self sabotage. Write the resolution line to entry.txt."""

import os

LINE = (
    "Resolution: no sugar. Jan 1, 12:07 a.m.: I ate the emergency "
    "chocolate I'd hidden from myself in November, taped to a note "
    "in my handwriting: 'Nice try.'"
)


def write_entry():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])

    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
    print(f"{len(LINE)} characters")
