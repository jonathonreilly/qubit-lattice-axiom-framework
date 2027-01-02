# Applies the points of referees 4 and 5 and the credit to D. Z. Liu to anchor3/r1.md. Run once from work/.
import io
p='anchor3/r1.md'
s=io.open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100])
    s=s.replace(a,b)

# 1. opening paragraph and priority
rep("""are separated from the vacuum at every β_M and every β_T, uniformly in the volume. The other half, the invariant states, stays open for larger β_T. The appendix is not used for Theorems 1 to 3.
""","""are separated from the vacuum at every β_M and every β_T, with a bound that depends only on β_M (for longitudinal sides that are multiples of a fixed length). The other half, the invariant states, stays open for larger β_T. The appendix is not used for Theorems 1 to 3.

*Priority.* The two-dimensional core of this appendix is not new. D. Z. Liu, "Exponential decay of charged correlations at all temperatures in two-dimensional lattice sigma models with non-Abelian symmetry" (Zenodo 23849842, dated 1 October 2026, unrefereed), Theorem 2.1, proves exponential decay of charged correlations for every compact connected semisimple symmetry group, for smooth interactions of either sign that may differ from edge to edge, for every finite subgraph of Z² and all boundary values, with a correlation length at most exp(4πκ_2β/Γ_K + o(β)).
That is more general than Theorem B (ii) below, and the rate is better. For the gauge model it gives Theorem 4 (b) for T <= min(n_0,n_1)/3 with log s(β_M) <= 2π𝖽β_M + o(β_M). I found the proof below before I knew his paper; the two referees of this appendix pointed it out. I give my proof because it is short and self-contained, so that Theorem 4 does not rest on an unrefereed paper, and because it gives a norm bound for the transfer operator on periodic slices (part (i) and (a)), which is not stated there.
It covers only homogeneous reflection positive models on tori. Its first half (Lemma A.4 and Proposition B.3) comes from the same source as his, OpenAI's O(n) paper; Lemma A.4 for general invariant weights and the annulus estimate for arbitrary boundary values are also in his companion paper (Zenodo 23849551). The second half is different: a chessboard estimate and an expansion with positive terms, in place of a renormalization of the stiffness and disagreement percolation.
""")

# 2. what it covers
rep("""For ν = law of U_ℓ = φ_yφ_{y'}^{-1} with independent Haar distributed φ_y it is the case "β_T = ∞" with trivial holonomies. In that case the weight is Πw_{β_M}(φ(x+e_μ,y)φ(x+e_μ,y+e_i)^{-1}φ(x,y+e_i)φ(x,y)^{-1}) with respect to Πdφ(x,y).
Up to the inverse this is symmetric under the exchange of the planes (0,1) and (2,3), so (a) holds in all four directions, for the directions 2, 3 with the rotations at the sites x and with M_2, M_3 ∈ 2sN. There, at large β_M, all six planes are weakly coupled or frozen.
""","""For ν = law of U_ℓ = φ_yφ_{y'}^{-1} with independent Haar distributed φ_y it is the case of a frozen transverse plane, "β_T = ∞", with trivial holonomies. (The limit β_T → ∞ of the first example on a finite Y is another measure; it keeps commuting holonomies. Theorem 4 covers it too.) With trivial holonomies the weight is Πw_{β_M}(φ(x+e_μ,y)φ(x+e_μ,y+e_i)^{-1}φ(x,y+e_i)φ(x,y)^{-1}) with respect to Πdφ(x,y).
For d = 4 this model is symmetric under the exchange of the planes (0,1) and (2,3), combined with φ → φ^{-1}. So there (a) holds in all four directions, for the directions 2, 3 with the rotations at the sites x and with M_2, M_3 ∈ 2sN. At large β_M all six planes of this model are weakly coupled or frozen.
""")
rep("""So for β_T > 3·10^{-5}r^{-2} the existence of a gap on the face is reduced to the gauge invariant states and stays open.
""","""So for β_T > 3·10^{-5}r^{-2} the existence of a gap on the face is reduced to the gauge invariant states and stays open.
*Notation.* t is the transfer operator in B.1, at the end of B.5 and in B.6, and a real parameter in B.3 and B.4.
""")

