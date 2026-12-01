import os

# Joke structure: setup (finished just in time) -> escalation (cat destroys it)
# -> punchline ("saved" makes the loss permanent, not recoverable).
LINE = "Finished it at midnight. One minute later my cat sat on the keyboard, selected all, deleted it, and saved."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
