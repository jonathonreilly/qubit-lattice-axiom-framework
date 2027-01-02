import sys
def rep(p, pairs):
    s=open(p,encoding='utf-8').read()
    for old,new in pairs:
        c=s.count(old)
        assert c==1, (p,c,old[:90])
        s=s.replace(old,new)
    open(p,'w',encoding='utf-8').write(s)
B='work/new/appB.md'
rep(B,[
# B.1 announcement
("to a theory with a Hilbert space, a Hamiltonian, a unique vacuum and the mass gap log(50/13)/(8s) of Corollary 8.1. By Corollary 8.3 the lowest excitation has the energy (1 + o(1)) pi/(2s) for B -> infinity.",
 "to a theory with a Hilbert space, a Hamiltonian, a unique vacuum and a mass gap of at least log(50/13)/(8s). By Corollary 8.3 the lowest excitation has the energy (1 + o(1)) pi/(2s) for B -> infinity, and by Corollary 8.4 the lowest one without centre charge has the energy (1 + o(1)) 2 pi/(2s)."),
# (d) true law
(" *True law.* By (5.7) and (5.8) the covariance changes by o(1) if P* is replaced by the true law on Lam with the twist (1,0), and again by o(1) if this is replaced by <.>_+.",
 " *True law.* The field u of the cube data is the blocked field U_0, by the construction in B.9 (c), (d) (up to the translation described there under \"Signs\", which does not change u on Z^4). By (5.7) and (5.8) the covariance changes by o(1) if P* is replaced by the true law on Lam with the twist (1,0), and again by o(1) if this is replaced by <.>_+."),
# 8.3: comment on the thin side
("The thin side is 2s. So as the thin side goes to 0 in physical units, the mass gap of the continuum theory is asymptotically pi divided by the thin side: the energy of one free gluon whose momentum is shifted by the twist.",
 "The thin side is 2s. So for B -> infinity, that is, when the coupling at the scale of the thin torus goes to 0, the mass gap of the continuum theory is asymptotically pi divided by the thin side: the energy of one free gluon whose momentum is shifted by the twist. (Theorem R defines no physical unit, only the coupling B at level zero. In the usual language of asymptotic freedom B -> infinity means that the thin side goes to 0 in physical units.)"),
("with a number kap > 0 that is fixed below. F contains only 1-links",
 "with a number kap > 0 that is fixed below and depends only on s, not on N. F contains only 1-links"),
(" On Lam the integral over p is replaced by a sum with the mesh pi/(2sm'), which changes the correlation by O(e^{-m'}) + o(1) for bounded T (Poisson summation for the main part). Fix kap such that the variance is 1.",
 " On Lam the integral over p is replaced by a sum with the mesh pi/(2sm'), which changes the correlation by O(e^{-m'}) + o(1) for bounded T (Poisson summation for the main part).\n The variance is kap^2 c_s/w up to a factor 1 + o(1) + O(e^{-m'}), c_s a number that depends only on s. Fix kap = c_s^{-1/2}. (w = W(0) may depend on N; so the variance cannot be normalised to 1 with an observable that is the same for all N. Found by referee P.) Then the argument of f has the law of sig_N X + o(1), X a standard Gaussian variable, with 1/(2 C_2) <= sig_N^2 <= 2/c_2."),
(" *Conclusion.* Let K >= 2 be an integer and t the least even number >= Ks. The centres of the reflected square and of the square translated by t have the distance 2h + s + t <= (K + 2) s, for large B. For a pair of standard Gaussian variables X, X' with the correlation rho > 0, Cov(f(X), f(X')) >= rho f_1^2 with f_1 = E[X f(X)] = P(|X| < 1) > 0.68. As in the proof of (d) the passages from the trial law to the true law on Lam, and from there to <.>_N, cost o(1) + C Phi_+(2sm'), and Phi_+(2sm') <= Phi_G(2sm') + o(1) is as small as we like if m' is large, depending on K. So for B >= B_0(K) and all N, with v = [F] - om(F) Om,",
 " *Conclusion.* Let K >= 2 be an integer and t the least even number >= Ks. The centres of the reflected square and of the square translated by t have the distance 2h + s + t <= (K + 2) s, for large B. For a pair of standard Gaussian variables X, X' with the correlation rho > 0 and sig^2 in [1/(2 C_2), 2/c_2], Cov(f(sig X), f(sig X')) >= rho f_1^2 with f_1 = E[X f(sig X)] = sig P(|X| < 1/sig) >= c. As in the proof of (d) the passages from the trial law to the true law on Lam, and from there to <.>_N, cost o(1) + C Phi_+(2sm'), and Phi_+(2sm') <= Phi_G(2sm') + o(1). Choose m' depending on K: 2m' >= K + 3, so that for large B the slab that contains the two functions has a width of at most 2sm' (this is needed for Lemma 1.4 (i)), and so large that C Phi_G(2sm') and the error O(e^{-m'}) are small compared with K^{-1/2} e^{-pi (K+2)/2}. So for B >= B_0(K) and all N, with v = [F] - om(F) Om,"),
(" (The proof shows (B.8) also for the flip-even gap of the lattice theories, for every N.",
 " (The proof shows (B.8) also for the flip-even gap of the lattice theories, for every N, in the infinite base; for finite base sides see Corollary 7.6 (b).)\n (Checks: (B.9), the eigenfunction,"),
])
s=open(B,encoding='utf-8').read()
i=s.index(" (Checks: (B.9), the eigenfunction,")
print(s[i:i+420])
