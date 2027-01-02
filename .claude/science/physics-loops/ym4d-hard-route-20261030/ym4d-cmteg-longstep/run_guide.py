"""Evaluate the preregistered ratio with the compiled finite_step program.

Run from a private scratch directory with positive niceness, single BLAS threads.
Give the executable as argv[1]. Output is one CSV table on stdout. Pass
--extend for just the two largest cases (data lines, suitable for appending).
Use --check to compare small boxes to the original mode sums and evaluate
the separate limiting-shape expression. These checks are numerical guides.
Pass --plain-poles to repeat the original, uncentered summation.
"""
import argparse
import os
from pathlib import Path
import resource
import subprocess
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("executable")
operation = parser.add_mutually_exclusive_group()
operation.add_argument("--extend", action="store_true")
operation.add_argument("--check", action="store_true")
parser.add_argument("--plain-poles", action="store_true")
args = parser.parse_args()
if os.getpriority(os.PRIO_PROCESS, 0) <= 0:
    raise SystemExit("run with positive niceness, e.g. nice -n 15")
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"

def command(dim, n, d, s):
    argv = [args.executable, *map(str, (dim, n, d, s))]
    if args.plain_poles:
        argv.append("--plain-poles")
    return argv


ratio = 64
if args.check:
    from math import pi
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ym4d-cmte-slabkernel"))
    from modes import evaluate as axial
    from gauge_trace import evaluate as midpoint
    from shape import epstein, shape_piece

    print("dimension,n,d,s,max_abs_su2_difference,max_abs_u1_difference")
    for dim, n, d, s in ((4, 4, 2, 2), (4, 7, 2, 3), (4, 8, 2, 4),
                         (4, 16, 4, 4), (5, 9, 2, 3)):
        line = subprocess.check_output(command(dim, n, d, s), text=True)
        data = list(map(float, line.split(",")))
        reference = [axial(n, h, [4]) if dim == 4 else midpoint(n, h, dim)
                     for h in (d, d*s)]
        errors = [max(abs(data[first+i]-value[key]) for i, value in enumerate(reference))
                  for first, key in ((4, "F"), (7, "U1"))]
        print(dim, n, d, s, *errors, sep=",")
        if any(error > 1e-10 for error in errors):
            raise SystemExit("small-box trace mismatch")
    limit = shape_piece(ratio)-shape_piece(1)+(22/3)*(ratio-1)*epstein()/(2*pi)**4
    print("cube-ending limiting shape", limit)
    raise SystemExit(0)

cases = [(4, d, ratio*d) for d in (1, 2, 4, 8, 16, 32, 64)]
cases += [(4, d, side) for d in (2, 4, 8, 16)
          for side in (ratio*d+1, 3*ratio*d//2, 2*ratio*d, 4*ratio*d)]
cases += [(5, d, ratio*d) for d in (1, 2, 3, 4, 6, 8)]
# Do the inexpensive controls and required heights before extending the range.
if args.extend:
    cases = [(4, 128, 8192), (5, 16, 1024)]
else:
    cases.sort(key=lambda c: (c[2]**(c[0]-2)*ratio*c[1], c))
    print("dimension,n,d,s,child_su2,parent_su2,gain_su2,child_u1,parent_u1,gain_u1", flush=True)
for dimension, d, n in cases:
    subprocess.run(command(dimension, n, d, ratio), check=True)
print("child peak RSS (OS units):", resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
      file=sys.stderr)
