import os

LINE = (
    "I promised Dad I'd quit sugar. Past me hid a bar in his toolbox, "
    "note: 'He opens this Sunday. Confess Saturday.'"
)


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", os.path.join(os.getcwd(), "output")])
    written = 0
    for target in targets:
        try:
            write_entry(target)
            written += 1
        except OSError:
            continue
    if written == 0:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
