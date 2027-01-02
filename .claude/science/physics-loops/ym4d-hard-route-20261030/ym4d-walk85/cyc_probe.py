# GUIDE ONLY (floating point at the end): extend row 2169's short-count recurrence (cycle_bound.py, copied formulas)
from math import comb
def projection_bound(span, allowance):
    positions = 3 * span**2 * (span + 1)
    total = 0
    for area in range(0, allowance+1, 2):
        if area in (2, 4, 8):
            continue
        cells = span**3
        max_volume = max(v for v in range(cells+1) if 216*v*v <= area**3)
        solids = sum(comb(cells, v) for v in range(1, max_volume+1)) if area else 1
        repeats = sum(comb(positions, j) * (2**span-1)**j for j in range((allowance-area)//2+1))
        total += solids * (span+1)**area * repeats
    return total
def short_counts(top):
    counts = {6: 4, 8: 0, 10: 60}
    for area in range(12, top+1, 2):
        cut = 4*area*counts.get(area-4, 0)
        cut += 2*area*sum(n * counts.get(area-2-i, 0) for i, n in counts.items())
        boxes = 128 + 4*sum(projection_bound(span, area-6*span) for span in range(2, (area-4)//6+1))
        counts[area] = cut + (area*boxes+5)//6
    return counts
c = short_counts(60)
for w in (0.2, 0.208, 0.21, 0.215):
    print("w", w)
    prev=None
    for a,n in c.items():
        t = n*w**a
        print("  ", a, "%.3e"%n, "%.3e"%t, "" if not prev else "rate/face %.3f"%((n/prev)**0.5))
        prev = n if n else prev
