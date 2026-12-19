"""MG91 control on a two-state positive transfer with four independent readouts."""

from collections import defaultdict
from itertools import product
from math import fsum, log1p, prod

from controls import check_memory, close, info


def run(b, r=.97):
    spins = (-1, 1)
    period = 16*b

    def circle(times):
        gaps = [y-x for x, y in zip(times, times[1:] + (times[0]+period,))]
        law = {x: prod((1 + u*v*r**g)/2 for u, v, g in zip(x, x[1:]+x[:1], gaps))
               for x in product(spins, repeat=len(times))}
        total = fsum(law.values())
        close(total, 1+r**period)
        return {key: val/total for key, val in law.items()}

    # Two retained segments of length 6b and two gaps of length 2b.
    ends = circle((3*b, 5*b, 11*b, 13*b))
    upper = info(ends, (3, 0), (1, 2))
    lower = log1p(r**period)
    bound = 2*log1p(r**(2*b))-lower
    assert upper <= bound
    # Directly sum over the four internal midpoints, with flips.
    raw = circle(tuple(i*b//2 for i in (0, 5, 11, 16, 21, 27)))
    shown = defaultdict(float)
    for x, y in product(raw, product(spins, repeat=4)):
        weights = [(1 + .93*x[j]*u)/2 for j, u in zip((1, 2, 4, 5), y)]
        shown[(x[0], x[3])+y] += raw[x]*prod(weights)
    a, c, p, q = (0,), (1,), (2, 5), (3, 4)
    pair, kept = info(shown, a, c), info(shown, p, q)
    cost = info(shown, a, c+q, p) + info(shown, c, a+p, q)
    assert lower <= pair <= kept + cost
    assert kept <= upper
    print(f"b={b} log trace={lower:.8f} opposite={pair:.8f} "
          f"observed={kept:.8f} conditional sum={cost:.8f} "
          f"inner ends={upper:.8f} upper={bound:.8f}")
    return kept > lower  # Negative control for replacing the gap bound by a full period.


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    results = [run(b) for b in (2, 4, 8, 16)]
    assert any(results)
    print("failures with full-period upper", sum(results))
    check_memory()
