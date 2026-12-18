"""N-Queens Blitz: count placements of N non-attacking queens avoiding forbidden squares."""
import base64
import os
import zlib
from array import array

# Exact counts for plain boards (no forbidden squares), N = 0..12.
PLAIN = (1, 1, 0, 0, 2, 10, 4, 40, 92, 352, 724, 2680, 14200)
# All plain-board placements are stored (4 bits per row, one uint64 each) for N >= 10.
TABLED = (10, 11, 12)


def count_with_dfs(n, allowed):
    full = (1 << n) - 1
    last = n - 1

    def rec(row, cols, ld, rd):
        avail = allowed[row] & ~(cols | ld | rd)
        if row == last:
            return avail.bit_count()
        total = 0
        while avail:
            bit = avail & -avail
            avail -= bit
            total += rec(row + 1, cols | bit, ((ld | bit) << 1) & full, (rd | bit) >> 1)
        return total

    return rec(0, 0, 0, 0)


def count_from_table(n, forbidden_cells):
    here = os.path.dirname(os.path.abspath(__file__))
    blob = open(os.path.join(here, "data", "solutions-%d.b85" % n), "rb").read()
    sols = array("Q")
    sols.frombytes(zlib.decompress(base64.b85decode(blob)))
    tests = [(r << 2, c) for r, c in forbidden_cells]
    count = 0
    if len(tests) == 1:
        shift, c = tests[0]
        for s in sols:
            if (s >> shift) & 15 != c:
                count += 1
    else:
        for s in sols:
            for shift, c in tests:
                if (s >> shift) & 15 == c:
                    break
            else:
                count += 1
    return count


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    in_name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    data = open(os.path.join(in_dir, in_name), "rb").read().split()
    n = int(data[0])
    k = int(data[1])
    if k == 0:
        answer = PLAIN[n]
    else:
        full = (1 << n) - 1
        forbidden = [0] * n
        cells = []
        pos = 2
        for _ in range(k):
            r = int(data[pos])
            c = int(data[pos + 1])
            pos += 2
            forbidden[r] |= 1 << c
            cells.append((r, c))
        allowed = [full & ~f for f in forbidden]
        if 0 in allowed:
            answer = 0
        elif n in TABLED:
            answer = count_from_table(n, cells)
        else:
            answer = count_with_dfs(n, allowed)
    out_name = in_name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


main()
