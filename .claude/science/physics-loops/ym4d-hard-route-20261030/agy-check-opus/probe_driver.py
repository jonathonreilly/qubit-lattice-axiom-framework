import sys, importlib.util
from fractions import Fraction as Fr
spec = importlib.util.spec_from_file_location("mp", sys.argv[1]); mp = importlib.util.module_from_spec(spec); spec.loader.exec_module(mp)
# Wilson-only 1L at Carbon's 1L Q8x8 edge (independent Opus value 0.992113653 at vP 173/100)
try:
    r = mp.certify_1L_square_and_eff_ball(8, Fr(239,500), Fr(173,100), Fr(0), Fr(0))
    print("WILSON_ONLY_0.478", r["alpha_eff_float"])
except AssertionError as e:
    print("ASSERT", e)
r = mp.certify_1L_square_and_eff_ball(8, Fr(2,5), Fr(1), Fr(1,50), Fr(1,600))
print("6PLANE_0.4", r["alpha_eff_float"])
r = mp.certify_1L_square_and_eff_ball(8, Fr(219,500), Fr(171,100), Fr(0), Fr(0))
print("WILSON_ONLY_0.438", r["alpha_eff_float"])
