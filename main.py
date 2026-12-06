import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_call():
    """Read the sealed Bitcoin price call and validate the gate.

    Gate: UTF-8 text of 1 to 280 characters, not only white space,
    a single line: one price number plus one sentence of reasoning.
    Fail fast with exit 1 and a clear message; write no output on failure.
    """
    with open(os.path.join(HERE, "call.txt"), "rb") as f:
        raw = f.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        print("gate: call.txt is not valid UTF-8", file=sys.stderr)
        sys.exit(1)
    text = text.rstrip("\n")
    if not 1 <= len(text) <= 280:
        print(f"gate: entry is {len(text)} characters, must be 1-280",
              file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry is only white space", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    return text.encode("utf-8")


def main():
    data = load_call()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    # Round-trip check: the file on disk must be byte-identical to the
    # validated input. A short write or a bad filesystem must fail loudly
    # instead of producing a silently truncated entry.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("gate: entry.txt on disk differs from call.txt", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
