"""Enumerate self-conjugate partitions by distinct row lengths, using integers."""
from math import comb
import json


def sizes(m, limit):
    powers = [m**i for i in range(limit)]
    for mask in range(1, 1 << limit):
        lengths = [x for i, x in enumerate(powers) if mask >> i & 1]
        # The first x_1 columns have height x_k, the next x_2-x_1
        # have height x_(k-1), and so on in a symmetric diagram.
        yield sum((x - prev) * y for x, prev, y in
                  zip(lengths, [0] + lengths, reversed(lengths)))


def check(m):
    top = 3*m - 1
    targets = {m**r: r for r in range(1, top+1, 2)}
    counts = {r: 0 for r in targets.values()}
    for area in sizes(m, top):
        if area in targets:
            counts[targets[area]] += 1
    h = m // 2
    first = comb(m-2, h-1) * comb(m-1, h-1)
    second = comb(m+h-2, h-2) if h >= 2 else 0
    for r, count in counts.items():
        expected = 1 + first + second if r == top else int(r >= m+1)
        if count != expected:
            raise ValueError((m, r, count, expected))
    return dict(base=m, subsets=2**top-1, counts_by_odd_exponent=counts)


if __name__ == "__main__":
    print(json.dumps([check(m) for m in (2, 4, 6, 8)], indent=2))
