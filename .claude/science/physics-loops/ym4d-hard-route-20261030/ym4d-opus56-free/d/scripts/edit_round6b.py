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

s = io.open(base + "/sec6.md", encoding='utf-8').read()
i = s.index("*(2) Two-dimensional spin models at every temperature.*")
j = s.index("- *RP^{N-1} models, N >= 3*")
new = """*(2) Two-dimensional spin models at every temperature.* This has nothing to do with gauge theory; I record it because recent papers leave special cases open.
- *O(N) model, N >= 3, ALL boundary conditions*, couplings of any sign bounded by B: |E[sigma_z | boundary]| <= C e^{-mR}, with C and m depending only on B, not on N (let SU(2) rotate three coordinates, one of them along the vector E[sigma_z | boundary]). Most of this can be read off posted papers, although none of them states it for N = 3:
 for couplings >= 0 and N = 3, OpenAI, "The canonical massive continuum limit of the two-dimensional O(3) model" (4 Oct 2026, unrefereed), Lemma 2.2 and Section 2.4, uniformly in arbitrary pins and in the couplings in [0,b]; for N > 3 condition on the other coordinates. For couplings of both signs and N >= 4, (3.61) of OpenAI's O(4) paper (again condition on the other coordinates),
 and Theorem 1.5 of Pei, arXiv:2611.01532v2 (11 November 2026), with a much better rate, exp(-pi beta (1 + o(1))), GIVEN three estimates from the O(4) paper; his Remark 7.11 says that the argument does not reach N = 3. For couplings >= 0, free boundary conditions are the theorem of OpenAI's O(n) paper, and constant and free ones that of Ding, Huang and Yang, arXiv:2611.04908v2 (16 December 2026),
 who write in Remark 1.3 that decay for all boundary conditions is natural to expect but does not seem immediate, with either method. So what is new here is N = 3 with frustrated couplings, weights that are not bilinear, and a short self-contained proof.
"""
s = s[:i] + new + s[j:]
io.open(base + "/sec6.md", 'w', encoding='utf-8').write(s)

sub(base + "/sec6.md", [
("For RP^2 and RP^3, Oshikawa, arXiv:2610.41256 (30 October 2026), proves exp(-c (log r)^2) and calls exponential decay open. I found no later proof; my search was short.",
 "For RP^2 and RP^3, Oshikawa, arXiv:2610.41256 (30 October 2026), proves exp(-c (log r)^2) with free boundary conditions and calls exponential decay open; he notes that the correlation inequalities which turn fast decay into exponential decay are not established for these models, and that arbitrary pinned boundaries are not covered. Steps 1 to 4 need no such inequality and cover both. I found no later proof; my search was short, and so was that of referee H."),
("Their rate is better: exp(-2 pi r beta (1 + o(1))).",
 "Their rate is better: exp(-2 pi r beta (1 + o(1))). Their way from a small twist cost to exponential decay is also different: independent coarse orientations and disagreement percolation (Section 3.10 there)."),
])
sub(base + "/appA.md", [
("New are the arbitrary pins in the annulus and the on-site term rho_0.)",
 "New, compared with that paper, are the arbitrary pins in the annulus and the on-site term rho_0.)"),
("Oshikawa, arXiv:2610.41256, already has the family inequality (A.1) with the same constant, arbitrary pins and left multiplication on S^3; the invariant on-site term rho_0 is not in his setting.",
 "Oshikawa, arXiv:2610.41256, already has the family inequality (A.1) with the same constant and left multiplication on S^3, and an annulus bound (Proposition D.1 there) for any subgraph and arbitrary arrays on both layers; so the arbitrary pins are not new either. The invariant on-site term rho_0 is not in his setting."),
])
