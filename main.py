import os
import sys

# Last-digit bytes that make a decimal integer even: 0 2 4 6 8.
EVEN_LAST = {48, 50, 52, 54, 56}


def solve(data):
    # Parity comes from the last digit, so odd numbers (some of them
    # a thousand digits long) never get converted at all. Even ones
    # go through int() and exact big-integer squaring.
    total = 0
    even_last = EVEN_LAST
    for tok in data.split():
        if tok[-1] in even_last:
            value = int(tok)
            total += value * value
    return str(total).encode() + b"\n"


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + out_name, "wb") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
