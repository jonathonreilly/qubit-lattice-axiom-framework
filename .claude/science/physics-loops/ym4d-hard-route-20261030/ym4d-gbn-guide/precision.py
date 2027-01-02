"""Reduce complete block means without changing the predeclared held-out estimator."""
import csv
import sys
from pathlib import Path

import numpy as np

from analyze import measure, moments, select


def reduce(src, dest):
    with src.open() as f:
        p, n, count = map(int, f.readline().split())
        if count != 16384:
            raise ValueError("unexpected chain length")
        raw = np.loadtxt(f).reshape(4, count//32, -1)
    assert np.all(raw[:, :, 0] == np.arange(4)[:, None])
    assert np.all(raw[:, :, 1] == np.arange(count//32))
    blocks = raw[:, :, 2:]
    assert blocks.shape[-1] == p+n+p*n+p*p and np.isfinite(blocks).all()
    train = blocks[:2].mean(axis=1, keepdims=True)
    a, v, _ = select(train, p, n)
    f, score, product, gram = np.split(blocks[2:], [p, p+n, p+n+p*n], axis=-1)
    aa = np.outer(a, a)
    weights = np.diag(np.diag(aa)) + 2*np.triu(aa, 1)
    held = np.stack([f@a, score@v, product@np.outer(a,v).ravel(), gram@weights.ravel()], axis=-1)
    direct = measure(blocks[2:], p, n, a, v)
    compact = measure(held, 1, 1, np.ones(1), np.ones(1))
    np.testing.assert_allclose(compact, direct, atol=1e-12)
    np.savez_compressed(dest, p=p, n=n, train=train, held=held, a=a, v=v)


def results(root):
    rows = []
    for path in sorted(root.glob("*.npz")):
        b, L, e = [int(s[1:]) for s in path.stem.split("_")]
        with np.load(path) as data:
            a, v, training = select(data["train"], int(data["p"]), int(data["n"]))
            # The sign of an SVD pair can differ across BLAS implementations.
            np.testing.assert_allclose(np.outer(a,v), np.outer(data["a"],data["v"]), atol=1e-9)
            # Descriptive only: cosine of each feature with the fitted loop in the training metric.
            _, gram = moments(data["train"].mean(axis=(0,1)), int(data["p"]), int(data["n"]))
            cosines = (gram @ a) / np.sqrt(np.diag(gram) * (a @ gram @ a))
            nearest = int(np.argmax(np.abs(cosines)))
            held = data["held"]
        args = (1, 1, np.ones(1), np.ones(1))
        r, se = measure(held, *args)
        c, d = [measure(chain[None,...], *args) for chain in held]
        z = abs(c[0]-d[0])/np.hypot(c[1], d[1])
        low, high = max(0.,abs(r)-5*se)**2, (abs(r)+5*se)**2
        rows.append(dict(beta=b/100,L=L,end=e,train=training,r=r,se=se,
                         ratio_squared=r*r,low=low,high=high,chains_z=z,
                         flag=int(z>5 or (e==0 and low>0)),nearest=nearest,
                         gradient_alignment=abs(cosines[nearest])))
    if len(rows)!=24:
        raise RuntimeError(f"expected 24 cases, found {len(rows)}")
    with (root.parent/"precision.tsv").open("w") as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


if __name__=="__main__":
    if len(sys.argv)==3:
        reduce(Path(sys.argv[1]), Path(sys.argv[2]))
    else:
        results(Path(__file__).resolve().parent/"precision")

