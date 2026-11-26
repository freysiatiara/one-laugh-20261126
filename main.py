import os

LINE = "I finally organized my inbox. It now has zero unread emails and one hundred unread regrets."

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def resolve_output():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(BASE_DIR, "entry.txt")


def main():
    line = LINE
    if not (1 <= len(line) <= 140) or not line.strip():
        raise SystemExit("entry line must be 1..140 chars and not whitespace only")
    output = resolve_output()
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(output, 0o644)
    # Read-back verification guard: confirm the written bytes are exactly
    # the intended line, within the 1..140 char limit; fail loudly otherwise.
    with open(output, "rb") as handle:
        written = handle.read()
    expected = line.encode("utf-8")
    if written != expected:
        raise SystemExit("output mismatch: written bytes differ from the intended line")
    if not (1 <= len(written) <= 140):
        raise SystemExit("output mismatch: length outside 1..140 chars")


if __name__ == "__main__":
    main()
