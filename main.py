import os

# The joke is told in three beats, each a (role, text) pair:
# setup (finished just in time) -> escalation (cat destroys it)
# -> punchline ("saved" makes the loss permanent, not recoverable).
BEATS = (
    ("setup", "Finished it at midnight."),
    ("escalation", "One minute later my cat sat on the keyboard, selected all, deleted it,"),
    ("punchline", "and saved."),
)


def build_line(beats=BEATS):
    return " ".join(text for _, text in beats)


def write_entry(out_dir, line):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir, build_line())


if __name__ == "__main__":
    main()
