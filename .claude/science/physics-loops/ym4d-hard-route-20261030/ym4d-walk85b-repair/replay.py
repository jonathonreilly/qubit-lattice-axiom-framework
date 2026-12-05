"""Replay row 2182 against the pinned sources, with all generated files in scratch."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "ym4d-e85"
os.environ.update({v: "1" for v in (
    "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS", "LEAN_NUM_THREADS")})
os.environ["ELAN_TOOLCHAIN"] = "leanprover/lean4:v4.36.0"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "ym4d-walk45-lean"))
from generate import graph

LEAN = Path.home() / ".elan/bin/lean"
CELLS = 257
WIDTH = 32*CELLS
MASK = (1 << WIDTH)-1
DIGIT = (1 << 32)-1
GUARDS = ((MASK // DIGIT) << 31)


def check(folder, module, compile_module=False):
    src = folder / (module + ".lean")
    log = folder / "logs" / ("row2182-" + module + ".log")
    cmd = ["/usr/bin/time", "-l", "/usr/bin/nice", "-n", "10", str(LEAN),
           "-j1", "-M", "5000"]
    if compile_module:
        cmd.extend(["-o", module + ".olean"])
    cmd.append(src.name)
    # Monitor the whole process group including Lean under time(1).
    with log.open("w") as out:
        proc = subprocess.Popen(cmd, cwd=folder, env=dict(os.environ, LEAN_PATH=str(folder)),
                                stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
        while proc.poll() is None:
            usage = subprocess.run(["ps", "-axo", "pgid=,rss="], capture_output=True,
                                   text=True, check=True).stdout
            rss = sum(int(t[1])*1024 for line in usage.splitlines()
                      if len(t := line.split()) == 2 and int(t[0]) == proc.pid)
            if rss > 1_800_000_000:
                import signal
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
                raise SystemExit(f"RSS guard in {module}: {rss} bytes. See {log}")
            time.sleep(.035)
    lines = log.read_text().splitlines()
    axioms = [ln for ln in lines if ln.startswith("'") and "axioms" in ln]
    if (proc.returncode or src.read_text().count("#print axioms") != len(axioms) or
            any(word in ln for ln in lines for word in ("error:", "sorryAx", "ofReduceBool"))):
        raise SystemExit(f"Failed {module}. See {log}")
    with (folder/"row2182-receipts.txt").open("a") as out:
        for ln in axioms:
            print(ln, file=out)
        for ln in lines:
            if "maximum resident set size" in ln or " real " in ln:
                print(module, ln.strip(), file=out)


def rotate(value, shift):
    offset = 32*(shift % CELLS)
    return ((value << offset) & MASK) | (value >> (WIDTH-offset))


def maximum(u, v):
    flag = (((u+GUARDS-v) & GUARDS) >> 31) * DIGIT
    return (u & flag) | (v & (MASK ^ flag))


def pending(folder):
    rules = graph()[3]
    data = ["import Pending", "namespace Repair2182.Pending",
            "def emptyFuture := Array.replicate 192 0"]
    slices = []
    for f in (0, 4):
        previous = [1]+[0]*31
        now = [0]*32
        for first, (rev, jump, *_) in enumerate(rules[:6]):
            if first != f:
                now[rev//6] += rotate(1, jump)
        hist = [previous, now]
        for _ in range(2, 10):
            nxt = [sum(rotate(now[rev//6], -jump) for rev,jump,*_ in rules[6*v:6*v+6])
                   - 5*previous[v] for v in range(32)]
            previous, now = now, nxt
            hist.append(now)
        rest = [0]*192
        parent = "emptyFuture"
        for age in range(9, 0, -1):
            score = [sum(5**(9-(n-age))*hist[n-age][v]
                         for n in (4,6,8,10) if n>age) for v in range(32)]
            here = []
            for rev, jump, *_ in rules:
                v = rev//6
                best = 0
                for j in range(6*v, 6*v+6):
                    if j != rev:
                        best = maximum(best, rest[j])
                here.append(rotate(score[v]+best, -jump))
            key = f"future{f}_{age}"
            data.append(f"def {key} : Array Nat := #[" + ",".join(map(hex, here)) + "]")
            slices.append((f, age, key, parent))
            rest, parent = here, key
    data.append("end Repair2182.Pending")
    (folder/"PendingData.lean").write_text("\n".join(data)+"\n")
    check(folder, "PendingData", True)
    for f, age, key, parent in slices:
        name = f"Age{f}_{age}"
        doc = ["import PendingData", "namespace Repair2182.Pending",
               "set_option maxRecDepth 100000", "set_option maxHeartbeats 0"]
        for start in range(0,192,24):
            thm = f"slice{f}_{age}_{start}"
            doc.extend([f"theorem {thm} : sliceOK {key} {parent} {f} {age} {start} 24 = true := by decide +kernel",
                        f"#print axioms {thm}"])
        (folder/(name+".lean")).write_text("\n".join(doc+["end Repair2182.Pending",""]))
        check(folder, name)
    name = "PendingValues"
    (folder/(name+".lean")).write_text("""import PendingData
namespace Repair2182.Pending
theorem atSeed : future0_1[0]! % 2^32 = 1997205 ∧ future4_1[4]! % 2^32 = 1682411 := by decide +kernel
#print axioms atSeed
end Repair2182.Pending
""")
    check(folder, name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("--phase", choices=["all","pending","endpoint"], default="all")
    args = parser.parse_args()
    folder = args.scratch.resolve()
    folder.mkdir(exist_ok=True)
    if "version 4.36.0," not in subprocess.check_output([LEAN, "--version"], text=True):
        raise SystemExit("Lean 4.36.0 required")
    if args.phase == "all":
        if any(folder.iterdir()):
            raise SystemExit("Use an empty scratch directory for the full replay")
        for phase in ("base","coarse","price"):
            subprocess.run([sys.executable, str(OLD/"replay.py"), str(folder), "--phase", phase],
                           check=True, env=os.environ)
    if args.phase in ("all", "pending"):
        for name in ("Falsifier", "Patches", "Pending"):
            shutil.copy(HERE/(name+".lean"), folder)
            check(folder, name, True)
        pending(folder)
    if args.phase in ("all", "endpoint"):
        for name in ("Pieces", "Price"):
            shutil.copy(HERE/(name+".lean"), folder)
            check(folder, name)


if __name__ == "__main__":
    main()
