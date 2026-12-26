# Version 4: adds Theorem 4 / Theorem B (Appendix B) to the statements. Run once from work/.
import io,sys
def rd(p): return io.open(p,encoding='utf-8').read()
def wr(p,s): io.open(p,'w',encoding='utf-8').write(s)
q0=rd('anchor3/q0.md')
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90])
    return s.replace(a,b)
q0=rep(q0,"All statements are unconditional: apart from classical theorems",
"""**Theorem 4 (static charges on the face β_L = ∞, every β_T).** Let d = 3 or 4. For every β_M > 0 there is a power of two s = s(β_M) <= exp(C(1+β_M)²), C absolute, such that for every β_T ∈ [0,∞), every transverse torus Y with all M_i >= 2 and longitudinal sides in 2sN the face model has these two properties.
(a) Every state in the directions 0 and 1 that is orthogonal to the functions invariant under the transverse gauge rotations h ∈ G^Y (that is, every state that contains a static charge) lies at least (log 4)/s above the vacuum. (b) A Wilson loop in a mixed plane with length T in direction 0, T at most half the side, and any width R < M_i is at most 8·4^{-T/s}.
The same is true for a frozen transverse plane, "β_T = ∞" with trivial holonomies, and for d = 4 then also with the roles of the planes (0,1) and (2,3) exchanged. Nothing is claimed about the gauge invariant states. For β_T > 3·10^{-5}r(β_M)^{-2} their gap is open.
This is a case of a statement on two-dimensional models with an SU(2) symmetry (Theorem B in Appendix B, where the precise formulations and the proofs are). The decay of charged correlations in such models is not new: D. Z. Liu posted a more general theorem with a better rate on 1 October 2026 (unrefereed; see the beginning of Appendix B). My proof is independent of his paper.

All statements are unconditional: apart from classical theorems""")
q0=rep(q0,"**What this is not.** The plane (2,3) is strongly coupled, β_T <= 3·10^{-5} r(β_M)^{-2}. The isotropic theory",
"**What this is not.** In Theorems 2 and 3 the plane (2,3) is strongly coupled, β_T <= 3·10^{-5} r(β_M)^{-2}. Theorem 4 has no such restriction, but it is a statement on the face only and only on states with static charges, so it is not a mass gap. The isotropic theory")
wr('anchor3/q0.md',q0)
print('q0 ok')
