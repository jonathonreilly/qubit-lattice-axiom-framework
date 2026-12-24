# Appendix C, version 7 -> version 8 (run once; backup in backup/before-v8)
p='anchor3/s1.md'
s=open(p,encoding='utf-8').read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90])
    s=s.replace(a,b)
def cut(start,end,new):
    # replace from the first occurrence of start up to (not including) the first occurrence of end after it
    global s
    assert s.count(start)==1,(s.count(start),start[:80])
    i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]

# ---- Theorem 6 (b), (c)
rep("(b) |<½ tr U_C>_∞| <= e^{-σ_{μν}TR} for every coordinate plane (μ,ν) and all T, R >= 1.\n",
    "(b) *Area law.* |<½ tr U_C>_∞| <= e^{-σ_{μν}TR} for every coordinate plane (μ,ν) and all T, R >= 1. In finite volume, on the torus N = 2^kn with k >= 1, |<½ tr U_C>_N| <= 3e^{-σ_{μν}TR} for T <= N_μ/2 and R <= N_ν/2, and a twist by -1 in the plane (μ,ν) costs very little free energy: 0 <= log(Z(N)/Z^{tw}(N)) <= 0.03e^{-σ_{μν}N_μN_ν}, where Z^{tw}(N) is the partition function with this twist (C.1).\n")
rep("(c) *Positive temperature.* Let k >= 1 and give one direction μ the fixed side L = 2^k n_μ. The states on the tori with the other sides 2^m n_i, i ≠ μ, converge as m → ∞, on all bounded gauge invariant observables that are local up to winding around the direction μ.",
    "(c) *Positive temperature.* Let k >= 1 and give one direction μ the fixed side L = 2^k n_μ. If the other sides go to infinity with bounded ratios, the expectations of all bounded gauge invariant observables that are local up to winding around the direction μ converge.")
rep("(If ε(n) = 0, then σ = +∞ and the expectations in (b) and (c) are 0.)",
    "(If ε(n) = 0, then σ = +∞, the expectations in (b) and (c) are 0, and Z^{tw}(N) = Z(N).)")
rep("and the confinement also holds at the temperatures 1/(2^k n_μ), k >= 1.\n",
    "and the confinement also holds at the temperatures 1/(2^k n_μ), k >= 1 (and at 1/L for every large even L, see C.9).\n")
rep("So Φ(D) <= 1/100 at one size D gives the gap, the area law with σ >= 0.34/D², and confinement at the temperatures 1/(2^k D), k >= 1.",
    "So Φ(D) <= 1/100 at one size D gives the gap, the area law with σ >= 0.34/D², in infinite volume and on the tori with four equal sides 2^kD, and confinement at the temperatures 1/(2^k D), k >= 1.")
rep("This is the order of the string tension 3/(2β_L) of the two-dimensional theory with coupling β_L.",
    "Up to the constant this is the string tension of the two-dimensional theory with the coupling β_L, which is about 3/(2β_L) for large β_L.")
rep("By (c) the test must then fail for every box n that has 2^k n_μ = L for some k >= 1 and some μ.",
    "By (c) the test must then fail for every box n that has 2^k n_μ = L for some k >= 1 and some μ. (I have not compared the boundary conditions.)")
rep("What is added here is the remark that these inequalities are not needed. The transverse sides may grow like the area of the plane section, and then the error is as small as e^{-σ·area}; and by C.1 (d) the error is bounded by untwisted quantities. I found no statement",
    "What is added here is the remark that these inequalities are not needed, if the sides are doubled in the right order: the transverse sides first, while the plane section is still small and the error is below e^{-σ·area}, and the sides of the plane afterwards, which costs no additive error. By C.1 (d) the error is bounded by untwisted quantities. The result holds on the tori 2^kn themselves, which have equal sides if n has. "
    "For dyadic tori this is the statement called (FLUX-4) in the record. (TUBE') itself is not proved here.\nI found no statement")
