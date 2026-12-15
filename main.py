import os

def main():
    ind = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outd = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_name = next(n for n in os.listdir(ind) if n.endswith(".in"))
    with open(os.path.join(ind, in_name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    pos = 0
    t = int(lines[pos]); pos += 1
    tbl = bytes(1 if i == 35 else 0 for i in range(256))
    out = []
    for _ in range(t):
        r, c = map(int, lines[pos].split()); pos += 1
        w = c + 2
        g = bytearray(b"#" * w)
        s = e = -1
        for i in range(r):
            row = lines[pos]; pos += 1
            j = row.find(83)  # b'S'
            if j >= 0:
                s = (i + 1) * w + j + 1
            j = row.find(69)  # b'E'
            if j >= 0:
                e = (i + 1) * w + j + 1
            g += b"#"
            g += row
            g += b"#"
        g += b"#" * w
        dist = bytearray(len(g))
        for i in range(0, len(g), w):
            dist[i:i + w] = g[i:i + w].translate(tbl)
        dist[s] = 1
        frontier = [s]
        d = 1
        while frontier and dist[e] == 0:
            d += 1
            nxt = []
            push = nxt.append
            for i in frontier:
                j = i - 1
                if dist[j] == 0:
                    dist[j] = 1; push(j)
                j = i + 1
                if dist[j] == 0:
                    dist[j] = 1; push(j)
                j = i - w
                if dist[j] == 0:
                    dist[j] = 1; push(j)
                j = i + w
                if dist[j] == 0:
                    dist[j] = 1; push(j)
            frontier = nxt
        out.append(str(d - 1) if dist[e] else "-1")
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(outd, out_name), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())

main()
