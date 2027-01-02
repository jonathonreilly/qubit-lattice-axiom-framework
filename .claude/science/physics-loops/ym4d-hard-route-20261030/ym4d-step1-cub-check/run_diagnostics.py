"""Row 2034 driver: run row 2032's exact Python diagnostics under python3 -I.

python3 -I drops the script folder from sys.path, so replay.py cannot import
its siblings. This driver adds the source folder by a path relative to this
file and calls replay.diagnostics() (the Lean part needs Lean 4.36.0, which
is not on this machine). Then it prints exact k_n for small cubes.
"""
import sys, time
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "ym4d-step1-cub"
sys.path.insert(0, str(SRC))
sys.dont_write_bytecode = True
import replay  # noqa: E402
from fixed_cube import coefficient  # noqa: E402

t0 = time.time()
replay.diagnostics()
print(f"diagnostics time {time.time()-t0:.1f}s")
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
for n in range(2, nmax + 1):
    t = time.time()
    k = coefficient(n)
    print(f"k_{n} = {k.numerator}/{k.denominator}  ~ {float(k):.12g}  ({time.time()-t:.1f}s)", flush=True)
