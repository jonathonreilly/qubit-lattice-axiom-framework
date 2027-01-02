import sys, io
base = sys.argv[1]
def sub(path, pairs):
    s = io.open(path, encoding='utf-8').read()
    for old, new in pairs:
        n = s.count(old)
        if n != 1:
            print("NOT UNIQUE (%d): %r" % (n, old[:90])); sys.exit(1)
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8').write(s)
    print("ok", path, len(pairs))
sub(base + "/sec8.md", [
("whatever the neutral variables do (ARGUED).\n  A useful exact fact:",
 "whatever the neutral variables do (ARGUED).\n  Only uniformity in the number V of transverse sites has content. For fixed V there is an area law at all couplings, for U(1) too (PROVED in one line, on a longitudinal plane without holes): multiply the links U_mu(u,x), mu = 1, 2, by a sign that depends only on (u,mu) and average, as in Step 5 of Section 2.2. This gives |E W(C)| <= tanh(beta_12 V)^{area}. (Exact check with the group Z_4 and V = 2, script `work/scripts/check_fixed_T_area_law.py`.)\n  A useful exact fact:"),
])
sub(base + "/sec9.md", [
("and with an enormous C: the annulus bound (a) says something only on scales N with log N of order 10^5 or more.",
 "and with an enormous C: for r beta = 1 the annulus bound (a) says something only on scales N with log N of order 10^5 or more (referee H's estimate)."),
])
