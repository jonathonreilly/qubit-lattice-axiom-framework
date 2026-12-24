import sys
D=sys.argv[1]
def R(s,o,n,c=1):
    assert s.count(o)==c,(s.count(o),o[:120]); return s.replace(o,n)
def rd(f): return open(D+"/"+f,encoding='utf-8').read()
def wr(f,s): open(D+"/"+f,"w",encoding='utf-8').write(s)
# ---------- q0
s=rd("q0.md")
s=R(s,"# A volume-uniform gap for SU(2) lattice gauge theory with very unequal couplings, five of six planes weakly coupled (conditional on a two-dimensional theorem)",
      "# A volume-uniform gap for SU(2) lattice gauge theory with very unequal couplings, five of six planes weakly coupled")
i=s.index("**The two-dimensional input.**"); j=s.index("**Theorem 1 (box criterion).**")
s=s[:i]+"""**The two-dimensional model.** For β > 0 let W_β(L,n) = ∫ Π_{bonds <xy> of Z_L × Z_n} w_β(U_x U_y^{-1}) Π dU_x. This is the two-dimensional O(4) model (= SU(2) principal chiral model) on a torus.
Let Δ_β(n) = 4 log W_β(n,n) - log W_β(2n,2n). Theorem A in Appendix A says that for every β > 0 there is an even r >= 4 with Δ_β(r) <= 2^{-10}. Let r(β) be the least such r and put 𝖡(β) = 1 + β + log r(β) < ∞. Appendix A also gives 𝖡(β) <= C(1+β)².
(A sharper statement is in OpenAI, "Sharp mass bounds for the two-dimensional O(4) model", 23 September 2026, Theorem 3.1: log r(β) <= C(1+β); and in the proof of its Theorem 9.2 the number 2^{-10} is reached at a size of fixed physical length along their continuum trajectory, so there r(β) is of the order of the correlation length β^{-1/2}e^{πβ}.
We call this [OA]. It is a posted, unrefereed paper. It is used below only in comments, never in a proof.)

"""+s[j:]
s=R(s,"**Theorem 2 (the face β_L = ∞), d = 4. Conditional on [OA].** The face model","**Theorem 2 (the face β_L = ∞), d = 4.** The face model")
s=R(s,"**Theorem 3 (large finite β_L). Conditional on [OA].** There is a constant K, depending only on the constant C in [OA], such that for every β_M > 0, every β_L >= K (1+β_M)^{10} r(β_M)² and every 0 <= β_T <= 3·10^{-5} r(β_M)^{-2}",
      "**Theorem 3 (large finite β_L).** There is an absolute constant K such that for every β_M > 0, every β_L >= K 𝖡(β_M)^{10} r(β_M)² and every 0 <= β_T <= 3·10^{-5} r(β_M)^{-2}")
s=R(s,"the same holds for every β_M > 0 and every β_L >= K (1+β_M)^{10} r(β_M)², from the box (a,a,M).","the same holds for every β_M > 0 and every β_L >= K 𝖡(β_M)^{10} r(β_M)², from the box (a,a,M).")
i=s.index("**Corollary (anisotropic Wilson action).**"); j=s.index("The region of Theorem 3 is a full neighbourhood")
s=s[:i]+"""**Corollary (anisotropic Wilson action).** Let β_L = βξ², β_M = β and, for d = 4, β_T = β/ξ². (With transverse lattice spacing ξ times the longitudinal one, this action has an isotropic classical continuum limit.) There is an absolute constant K' such that for every β > 0 and every ξ >= K'𝖡(β)^5(1+β^{-1/2}) r(β) the theory has a volume-uniform gap.
So at every bare coupling β, however weak, there is a gap if the bare anisotropy ξ is large enough.
*Proof.* β_L >= K'²𝖡(β)^{10}r(β)² because β(1+β^{-1/2})² >= 1, and β_T <= K'^{-2}r(β)^{-2} because β <= 𝖡(β)^{10}. Take K'² >= max(K, 10^5). ∎

All statements are unconditional: apart from classical theorems that are named where they are used, everything is proved in this text.

"""+s[j:]
s=R(s,"at large β_M they have no gap (Fröhlich-Spencer), [OA] has no analogue, and Theorem 2 is false. Section 8 says exactly where the group enters.",
      "at large β_M they have no gap (Fröhlich-Spencer), Theorem A fails, and Theorem 2 is false. Section 8 says exactly where the group enters.")
wr("q0.md",s)
# ---------- q3 (Section 3, conventions and Lemmas 3.3, 3.4)
import glob,os
allq=[f for f in sorted(os.listdir(D)) if f.startswith("q") and f.endswith(".md")]
def sub(o,n,c=1):
    hit=[f for f in allq if o in rd(f)]
    assert len(hit)==1,(hit,o[:100]); s=rd(hit[0]); assert s.count(o)==c,(s.count(o),o[:100]); wr(hit[0],s.replace(o,n)); return hit[0]
