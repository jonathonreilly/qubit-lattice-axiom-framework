# usage (from work/): python3 -I tools/apply_referee17.py      takes in the points of referee 17 in anchor3/s1.md (run once)
p='anchor3/s1.md'
s=open(p,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old)
    assert n==1,(n,old[:90])
    s=s.replace(old,new)

# point 9 and point 3
rep("The rate of convergence does not depend on the couplings: if K >= 4, N_μ >= 2^Kn_μ for all μ, |F| <= 1, and F depends only on links in 2^{K-1}n_i successive steps of each direction i, then |<F>_N - <F>_∞| <= 4^d 2^{-2^{K-1}}.",
    "The rate of convergence depends on the couplings only through n: if K >= 4 is an integer, N_μ >= 2^Kn_μ for all μ, |F| <= 1, and F depends only on links in 2^{K-1}n_i successive steps of each direction i, then |<F>_N - <F>_∞| <= 4^d 2^{-2^{K-1}}. (The links in t successive steps of direction i are the links U_i(x) with a <= x_i < a+t and the links U_j(x), j ≠ i, with a <= x_i <= a+t, for some a.)")
# point 8
rep("(If ε(n) = 0, then σ = +∞, the expectations in (b) and (c) are 0, and Z^{tw}(N) = Z(N).)",
    "(ε(n) = 0 happens only if all couplings are 0. Then σ = +∞, the expectations in (b) and (c) are 0, and Z^{tw}(N) = Z(N).)")
rep("If ε(n) = 0, every q ∈ (0,1/2] is allowed, so the left sides are 0. For T <= N_0/2",
    "If ε(n) = 0, every q ∈ (0,1/2] is allowed, so the left sides are 0. (If some β_{μν} > 0, then T_μ is not zero on the functions that are odd under C_1, for any box, so S_μ > 0 and ε(n) > 0. So this case is the trivial one.) For T <= N_0/2")
# point 10
rep("- log Z(2D,2D,2D,2D). (This is the function in which the problem was posed to me.) Along","- log Z(2D,2D,2D,2D). Along")
rep("in infinite volume and on the tori with four equal sides 2^kD, k >= 1, and confinement","in infinite volume and, in the sense of (b), on the tori with four equal sides 2^kD, k >= 1, and confinement")
# point 6
rep("""(ii) *The case p = k+m+1.* Let p' >= k+m, and let y_l be the numbers of C.3 (b). Double the directions 2 and 3. By C.1 (d) for direction 2 and then for direction 3,
g[k,m;p'+1,p'] <= 3g[k,m;p',p'] + d_2[k,m;p'-1,p'] <= 3g[k,m;p',p'] + y_{p'-1},
g[k,m;p'+1,p'+1] <= 3g[k,m;p'+1,p'] + d_3[k,m;p'+1,p'-1] <= 9g[k,m;p',p'] + 3y_{p'-1} + 2.006y_{p'-1};
the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. Take p' = k+m. By (Cd) and C.1 (a), g[k,m;p',p'] <= 2.7·10^{-4}Q, and since p'-1 = k+m-1 >= m, y_{p'-1} <= 0.001q_{p'-1} = 0.001Q. So
""",
"""(ii) *Doubling of the directions 2 and 3.* Let the sides in the directions 0 and 1 be any fixed integers, and write g(p,p') and d_i(p,p') for the quantities at the box with the sides 2^pn_2 and 2^{p'}n_3 in the directions 2 and 3. Let y_p be the maximum of d_2(p,p+1) and d_3(p+1,p). If p >= 1 and y_{p-1} <= 1/100, then
(Cg) g(p+1,p+1) <= 9g(p,p) + 5.006y_{p-1}.
Indeed, C.1 (d) for direction 2 and then for direction 3 gives
g(p+1,p) <= 3g(p,p) + d_2(p-1,p) <= 3g(p,p) + y_{p-1}, g(p+1,p+1) <= 3g(p+1,p) + d_3(p+1,p-1) <= 9g(p,p) + 3y_{p-1} + 2.006y_{p-1};
the last bound is Lemma C.2 for 𝓓 = {2,3} with s = 1. (For d = 3 there is one step: g(p+1) <= 3g(p) + y_{p-1} with y_p = d_2(p).)
*The case p = k+m+1.* Use (Cg) with k+m in place of p; the numbers y are those of C.3 (b). By (Cd) and C.1 (a), g[k,m;k+m,k+m] <= 2.7·10^{-4}Q, and since k+m-1 >= m, y_{k+m-1} <= 0.001q_{k+m-1} = 0.001Q. So
""")
rep("Let k >= 2 and m = k, and use (ii) twice, with p' = 2k and p' = 2k+1. Now p'-1 >= 2k-1 >= m+1, so y_{p'-1} <= 3·10^{-6}Q.",
    "Let k >= 2 and m = k, and use (Cg) twice, with p = 2k and p = 2k+1. Now p-1 >= 2k-1 >= m+1, so y_{p-1} <= 3·10^{-6}q_{p-1} <= 3·10^{-6}Q.")
