import os

# The joke is assembled from its three beats instead of being one literal:
# setup (finished just in time) -> escalation (cat destroys it)
# -> punchline ("saved" makes the loss permanent, not recoverable).
SETUP = "Finished it at midnight."
ESCALATION = "One minute later my cat sat on the keyboard, selected all, deleted it,"
PUNCHLINE = "and saved."


def build_line():
    return " ".join((SETUP, ESCALATION, PUNCHLINE))


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build_line() + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