rep("An area law for the vortex free energy on tori with four equal sides is not proved here, and neither is (TUBE').\n","")

# ---- C.4
cut("**C.4 Proposition (the odd part in long boxes).**","**C.5 Lemma",
"""**C.4 Proposition (the odd part).** Let k, m >= 1 and max(k,m) <= p <= k+m+1. The box B = [k,m;p,p] (for d = 3: [k,m;p]) satisfies
o(B) <= 0.01 q^{2^{k+m-1}}.
The plane section of B has the area A = 2^{k+m}n_0n_1. So for q = 50 ε(n) the bound is 0.01e^{-σ_{01}A}. The torus 2^kn, k >= 1, is the case m = p = k.

*Proof.* d = 4; for d = 3 there is one transverse step instead of two, and the errors are smaller. The claim is symmetric in the directions 0 and 1, so let m >= k.

*Step 1: p = k+m+1.* Induction on k+m. For k = m = 1, C.1 (b), 1.2 (b) and C.3 (c) give o[1,1;3,3] <= 0.54d_1[1,1;3,3] <= 0.54·0.0041·4q_1 <= 0.01q².
Let k+m >= 3. Then m >= 2 and m' := m-1 >= max(1,k-1). Put p' = k+m = k+m'+1, and assume the claim for B' = [k,m';p',p'].
Doubling of direction 1: by C.1 (c), o[k,m;p',p'] <= o(B')²e^{d_1(B')}. By C.3 (c) (here p'-m'-1 = k) d_1(B') <= 0.0041·4^kq_{m'} <= 0.0041·4^k2^{-2^k} <= 0.0041 if m' >= k, and d_1(B') <= 0.0201·4^kq_{k-1} <= 0.0201·4^k2^{-2^{k-1}} <= 0.0201·4 if m' = k-1 (then k >= 2). So d_1(B') <= 0.1 and
o[k,m;p',p'] <= e^{0.1}(0.01q^{2^{k+m-2}})² <= 1.2·10^{-4}q^{2^{k+m-1}}, g[k,m;p',p'] <= 2.7·10^{-4}q^{2^{k+m-1}}
by C.1 (a).
Doubling of the directions 2 and 3: let y_p be the numbers of C.3 (b). By C.1 (d) for direction 2 and then for direction 3,
g[k,m;p'+1,p'] <= 3g[k,m;p',p'] + d_2[k,m;p'-1,p'] <= 3g[k,m;p',p'] + y_{p'-1},
g[k,m;p'+1,p'+1] <= 3g[k,m;p'+1,p'] + d_3[k,m;p'+1,p'-1] <= 9g[k,m;p',p'] + 3y_{p'-1} + 2.006y_{p'-1};
the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. Since p'-1 = k+m-1 >= m, y_{p'-1} <= 0.001q_{p'-1} = 0.001q^{2^{k+m-1}}. So
o(B) <= g(B) <= (9·2.7·10^{-4} + 0.0051)q^{2^{k+m-1}} <= 0.01q^{2^{k+m-1}}.

*Step 2: p <= k+m.* We start from a box with the same p for which the claim is known, and double only sides in the directions 0 and 1. The start is [k',m';p,p] with
- (k',m') = (k,p-1-k) if p >= 3 and p >= 2k. Then p >= k+2, so 1 <= m' < m and m' >= k-1.
- (k',m') = (⌊(p-1)/2⌋,⌈(p-1)/2⌉) if 3 <= p < 2k. Then 1 <= k' <= m' <= k-1.
- (k',m') = (1,1) if p <= 2.
In the first two cases k'+m'+1 = p, and Step 1 is the claim for this box. In the third case C.1 (b) and 1.2 (b) give o[1,1;1,1] <= 0.54d_0(2n) <= 0.54·0.6ε(n)² <= 0.01q² and o[1,1;2,2] <= 0.54d_1[1,1;2,2] <= 0.54x_1 <= 0.01q² (C.3 (a)).
Now double, one at a time, the one of the sides in the directions 0, 1 that has the smaller exponent (direction 1, if the exponents are equal), until the exponent in direction 0 is k. Then double the side in direction 1 until its exponent is m. Let j be the exponent of a side before it is doubled. Then the other exponent is at most j+1, j+1 <= max(k,m) <= p, and p-1-j <= j+1.
(In the first case only direction 1 is doubled, and p-1-j <= p-1-m' = k <= m'+1 <= j+1. In the second case p-1-j <= p-1-k' = m' <= k'+1 <= j+1. In the third case p-1-j <= 0.) So C.3 (c) applies: the number d in C.1 (c) for this doubling is at most
0.0201·4^{p-j-1}q_j <= 0.0201·4^{j+1}2^{-2^j} <= 0.0201·4 <= 0.1.
Let k'', m'' be the exponents before the doubling and Q = q^{2^{k''+m''-1}}. If o <= 0.01Q before, then o <= e^{0.1}(0.01Q)² <= 0.01Q² afterwards, and this is the claim for the next box. After the last doubling it is the claim for B. ∎

*Why this order.* A doubling of a transverse side has an additive error of about e^{-c·(transverse side)}, and this error must not exceed the bound e^{-σA} for the area A at that moment. So the transverse sides are doubled while the plane section is still small (Step 1). The sides of the plane can be doubled afterwards without additive error (Step 2). If one doubles all sides in turn, the errors are about e^{-c'√A}, and one gets no area law in this way.

""")

