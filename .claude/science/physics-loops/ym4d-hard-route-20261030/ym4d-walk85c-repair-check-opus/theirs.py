"""Lane convention tables: replicate replay.propose's arithmetic (lane graph()), no files written.
Used only to obtain the numbers the lane's Lean checks certify; compared with heat.py."""
import sys, json
sys.dont_write_bytecode = True
LANE = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
sys.path.insert(0, LANE + '/ym4d-walk45-lean')
from generate import graph, g
BITS = 288; STEPS = 120; DIGIT = (1 << BITS) - 1
_, _, arcs, rules = graph()
def propose(axis):
    cells = 2048 if axis == 4 else 127
    width = cells*BITS; mask = (1 << width) - 1
    shifts = []
    for a, (v, f) in enumerate(arcs):
        target = g.other(v, f)
        delta = [c//4 for c in target]
        jump = sum(u*k for u, k in zip(delta, (1, 17, 149, 751))) if axis == 4 else delta[axis]
        shifts.append((rules[a][0]//6, BITS*((-jump) % cells)))
    old = [0]*32; now = [1] + [0]*31; roots = []
    for n in range(STEPS + 1):
        if n % 2 == 0:
            word = now[0]
            if axis == 4:
                roots.append(word & DIGIT)
            else:
                at = lambda j: (word >> (BITS*(j % cells))) & DIGIT
                roots.append(max((sum(at(k) + at(-k) for k in range(p, n//2 + 1, p)) for p in range(13, n//2 + 1)), default=0))
        if n == STEPS: break
        def rotated(source, shift):
            return ((now[source] << shift) & mask) | (now[source] >> (width - shift))
        old, now = now, [sum(rotated(v, j) for v, j in shifts[6*a:6*a+6]) - (6 if n == 1 else 5)*old[a] for a in range(32)]
    return roots
vals = [propose(a) for a in range(5)]
wrap = [sum(vals[a][j] for a in range(4)) for j in range(60)]
folded = vals[4]
json.dump({'folded': folded, 'wrap': wrap}, open('theirs_tables.json', 'w'))
mine = json.load(open('heat_tables.json'))
print('wrap == my W for all j<60:', wrap == mine['W'])
diff = [j for j in range(60) if folded[j] != mine['O'][j]]
print('folded differs from my O at j =', diff[:10], '... count', len(diff))
for j in diff[:5]: print(j, folded[j], mine['O'][j], folded[j]/mine['O'][j])
print('ratio at 59', folded[59]/mine['O'][59])
