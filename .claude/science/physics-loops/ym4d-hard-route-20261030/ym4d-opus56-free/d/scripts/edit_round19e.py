p='work/new/sec7.md'
s=open(p,encoding='utf-8').read().rstrip('\n')
assert 'Round 12' not in s
s+='''

**Round 12, on Section B.11 with Corollary 8.3.**

Corollary 8.3, the size of the gap, was added after referee O's report.

*Referee P* (files in `work/refP/`; a fresh subagent, asked for the first step of B.11 that does not follow, and for a check of Corollary 8.3). Verdict: nothing fatal; Corollary 8.2 follows as written; the statement of Corollary 8.3 stands, but its proof had one real gap. His points, all accepted and repaired:
1. The gap: I had normalised the observable of Corollary 8.3 to variance 1. The variance contains the number w = W(0), which may depend on N, so the observable depended on N, and a limit of correlations exists only for a fixed one. Repair (his): fix the normalisation independently of N; then the variance lies between two positive constants, and only a constant in the lower bound changes.
2. The proof of (d) uses that the field u of the cube data is the blocked field U_0. This is true by the construction in B.9, but it was not said.
3. "As the thin side goes to 0 in physical units" is a comment, because Theorem R contains no physical unit. The text now speaks of B -> infinity.
4. Two conditions on m' were missing in the proof of Corollary 8.3 (the width of the slab in Lemma 1.4 (i), and the size of the error e^{-m'}).
5. Wording: a gap "of at least" in B.1; finite base sides at the end of the proof; closeness of two limits in Remark 5; the clause on the kernels and the words about the thin side in Section 0; the U(1) test for Theorems 7 and 8 in Section 0; "the ultraviolet part of the route is done" in Section 9.
His tests: the entry 1/(w lap(k)) + O(1/|k|) for 12 random admissible W; rho(T) T^{1/2} e^{pi T/2} from 1.58 to 1.72 for T = 1 to 20; a Monte Carlo simulation of the twisted SU(2) theory at N = 0 (thin side 4, beta = 24) with the observable of the proof: mass 0.7505 at distance 1 against omega_4 = 0.7478, and 0.96 of the predicted amplitude. For U(1) he found the same stop as referee O.
Not checked by him: the proofs of Theorems 1, 2, 7 and 8, the rest of Theorem R, Z.minLength = 0; nothing was compiled.
'''
open(p,'w',encoding='utf-8').write(s)
p='work/new/sec8.md'
s=open(p,encoding='utf-8').read()
old="This would be confinement in the two large directions; it says nothing about large s."
assert s.count(old)==1
s=s.replace(old, old+'''
  It would also be a weaker sign than it looks. For U(1) on R^2 x T^2 the area law in the large plane is true and elementary: averaging over signs, as in Step 5 of Section 2.2, gives |<W(C)>| <= tanh(beta n^2)^{area} for every group that contains -1, and the true tension of U(1) is of the order of the coupling divided by s^2, that of two-dimensional Maxwell theory. So an area law on the thin torus does not tell the two groups apart. For SU(2) with the twist the expected tension is of the order exp(-4 pi^2/g(s)^2)/s^2, from centre vortices (Tanizaki and Uensal, arXiv:2201.06166; ARGUED in the literature), and (ARGUED here) a bound uniform in the cutoff is equivalent to a positive lower bound, uniform in N, for Z^{11}/Z^{10} on one base torus.''')
open(p,'w',encoding='utf-8').write(s)
print('ok')
