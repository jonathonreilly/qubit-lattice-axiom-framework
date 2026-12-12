import sys
from twostate import run
for x in [0.5, 0.01, 1e-4, 1e-8]:
    for D in [32, 128, 512, 2048, 8192, 32768]:
        U, hc, fold, cs = run(D, x, ngrid_lo=1e-8)
        print(f"x={x:g} D={D}: U={U:.6e} (1/2)intCov={hc:.6e} fold={fold:.6e} U/fold={U/fold:.4g} CS={cs}"); sys.stdout.flush()
