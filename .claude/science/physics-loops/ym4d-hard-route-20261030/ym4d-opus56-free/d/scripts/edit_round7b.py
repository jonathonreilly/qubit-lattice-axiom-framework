import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new,cnt=1):
    p=os.path.join(D,f); s=open(p).read()
    assert s.count(old)==cnt,(f,s.count(old),old[:70])
    open(p,'w').write(s.replace(old,new))
rep('sec8.md',"int (-e'(beta)) d beta <= 1 gives, for most beta, a zero-momentum energy correlation bounded by 1/t up to a set of beta of measure t. This is not enough","int (-e'(beta)) d beta <= 1 gives, for every t > 0 and all beta outside a set of measure t, a zero-momentum energy correlation of at most 1/t. This is not enough")
p=os.path.join(D,'sec7.md'); s=open(p).read().rstrip('\n')
s+="""

**Round 6, on the whole file.**

*Referee I* (files in `work/refI/`). Verdict: no false theorem and no failing step in the proofs of Theorems 1 to 4, 6, 6' and A, Proposition 5, Corollaries 3.2 (as a conditional statement), 4.1 and 6''. The first step that did not hold as written is in a side remark marked PROVED (Section 5, the comparison with an effective theory at n' >= 2):
it used Phi_G(4n') < 1/50 for every n' >= 2, and the file had only a table for five values. He gave the monotonicity argument that closes it; it is now in Remark 1 of Section 2.3, with my own computation. His other points, all accepted:
1. Theorem 3 (b) was announced for all transverse sizes and proved for square ones. His extension to all rectangles is now in the proof (lambda_0 = 1/(550 n^2) in place of 1/(506 n^2)); I checked it again.
2. "Every compact semisimple group" has to be "connected" (O(3) with f = det is a counterexample).
3. The remark on Pin(2) in Section 2.3 had no status mark; it is ARGUED.
4. Remark 5 of Section 6.2: the list of sites must contain both end points of every edge.
5. The neutral half is of course known when all couplings are small.
6. (F7): the exponent is C itself, so C has to be small enough, not only free of the box size.
7. Credit: the sum over signs in Step 5 of Section 2.2 and the area law in (F30) are formulas (36) and (40) of Misumi's paper.
8. Four trivial corrections of wording.
He derived every proof outside this section again by hand. His programs test Theorem 1 on 188 exact Ising tori and 420 free-field models, (2.2) on four lattices, the Bessel bound (4.4) (worst constants 0.467 and 0.468 against the 0.4 and 0.3 used), (6.3) by quadrature to 5e-7 and its second iterate by simulation, (A.2) to 2e-11, and Lemma A.4 on 6000 random cycles.
"""
open(p,'w').write(s)
print('ok')
