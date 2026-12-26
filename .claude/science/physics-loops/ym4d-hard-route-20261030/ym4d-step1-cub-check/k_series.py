"""Row 2034 GUIDE: exact k_n from row 2032's fixed_cube.py, saved as text.

Usage: python3 -I ym4d-step1-cub-check/k_series.py NMAX
Writes ym4d-step1-cub-check/k_values.txt (n, numerator, denominator).
Not a proof input: it tests whether the evaluator's large-n trend has the
log coefficient -11/(8 pi^2) that row 2032 (2) takes from row 1827 (13).
"""
import sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ym4d-step1-cub"))
sys.dont_write_bytecode = True
from fixed_cube import coefficient  # noqa: E402

out = HERE / "k_values.txt"
done = {}
if out.exists():
    for line in out.read_text().split("\n"):
        if line.strip():
            n, a, b = line.split()
            done[int(n)] = (a, b)
nmax = int(sys.argv[1])
for n in range(2, nmax + 1):
    if n in done:
        continue
    t = time.time()
    k = coefficient(n)
    with out.open("a") as f:
        f.write(f"{n} {k.numerator} {k.denominator}\n")
    print(f"n={n} done in {time.time()-t:.1f}s ~ {float(k):.15g}", flush=True)
