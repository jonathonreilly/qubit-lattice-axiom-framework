#!/usr/bin/env python3
"""Reproduce labeled guide calculations; never evidence for a theorem."""
import importlib.util
import math
from pathlib import Path

LANE = Path(__file__).resolve().parents[1]
OLD = LANE / "ym4d-cmtej-ledgerguide-luna" / "guide.py"
spec = importlib.util.spec_from_file_location("ledgerguide", OLD)
guide = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guide)

# SU(2) Stefan-Boltzmann estimate: 2 polarizations x 3 adjoint colors.
# L/beta=512 is fixed by the requested neutral thermal sum.
aspect = 512
logz_sb = (math.pi**2 / 90.0) * 6.0 * aspect**3
print("GUESSED high-T SU(2) SB log Z_exc =", f"{logz_sb:.9g}")
print("GUESSED log10(s_N) =", f"{logz_sb / math.log(10):.9g}")
print("GUESSED T/Tc range over x in [0.1,5] =",
      f"{512/(0.7092*5):.6g}..{512/(0.7092*0.1):.6g}")
print("x  neutral_weighted  flux_weighted  cube_flux_deficit  vacuum_V  W_model")
for x in (2.0, 2.5, 3.0, 3.1768214667693644, 3.5, 4.0, 5.0):
    _, neutral, flux, cube_deficit, vacuum, w = guide.ledgers(x)
    print(f"{x:.6g} {sum(neutral):.9g} {sum(flux):.9g} "
          f"{cube_deficit:.9g} {vacuum:.9g} {w:.9g}")
