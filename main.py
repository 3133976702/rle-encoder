import sys
data = sys.stdin.buffer.read().strip()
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
sys.stdout.buffer.write(out + b"\n")
