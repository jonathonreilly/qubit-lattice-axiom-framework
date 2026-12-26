import os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
def rep(f,old,new,cnt=1):
    p=os.path.join(D,f); s=open(p).read()
    assert s.count(old)==cnt,(f,s.count(old),old[:70])
    open(p,'w').write(s.replace(old,new))
# --- sec0
rep('sec0.md',"Theorem 6' gives the same for every compact semisimple gauge group","Theorem 6' gives the same for every compact connected semisimple gauge group")
# --- sec1
rep('sec1.md',"If Phi(a) = 0 replace it\nbelow by any small positive number.","If Phi(a) = 0, let theta\nbelow be any small positive number instead.")
rep('sec1.md',"(i) |<O>_b - omega_{b^}(O)| <= 2||O|| s_i(b'), b' = b with b_i replaced by b_i - r.","(i) |<O>_b - omega_{b^}(O)| <= 2||O|| s_i(b'), b' = b with b_i replaced by b_i - r (b_i > r).")
# --- sec2
rep('sec2.md',"""   These are the values at beta = infinity. There a base side of 3n is enough for n >= 3, 4n for n = 2, and 5n for n = 1. The m(eta) that the proof uses is larger.
""","""   These are the values at beta = infinity. There a base side of 3n is enough for n >= 3, 4n for n = 2, and 5n for n = 1. The m(eta) that the proof uses is larger.
   *For all n (PROVED, with a small computation):* Phi_G(4n) <= 0.0030 for n >= 2 and Phi_G(3n) <= 0.0162 for n >= 3. Write k_mu = th_mu/n and keep the colour and th fixed. With t = 1/n and S = (sum sin^2(th_mu t/2))^{1/2} one has n omega(k) = 2 (S/t) (arcsinh(S)/S). For |k_mu| <= pi both factors decrease in t.
   So the term of each label (colour, th) in (2.2) with M = cn decreases as n grows. Hence for n >= n_b, Phi_G(cn) is at most the sum of the terms at n_b, where a label with a component k_mu = pi counts twice for each such component (for larger n the labels th_mu = +-pi n_b are different),
   plus, for every n' > n_b, the terms at n' of the labels that occur at n' for the first time. These have a component |k_mu| > pi(1 - 1/n'), and their sum is below 10^{-6}. Script `work/scripts/phiG_all_n.py`. (Referee I pointed out that the table alone does not cover all n; the monotonicity is his.)
""")
rep('sec2.md',"""the proof uses one pair""","""the proof uses one pair""",0)
rep('sec2.md',"""   same method gives a uniform gap, although the four-dimensional theory is expected to have a massless photon. So a gap""","""   same method should give a uniform gap (ARGUED: there are three classes of vacua, and one needs a lower bound, uniform in n, for the differences of their Gaussian free energies, which I have not written down), although the four-dimensional theory is expected to have a massless photon. So a gap""")
rep('sec2.md',"With O = 1 this also bounds Z^0 - Z^1. So <O>_{k=0} - <O>_+ -> 0 as the base grows (n and beta fixed). []","With O = 1 this also bounds Z^0 - Z^1. So <O>_{k=0} - <O>_+ -> 0 as the base grows (n and beta fixed). (The exact sum over these signs is also formula (36) of Misumi's paper; he gets from it the area law |<W(C)>| <= tanh(beta n^2)^{area}, his (40).) []")
# --- sec3
rep('sec3.md',"lambda_0 = 1/(506 n^2). For 0 <= lambda <= lambda_0, Phi^f(a°) <= 1/1000. Hence, with theta = 0.244:","lambda_0 = 1/(550 n^2). For 0 <= lambda <= lambda_0, Phi^f(a°) <= 0.000924 < 1/1000. Hence, with theta = 0.226:")
rep('sec3.md',"(b) for EVERY transverse torus (Z/T)^2, T >= 2, the longitudinal tori","(b) for EVERY transverse torus (Z/T_3) x (Z/T_4), T_3, T_4 >= 2, the longitudinal tori")
rep('sec3.md'," m = n^{-1} log(1/theta) >= 1.4/n. The rate does not depend on T or on lambda in [0, lambda_0]."," m = n^{-1} log(1/theta) >= 1.4/n. The rate does not depend on T_3, T_4 or on lambda in [0, lambda_0].")
rep('sec3.md',"  Phi^f_lambda(a°) <= Phi^f_0(a°) + 8 lambda^2 (4 n^2)^2 <= 1/2000 + 128 (lambda n^2)^2 <= 1/1000.","  Phi^f_lambda(a°) <= Phi^f_0(a°) + 8 lambda^2 (4 n^2)^2 <= 1/2000 + 128 (lambda n^2)^2 <= 0.000924,  so K_4 Phi^f(a°) <= 0.226 = theta.")
s=open(os.path.join(D,'sec3.md')).read()
i=s.index("**(b) for d = 4.** Choose k with"); j=s.index("Unbounded ratios L_2/L_1 are allowed:")
new="""**(b) for d = 4.** The directions 3 and 4 can be exchanged; let T_4 <= T_3. Choose k >= 0 with 2^{k+1} <= T_4 <= 2^{k+2} and put b = (2^k n, 2^k n, 2^{k+1}, T_4). Theorem 1 (b) with t = (1,1,1,2) gives E(b) <= (2/15) K_4^{-1} theta^{2^k}.
 *Directions 1, 2, 3 at fixed T_4.* As in the proof of Theorem 1 (d), 8F(b) - F(D_{123} b) = 8E(b) - E(D_{123} b) <= 8E(b) <= 0.00438 theta^{2^k}. This is <= 1/1000, and 57 times it is <= theta_1 := (1/4) theta^{2^k} <= 0.057. So Theorem 1 with D = 3 applies to (L_1, L_2, L_3) -> Z(L_1, L_2, L_3, T_4) at the side vector (2^k n, 2^k n, 2^{k+1}). Let E' be its function E.
 *Directions 1, 2 at fixed T_3, T_4.* Choose j >= 0 with 2^{j+k+1} <= T_3 <= 2^{j+k+2} and put b' = (2^{j+k} n, 2^{j+k} n, T_3). By part (b) with t = (1,1,2), E'(b') <= (2/7) K_3^{-1} theta_1^{2^j}. So 4F(b') - F(D_{12} b') <= 4E'(b') <= 0.0201 theta_1^{2^j}, which is <= 1/50, and 13 times it is <= theta_1^{2^j}.
So Theorem 1 (b), (c) with D = 2 and Lemma 1.4 apply to all larger longitudinal tori of bounded side ratio, not only to the dyadic ones, and the gap is at least (2^{j+k} n)^{-1} log(theta_1^{-2^j}) >= (2^k n)^{-1} log(theta^{-2^k}) = n^{-1} log(1/theta).
"""
s=s[:i]+new+s[j:]
open(os.path.join(D,'sec3.md'),'w').write(s)
rep('sec3.md',"0 <= lambda <= 1/(506 n_N^2)","0 <= lambda <= 1/(550 n_N^2)")
# --- sec4
rep('sec4.md',"lambda_0 = 1/(506 n_0^2)","lambda_0 = 1/(550 n_0^2)")
# --- sec5
rep('sec5.md',"G_j(t) = <psi, T^{t/a_j} psi> with T normalised to lambda_1 = 1 and psi orthogonal to the vacuum,","G_j(t) = <psi, T^{t/a_j} psi> with T normalised to lambda_1 = 1 and psi orthogonal to the vacuum (t/a_j is rounded to an integer; the factor that this costs tends to 1),")
rep('sec5.md',"+ 5 . 10^{-3} < 1/50 by (2.3) and Remark 1 of Section 2.3.","+ 5 . 10^{-3} < 1/50 by (2.3) and the bound Phi_G(4n') <= 0.0030 of Remark 1 in Section 2.3.")
# --- sec6
rep('sec6.md',"If such an f depends on edges at the transverse sites x_1, ..., x_n, let A_i be the average over the rotations at x_i.","Let x_1, ..., x_n be all end points of the edges on which such an f depends, and let A_i be the average over the rotations at x_i, so that A_1 ... A_n f = 0.")
rep('sec6.md',"### 6.3 The general form: every compact semisimple group, and a by-product in two dimensions","### 6.3 The general form: every compact connected semisimple group, and a by-product in two dimensions")
rep('sec6.md',"The neutral half is known only for SU(2) and small beta_34 (Theorem 3). For SU(N), N >= 3, I know no proof even at beta_34 = 0:","(\"Connected\" is needed: for G = O(3) and f = det the sheets carry an Ising sign, which orders at large beta.)\nWhen beta and beta_34 are both small, Dobrushin's uniqueness theorem gives decay for neutral observables too, for every G. For larger beta the neutral half is known only for SU(2) and small beta_34 (Theorem 3). For SU(N), N >= 3, I know no proof even at beta_34 = 0:")
# --- sec8
rep('sec8.md',"with C free of the box size would give the crude lattice exponent that Theorem T of the record tolerates (c < (1 + p/4) c_1, c_1 = 3 pi^2/11).","with C free of the box size would give a crude lattice exponent c = C. Theorem T of the record tolerates it if C < (1 + p/4) c_1, c_1 = 3 pi^2/11.")
rep('sec8.md',"a zero-momentum energy correlation bounded by 1/t. This is not enough","a zero-momentum energy correlation bounded by 1/t up to a set of beta of measure t. This is not enough")
rep('sec8.md',"This gives |E W(C)| <= tanh(beta_12 V)^{area}. (Exact check","This gives |E W(C)| <= tanh(beta_12 V)^{area}. (This is the bound (40) of Misumi, arXiv:2612.00849, with the same proof. Exact check")
print('ok')
