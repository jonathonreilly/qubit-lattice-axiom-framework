import os,sys
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new','sec7.md')
s=open(p).read()
if 'Referee O' in s:
    print('already done'); sys.exit(0)
s=s.rstrip('\n')+"""

**Round 11, on Section B.11.**

Corollary 8.2, the continuum limit along a subsequence, was added after referee N's report.

*Referee O* (files in `work/refO/`; a fresh subagent, who was asked only for the first step of B.11 that does not follow). Verdict: the corollary holds after a small repair; nothing fatal. His points, all accepted and repaired:
1. The first step that did not follow: "K_{m,M} depends on N only through the couplings". Theorem R, as I had written it, only says that kernels exist for every N. The clause is true in the source (only the noise contains a coupling), it is now part of (R1), and I checked it again there. He also gave a way to do without it (Remark 6 in B.11).
2. "It is node T4" was too strong: T4 in the record speaks of the renormalised local fields.
3. The uniformity in N of the infinite-base limit holds for the flip-even states; for the untwisted base alone there is one more error.
4. "Reflection positive" was claimed for all functions in y_3 > 0; it is proved for those at a distance c_M from the plane.
5. In (d) the covariance matrix W, and with it the Gaussian pair, depends on B and N; the convergence has to be uniform over the class of (G2). It is.
6. In (d) Lemma 1.4 (iii) states no rate; the rate is in its proof.
7. In (c) the base must be large enough for the blocked observable to miss a column of links.
8. Two labels: a comparison of two periods "would be enough" for uniqueness is ARGUED, not proved; in (F34) the condition on r_B has to hold given the fields outside.
He found correct: the density bounds and the compactness, the construction of the Hilbert space, the semigroup and the Hamiltonian, the order of the limits in (c), the order of the choices R, m', B in (d), and Remark 4. His tests: pi^2 R^4 w G(R) = 1.037, 1.013, 1.003 at R = 12, 20, 40 for W = w.1; for random non-scalar W with scalar W(0) 1.060, 0.975, 1.037 at R = 12. For U(1) the argument stops at the first sentence of B.11, because Phi_+ < 1/50 fails (no isolated vacuum).
Not checked by him: Lean was not compiled; Theorems 7 and 8 were not refereed again; the ARGUED steps of Remark 5. While searching he saw three lines of this section.
"""
open(p,'w').write(s)
print('ok')
