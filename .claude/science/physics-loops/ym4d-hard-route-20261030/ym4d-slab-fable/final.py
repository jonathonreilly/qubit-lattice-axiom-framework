"""Assemble the retained-fraction tables.
Delta_G(b,d,n) = H1(d,n) - H1(bd,n)                       (table1.json, Hinf.json)
floor loss     = bd * L_n(R),  R = c d                     (kernel.py: exact kernel sin k_s / lambda)
eps            = extra loss of the hard-cut Schur field    (eps*.json; only for bd <= 8, one n each)
rho_hi = (Delta_G - floor)/(g1 log b)   : no linear range-R field does better (Gaussian order)
rho_lo = (Delta_G - floor - eps)/(g1 log b) : attained by the explicit hard-cut Schur field
allow  = (Delta_G - floor - eps - (2/3) g1 log b)/Delta_G  : room left for the interacting error
"""
import json, glob, math
import numpy as np
import kernel

g1 = 11 / (3 * math.pi ** 2)
T = {tuple(map(int, k.split(","))): v for k, v in json.load(open("table1.json")).items()}
Hinf = {int(k): v for k, v in json.load(open("Hinf.json")).items()}
Linf = json.load(open("Linf.json"))["Linf"]
KAP = 0.0881922
EPS = {}
for fn in glob.glob("eps_*.json"):
    for spec, d in json.load(open(fn)).items():
        D, n = map(int, spec.split(","))
        for R, v in d.items():
            EPS.setdefault(D, {}).setdefault(int(R), {})[n] = v[2]
_Ln = {}
def Ln(n, R):
    if n is None:
        return Linf[R] if R <= 32 else KAP / (R + 0.5)
    if n not in _Ln:
        _Ln[n] = kernel.L_n(n)
    return 0.0 if R >= n // 2 else _Ln[n][R]
def eps(D, R):
    """largest computed value over the n available (weakly n dependent); None if not computed"""
    if D == 1:
        return 0.0
    if D in EPS and R in EPS[D]:
        return max(EPS[D][R].values())
    return None
def H1(D, n):
    if n is None:
        return Hinf[D][0] if D in Hinf else None
    v = T.get((D, n))
    return v if (v is None or not isinstance(v, list)) else v[-1]

rows = []
print("b d n | Delta_G ratio | c: rho_hi rho_lo allow ...")
for b in (2, 3, 4):
    lb = g1 * math.log(b)
    for d in (1, 2, 3, 4, 6, 8):
        D = b * d
        for nm in (4, 8, None):
            n = None if nm is None else nm * D
            h, hD = H1(d, n), H1(D, n)
            if h is None or hD is None or (n is not None and n > 256):
                continue
            dG = h - hD
            line = "%d %2d %4s | %.4f |" % (b, d, "inf" if n is None else str(n), dG / lb)
            for c in (1, 2, 3, 4):
                R = c * d
                if n is not None and R > n // 2:
                    line += "  c=%d: --" % c
                    continue
                fl = D * Ln(n, R)
                e = eps(D, R)
                hi = (dG - fl) / lb
                if e is None:
                    line += "  c=%d: hi %.3f lo  n/a " % (c, hi)
                else:
                    lo = (dG - fl - e) / lb
                    al = (dG - fl - e - 2 / 3 * lb) / dG
                    line += "  c=%d: [%.3f,%.3f] a=%+.3f" % (c, lo, hi, al)
                rows.append((b, d, n, c, dG, fl, e))
            print(line)
json.dump(rows, open("final_rows.json", "w"))

# scaling limits of the floor: D * L_n(R) at fixed R/D and n/D
print("\nscaling of the floor  D*L_n(R):  rows (n/D, R/D), columns D")
for nm in (4, 8):
    for rr in (0.25, 0.5, 1.0, 1.5):
        s = "n/D=%d R/D=%.2f:" % (nm, rr)
        for D in (4, 8, 16, 32):
            n = nm * D
            if n > 256: continue
            s += "  D=%d: %.5f" % (D, D * Ln(n, int(round(rr * D))))
        print(s)
s = "n=inf:"
for rr in (0.25, 0.5, 1.0, 1.5):
    s += "  R/D=%.2f: %.5f (D=16) -> kappa/(R/D)=%.5f" % (rr, 16 * Ln(None, int(rr * 16)), KAP / rr)
print(s)