# ---- C.6
rep("In (a) and (b) F may wind around the torus in the directions whose side is not changed.",
    "In (a), (b) and (d) F may wind around the torus in the directions whose side is not changed.")
rep("(b2) |<F>_{[k,m+1;m+1,m+1]} - <F>_{[k,m;m,m]}| <= 0.4q_{m-1} for m >= k >= 1 with 2^mn_j >= 2t for j >= 1;\n(b3) |<F>_{[k,m;p,p]} - <F>_{[k,m;m,m]}| <= 0.3q_{m-1} for p >= m >= k >= 1 with 2^mn_j >= 2t for j >= 2.\n",
    "(b2) |<F>_{[k,m+1;m+1,m+1]} - <F>_{[k,m;m,m]}| <= 0.4q_{m-1} for m >= k >= 1 with 2^mn_j >= 2t for j >= 1.\n")
rep("over all boxes N with integer sides 2^kn_μ <= N_μ <= 2^{k+c}n_μ goes to 0 as k → ∞.\n",
    "over all boxes N with integer sides 2^kn_μ <= N_μ <= 2^{k+c}n_μ goes to 0 as k → ∞.\n"
    "(d) Let k >= 1 be fixed, c >= 0 an integer, and let F depend only on links in t successive steps of each direction i >= 1. The supremum of |<F>_N - <F>_{[k,m;m,m]}| over all boxes N with N_0 = 2^kn_0 and integer sides 2^mn_i <= N_i <= 2^{m+c}n_i, i >= 1, goes to 0 as m → ∞.\n")
rep(" In (b3) the step from p' to p'+1, m <= p' < p, costs at most 4·0.54·(1+2.006)y_{p'-1} <= 6.5·0.02q_{p'-1} with y from C.3 (b), and Σ_{l>=m-1}q_l <= 2q_{m-1}.","")
rep("So by 1.2 (c) and induction d_j(E_i[e']) <= 0.6(2.06^{s-1}ε(2^Kn))²,",
    "The two sides in direction j differ by at least one doubling, so by (Cb), 1.2 (c) and induction d_j(E_i[e']) <= 0.6(2.06^{s-1}ε(2^Kn))²,")
rep("By the first part with K = k-2 and 1.2 (c), A_0(k,c) <= 2.06^{3(c+1)}ε(2^{k-2}n) → 0 as k → ∞, for every c.",
    "By the first part with K = k-2 and (Cb), A_0(k,c) <= 2.06^{3(c+1)}ε(2^{k-2}n) for large k. So A_0(k,c) → 0 as k → ∞, for every c.")
