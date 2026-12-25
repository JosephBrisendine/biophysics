"""A family of cells that divide and die at random."""
import numpy as np


def grow(rng, T, birth=1., death=.3, start=1, limit=200000):
    """Every cell divides at the rate birth and dies at the rate death. A division ends one cell and starts two."""
    while True:
        cells = [dict(parent=None, start=0., kids=[]) for _ in range(start)]
        i = 0
        while i < len(cells) and len(cells) < limit:
            c = cells[i]
            c["end"] = c["start"] + rng.exponential(1/(birth + death))
            if c["end"] < T and rng.random() < birth/(birth + death):
                for _ in range(2):
                    c["kids"].append(len(cells))
                    cells.append(dict(parent=i, start=c["end"], kids=[]))
            i += 1
        if sum(c["end"] >= T for c in cells) > 8*start:
            return cells


def layout(cells):
    """A height for every cell: leaves in order, a mother midway between her daughters."""
    y, nxt = {}, 0
    for r in (i for i, c in enumerate(cells) if c["parent"] is None):
        stack = [(r, False)]
        while stack:
            i, seen = stack.pop()
            k = cells[i]["kids"]
            if not k:
                y[i] = nxt
                nxt += 1
            elif seen:
                y[i] = (y[k[0]] + y[k[1]])/2
            else:
                stack += [(i, True), (k[1], False), (k[0], False)]
    return y
