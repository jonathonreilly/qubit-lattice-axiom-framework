import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new,cnt=1):
    p=os.path.join(D,f); s=open(p).read()
    assert s.count(old)==cnt,(f,s.count(old),old[:70])
    open(p,'w').write(s.replace(old,new))

# J first failing step: A.4, second proof on long thin tori
rep('appA.md',
"This way uses only A.1 to A.3 and Section 6.1, which does not depend on A.4 to A.6. It needs no condition on the sides of the torus, and for couplings of both signs with |b_e| <= B it gives |E[q^1_x q^1_y]| <= A_0 e^{-m_0 dist(x,y)}.",
"""This way uses only A.1 to A.3 and Section 6.1, which does not depend on A.4 to A.6. It needs no divisibility of the sides, and for couplings of both signs with |b_e| <= B it gives |E[q^1_x q^1_y]| <= A_0 e^{-m_0 dist(x,y)}.
As it stands, Theorem 6' covers only dist(x,y) <= L_1/2 on a torus with sides L_1 <= L_2, because a larger ball is not a subgraph of Z^2. On a square torus that is everything. For larger distances on a long torus only the input (6.2) has to be supplied for r > L_1/2; the rest of Section 6.1 uses the triangle inequality and the bound 8d for the number of sites at distance d, which hold on the torus.
For N = 2^i L_1 take in Step 1 of A.3, in place of the annulus, the two strips {N <= |u_2 - k_2| <= 2N} (whole circles in direction 1) and a profile that is linear in u_2. Then ||h||^2 <= 2 . 2^{-i}, Lemma A.1 (ii) gives R_t(h,h) <= 2 bh 2^{-i}, and the maximum argument of Step 3 gives Z(g eta, eta') >= (1 - 4 pi^2 bh 2^{-i}) Z(eta, eta').
So the induction of Theorem 6 (b) goes on with the factors min(1, 4 pi^2 bh 2^{-i}); their product over i <= j is at most C 16^{-j}, and del(r) <= C r^{-4} holds for all r. (Gap found and closed by referee J.)""")

# J wording 1: two estimates of the annulus constant
rep('sec3.md',
"already for B = 1 a referee estimated log N_B ~ 10^24 with a concrete choice of the cut-off functions.",
"already for B = 1 a referee estimated log N_B ~ 10^24 with one choice of the cut-off functions. (The condition 4 p_N^{1/25} < 1 means log N_B > 4^{25} C, about 10^{15} C, with C the constant of Proposition A.3. This estimate has C ~ 10^9; the C ~ 10^5 quoted in Section 9 belongs to other cut-off functions and would give 10^{20}.)")
rep('sec9.md',"(referee H's estimate).","(referee H's estimate of C; an earlier referee had 10^9 with other cut-off functions).")

# J wording 2: normalisation of e^2
rep('sec4.md',"(eps = e^2 a^2 at fixed physical e, beta = beta_N)","(eps = 1/beta_12 = e^2 a^2/4 at fixed physical e, beta = beta_N)")

# J wording 3
rep('sec7.md',"6. He observed that Theorem 6' gives (A.0) on every torus and for both signs (now a second proof in A.4), and that the constants for O(N) do not depend on N.",
"6. He observed that Theorem 6' gives (A.0) for both signs and without a condition on the sides (now a second proof in A.4; for long thin tori it needed a supplement, see referee J), and that the constants for O(N) do not depend on N.")

# J wording 4: status labels
rep('sec8.md',"- **(F17)** Durhuus-Frohlich slabs with arbitrary external fields: uniform decay is false, because an abelian background leaves an XY phase. With a field on one side only it holds.",
"- **(F17)** Durhuus-Frohlich slabs with arbitrary external fields: uniform decay should be false, because an abelian background leaves an XY phase (ARGUED). With a field on one side only it holds.")
rep('sec8.md',"- **(F21)** A better threshold in the doubling criterion. Even the optimal threshold needs a box of size about the inverse deconfinement temperature, which is outside perturbation theory. So constants do not matter for the crux.",
"- **(F21)** A better threshold in the doubling criterion. Even the optimal threshold needs a box of size about the inverse deconfinement temperature, which is outside perturbation theory (ARGUED). So constants do not matter for the crux.")
print('ok')
