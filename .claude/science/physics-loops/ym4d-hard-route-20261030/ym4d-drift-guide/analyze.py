"""Reduce completed independent outer paths. No fits or adaptive choices."""
import csv
import gzip
import argparse
from zipfile import ZIP_DEFLATED, ZipFile
from itertools import product
from pathlib import Path
import math
import numpy as np

BASE = Path(__file__).resolve().parent
BINS = ("full", "smooth", "middle", "rough")
FIELDS = "mass trace uj us dx dz wx wz nx nz sector ml xl zl rl mh xh zh rh".split()
GROUPS = tuple(product(range(2), repeat=2))
SCHEMES = tuple(product(("unit", "rough"), ("all", "tree")))
CELLS = tuple(product((102, 160, 230), (1, 2, 4), (4, 6, 8)))


REPEATS = ((230, 1, 8), (160, 1, 6), (230, 1, 4), (160, 1, 8),
           (230, 1, 6), (230, 2, 6), (230, 2, 8))


def exchange(source, beta, n, side):
    rows = []
    for hot, half in GROUPS:
        name = f"b{beta}_n{n}_l{side}_h{hot}_g{half}.mix"
        raw = source.read(name).decode().splitlines()
        mix = [[int(i) for i in line.split()[1:]] for line in raw if line.startswith("mix ")]
        arr = np.array(mix)
        if arr.shape != (16, 15) or not np.array_equal(arr[:, 0], np.arange(16)):
            raise ValueError(f"broken exchange record {name}")
        reached = int(arr[:, 1].sum())
        accepted = arr[:, 2:-1].sum(axis=0)
        tried = arr[:, -1].sum()
        if (accepted > tried).any() or tried != 1024:
            raise ValueError("exchange counts")
        rows.append((beta, n, side, hot, half, reached, tried, *accepted))
    return rows


def records(beta, n, side, source, tempered):
    groups = []
    for hot, half in GROUPS:
        name = f"b{beta}_n{n}_l{side}_h{hot}_g{half}.csv"
        with source.open(name) as stream:
            raw = np.loadtxt(stream, delimiter=",").reshape(16, 4, -1)
        seeds = (2142000000 if tempered else 2042000000) + beta*100000 + side*1000 + n*100 + hot*40 + half*20 + np.arange(16)
        if raw.shape != (16, 4, 22) or not np.isfinite(raw).all():
            raise ValueError(f"bad records {name}")
        for j, expected in enumerate((np.arange(16)[:, None], seeds[:, None], np.arange(4))):
            if not (raw[:, :, j] == expected).all():
                raise ValueError(f"wrong error unit, stream, or bin in {name}")
        a = raw[:, :, 3:]
        if not (np.allclose(a[:, 0, 0], 1) and np.allclose(a[:, 1:, 0].sum(axis=1), 1)):
            raise ValueError("bin mass")
        if not np.allclose(a[:, 0, 2:10], a[:, 1:, 2:10].sum(axis=1), atol=2e-12):
            raise ValueError("bin moments do not add")
        if (a[:, :, 2] < 0).any() or (a[:, :, 2] > a[:, :, 0]+1e-12).any():
            raise ValueError("weight outside its range")
        if not np.allclose(a[:, :, 11:14] + a[:, :, 15:18], a[:, :, [0, 4, 5]], atol=2e-12):
            raise ValueError("drawn-end patch moments do not add")
        groups.append(a)
    return np.array(groups)


def estimate(means, metric):
    m = dict(zip(FIELDS, means.T))
    if metric in m:
        return m[metric]
    role, end, *choice = metric.split("_")
    if role == "patch":
        numerator, denom = m[end+choice[0]], m["m"+choice[0]]
    elif role == "velocity":
        numerator, denom = m["d"+end], m["mass"]
    else:
        weight, rep = choice
        numerator = m[("d" if weight == "unit" else "w")+end]
        if weight == "rough":
            energy = m["us" if rep == "all" else "uj"]
        else:
            energy = m["mass"] * (4 if rep == "all" else 1)
        denom = np.sqrt(energy)
    return np.divide(numerator, denom, out=np.full_like(denom, np.nan), where=denom > 0)


def jackknife(points, metric):
    size = len(points)
    center = estimate(points.mean(axis=0, keepdims=True), metric)[0]
    loo = estimate((points.sum(axis=0)-points)/(size-1), metric)
    se = math.sqrt((size-1)*np.mean((loo-loo.mean())**2))
    if not np.isfinite([center, se]).all():
        return (math.nan, math.nan, math.nan, math.nan)
    return (center, se, center-5*se, center+5*se)


def common(intervals):
    return np.isfinite(intervals).all() and max(row[2] for row in intervals) <= min(row[3] for row in intervals)


