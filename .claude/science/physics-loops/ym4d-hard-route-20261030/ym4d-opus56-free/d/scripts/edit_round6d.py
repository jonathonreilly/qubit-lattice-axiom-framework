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
("  Rotating one layer of links by a constant colour rotation has a fixed cost per site, because the colour frame is locked to the neighbouring layers by the ultraviolet part of the curvature.",
 "  Rotating one layer of links by a constant colour rotation has a fixed cost per site, because the colour frame is locked to the neighbouring layers by the ultraviolet part of the curvature.\n  A shift of the links, U -> e^B U, is an exact symmetry of the Haar measure too, and the sum over momenta would again give a logarithm (int d^4 p/p^4). But the plaquette background that it produces is a covariant curl, which depends on U. So the identity (A.2) does not close: the terms with one fluctuation of U and one B are of the same order as the logarithm (ARGUED).\n  The record has the matching negative result for pinned cells (`library/gap-pinned-cell-gauge-max.md`, Proposition B', checked there by two models): already a pure gradient of fixed colour has a positive response, so there is no bound by the classical curl energy."),
("It would be confinement with all six plaquette couplings as large as one likes, which is false for U(1). Expected string tension 3/(8 beta_12), because",
 "It would be confinement in one plane with all six plaquette couplings as large as one likes, which is false for U(1). Expected string tension 3/(2 beta_12), because"),
("  What I could not get is a local constant that does not depend on the transverse volume. With one transverse site at a time the flux leaks to the neighbouring site through a loop of matter around the whole block, and that has to be summed over the transverse lattice. Not done; and it says nothing about the gap.",
 "  What I could not get is a local constant that does not depend on the transverse volume. One transverse site at a time cannot work: the frozen neighbours act on the links at x_0 like an external field, the flux can end on them, and given the neighbours the loop has only a perimeter law. With all sites at once the flux can sit at any of them, and the trace bounds lose the logarithm of their number, as in (F31). Not done; and it says nothing about the gap."),
])
s = io.open(base + "/sec9.md", encoding='utf-8').read().rstrip("\n")
s += """

*If somebody continues from here,* these are the concrete open inputs, in the order in which I would try them. None of them is easy.
- (UV-tw) of Section 5: partition functions of two tori of small physical size, with twist, up to one extensive constant and a factor 1 + O(10^{-3}). There is no infrared problem in it. It would give a gap, uniform in the cutoff, with two large directions. It does not touch the crux.
- The neutral half on the face at larger beta_34 (FACE-SG). For large beta_34 it has the same difficulty as the isotropic problem (F19), but the charged half is out of the way.
- A crude bound on the correlation length of the isotropic lattice theory, exp(c beta) with c inside the tolerance of Theorem T of the record (F7, F13). This is the crux in its weakest known form, and I have no idea for it.
"""
io.open(base + "/sec9.md", 'w', encoding='utf-8').write(s)
print("ok sec9")
