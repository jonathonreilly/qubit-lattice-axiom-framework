"""Replay the two predeclared grids. Raw results are one JSON record per seed."""

import argparse
import concurrent.futures
import json
import os
from itertools import islice
from pathlib import Path
import resource
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "ym4d-cmteg-shortstep" / "slab.c"
WORKERS = 4


def parameters(followup):
    if followup:
        return {3: (12, 24)}, (20, 35), (5, 6), 160000
    return {1: (4, 8, 12), 2: (8, 12, 16)}, (10, 18, 24), (4, 5, 6), 20000


def raw_path(directory, followup):
    return directory / ("followup.jsonl" if followup else "guide.jsonl")


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--followup", action="store_true", help="use the separately planned second grid")
    parser.add_argument("--output-dir", type=Path, default=HERE, help="directory for the raw chain records")
    return parser.parse_args()


def schedule(followup=False):
    parent_heights, betas, floor_sides, floor_sweeps = parameters(followup)
    points = {
        ("wide", n, h, b, 400, 2000)
        for d, sides in parent_heights.items()
        for n in sides
        for h in (d, 2 * d)
        for b in betas
    }
    points.update(
        ("floor", n, h, 20, 2000, floor_sweeps)
        for n in floor_sides
        for h in (8, 16)
    )
    first_seed = 22540001 if followup else 22530001
    for index, point in enumerate(sorted(points)):
        for replica in range(2):
            yield (*point, replica, first_seed + 2 * index + replica)


def measure(exe, job):
    grid, n, h, b, discard, sweeps, replica, seed = job
    args = [exe, str(n), str(h), str(b / 10), str(discard), str(sweeps), str(seed)]
    result = subprocess.run(args, cwd=Path(exe).parent, capture_output=True, text=True, check=True)
    row = json.loads(result.stdout)
    if (row["n"], row["d"], row["beta"], row["ntherm"], row["nmeas"]) != (
        n, h, b / 10, discard, sweeps
    ):
        raise RuntimeError("unexpected slab output for seed %d" % seed)
    return dict(row, grid=grid, replica=replica, seed=seed)


def main():
    opts = arguments()
    followup = opts.followup
    raw = raw_path(opts.output_dir, followup)
    raw.parent.mkdir(parents=True, exist_ok=True)
    priority = os.getpriority(os.PRIO_PROCESS, 0)
    if priority < 10:
        os.nice(10 - priority)
    os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    # slab.c allocates a 4-double quaternion per link plus two neighbour
    # arrays. All four simultaneous grids together allocate under 64 MiB.
    for _, n, h, *_ in schedule(followup):
        if (128 * (h + 1) + 24) * n**3 >= 16 * 1024**2:
            raise ValueError("geometry outside the memory budget")
    previous = set()
    expected = {job[-1] for job in schedule(followup)}
    if raw.exists():
        for line in raw.read_text().splitlines():
            row = json.loads(line)
            seed = row["seed"]
            if seed not in expected or seed in previous:
                raise ValueError("unexpected or duplicate recorded seed")
            previous.add(seed)
    todo = [job for job in schedule(followup) if job[-1] not in previous]
    if not todo:
        print("All %d chain records already exist." % len(expected))
        return
    # Interleave short and long jobs so both diagnostics start early.
    wide = iter(job for job in todo if job[0] == "wide")
    floor = iter(job for job in todo if job[0] == "floor")
    order = []
    while len(order) < len(todo):
        order.extend(islice(floor, 1))
        order.extend(islice(wide, 5))
    with tempfile.TemporaryDirectory(prefix="r2253-guide-") as tmp:
        exe = str(Path(tmp) / "slab")
        subprocess.run(["clang", "-O3", SOURCE.name, "-o", exe, "-lm"], cwd=SOURCE.parent, check=True)
        with raw.open("a", buffering=1) as out, concurrent.futures.ThreadPoolExecutor(WORKERS) as pool:
            futures = [pool.submit(measure, exe, job) for job in order]
            for future in concurrent.futures.as_completed(futures):
                out.write(json.dumps(future.result(), sort_keys=True) + "\n")
    print("Recorded %d distinct chains." % (len(previous) + len(todo)))
    print("Maximum child RSS (system units):", resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)


if __name__ == "__main__":
    main()
