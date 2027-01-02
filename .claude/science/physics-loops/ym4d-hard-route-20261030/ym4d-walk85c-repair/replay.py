"""Replay the ordinary heat bounds and the row-2186 inequalities in an empty directory.

Use --prepared to resume after the preceding phases in the same scratch directory.
Python proposes numerals. The Lean proofs link every slice at its two boundaries.
"""
import argparse
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
             "VECLIB_MAXIMUM_THREADS", "LEAN_NUM_THREADS"):
    os.environ[name] = "1"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["ELAN_TOOLCHAIN"] = "leanprover/lean4:v4.36.0"
sys.dont_write_bytecode = True
sys.path.insert(0, str(LANE / "ym4d-walk45-lean"))
from generate import graph, g
from extended import pending, readouts, window_tests
LEAN = Path.home() / ".elan/bin/lean"
BITS = 288
STEPS = 120
DIGIT = (1 << BITS) - 1


def check(folder, name, compile_module=False):
    path = folder / (name + ".lean")
    log = folder / "logs" / (name + ".log")
    command = ["/usr/bin/time", "-l", "/usr/bin/nice", "-n", "10",
               str(LEAN), "-j1", "-M", "5000"]
    if compile_module:
        command += ["-o", name + ".olean"]
    command.append(path.name)
    with log.open("w") as out:
        proc = subprocess.Popen(command, cwd=folder, stdout=out, stderr=subprocess.STDOUT,
                                env=dict(os.environ, LEAN_PATH=str(folder)), start_new_session=True)
        while proc.poll() is None:
            ps = subprocess.check_output(["ps", "-axo", "pgid=,rss="], text=True)
            rss = sum(int(r)*1024 for p,r in (line.split() for line in ps.splitlines())
                      if int(p) == proc.pid)
            limit = 2_600_000_000 if name == "ShortMarks" or name.startswith("MarkPart") else 1_800_000_000
            if rss > limit:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
                raise RuntimeError(f"RSS guard at {rss} bytes in {name}; see {log}")
            time.sleep(.04)
    lines = log.read_text().splitlines()
    axioms = [line for line in lines if line.startswith("'") and "axioms" in line]
    if (proc.returncode or len(axioms) != path.read_text().count("#print axioms")
            or any(s in line for line in lines for s in ("sorryAx", "ofReduceBool", "error:", "PANIC"))):
        raise RuntimeError(f"Lean check failed in {name}; see {log}")
    with (folder / "row2186-receipts.txt").open("a") as out:
        for line in axioms:
            print(line, file=out)
        for line in lines:
            if "maximum resident set size" in line:
                print(name, line.strip(), file=out)


def prepare(folder):
    previous = LANE / "ym4d-e85"
    for phase in ("base", "coarse"):
        subprocess.run([sys.executable, "-B", str(previous/"replay.py"), str(folder),
                        "--phase", phase], check=True)
    sys.path.insert(0, str(previous))
    from certificates import short_mark_data
    for name in ("Basis", "Geometry", "Short"):
        shutil.copy(LANE/"ym4d-walk45-lean"/(name+".lean"), folder)
        check(folder, name, True)
    short_mark_data(folder)
    check(folder, "MarkData", True)
    for lo in range(0,336,16):
        check(folder, f"MarkPart{lo}")
    for name in ("ShortMarks", "Endpoint"):
        shutil.copy(previous/(name+".lean"), folder)
        check(folder, name, True)
    shutil.copy(LANE/"ym4d-walk85b-repair"/"Patches.lean", folder)
    check(folder, "Patches", True)


