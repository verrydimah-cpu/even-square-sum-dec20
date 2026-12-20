"""Sum of squares of the even integers on one input line.

Reads the single file in /input (<id>.in) and writes the exact decimal
answer to /output/<id>.out.  Odd tokens are rejected by inspecting the
parity of their last byte ('0' is 48, '1' is 49, ...), so a 1,000-digit
odd integer is never converted at all; even tokens go through int() and
are squared with exact big-integer arithmetic.
"""

import os


def solve(data):
    total = 0
    _int = int  # local binding: this loop runs up to 500,000 times
    for tok in data.split():
        # Last byte parity == last digit parity ('0' is 48, '1' is 49),
        # so odd integers -- sign included -- are skipped unconverted.
        if not tok[-1] & 1:
            n = _int(tok)
            total += n * n
    return total


def main():
    names = sorted(os.listdir("/input"))
    # The grader puts exactly one <id>.in in /input; fall back to the
    # sole file present if it ever arrives without the suffix.
    name = next((n for n in names if n.endswith(".in")), names[0])
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    answer = solve(data)  # 0 when no integer is even
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + stem + ".out", "wb") as fh:
        fh.write(str(answer).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
