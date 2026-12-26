"""F3(c), F4, F6: exponent bookkeeping and endpoint budget numbers (exact fractions; GUIDE)."""
from fractions import Fraction as Fr
import math
# error terms s^m / b^k (logs ignored; the hypothesis s^15 L^3/b -> 0 leaves polynomial slack except in the
# main term).  Worst admissible gamma is 1/15 (s = b^gamma up to logs).
terms = {"(4) b s^1.5 R^3 ~ (s^15/b)^(1/2)": (Fr(15, 2), Fr(1, 2)), "(4) M s R^2 ~ s^9/b": (9, 1),
         "chart s^1.5 R ~ (s^7/b)^(1/2)": (Fr(7, 2), Fr(1, 2)), "(5) s^(11/2)/sqrt b": (Fr(11, 2), Fr(1, 2)),
         "(6) s^11/b": (11, 1), "insertion s^14/b": (14, 1), "replacement s^6/sqrt b": (6, Fr(1, 2)),
         "replacement s^9/b": (9, 1), "Q_K contact s^(7/2)/sqrt b": (Fr(7, 2), Fr(1, 2)), "s <= b": (1, 1)}
g = Fr(1, 15)
for name, (m, k) in terms.items():
    e = m * g - k
    print(f"F3c {name}: exponent of b at gamma=1/15: {e}  {'OK (<0)' if e < 0 else 'FAIL'}")
print("F3c main hypothesis at s=(b/L^4)^(1/15): s^15 L^3/b = 1/L -> 0  OK")
# F4: p = b^(1/30): s^15/b = b^(-1/2) -> 0; log(r/p) ~ (1/15 - 1/30) log b
print("F4 p: 15*(1/30) - 1 =", Fr(15, 30) - 1, "; log(r/p)/log(beta) ->", Fr(1, 15) - Fr(1, 30))
# F6 numbers
g1 = 11 / (3 * math.pi ** 2); kap = 1 / (4 * math.log(2)); delta = (g1 - kap) / 2
for beta in (1e2, 4e2, 1e4, 1e6):
    lq = math.sqrt(beta)  # log q up to o(1)
    LB = 16 * lq + math.log1p(2 * math.exp(-16 * lq))
    p = math.floor(beta ** (1 / 30))
    print(f"F6 beta={beta:g}: (1+log q)^2/beta={(1+lq)**2/beta:.4f}  L_B^3/q={LB**3*math.exp(-lq):.3e}  "
          f"log(q/p)={lq-math.log(p):.2f}  delta*log(q/p)={delta*(lq-math.log(p)):.4f}")
print(f"delta={delta:.10f}")