def write_state(folder, axis, n, old, now):
    name = f"HeatState{axis}_{n}"
    preamble = "import Heat\nimport Witness\nnamespace WalkRepair2186.Heat\n"
    if n == 0:
        body = f"def state{axis}_{n} := start\n"
    else:
        sides = []
        for idx, words in enumerate((old, now)):
            terms = []
            for v, word in enumerate(words):
                filename = f"{name}_{idx}_{v}.bin"
                (folder/filename).write_bytes(word.to_bytes((word.bit_length()+7)//8, "little"))
                terms.append(f'walkNat% "{filename}"')
            sides.append("#["+",".join(terms)+"]")
        body = f"def state{axis}_{n} : Array Nat × Array Nat := ("+",\n".join(sides)+")\n"
    (folder/(name+".lean")).write_text(preamble+body+"end WalkRepair2186.Heat\n")
    return name


def propose(folder, axis, stride, arcs, rules):
    cells = 2048 if axis == 4 else 127
    width = cells*BITS
    mask = (1 << width)-1
    shifts = []
    for a,(v,f) in enumerate(arcs):
        target = g.other(v,f)
        delta = [c//4 for c in target]
        jump = sum(u*k for u,k in zip(delta, (1,17,149,751))) if axis==4 else delta[axis]
        shifts.append((rules[a][0]//6, BITS*((-jump)%cells)))
    old = [0]*32
    now = [1]+[0]*31
    roots = []
    states = []
    for n in range(STEPS+1):
        if n%stride == 0:
            states.append(write_state(folder, axis, n, old, now))
        if n == STEPS:
            break
        if n%2 == 0:
            word = now[0]
            if axis==4:
                roots.append(word & DIGIT)
            else:
                def at(j):
                    return (word >> (BITS*(j%cells))) & DIGIT
                roots.append(max((sum(at(k)+at(-k) for k in range(p,n//2+1,p))
                                  for p in range(13,n//2+1)), default=0))
        def rotated(source, shift):
            return ((now[source] << shift) & mask) | (now[source] >> (width-shift))
        old, now = now, [sum(rotated(v,j) for v,j in shifts[6*a:6*a+6])
                         -(6 if n==1 else 5)*old[a] for a in range(32)]
    return roots, states, [s for _,s in shifts]


def heat(folder):
    shutil.copy(HERE/"Heat.lean", folder)
    check(folder, "Heat", True)
    _,_,arcs,rules = graph()
    jobs = []
    counts = []
    shifts = []
    for axis in range(5):
        stride = 2 if axis==4 else 4
        roots, names, shift = propose(folder, axis, stride, arcs, rules)
        jobs.append((axis,stride,names))
        counts.append(roots)
        shifts.append(shift)
    array = lambda items: "#["+",".join(map(str,items))+"]"
    (folder/"HeatCounts.lean").write_text(
        "namespace WalkRepair2186.Heat\ndef values : Array (Array Nat) := "+
        array(map(array,counts))+"\ndef shifts : Array (Array Nat) := "+
        array(map(array,shifts))+"\nend WalkRepair2186.Heat\n")
    check(folder, "HeatCounts", True)
    for axis, stride, names in jobs:
        for lo in range(0,192,24):
            label = f"HeatShift{axis}_{lo}"
            theorem = f"shift{axis}_{lo}"
            (folder/(label+".lean")).write_text(f"""import Heat
import HeatCounts
namespace WalkRepair2186.Heat
set_option maxHeartbeats 0
theorem {theorem} : (List.range 24).all (fun j =>
    shifts[{axis}]![{lo}+j]! == bits*Walk45.imod (-jump {axis} ({lo}+j)) (cells {axis})) = true := by decide +kernel
#print axioms {theorem}
end WalkRepair2186.Heat
""")
            check(folder,label)
        check(folder, names[0], True)
        for j,parent in enumerate(names[:-1]):
            child = names[j+1]
            check(folder, child, True)
            n = j*stride
            label = f"HeatProof{axis}_{n}"
            theorem = f"batch{axis}_{n}"
            file = f"""import {parent}
import {child}
import HeatCounts
namespace WalkRepair2186.Heat
set_option maxHeartbeats 0
set_option maxRecDepth 100000
theorem {theorem} : checkBatch {axis} {n} {stride} shifts[{axis}]!
    state{axis}_{n}.1 state{axis}_{n}.2 state{axis}_{n+stride}.1 state{axis}_{n+stride}.2
    values[{axis}]! = true := by decide +kernel
#print axioms {theorem}
end WalkRepair2186.Heat
"""
            (folder/(label+".lean")).write_text(file)
            check(folder, label)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("--prepared", action="store_true")
    parser.add_argument("--phase", choices=("all","heat","pending","price"), default="all")
    args = parser.parse_args()
    folder = args.scratch.resolve()
    folder.mkdir(exist_ok=True)
    if "version 4.36.0," not in subprocess.check_output([LEAN,"--version"],text=True):
        raise RuntimeError("Lean 4.36.0 required")
    if not args.prepared:
        if any(folder.iterdir()):
            raise RuntimeError("An empty scratch directory is required")
        prepare(folder)
    if args.phase in ("heat","all"):
        heat(folder)
    if args.phase in ("pending", "price", "all"):
        shutil.copy(HERE/"Ordinary.lean", folder)
        check(folder, "Ordinary", True)
    if args.phase in ("pending", "all"):
        pending(folder, graph, check)
        readouts(folder, check)
    if args.phase in ("price","all"):
        for name in ("FirstPrice", "Sector", "Windows", "Price", "Dense"):
            shutil.copy(HERE/(name+".lean"), folder)
            check(folder, name, name in ("Sector", "Windows"))
            if name == "Windows":
                window_tests(folder, check)


if __name__ == "__main__":
    main()
