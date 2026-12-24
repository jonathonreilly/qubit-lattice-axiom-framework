# one-time edit: remark 1.6 (the test and the finite-size correction of the free energy), and the corresponding comments in C.0
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:90]); return s.replace(a,b)
p='anchor3/q1.md'; s=rd(p)
a="## 2. The face β_L = ∞ (Theorem 2)"
new="""**1.6 Remark (the test in other words).** Fix n. For boxes N with sides N_μ = 2^{a_μ}n_μ, a_μ >= 0, let |N| = ΠN_μ. Since d_i(N) >= 0, log Z(N)/|N| does not increase when a side is doubled. Let -f be its infimum over all a; it is finite, because all weights are bounded below, and it is the limit when all a_μ → ∞. Put r(N) := log Z(N) + f|N| >= 0. This is the finite size correction of the free energy on the torus N. We have
r(E_iN) = 2r(N) - d_i(N) <= 2r(N).
*Some box 2^kn passes the test ε <= 1/100 if and only if r(2^kn) → 0 as k → ∞. It is enough that r(n) <= 2^{-d}/100.*
*Proof.* ε(n) = max_i [2r(n_i; 2n_j) - r(2n)] <= 2·2^{d-1}r(n) = 2^d r(n). This gives the second statement, and with 2^kn in place of n one direction of the first. For the other direction we may assume that n itself passes. For k >= 1 double the sides of 2^kn one after the other. By 1.2 (c) and steps 1 to 4 above, applied to the box 2^{k-1}n, all numbers d_i(N) on this way are at most δ_k := 0.6(8.2 ε(2^{k-1}n))². As r(N) = ½r(E_iN) + ½d_i(N), this gives r(2^kn) <= 2^{-d}r(2^{k+1}n) + δ_k. We iterate this. Since 2^{-dl}r(2^{k+l}n) = |2^kn|·r(2^{k+l}n)/|2^{k+l}n| → 0 as l → ∞, r(2^kn) <= Σ_{l>=0}2^{-dl}δ_{k+l} <= 2δ_k → 0. ∎
So the test asks that the free energy on the torus has no finite size correction in the limit. This excludes massless theories, in which r does not go to 0, and also gapped phases with several vacua: with D vacua on the periodic slice, r → log D (for example D = 2^{d-1} for Z_2 lattice gauge theory at large β). This is only a reformulation of the hypothesis of Theorem 1, not a way to verify it.

"""
s=sub(s,a,new+a) if a in s else s.rstrip("\n")+"\n\n"+new
wr(p,s)
p='anchor3/s1.md'; s=rd(p)
s=sub(s,"The test sees more than a gap of local observables: it needs a unique vacuum on the torus.",
        "The test sees more than a gap of local observables: it needs a unique vacuum on the torus (1.6).")
s=sub(s,"That an exponentially small free energy of a vortex sheet gives the area law is due to 't Hooft (1979), Mack and Petkova (1980), Tomboulis and Yaffe (1985);",
        "That a theory with a gap should confine electric or magnetic flux is a heuristic argument of 't Hooft (1979), from the duality of the fluxes on a torus. That an exponentially small free energy of a vortex sheet gives the area law is due to him, Mack and Petkova (1980), Tomboulis and Yaffe (1985);")
s=sub(s,"I found no statement of Theorem 6 in the literature (a handful of web searches), which proves nothing about its novelty.",
        "I found no statement of Theorem 6 in the literature (about ten web searches), which proves nothing about its novelty. A survey of 2026 (Zhou, Reed and Hayes, arXiv:2605.02156, Section 4) lists as an open problem to find assumptions under which exponential decay of gauge invariant correlations, centre symmetry and positivity imply an area law. Theorem 6 gives one such assumption, the box test; by 1.6 it says that the free energy on periodic lattices has no finite size correction in the limit.")
wr(p,s)
print('ok')
