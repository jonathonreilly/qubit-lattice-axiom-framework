"""Final zone averages of the matched closed-square integrands:
tree slice (J_perp) and ghost (J_ghost = -2 <g_ghost>), fine grids."""
import sys, time, numpy as np
import sys2, integ
T = sys2.System('tree', 'c'); G = sys2.System('ghost', 'c')
for L in [int(a) for a in sys.argv[1:]]:
    t0 = time.time()
    pt = integ.average(T.g_parts, L); pg = integ.average(G.g_parts, L)
    print('L', L, 'J_perp(tree) = %.9f' % pt.sum(), ' J_U = %.9f' % pt[0], ' <g_ghost> = %.9f' % pg.sum(),
          ' J_ghost = %.9f' % (-2*pg.sum()), ' J_perp - J_ghost = %.9f' % (pt.sum() + 2*pg.sum()), 'secs', round(time.time()-t0, 1), flush=True)
