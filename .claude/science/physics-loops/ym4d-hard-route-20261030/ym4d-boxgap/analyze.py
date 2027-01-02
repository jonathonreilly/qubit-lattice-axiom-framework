"""Aggregate replica-half statistics. Input: per-case CSVs or one concatenated CSV.gz."""
import argparse
import csv
import gzip
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

FIELDS = ("energy", "var", "cov1", "norm1", "cov2", "norm2")
OBS = ("corner", "links", "planes", "top")
METHODS = ("RQ", "lag1", "lag2")


def read_data(paths):
    groups = defaultdict(dict)
    for path in paths:
        opener = gzip.open if path.suffix == ".gz" else open
        with opener(path, "rt") as fp:
            for row in csv.DictReader(fp):
                group = (row["geometry"], int(row["m"]), row["field"], float(row["beta"]),
                         int(row["N"]), row["obs"])
                stamp = (int(row["rep"]), int(row["half"]))
                if stamp in groups[group]:
                    raise ValueError(f"duplicate record {group} {stamp}")
                vals = tuple(float(row[key]) for key in FIELDS)
                if not all(math.isfinite(x) for x in vals):
                    raise ValueError(f"nonfinite statistic {group} {stamp}")
                groups[group][stamp] = vals
    return groups


def sums(vectors):
    return tuple(map(math.fsum, zip(*vectors)))


def upper(stats, links, method):
    energy, var, c1, n1, c2, n2 = stats
    if method == "RQ":
        return energy / var
    lag = 1 if method == "lag1" else 2
    rho = c1 / n1 if lag == 1 else c2 / n2
    if rho <= 0:
        return math.nan
    return -links * math.expm1(math.log(rho) / (links * lag))


def jackknife(vectors, links, method):
    total = sums(vectors)
    value = upper(total, links, method)
    deleted = [upper(tuple(a-b for a, b in zip(total, v)), links, method) for v in vectors]
    mean = statistics.mean(deleted)
    size = len(vectors)
    se = math.sqrt((size-1)/size * sum((v-mean)**2 for v in deleted))
    return value, se


def results(groups):
    for key, rows in sorted(groups.items()):
        geometry, side, field, beta, links, obs = key
        n = len(rows) // 2
        if set(rows) != {(i, h) for i in range(n) for h in (0, 1)} or n < 2:
            raise ValueError(f"incomplete replica pairs {key}")
        pair_totals = [sums([rows[i, 0], rows[i, 1]]) for i in range(n)]
        halves = [sums(rows[i, h] for i in range(n)) for h in range(2)]
        for method in METHODS:
            value, se = jackknife(pair_totals, links, method)
            early, late = [upper(v, links, method) for v in halves]
            yield (geometry, side, field, beta, links, obs, method, n, value, se, early, late)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="+")
    args = parser.parse_args()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(("geometry", "m", "field", "beta", "N", "obs", "method", "pairs",
                  "estimate", "se", "first", "second"))
    for r in results(read_data(args.csv)):
        out.writerow((*r[:8], *(format(x, ".9g") for x in r[8:])))


if __name__ == "__main__":
    main()
