"""Replay row 2017. Use a private scratch directory and the shared numeric lease."""
import argparse
from contextlib import contextmanager
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
LANE = HERE.parent
ROOT = LANE.parents[3]
ENV = dict(os.environ, **{k: "1" for k in (
    "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
    "MKL_NUM_THREADS", "BLIS_NUM_THREADS", "NUMEXPR_NUM_THREADS")})
LOCK_ENV = dict(ENV, PYTHONPATH=str(LANE / "ym4d-strong-planar/lock-source"))
LOCK = [sys.executable, str(ROOT / "scripts/lab_ops.py"), "numeric-lock"]
LEAN = [str(Path.home() / ".elan/bin/lean"), "+leanprover/lean4:v4.36.0", "-j1", "-M1450"]


def available_memory():
    out = subprocess.check_output(["memory_pressure", "-Q"], text=True)
    return int(re.search(r"free percentage: (\d+)%", out)[1])


@contextmanager
def lease(scratch, mode):
    holder = ["--holder", f"carbon3-{mode}-{scratch.name}"]
    while True:
        out = subprocess.run(LOCK + ["acquire", *holder, "--purpose", f"2017 {mode} replay",
                                     "--ttl-hours", "3"], env=LOCK_ENV, capture_output=True, text=True)
        if out.returncode == 0:
            print(out.stdout, flush=True)
            break
        if out.returncode != 2 or json.loads(out.stdout).get("status") != "held":
            sys.exit(out.stderr or out.stdout)
        time.sleep(30)
    try:
        while available_memory() < 50:
            time.sleep(30)
        yield
    finally:
        subprocess.run(LOCK + ["release", *holder], env=LOCK_ENV, check=True)


def checked(args, work, log):
    with log.open("w") as stream:
        proc = subprocess.Popen(["nice", "-n", "15", *args], cwd=work,
                                env=dict(ENV, LEAN_PATH=str(work)),
                                stdout=stream, stderr=subprocess.STDOUT)
        try:
            while True:
                try:
                    status = proc.wait(timeout=1)
                    break
                except subprocess.TimeoutExpired:
                    rss = subprocess.run(["ps", "-o", "rss=", "-p", str(proc.pid)],
                                         capture_output=True, text=True)
                    if rss.stdout.strip() and int(rss.stdout) > 2_000_000:
                        sys.exit(f"RSS limit exceeded. See {log}")
        finally:
            if proc.poll() is None:
                proc.kill()
                proc.wait()
        if status:
            sys.exit(f"{args[-1]} exited {status}. See {log}")


def original(scratch):
    source = LANE / "carbon3/crux3_verify_sec6_strong_band.py"
    target = scratch / source.name
    shutil.copyfile(source, target)
    checked([sys.executable, "-I", str(target)], scratch, scratch / "sec6.log")
    cert = "crux3_sec6_strong_band_certificate.json"
    if (scratch / cert).read_bytes() != (LANE / "carbon3" / cert).read_bytes():
        sys.exit("Replayed and filed certificates differ")
    print("Certificate matches the pinned file byte for byte.", flush=True)


def auxiliary_certificates(work, logs):
    ladder = (LANE / "agy-ladder/CruxLadderAgy.lean").read_text()
    rows = ladder[ladder.index("def nMat31 :"):ladder.index("def checkFiber31Rows")]
    (work / "Fibre.lean").write_text("import Init\nset_option maxRecDepth 4096\n" + rows +
                                    (HERE / "Fibre.lean.in").read_text())
    checked([*LEAN, "Fibre.lean"], work, logs / "Fibre.log")
    geometry = (HERE / "Geometry.lean.in").read_text()
    for n in (8, 12):
        for test, count in [("rowShape", 6*n+2), ("entryShape", 4*n+2)]:
            for start in range(0, count, 4):
                name = f"{test}_{n}_{start}"
                geometry += (f"theorem {name} : (List.range {min(4,count-start)}).all "
                             f"(fun j => {test} {n} ({start}+j)) = true := by decide +kernel\n"
                             f"#print axioms {name}\n")
    (work / "Geometry.lean").write_text(geometry+"end SquareCheck\n")
    checked([*LEAN, "Geometry.lean"], work, logs / "Geometry.log")
    shutil.copyfile(HERE / "DirectionSums.lean", work / "DirectionSums.lean")
    checked([*LEAN, "DirectionSums.lean"], work, logs / "DirectionSums.log")


def kernel(scratch):
    work = scratch / "finite"
    work.mkdir(exist_ok=True)
    logs = work / "logs"
    logs.mkdir(exist_ok=True)
    for name in ["LeafBounds", "Square", "Prices"]:
        shutil.copyfile(HERE / (name+".lean"), work / (name+".lean"))
        checked([*LEAN, "-o", name+".olean", name+".lean"], work, logs/(name+".log"))
    for n in (8,12):
        checked([sys.executable, "-I", str(HERE/"export_square.py"), str(work), str(n)],
                work, logs/f"export{n}.log")
        checked([*LEAN, "-o", f"Data{n}.olean", f"Data{n}.lean"], work, logs/f"Data{n}.log")
        sp = 4*n+2
        names = [f"Case{n}C_{w}_{sp+t}" for w in range(1,n) for t in range(n)]
        names += [f"Case{n}R_{r}_{pin}" for r in range(n) for pin in range(sp+2*n)
                  if pin < sp or (r == 0 and pin < sp+n) or (r == n-1 and pin >= sp+n)]
        names += [f"Cover{n}_{x}" for x in range(n+2)] + [f"Total{n}"]
        digest = sha256()
        proofs = 0
        axioms = set()
        for i,name in enumerate(names):
            src = work / (name+".lean")
            log = logs / (name+".log")
            checked([*LEAN, src.name], work, log)
            content = log.read_text()
            if "sorryAx" in content or "error:" in content:
                sys.exit(f"Invalid proof receipt {log}")
            tests = src.read_text().count("#print axioms")
            if tests != content.count("depends on axioms:") + content.count("does not depend on any axioms"):
                sys.exit(f"Missing axiom receipt in {log}")
            for hit in re.findall(r"depends on axioms: \[([^\]]*)\]", content):
                axioms.update(hit.split(", "))
            proofs += tests
            digest.update((name+" "+sha256(src.read_bytes()).hexdigest()+"\n").encode())
            if (i+1)%100 == 0:
                print(f"N={n} checked {i+1}/{len(names)} files", flush=True)
        print(f"N={n} PASS. Files {len(names)}, kernel decisions {proofs}, axioms {sorted(axioms)}, "
              f"ordered source digest {digest.hexdigest()}", flush=True)

    auxiliary_certificates(work, logs)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("scratch", type=Path)
    p.add_argument("mode", choices=("original","kernel"), default="original", nargs="?")
    args = p.parse_args()
    scratch = args.scratch.resolve()
    if not scratch.is_dir():
        sys.exit("Provide an existing private scratch directory")
    with lease(scratch, args.mode):
        (kernel if args.mode == "kernel" else original)(scratch)


if __name__ == "__main__":
    main()
