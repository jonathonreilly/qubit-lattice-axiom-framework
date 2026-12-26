import re
def load(n): return open(n,encoding='utf-8').read()
def save(n,s): open(n,'w',encoding='utf-8').write(s)
def R(s,o,n,c=1):
    assert s.count(o)==c,(s.count(o),o[:110]); return s.replace(o,n)

# ---------- q0: statements
s=load("q0.md")
s=R(s,"# A volume-uniform gap for SU(2) lattice gauge theory with all planes but one weakly coupled",
 "# A volume-uniform gap for SU(2) lattice gauge theory with very unequal couplings, five of six planes weakly coupled (conditional on a two-dimensional theorem)")
s=R(s,"(Their weight exp(β σ·σ') differs from w_β by a constant factor per bond, which cancels in Δ.)",
 "(Their weight exp(β σ·σ') differs from w_β by a constant factor per bond, which cancels in Δ. To get [OA] from (3.3) take n even, close to A(1+β)Ξ(β), with A a large absolute constant.)")
s=R(s,"By its Theorem 9.2 the same number 2^{-10} is reached at a size M_0 L^N of fixed physical length along their continuum trajectory, so",
 "In the proof of its Theorem 9.2 the same number 2^{-10} is reached at a size M_0 L^N of fixed physical length along their continuum trajectory, so")
a=s.index("**Theorem 2 (the face"); b=s.index("**What this is not.**")
s=s[:a]+"""**Theorem 2 (the face β_L = ∞), d = 4. Conditional on [OA].** The face model is defined by setting the links U_0, U_1 to 1. It consists of SU(2) spins U_i(x,y), i = 2, 3, x ∈ Z², y ∈ Z², with weight
Π w_{β_M}(U_i(x+e_μ,y) U_i(x,y)^{-1}) Π w_{β_T}(U_{23}(x,y)). For every β_M > 0 and 0 <= β_T <= 3·10^{-5} r(β_M)^{-2} it has a volume-uniform gap from the box (2r,2r,1,1), r = r(β_M), with rates >= 0.8/r in the directions 0, 1 and >= 1.6 in the directions 2, 3.
(This is a definition, not the limit β_L → ∞ of the theory on a torus. That limit keeps flat connections with holonomy, that is winding electric flux without energy, and has no gap on a finite slice.)

**Theorem 3 (large finite β_L). Conditional on [OA].** There is a constant K, depending only on the constant C in [OA], such that for every β_M > 0, every β_L >= K (1+β_M)^{10} r(β_M)² and every 0 <= β_T <= 3·10^{-5} r(β_M)^{-2}
the four-dimensional theory has a volume-uniform gap, with rates >= 0.01 β_L^{-1/2} in the directions 0, 1 and >= 0.008 in the directions 2, 3. The box is (a,a,M,M) with a = 2^{k+1} r(β_M), M the power of 2 in [4k,8k), and M <= a²/β_L < 4M; these conditions fix k.
For d = 3, where there is no β_T, the same holds for every β_M > 0 and every β_L >= K (1+β_M)^{10} r(β_M)², from the box (a,a,M).

So the region of Theorem 3 is a full neighbourhood of the point (1/β_L, β_T) = (0,0) for each β_M. In d = 4 five of the six plaquette planes, and in d = 3 all three, may have a coupling β as large as one likes. But the couplings must be very unequal: β_L has to be at least of order r(β_M)², which is exponentially large in β_M,
and the transverse correlation length is of order one lattice unit or less (Section 9). For compact U(1) the matter fields U_i are XY models; at large β_M they have no gap (Fröhlich-Spencer), [OA] has no analogue, and Theorem 2 is false. Section 8 says exactly where the group enters.

"""+s[b:]
s=R(s,"Take the box (a,a,M,M) with a much larger than r(β_M), a²/β_L of order M and M of order log(a/r).","The box (a,a,M,M) has a much larger than r(β_M) and M of order log(a/r).")
save("q0.md",s)

# ---------- q1
s=load("q1.md")
s=R(s,"T_μ >= 0. T_μ has a continuous, strictly positive kernel on a compact space, so it is trace class and its top eigenvalue is simple.",
 "T_μ >= 0. T_μ has a continuous, strictly positive kernel on a compact space. Since T_μ >= 0 it is trace class (Mercer), and by positivity of the kernel its top eigenvalue is simple.")
save("q1.md",s)

# ---------- q2: p(l) -> 𝔭_l
s=load("q2.md")
s=s.replace("p(l+1)","𝔭_{l+1}").replace("p(k-1)","𝔭_{k-1}").replace("p(l)","𝔭_l").replace("p(i)","𝔭_i").replace("p(k)","𝔭_k")
s=R(s,"W_Y(L,n) := Z_f(L,n,(M_i)) is the partition function of the face model of Section 2; it is symmetric in L and n.",
 "W_Y(L,n) := Z_f(L,n,(M_i)) is the partition function of the face model of Section 2; it is symmetric in L and n. The letter r without an index always means r(β_M).")
save("q2.md",s)

# ---------- q3: number ω -> 𝖾 ; radius r_0 -> ϱ_0
s=load("q3.md")
s=s.replace("r_0","ϱ_0")
s=R(s,"and ω := C𝖣²[(2/5)^{M/2} + s_k]^{1/3}.","and 𝖾 := C𝖣²[(2/5)^{M/2} + s_k]^{1/3}.")
s=R(s,"- α_Y|ξ|²| <= ω|ξ|².","- α_Y|ξ|²| <= 𝖾|ξ|².")
s=R(s,"|α_{(M,2M)} - α_{(2M,2M)}| <= ω;","|α_{(M,2M)} - α_{(2M,2M)}| <= 𝖾;")
s=R(s,"<= 3𝖣²ζ^{1/3} <= ω. Let","<= 3𝖣²ζ^{1/3} <= 𝖾. Let")
save("q3.md",s)