rep("Now double the directions 2 and 3 as in (ii) of the proof of C.4, with p' = k+m+1:","Now (Cg) with p = k+m+1 gives")
# point 5
rep("Let f = <Ω,AΩ>λ_0^{-t}, |f| <= 1, and s = S_i(N^-)","Let φ = <Ω,AΩ>λ_0^{-t}, |φ| <= 1, and s = S_i(N^-)")
rep("λ_0^{-m}Tr(AT_i^{m-t}) = f + r with |r| <= s","λ_0^{-m}Tr(AT_i^{m-t}) = φ + r with |r| <= s")
rep("So <F> = (f+r)/(1+s') differs from f by |r - fs'|/(1+s') <= 2s","So <F> = (φ+r)/(1+s') differs from φ by |r - φs'|/(1+s') <= 2s")
# point 4
rep("By Lemma C.2 u(N^{(1)}) <= 50u² <= u/2, and N_i >= 2N^{(1)}_i for i ∈ 𝓓. So the claim holds",
    "By Lemma C.2 u(N^{(1)}) <= 50u² <= u/2 <= 4^{1-f}/100, and N_i >= 2N^{(1)}_i for i ∈ 𝓓. The hypothesis on F holds for N^{(1)} too, because N°_i <= N^{(1)}_i. So the claim holds")
# point 2
rep("and 0.01(1+S_0(N)) <= 1. So λ_-","and 0.01(1+S_0(N)) <= 1, because S_0(N) <= 0.54d_0(N) <= 0.54·0.6ε(2^{k-1}n)² by 1.2. So λ_-")
# point 7
rep("The lemmas of Section 1 and of this appendix hold for it, because they never use more than the transfer operators in the directions that occur (if only two directions are left,",
    "The lemmas of Section 1 and of this appendix hold for it. Indeed, 1.2, 1.3, C.1 and C.5 use only the transfer operators of the directions named in them; Lemma C.2 is stated for any set 𝓓; and C.3 and C.4 are then the versions for one dimension less, whose constants are not larger (if only two directions are left,")
# point 1
rep("*Remark (long transverse sides; from the referee of version 9).* The bound on the cost of a twist is not restricted to the tori 2^kn. Let i be a transverse direction, keep the other sides fixed, and write g(M), S_i(M) for the box with the side M in direction i. For integers M' >= 2M\ng(M') <= (M'/M - 1)(g(2M) + S_i(M)).\n",
    "*Remark (long transverse sides; from the referees of version 9).* The bound on the cost of a twist is not restricted to the tori 2^kn. Let i be a transverse direction, keep the other sides fixed, and write g(M), S_i(M) for the box with the side M in direction i. For integers M' >= 2M\n(Ch) g(M') <= (M'/M - 1)(g(2M) + log(1+S_i(M))).\n")
i=s.index("We subtract and use log Z^{tw}(2M) >= 2M log λ_0 - g(2M)")
s=s[:i]+"""We subtract and use log Z^{tw}(2M) >= 2M log λ_0 - g(2M) and log Z^{tw}(M) <= log Z(M) = M log λ_0 + log(1+S_i(M)).
Now let k, m >= 1, let the plane section have the sides 2^kn_0 and 2^mn_1, so that its area is A = 2^{k+m}n_0n_1, and put M_i = 2^{k+m}n_i for i >= 2. Then for all integers M'_i >= 2M_i the box with these sides satisfies
(Ci) log(Z/Z^{tw}) <= 0.023 e^{-σ_{01}A} Π_{i>=2} (M'_i/M_i).
So the free energy of a vortex sheet per unit of transverse volume is exponentially small in the area of the plane section, however long the transverse sides are.
*Proof.* We may assume m >= k. Let q = 50 ε(n) > 0, P = k+m and X = q^{2^{P-1}} = e^{-σ_{01}A}; so q_P <= X. By C.4 (with p = P+1) and C.1 (a), g <= 0.022X at the box with the transverse sides 2M_i. Let d = 4. By C.3 (b) S_2(M_2,2M_3) <= 0.54y_P <= 2·10^{-6}q_P. (We write only the transverse sides.) So (Ch) in direction 2 gives g(M'_2,2M_3) <= 0.0221(M'_2/M_2 - 1)X. For direction 3 we need S_3(M'_2,M_3). In general log(1+S_i) <= d_i, because d_i = 2 log(1+S_i) - log(1+S'), where S' <= S_i belongs to the doubled side. By (Cc) with i = 3, j = 2 and N = (2M_2,M_3)
d_3(M'_2,M_3) <= (M'_2/(2M_2))[d_3(2M_2,M_3) + S_2(2M_2,2M_3)] + 2S_2(2M_2,M_3).
Here d_3(2M_2,M_3) <= y_P <= 3·10^{-6}q_P. By 1.2 S_2(2M_2,2M_3) <= 0.54·0.6y_P², and since d_2(M_2,M_3) <= 0.6d_2(M_2/2,M_3)² <= 0.6y_{P-1}² <= 10^{-6}q_P, also S_2(2M_2,M_3) <= 0.54·0.6·10^{-12}q_P². So d_3(M'_2,M_3) <= 2·10^{-6}(M'_2/M_2)q_P, and (Ch) in direction 3 gives
g(M'_2,M'_3) <= (M'_3/M_3 - 1)(0.0221 + 2·10^{-6})(M'_2/M_2)X <= 0.023(M'_2/M_2)(M'_3/M_3)X.
For d = 3 the first of the two steps is the whole proof. ∎
For transverse sides shorter than 2M_i the area bound is proved only for the dyadic boxes of C.4. The factor e^{-σ_{01}A} cannot be read off from (Ch) alone: S_i(M) is small because M is long, not because A is large, and here M_i has been chosen so long that q_P <= X.
"""
open(p,'w',encoding='utf-8').write(s)
print(len(s))