# 3. heading of B.2
rep("**B.2 Two consequences of positivity.**","**B.2 Two general inequalities.** (W2) is used only for Lemma B.1 and for t >= 0.")

# 4. colour indices
rep("(b) ½tr 𝖫(x)𝖫(x')^{-1} = ½Σ_{a,b}𝖫_{ab}(x)𝖫̄_{ab}(x'), x' = x+Te_0. 𝖫_{ab}(x) is a function","(b) ½tr 𝖫(x)𝖫(x')^{-1} = ½Σ_{m,m'=1,2}𝖫_{mm'}(x)𝖫̄_{mm'}(x'), x' = x+Te_0. 𝖫_{mm'}(x) is a function")

# 5. remarks
i=s.index("**B.7 Remarks.**")
s=s[:i]+"""**B.7 Remarks.** *(U(1).)* For U(1) the first step that fails is Proposition B.3, through Lemma A.4 (one axis, no commutator). The removal of the windings by (B.2) has no analogue either, because it needs a second axis. The conclusion is false: for β_T = 0 and large β_M the model consists of XY models with a power law (Section 8), and the charged states have no gap.

*(What the general form covers.)* Theorem B applies to nearest neighbour models on tori with a weight w that is the same on all edges and satisfies (W1) - (W3) for a non-trivial action of SU(2). Examples are the O(n) models with n >= 3, the RP^{n-1} models, n >= 3, with weight exp(β(q_x·q_y)²), and the principal chiral models of any compact simple group (restrict the action to one SU(2) subgroup; it acts non-trivially in every non-trivial irreducible representation).
It says nothing on observables invariant under this SU(2), for example the pseudoscalar det(q_x,q_y,q_z) in the O(3) model. An abelian identity component is not enough (the XY model has the non-abelian symmetry group O(2)).

*(Earlier work.)* All these examples are covered by Liu's theorem, see the beginning of the appendix. For the O(n) models exponential decay was proved first by OpenAI (23 September 2026) and in another way by Ding, Huang and Yang (arXiv:2611.04908). For RP² M. Oshikawa (arXiv:2610.41256, 30 October 2026, with a Lean verification) proves the bound exp(-c log²r) at every temperature. Orientation variables on a coarse grid are also used in [OA], Section 3.10.
I have not seen elsewhere the short proof of Proposition B.3 for a square with one connected pinned boundary, its use with the chessboard estimate in step (5) of Proposition B.4, and the expansion with positive terms.

*(Invariant states.)* No argument that uses only (W1) - (W3) can control them. Van Enter and Shlosman (Phys. Rev. Lett. 89 (2002) 285702, arXiv:cond-mat/0205455) prove for the two-dimensional XY model with the weight exp(β((1+cos(φ_x-φ_y))/2)^p), p large, that at some β two different Gibbs states coexist; they differ in the probability that a bond is ordered, which is an invariant observable. They write that the extension to n components is immediate.
For n >= 3 and an integer p the weight exp(β((1+q_x·q_y)/2)^p) satisfies (W1) - (W3) (with b of order βp²), so the charged correlations decay exponentially at every β, also at such a transition. So for the invariant states one has to use more about the Wilson weight. At β_T = 0 this is Lemma A.2; I know of no substitute for β_T > 0, and I cannot exclude that there are first order transitions on the face at some β_T.

*(Expected.)* For β_T = ∞ and d = 4 the one-loop flow gives a gap for all states at every β_M, of order e^{-11β_M} and nearly independent of the size of Y (ARGUED, see Section 18). The lower bound proved here for the charged states is of order exp(-C(1+β_M)²); Liu's theorem gives e^{-4πβ_M(1+o(1))} for the correlation functions.
"""
io.open(p,'w',encoding='utf-8').write(s)
print(len(s))
