# GUIDE probe (not a proof): rebuild Neon's Checks 1-4 with OPTIMISTIC absolute-integrand constants.
# Usage: python3 -I make_probe.py replay_extracted.py OUT.py RHO ETA4 ETA6
# It replaces W1_H/u by max(old, abs lower bound) and scales W1_I by sqrt(3 E|chi_1| / 3^{1/3}),
# then stops after Check 4. Lower bounds make the probe favour the note: a FAIL here means the
# certificate cannot reach 253/500 once the absolute-value step is repaired with these parameters.
import sys
src, out, rho, e4, e6 = sys.argv[1:6]
lines = open(src).read().split("\n")
cut = next(i for i, l in enumerate(lines) if "CHECK 5: Exact Rational" in l) - 1
body = lines[:cut]
i_rho = next(i for i, l in enumerate(body) if l.startswith("rho_c = Fraction(117, 100)"))
body[i_rho] = f"rho_c = Fraction({rho}); e4_c = Fraction({e4}); e6_c = Fraction({e6})"
i_ca = next(i for i, l in enumerate(body) if l.startswith("C_A   = exact_su2"))
patch = [
    "import math as _m",
    "_sI = Fraction(_m.sqrt(3*3*_m.sqrt(3)/(2*_m.pi)/3**(1/3))).limit_denominator(10**6)",
    "for _C, _w in ((C_low, Fraction(20892, 10000)), (C_B, Fraction(20452, 10000)), (C_A, Fraction(20428, 10000))):",
    "    _C['W1_H_ratio_hi'] = max(_C['W1_H_ratio_hi'], _w)",
    "    _C['W1_I_hi'] = _C['W1_I_hi'] * _sI",
    "print('PROBE constants: W1H/u', [float(c['W1_H_ratio_hi']) for c in (C_low, C_B, C_A)], 'W1I', [float(c['W1_I_hi']) for c in (C_low, C_B, C_A)], 'rho,eta4,eta6', float(rho_c), float(e4_c), float(e6_c))",
]
body = body[:i_ca + 1] + patch + body[i_ca + 1:]
open(out, "w").write("\n".join(body) + "\nprint('PROBE: CHECKS 1-4 PASSED')\n")