print(sub("**3.0 Conventions.** Fix β = β_M > 0, r = r(β), R = 2r (even, >= 8), a_k = 2^k R,","**3.0 Conventions.** Fix β = β_M > 0, r = r(β), 𝖡 = 𝖡(β) = 1+β+log r, R = 2r (even, >= 8), a_k = 2^k R,"))
print(sub("**Lemma 3.4 (sharper smoothness).** Let k >= max(b,2), 2^k >= C(1+β) and |Y| <= a_k².","**Lemma 3.4 (sharper smoothness).** Let k >= max(b,2), 2^k >= C𝖡 and |Y| <= a_k²."))
print(sub("<= C, since log R <= C(1+β) and 2^k >= C(1+β).","<= C, since log R <= C𝖡 and 2^k >= C𝖡."))
print(sub("(S1) M = M(k), (S2) M <= a²/β_L < 4M with a := a_k, (S3) 2^k >= K_1(1+β)^5,","(S1) M = M(k), (S2) M <= a²/β_L < 4M with a := a_k, (S3) 2^k >= K_1𝖡^5,"))
print(sub("with a large constant K_1 (depending only on the constant in [OA]), and n, N","with a large absolute constant K_1, and n, N"))
print(sub("and the assumptions of all statements of Sections 3 and 4 hold (log r <= C(1+β)).","and the assumptions of all statements of Sections 3 and 4 hold."))
print(sub("𝖣² = C(1+β)log a <= C(1+β)²k.","𝖣² = C(1+β)log a <= C𝖡²k, because log a = (k+1)log 2 + log r."))
print(sub("**7.1 Choice of scales.** Let β = β_M > 0, β_L >= K(1+β)^{10}r(β)² with K = K_1²,","**7.1 Choice of scales.** Let β = β_M > 0, β_L >= K𝖡^{10}r² with r = r(β), 𝖡 = 𝖡(β), K = K_1²,"))
print(sub("Then 4^{k+1}r² = a² >= 4β_L >= 4K(1+β)^{10}r², so 2^k >= K_1(1+β)^5, which is (S3).","Then 4^{k+1}r² = a² >= 4β_L >= 4K𝖡^{10}r², so 2^k >= K_1𝖡^5, which is (S3)."))
# ---------- Section 8, 9
f=[f for f in allq if "## 8. Where the group enters" in rd(f)][0]; s=rd(f)
i=s.index("## 8. Where the group enters"); j=s.index("## 9. Limits of the result")
s=s[:i]+"""## 8. Where the group enters; the abelian case

The proofs use the group G in two places.
1. General facts for a compact group (positivity, characters, gauge covariance), the facts on the weight p in Lemma 4.1, and that conjugacy classes of SU(2) are labelled by |v|.
2. Theorem A: an even r with Δ_β(r) <= 2^{-10}. Its proof uses that SU(2) acts on the spins by rotations that do not commute (Lemma A.4 and Proposition A.5), and correlation inequalities for O(4) and O(3) spins (Lemma A.2 and A.5).
For G = U(1) the matter fields are XY models. Item 1 has an analogue, with other constants in Lemma 4.1; since M, and so a²/β_L, grows with k in 5.2, other constants there do no harm. **Item 2 is the step that fails, and in it the first thing that fails is Lemma A.4:** with one rotation axis all commutators vanish and there is no
estimate of the twist cost. No other argument can replace it: at large β no r with Δ_β(r) <= 2^{-10} exists, since by the criterion of 2.2 and 3.1 it would give exponential decay of all correlations in the limits of the torus states, while Fröhlich and Spencer (1981) prove a power law lower bound for the two-point function
with free boundary conditions, and by Ginibre's inequality the torus two-point function is at least as large. So for U(1) and large β_M Theorem 2 is false: at β_T = 0 the model is a product of massless XY models.

"""+s[j:]
s=R(s,"- It is conditional on [OA], a posted and unrefereed theorem whose proof I have not checked.\n","")
s=R(s,"- *The couplings are very unequal.* β_T <= 3·10^{-5}/r(β_M)² is exponentially small and β_L >= K(1+β_M)^{10}r(β_M)² exponentially large in β_M.",
      "- *The couplings are very unequal.* β_T <= 3·10^{-5}/r(β_M)² is exponentially small and β_L >= K𝖡(β_M)^{10}r(β_M)² exponentially large in β_M. The proof in Appendix A gives only r(β) <= exp(C(1+β)²) with a huge C; that r(β) is of the order of the correlation length is known only through [OA].")
s=R(s,"it is generated dynamically and comes from [OA].","it is generated dynamically and comes from Theorem A.")
s=R(s,"- On the face (Theorem 2) the seed box has side 2r(β_M) in the longitudinal directions. This is a fixed physical length as the longitudinal cutoff is removed, and the constants are absolute. In Theorem 3 the condition on β_L contains powers of β_M, that is powers of the logarithm of the cutoff. The factor (1+β_M)^{10} comes from crude second order estimates",
      "- On the face (Theorem 2) the seed box has side 2r(β_M) in the longitudinal directions, and the constants are absolute. Given [OA], this is a fixed physical length as the longitudinal cutoff is removed. In Theorem 3 the condition on β_L contains powers of 𝖡(β_M), that is powers of the logarithm of the cutoff. The factor 𝖡^{10} comes from crude second order estimates")
s=R(s,"which [OA] does not state.","which neither Appendix A nor [OA] provides.")
wr(f,s)