# ---------- q4: variance τ -> ϖ
s=load("q4.md")
s=s.replace("τ","ϖ")
s=R(s,"Let r_j be the eigenvalue of convolution with p on spin j,","Let r_j (always with an index j = 0, ½, 1, ...) be the eigenvalue of convolution with p on spin j,")
save("q4.md",s)

# ---------- q5
s=load("q5.md")
s=s.replace("τ","ϖ").replace("ωM³","𝖾M³").replace("(α_Y+ω)","(α_Y+𝖾)")
assert "ω" not in s, s[s.index("ω")-80:s.index("ω")+20]
s=R(s,"with a large absolute constant K_1, and n, N","with a large constant K_1 (depending only on the constant in [OA]), and n, N")
s=R(s,"If K_1 is large enough, each such quantity,","K_1 is fixed so large that all smallness conditions used in Sections 5 to 7 hold, and that each such quantity,")
s=R(s,"and any fixed finite sum of them, is at most 10^{-3}·2^{-k/10}. Indeed","and the sum of all error terms that occur below (a fixed finite number), is at most 10^{-3}·2^{-k/10}. This is possible:")
save("q5.md",s)

# ---------- q6
s=load("q6.md")
s=s.replace("nNτ","nNϖ").replace("|Y|nτ","|Y|nϖ").replace("(α_Y-ω)","(α_Y-𝖾)").replace("ωM³","𝖾M³")
s=s.replace("v_min","𝔡_min").replace("v_max","𝔡_max")
s=R(s,"and v(g) = ∫𝐩(dV)(1 - Γ(g,V)), 𝔡_min and 𝔡_max its extrema.","and 𝔡(g) = ∫𝐩(dV)(1 - Γ(g,V)), 𝔡_min and 𝔡_max its extrema.")
s=R(s,"∫|ψ|²(1-v)dg","∫|ψ|²(1-𝔡)dg")
save("q6.md",s)

# ---------- q7
s=load("q7.md")
s=s.replace("n_0n_1τ","n_0n_1ϖ").replace("|Y'|τ(","|Y'|ϖ(").replace("CM³ω","CM³𝖾")
a=s.index("## 8. Where the group enters")
s=s[:a]+"""## 8. Where the group enters; the abelian case

The proofs use the group G in three places.
1. General facts for a compact group (positivity, characters, gauge covariance), the facts on the weight p in Lemma 4.1, and that conjugacy classes of SU(2) are labelled by |v|.
2. For Theorem 2 one number: an even r with Δ_β(r) <= 2^{-10}.
3. For Theorem 3 also the growth bound log r(β) <= C(1+β), which is used in Lemma 3.4 (Step 3) and in 5.2.
For G = U(1) the matter fields are XY models. Items 1 and 3 have analogues (with other constants in Lemma 4.1; 5.2 lets M, and so a²/β_L, grow with k, which absorbs them). Item 2 is the step that fails. At large β no such r exists: by the criterion of 2.2 and 3.1 it would give exponential decay of all correlations in the limits of the torus states,
while Fröhlich and Spencer (1981) prove a power law lower bound for the two-point function with free boundary conditions, and by Ginibre's inequality the torus two-point function is at least as large. So for U(1) and large β_M Theorem 2 is false: at β_T = 0 the model is a product of massless XY models.

## 9. Limits of the result

- It is conditional on [OA], a posted and unrefereed theorem whose proof I have not checked.
- *The couplings are very unequal.* β_T <= 3·10^{-5}/r(β_M)² is exponentially small and β_L >= K(1+β_M)^{10}r(β_M)² exponentially large in β_M.
- *Physical meaning.* Think of a longitudinal lattice spacing that is much smaller than the transverse one. The large values of β_L and β_M then only say that the longitudinal lattice is fine. Measured at the scale of the transverse spacing the matter fields are strongly coupled: their correlation length r(β_M) is short compared with (β_L)^{1/2}, the length at which the
  longitudinal gauge field becomes strong. The transverse correlation length is of order one lattice unit (at most 1/1.6 on the face). So no limit inside the region is a rotation invariant four-dimensional theory; at most the two longitudinal cutoffs can be removed. What is not strong coupling expansion is the gap of the matter fields themselves, which comes from asymptotic freedom in two dimensions.
- On the face (Theorem 2) the seed box has side 2r(β_M) in the longitudinal directions. This is a fixed physical length as the longitudinal cutoff is removed, and the constants are absolute. In Theorem 3 the condition on β_L contains powers of β_M, that is powers of the logarithm of the cutoff. The factor (1+β_M)^{10} comes from crude second order estimates
  and is not expected to be needed; removing it needs control of the matter current at all scales between the cutoff and r(β_M), which [OA] does not state.
- *Volumes.* The uniformity is along the boxes 2^k·(seed box), and in every limit of those torus states.
- *The rate β_L^{-1/2} in Theorem 3.* On the slices of side 2a used here, a state with electric flux winding once has a rate of order a/β_L, that is β_L^{-1/2} up to logarithms. So for these finite slices the bound has the right order. In infinite volume winding flux is absent and the gap is expected to be of order 1/r(β_M); this is not proved here.
"""
save("q7.md",s)
print("ok")