def lower(row):
    return max(0., row[2], -row[3])


def write(name, header, rows):
    path = BASE / name
    handle = gzip.open(path, "wt", newline="") if name.endswith(".gz") else path.open("w", newline="")
    with handle as out:
        wr = csv.writer(out, delimiter="\t", lineterminator="\n")
        wr.writerow(header.split())
        for row in rows:
            wr.writerow([f"{x:.10g}" if isinstance(x, (float, np.floating)) else x for x in row])


def analyze(source, tempered):
    estimates, tests, controls, swaps = [], [], [], []
    prefix = "temper-" if tempered else ""
    for beta, n, side in (REPEATS if tempered else CELLS):
        data = records(beta, n, side, source, tempered)
        key = (beta, n, side)
        control_ok = True
        if tempered:
            visits = exchange(source, *key)
            swaps.extend(visits)
            control_ok = all(row[5] >= 24 for row in visits)
        for metric in ("nx", "nz", "trace", "sector"):
            stats = [jackknife(group[:, 0], metric) for group in data]
            ok = common(stats)
            if metric in ("nx", "nz"):
                ok = all(s[2] <= 0 <= s[3] for s in stats)
            if tempered or metric != "sector":
                control_ok &= ok
            for (hot, half), s in zip(GROUPS, stats):
                controls.append((*key, metric, hot, half, *s, int(ok)))
        for weight, rep in SCHEMES:
            floors = {"x": [], "z": []}
            consistent = True
            for j, label in enumerate(BINS):
                for end in ("x", "z"):
                    metric = f"response_{end}_{weight}_{rep}"
                    stats = [jackknife(group[:, j], metric) for group in data]
                    pooled = jackknife(data[:, :, j].reshape(64, -1), metric)
                    ok = common(stats)
                    consistent &= ok
                    if ok:
                        floors[end].append((min(lower(s) for s in stats), label))
                    for index, s in enumerate([*stats, pooled]):
                        groupname = ("cold0", "cold1", "hot0", "hot1", "pooled")[index]
                        estimates.append((*key, label, metric, groupname, *s, int(ok)))
            a, abin = max(floors["x"], default=(0., "none"))
            b, bbin = max(floors["z"], default=(0., "none"))
            product_floor = 4*a*b
            if not (control_ok and consistent):
                verdict = "unresolved-control" if not control_ok else "unresolved-split"
            elif product_floor >= 1:
                verdict = "refuted"
            else:
                verdict = "not-refuted"
            tests.append((*key, weight, rep, a, abin, b, bbin, product_floor,
                          int(control_ok), int(consistent), verdict))
        for j, label in enumerate(BINS):
            for metric in ("mass", "velocity_x", "velocity_z", "ml", "mh",
                           "patch_x_l", "patch_z_l", "patch_r_l",
                           "patch_x_h", "patch_z_h", "patch_r_h"):
                stats = [jackknife(group[:, j], metric) for group in data]
                pooled = jackknife(data[:, :, j].reshape(64, -1), metric)
                for groupname, s in zip(("cold0", "cold1", "hot0", "hot1", "pooled"), [*stats, pooled]):
                    estimates.append((*key, label, metric, groupname, *s, int(common(stats))))
    write(prefix+"estimates.tsv.gz", "beta100 N L bin metric group estimate SE low5 high5 overlap", estimates)
    write(prefix+"controls.tsv", "beta100 N L control hot half estimate SE low5 high5 check", controls)
    write(prefix+"decisions.tsv", "beta100 N L weight representative A_floor A_bin B_floor B_bin fourAB_floor controls splits decision", tests)


    if tempered:
        edges = " ".join(f"accept{k}" for k in range(12))
        write("temper-exchange.tsv", "beta100 N L hot half reached tries "+edges, swaps)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("groups", type=Path, nargs="?")
    parser.add_argument("--temper", action="store_true")
    args = parser.parse_args()
    archive = BASE / ("temper-blocks.zip" if args.temper else "blocks.zip")
    if args.groups:
        temporary = archive.with_suffix(".partial.zip")
        with ZipFile(temporary, "w", compression=ZIP_DEFLATED) as output:
            for beta, n, side in (REPEATS if args.temper else CELLS):
                for hot, half in GROUPS:
                    stem = f"b{beta}_n{n}_l{side}_h{hot}_g{half}"
                    for ext in (("csv", "mix") if args.temper else ("csv",)):
                        name = f"{stem}.{ext}"
                        output.write(args.groups/name, name)
        with ZipFile(temporary) as source:
            analyze(source, args.temper)
        temporary.replace(archive)
    else:
        with ZipFile(archive) as source:
            analyze(source, args.temper)