rep("for all k with 2^{k-1}n_μ >= t, where t is the extension of F. ∎",
    "for all k with 2^{k-1}n_μ >= t, where t is the extension of F.\n"
    "(d) This is the proof of (c) for the directions 1,...,d-1 alone, with the fixed side N_0 = 2^kn_0. In place of ε(2^Kn) one has the number x_K of C.3 (a), K >= k-1. By definition it is the maximum of the numbers d_i[a] with i >= 1, a_0 = k, a_i = K and a_j = K+1 for j ∉ {0,i}, and it tends to 0 as K → ∞. The Lemma 1.3 and (Cc) are used only for i, j >= 1. ∎")

# ---- C.7
cut("(b) Let (μ,ν) = (0,1) and B_k = [k,k;2k+1,2k+1].","**C.8 Other groups",
"""(b) Let (μ,ν) = (0,1) and N = 2^kn, k >= 1. By C.4 with m = p = k, o(N) <= 0.01q^{2^{2k-1}}, and 2^{2k-1} = N_0N_1/(2n_0n_1). So C.1 (a) gives log(Z(N)/Z^{tw}(N)) = g(N) <= 2.2o(N) <= 0.03q^{N_0N_1/(2n_0n_1)}, and C.5 (b) gives
|<½ tr U_C>_N| <= 8^{T/N_0}o(N)^{TR/(N_0N_1)} <= 8^{T/N_0}q^{TR/(2n_0n_1)} for T < N_0 and R <= N_1/2.
If ε(n) > 0 take q = 50 ε(n). If ε(n) = 0, every q ∈ (0,1/2] is allowed, so the left sides are 0. For T <= N_0/2 the prefactor is at most 8^{1/2} < 3. This is the statement in finite volume. For k → ∞ the prefactor tends to 1, and <½ tr U_C>_N → <½ tr U_C>_∞ by (b1), because ½ tr U_C is a local gauge invariant observable.
(c) Let (μ,ν) = (0,1), and let F be a bounded gauge invariant function of links that lie in a bounded region up to translations in direction 0. By (b2) <F>_{[k,m;m,m]} converges as m → ∞, and by (d) of C.6 every sequence of boxes with N_0 = 2^kn_0 whose other sides go to infinity with bounded ratios has the same limit (as in (a)). For m >= k and 2^mn_1 >= 2R, C.5 (a) and C.4 for the box [k,m;m,m] give
0 <= <χ(x)χ(x+Re_1)> <= 2q^{2^{k+m-1}R/(2^mn_1)} = 2q^{2^{k-1}R/n_1}.
For q = 50 ε(n) this is 2e^{-σ_{01}LR} with L = 2^kn_0. ∎

""")

# ---- C.8 prefactor of the finite volume statement
rep("The prefactor tends to 1 as before. ∎",
    "The prefactor tends to 1 as before; in the finite volume statement (T <= N_μ/2) it is at most 2δ in place of 3, and Z^{tw} stands for any of the Z^{(l)}. ∎")
# ---- C.9
rep(" The state in (c) is the limit along tori whose sides i ≠ μ are 2^m n_i or [k,m;p,p] with p >= m; other shapes were not looked at.",
    "\n(c) is stated for the sides L = 2^kn_μ. It holds for every sufficiently large even L, with some σ(L) > 0 in place of σ: S_i(N) decreases in N_i and d_i <= 2S_i, so the proof of C.6 (c) shows that ε(n') → 0 as k → ∞, uniformly in the boxes n' with integer sides 2^kn_i <= n'_i <= 2^{k+1}n_i. So one can apply (c), with k = 1, to such a box n' with n'_μ = L/2.")
open(p,'w',encoding='utf-8').write(s)
print("ok",len(s))
