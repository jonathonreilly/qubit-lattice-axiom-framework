# applies the corrections of referee 19 to the sources (run once from work/)
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def rep(p,pairs):
    s=rd(p)
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a[:90]); s=s.replace(a,b)
    wr(p,s); print(p,len(pairs),"replacements")
rep('../attack.md',[
 ("A bound dPhi_D/dbeta <= C Phi_D log(e/Phi_D), uniform in D and beta,","A bound dPhi_D/dbeta <= C Phi_D log(e/Phi_D) wherever Phi_D <= 1, with C uniform in D and beta,"),
 ("(free Maxwell neutral trace about 0.022 at aspect one, about 0.5 at time n/2; small-volume SU(2) has Phi >= 8 log 8 = 16.6)","(free Maxwell neutral trace about 0.026 at aspect one, about 1.7 at time n/2, corrected: an earlier version gave 0.022 and 0.5, the share of the lowest level only; small-volume SU(2) has Phi >= 8 log 8 = 16.6)"),
 ("on a symmetric torus with one twist, F(L) ~ 2 log(1/g^2(L)) + c for SU(2) against ~ 1/g^2 for U(1).","on a small symmetric torus with one twist, F(L) = (3/2) log(1/g^2(L)) + log log(1/g^2(L)) + O(1) for SU(2) (corrected, an earlier version had the coefficient 2; the flat set has codimension 9n^4 with the twist and 9n^4-3 without, and the double logarithm comes from the neighbourhood of the central flat fields) against ~ 1/g^2 for U(1)."),
])
rep('brief_section.md',[
 ("every state that carries a static charge (every state not invariant under the transverse gauge rotations) lies above the vacuum by at least exp(-C(1+beta_M)^2), for every volume.","every state that carries a static charge (every state orthogonal to all states that are invariant under the transverse gauge rotations) lies above the vacuum by at least exp(-C(1+beta_M)^2), uniformly in the volume, for longitudinal sides that are multiples of a fixed length 2s(beta_M)."),
 ("charges at these sites cost an energy of at least exp(-C(1+beta_M)^2), for every volume and whatever the other couplings are.","charges at these sites cost an energy of at least exp(-C(1+beta_M)^2), whatever the other couplings are and uniformly in the volume, again for longitudinal sides that are multiples of 2s(beta_M)."),
 ("Up to a factor 3 the same bound holds in finite volume, on the tori 2^k n themselves, and there","Up to a factor 3 the same bound holds in finite volume, on the tori 2^k n themselves (k >= 1, T and R at most half the side), and there"),
 ("and the same proof works, with the same constants, for SU(N) with loops in the defining representation.","and the same proof works for SU(N) with loops in the defining representation (the same sigma, other prefactors, C.8)."),
 ("- No human expert has read the proofs.","- No human expert has read the proofs. The step to read first is Lemma A.4 together with Proposition A.5 (the twist estimate): Theorems A, 2, 3, 4 and 5 all rest on it."),
])
rep('log18.md',[
 ("Answer: every state that carries a static charge lies above the vacuum by an amount that depends only on beta_M, for every volume, every transverse torus and every beta_T.","Answer: every state that carries a static charge lies above the vacuum by an amount that depends only on beta_M, for all longitudinal sides that are multiples of a fixed length 2s(beta_M), every transverse torus and every beta_T."),
 ("So charges at y cost an energy at least exp(-C(1+beta_M)^2), whatever the volume and the other couplings.","So charges at y cost an energy at least exp(-C(1+beta_M)^2), whatever the other couplings and the transverse size, for longitudinal sides as in Theorem 4."),
 ("so correlation inequalities of this kind are not available;","so correlation inequalities of this kind are not available for neutral quantities (for charged ones see entry (n) below);"),
])
