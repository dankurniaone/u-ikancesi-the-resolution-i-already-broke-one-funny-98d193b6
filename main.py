import os

LINE = "Sorry, Ben. I swore I'd stop finishing your sentences. At the altar you hesitated at 'I do,' so I finished it for you."


def write_entry():
    folders = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"]
    paths = []
    for folder in folders:
        if folder:
            path = os.path.join(folder, "entry.txt")
            if path not in paths:
                paths.append(path)
    for path in paths:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    write_entry()
