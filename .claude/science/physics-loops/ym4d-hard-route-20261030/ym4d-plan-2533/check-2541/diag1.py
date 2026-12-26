import sys, tt2, twoloop_int as TI
mode = sys.argv[1]; names = sys.argv[2:]
for nm in names:
    keep = {}
    r0, r2, stats, poly0, poly = tt2.run(nm, mode == 'general', keep)
    tt2.report(nm, r0, r2)
    for tag, p in keep['tags'].items():
        r = tt2.integrate2(p)
        for nx in sorted(r):
            sp, sn = r[nx]; tot = sp + sn
            print('     %-6s X^%d : %s' % (tag, nx, tot.show(-3, 0)))
