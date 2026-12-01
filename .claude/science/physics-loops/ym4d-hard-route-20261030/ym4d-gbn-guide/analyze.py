"""Rebuild the held-out response estimates from consecutive block means."""
import csv
import gzip
from pathlib import Path

import numpy as np


def moments(row, p, n):
    f, s, mixed, upper = np.split(row, [p, p+n, p+n+p*n])
    upper = upper.reshape(p, p)
    gram = upper + np.triu(upper, 1).T
    cross = mixed.reshape(p, n) - np.outer(f, s)
    return cross, gram


def select(blocks, p, n):
    cross, gram = moments(blocks.mean(axis=(0, 1)), p, n)
    d, basis = np.linalg.eigh(gram)
    keep = d > d[-1] * 1e-9
    whitening = basis[:, keep] / np.sqrt(d[keep])
    u, singular, vt = np.linalg.svd(whitening.T @ cross, full_matrices=False)
    return whitening @ u[:, 0], vt[0], 2 * singular[0]


def measure(blocks, p, n, a, v):
    def signed(row):
        cross, gram = moments(row, p, n)
        return 2 * (a @ cross @ v) / np.sqrt(a @ gram @ a)

    center = signed(blocks.mean(axis=(0, 1)))
    errors = []
    for merge in [1, 2]:
        groups = blocks.reshape(len(blocks), -1, merge, blocks.shape[-1]).mean(axis=2)
        groups = groups.reshape(-1, groups.shape[-1])
        total = groups.sum(axis=0)
        omitted = [signed((total - group) / (len(groups)-1)) for group in groups]
        errors.append(np.std(omitted) * np.sqrt(len(groups)-1))
    return center, max(errors)


def analyze(path):
    with gzip.open(path, "rt") as src:
        p, n, length = map(int, src.readline().split())
        table = np.loadtxt(src).reshape(4, length//32, -1)
    assert np.all(table[:, :, 0] == np.arange(4)[:, None])
    assert np.all(table[:, :, 1] == np.arange(length//32))
    blocks = table[:, :, 2:]
    assert blocks.shape[-1] == p+n+p*n+p*p and np.isfinite(blocks).all()
    a, v, train = select(blocks[:2], p, n)
    hold = blocks[2:]
    r, se = measure(hold, p, n, a, v)
    first, second = [measure(chain[None, ...], p, n, a, v) for chain in hold]
    z = abs(first[0]-second[0]) / np.hypot(first[1], second[1])
    low, high = max(0., abs(r)-5*se)**2, (abs(r)+5*se)**2
    beta, side, end = [int(s[1:]) for s in path.stem.split("_")]
    return dict(beta=beta/100, L=side, end=end, train=train, r=r, se=se,
                ratio_squared=r*r, low=low, high=high, chains_z=z,
                flag=int(z>5 or (end == 0 and low>0)),
                loop_coefficients=" ".join(map(str, a)),
                score_coefficients=" ".join(map(str, v)))


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    rows = [analyze(p) for p in sorted((root/"data").glob("*.gz"))]
    if len(rows) != 24:
        raise RuntimeError(f"expected 24 completed cases, found {len(rows)}")
    with (root/"results.tsv").open("w") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print("{beta:.2f} {L} {end} {r:+.5f}({se:.5f}) {ratio_squared:.7f} [{low:.7f}, {high:.7f}] z={chains_z:.2f} flag={flag}".format(**row))
