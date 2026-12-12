"""Replay a generated Lean suite and keep the complete logs in SCRATCH.

Generate the inputs first and hold the lane numeric lock for a long run.
Example: python3 -I run_replays.py SCRATCH q8 --lean /path/to/lean
"""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import time

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("scratch", type=Path)
parser.add_argument("suite", choices=["small", "gaussian", "global", "q8"])
parser.add_argument("--lean", default=shutil.which("lean"))
args = parser.parse_args()
if not args.lean:
    parser.error("Pass --lean with the path to Lean 4.36.0.")
scratch = args.scratch.resolve()
if args.suite == "small":
    names = (
        "Strip SmallStrip Exit RG Lasso Flux Bulk Buffer Decimals Cell Peel AttackAll "
        "Rungs LassoBox RgDigits TreeResponse Tile RawCell Rung12 Sparse RgWindows Bloch"
    ).split()
    shutil.copyfile(Path(__file__).with_name("Bloch.lean"), scratch / "Bloch.lean")
elif args.suite == "gaussian":
    names = []
    for name, count in [
        ("GaussianZero", 19), ("GaussianSmall", 19), ("GaussianOne", 19),
        ("GaussianTen", 19), ("CoverCell", 19), ("CoverCube", 44),
    ]:
        names.extend(f"{name}W{i:02d}" for i in range(count))
        names.append(name + "Summary")
elif args.suite == "global":
    names = ["GlobalWeights"] + [f"GlobalCell{i:02d}" for i in range(16)]
else:
    names = ["Q8Data", "Q8Summary"] + [f"Q8Sys{i:03d}" for i in range(344)]

env = os.environ.copy()
for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    env[variable] = "1"
env["LEAN_PATH"] = str(scratch)
os.nice(10)
for name in names:
    options = ["-o", "Q8Data.olean"] if name == "Q8Data" else []
    log = scratch / (name + ".log")
    peak = 0
    with log.open("w") as stream:
        process = subprocess.Popen(
            [args.lean, "-j1", "-M1650", *options, name + ".lean"],
            env=env, cwd=scratch, stdout=stream, stderr=subprocess.STDOUT,
        )
        while process.poll() is None:
            rss = subprocess.run(
                ["ps", "-o", "rss=", "-p", str(process.pid)], capture_output=True, text=True,
            ).stdout.strip()
            if rss:
                peak = max(peak, int(rss))
                if peak > 1_900_000:
                    process.kill()
                    process.wait()
                    break
            time.sleep(0.2)
    receipt = log.read_text()
    print(name, process.returncode, peak, flush=True)
    if process.returncode or "sorryAx" in receipt or "error:" in receipt or "axioms" not in receipt:
        raise SystemExit(f"Failed certificate: {log}")
print("Verified", len(names), "files.")
