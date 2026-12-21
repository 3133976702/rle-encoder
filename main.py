import sys


def encode(data: bytes) -> bytes:
    out = bytearray()
    i, n = 0, len(data)
    while i < n:
        c = data[i]
        j = i + 1
        while j < n and data[j] == c:
            j += 1
        out.append(c)
        out += b"%d" % (j - i)
        i = j
    return bytes(out)


def main():
    data = sys.stdin.buffer.read().strip()
    sys.stdout.buffer.write(encode(data) + b"\n")


if __name__ == "__main__":
    main()
