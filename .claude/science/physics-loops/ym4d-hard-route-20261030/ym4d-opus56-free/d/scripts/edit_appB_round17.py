# adds B.11 to work/new/appB.md, and two sentences in B.1 and B.10
import os,sys
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','new')
p=os.path.join(base,'appB.md')
s=open(p).read()
def rep(a,b):
    global s
    if s.count(a)!=1:
        print('count',s.count(a),a[:70]); sys.exit(1)
    s=s.replace(a,b)
if 'Corollary 8.2' in s:
    print('already done'); sys.exit(0)

rep("""*Conventions for the proofs.* N, B, s are as in Theorem 8.""",
"""**Corollary 8.2 (PROVED under the same two inputs; statement and proof in B.11).** For B large enough and s as in Theorem 8 every sequence N -> infinity has a subsequence along which the lattice theories converge, on R^2 times a twisted torus of side 2s, to a theory with a Hilbert space, a Hamiltonian, a unique vacuum and the mass gap log(50/13)/(8s) of Corollary 8.1.

*A remark on the couplings.* The histories are fixed by the coupling at level zero, beta_0 = B. So beta^(N) depends on N and also on the period s (field `reaches` of `Selected`).

*Conventions for the proofs.* N, B, s are as in Theorem 8.""")

rep("""Not needed: its statements about continuum limits,""",
"""Not needed, neither for Theorem 8 nor for Corollaries 8.1 and 8.2: its statements about continuum limits (they would matter for uniqueness, see the end of B.11),""")

s=s.rstrip('\n')+"""

### B.11 A continuum limit with a gap, along a subsequence

B and s are fixed now, and N -> infinity. The base is R^2: the directions 1, 2 form a torus of side 2s with the twist, the directions 3, 4 are infinite. Lengths are in units of level zero, so T_M has the spacing 1/d_M. Fields are lifted to the covering space as in Section 5.2.

*The states.* By Theorems 8 and 7, Phi_+ < 1/50 for the base sides 8s, for every N. So for every N the twisted tori have an infinite-base limit <.>_N on the bounded gauge-invariant local functions of U_N (Theorem 1 and Step 5 of Section 2.2). Given U_N draw U_{N-1}, ..., U_0 with the kernels K_m. Let AA^M be the set of the bounded gauge-invariant Borel functions F of finitely many links of T_M. For F in AA^m and m <= M <= N let K_{m,M}F be the conditional mean of F(U_m) given U_M, and om_N(F) = <K_{m,N}F>_N. By (R1) K_{m,M}F is gauge invariant, and it depends only on the links of U_M at distance <= c_m - c_M from the links of F, where

  c_m = sum_{j >= m} (J_{j+1} + 5)/d_j <= 2 ka_m/d_m.

K_{m,M} depends on N, but only through the couplings beta_{m+1}, ..., beta_M in the noise densities. Let DD be the union over M of the groups (2/d_M) Z; it is dense in R. tau_t is the translation by t in direction 3, and th the reflection y_3 -> -y_3.

**Corollary 8.2 (PROVED from Theorem R and Z.minLength = 0).** Let B be large enough. Every sequence of numbers N has a subsequence (N_j) such that:

(a) om(F) = lim_j om_{N_j}(F) exists for every M and every F in AA^M. Under om any k links of U_M have a joint density with respect to the Haar measure between exp(-C ka_M b_M k) and exp(C ka_M b_M k).
(b) om is invariant under tau_t, t in DD, and under th, and reflection positive in direction 3. There are a Hilbert space HH, a self-adjoint operator H >= 0 on it, a unit vector Om with H Om = 0, and for every F in AA_+^M (the F in AA^M whose links lie in y_3 > c_M; any M) a vector [F] in HH, such that [1] = Om, the [F] span a dense subspace, and om(th(F)* . tau_t G) = <[F], e^{-tH} [G]> for 0 < t in DD.
(c) H >= m_1 := log(50/13)/(8s) on the orthogonal complement of Om. So Om is the only vacuum, and there is no spectrum in (0, m_1).
(d) The theory is not trivial: HH is not C Om. More precisely H has spectrum in [m_1, C].
The same holds for direction 4.

*Proof of (a).* The proof of the first half of (B.2) uses only the form of the kernels (for U_N the form of Wilson's action). So it holds on every box with any twist, and the conditional density of k links of U_M given all the others lies between exp(-C ka_M b_M k) and exp(C ka_M b_M k). This passes to the infinite base and to the marginal law of k links. (Functions that are not gauge invariant are averaged over the gauge group first.) So for given k links the densities are bounded in L^infinity uniformly in N. Bounded sets of L^infinity, the dual of the separable space L^1, are weak-* sequentially compact, and there are countably many finite sets of links. A diagonal sequence gives (a). Choose it such that also beta_m converges for every m; this is possible, as b_m/2 <= beta_m <= 2 b_m.
 Then for F in AA^m the functions K_{m,M}F of the theory N_j converge uniformly to a function K^_{m,M}F in AA^M: only finitely many noise densities are involved, and they converge in L^1. So

  om(F) = om(K^_{m,M}F),   m <= M.     (B.6)

 In this sense F and K^_{m,M}F are the same observable, seen on two levels.

*Proof of (b).* *Translations.* The composition of the reflections of axis 3 about two neighbouring sites of T_m is the translation by 2/d_m. By (R1) K_j commutes with it for all j >= m, since d_j/d_m is an integer. <.>_N is invariant under it. For F in AA^m and t in (2/d_M) Z, M >= m, let tau_t F be the function tau_t K^_{m,M}F in AA^M. Then om(tau_t F) = om(F).
 *Reflection.* K_{m,M} and K^_{m,M} map AA_+^m to AA_+^M, because c_m - (c_m - c_M) = c_M; and for F in AA_+^M the function K_{M,N}F depends only on links in y_3 > 0. Let F, G be in AA_+^M. Given U_N, the values of th(F)* and of G are made from the tags and noises at different places, on every level, so they are independent. The plane y_3 = 0 contains sites of all lattices T_j; so by the symmetry in (R1) the conditional mean of th(F)* is th(K_{M,N}F)*. Hence

  om_N(th(F)* . G) = < th(K_{M,N}F)* . K_{M,N}G >_N.     (B.7)

 On the right side stand functions of the Wilson field in y_3 > 0 and their reflections. So for t >= 0 in (2/d_M) Z we have om_N(th(F)* . tau_t F) = <psi, T_3^{t d_N} psi> with the transfer operator of direction 3, T_3 >= 0, divided by its top eigenvalue (first for a finite side M_4 and infinite M_3, then in the limit M_4 -> infinity), and this is >= 0.
 *Hilbert space.* Let AA_+ be the union of the AA_+^M. For F, G in AA_+ let <F, G> = om(th(F)* . G), both functions lifted to a common level by K^; by (B.6) and (B.7) the level does not matter. This form is >= 0; let HH_0 be the Hilbert space that it defines, [F]_0 the class of F. For t >= 0 in DD put T_t [F]_0 = [tau_t F]_0. As th tau_t = tau_{-t} th, <F, tau_t G> = <tau_t F, G>. So |[tau_t F]_0|^2 = <F, tau_{2t} F> <= |[F]_0| |[tau_{2t} F]_0|; iterate this and use |[tau_{2^n t} F]_0| <= sup |F|: |[tau_t F]_0| <= |[F]_0|. So the T_t are well-defined self-adjoint contractions with T_t T_{t'} = T_{t+t'}, and T_t >= 0 by the last paragraph.
 So T_t decreases as t grows. Let P_0 be the strong limit of T_t for t -> 0, a projection, and HH = P_0 HH_0. T_t P_0 = T_t for t > 0, since |T_t (1 - P_0) v| <= |T_eps (1 - P_0) v| -> 0 for eps -> 0. On HH the T_t, t > 0, are injective: if T_t v = 0, then T_eps v = 0 for eps = 2/d_M, M large, because T_t is a power of T_eps; so v = P_0 v = 0. Any two elements of DD are integer multiples of a third one. Therefore H = -t^{-1} log T_t does not depend on t, and T_t = e^{-tH} on HH. Put [F] = P_0 [F]_0 and Om = [1] = [1]_0.
 (HH differs from HH_0 only if some blocked fields are not continuous in time at t = 0. I do not know this, and it does not matter: correlations at positive distances are described by HH.)

*Proof of (c).* Let F be in AA_+^M and F^ = K_{M,N}F. F^ is local, so it acts in the flip-even sector. By Corollary 8.1, for every N and every finite side M_4 >= 8s, and hence in the infinite base,

  < th(F^)* . tau_t F^ >_N - |<F^>_N|^2 <= e^{-m_1 t} ( < th(F^)* . F^ >_N - |<F^>_N|^2 ),   0 <= t in (2/d_M) Z.

 With (B.7) this passes to the limit: <v, T_t v> <= e^{-m_1 t} |v|^2 for v = [F]_0 - om(F) Om. These v are dense in the orthogonal complement of Om.

*Proof of (d).* Take F = min(1, B |1 - u_p|^2), u = U_0, p a plaquette of T_0 in the plane (1,2) at the height y_3 = h, h an integer between c_0 and 2 ka_0 + 2, so F is in AA_+^0. For even t > 0

  <[F], T_t [F]> - om(F)^2 = lim_j ( the covariance of the values of F at the heights -h and h + t under <.>_{N_j} ),

 two plaquettes at distance R = 2h + t. I show that this is larger than a positive constant if R is chosen well. R, m' and then B are chosen in this order.
 *Explicit law.* Let Lam be the box with the sides (2s, 2s, 4sm', 4sm') and the twist (1,0), and let u have the law P*. By Step 2 (c) of Section 5.3 we may replace P* by the trial law there, up to o(1) in total variation. Under it B |1 - u_p|^2 = |x_p|^2 + o(1) in probability, x_p = (d_V Y)_p in R^3, Y Gaussian with covariance Q_V^{-1}. As s -> infinity (that is, as B -> infinity) the pair (x_p, x_{p'}) converges in law to a Gaussian pair with E x_p x_p^T = G(0) 1 and E x_p x_{p'}^T = G(R) 1, where G(R) is the Fourier coefficient at R e_3 of the entry (12,12) of d(q) Q(q)^{-1} d(q)*. (The signs of the vacuum V in the directions 3, 4 do not matter, and there is no rotation between two plaquettes over the same point of the thin torus.)
 For W = w.1 this entry is w^{-1} (|q_1|^2 + |q_2|^2)/|q|^2 up to terms of higher order at q = 0. For general W write W(q) = W(0) + O(|q|), W(0) = w.1. As in Step 2 (a) the difference has Fourier coefficients O(R^{-5} (1 + log R)), and since 1/|q|^2 belongs to 1/(4 pi^2 |y|^2),

  G(R) = w^{-1} pi^{-2} R^{-4} + O(R^{-5} (1 + log R)).

 So there is an even R, which depends only on c_2, C_2 and ka_0, with G(R) >= c > 0 and R > 2h. For f(x) = min(1, |x|^2) and Gaussian vectors as above Cov(f(x_p), f(x_{p'})) = sum_{k >= 1} rho^k |f_k|^2, rho = G(R)/G(0), f_k the component of f in the k-th Hermite chaos. f is even, so only even k occur, and f_2 is not 0. So the covariance is at least a constant c_R > 0, and for large B it is at least c_R/2 under P* on Lam.
 *True law.* By (5.7) and (5.8) the covariance changes by o(1) if P* is replaced by the true law on Lam with the twist (1,0), and again by o(1) if this is replaced by <.>_+. By Theorem 1 with a = (2sm', 2sm') and Lemma 1.4 (iii) the passage from <.>_+ on Lam to <.>_N changes it by at most C Phi_+(2sm') <= C (Phi_G(2sm') + o(1)), and by Lemma 2.1 this is at most c_R/8 if m' is large. So the covariance under <.>_N is at least c_R/4, for all N.
 So <v, e^{-tH} v> >= c_R/4 for v = [F] - om(F) Om, while |v| <= 1 and t <= R. So v is not 0, and H has spectrum below t^{-1} log(4/c_R). []

*Remarks.*
1. *What this is.* It is node T4 of your Route T for small s, in the sense of subsequences and given the theorem of the release: a continuum theory with gauge group SU(2), with two infinite directions, a fixed thin torus with a twist in the others, and a positive mass gap. The observables are all gauge-invariant functions of the blocked fields U_M, on all scales. It says nothing about large s.
2. *Order of the limits.* In Theorem 1 the error in the base size depends only on Phi_+. So the convergence of the twisted tori to the infinite base is uniform in N, and om is also the limit of the continuum limits on finite tori.
3. *Not proved:* invariance under rotations of the (3,4)-plane by angles other than multiples of pi/2; the connection with the renormalised local fields of the release, whose correlation functions converge at fixed volume, on periodic cubes; uniqueness (Remark 5).
4. *Free energies and traces for all boxes, uniformly in N (PROVED).* For every N and every untwisted box Lam with sides in s Z, |log Z(Lam) - (c_X + b_X) v| <= C L v/s^4. Consequently log M_i(s) <= C L v_3/s^3 for every cross-section with sides in s Z and volume v_3: at most exp(sE + C L v_3/s^3) eigenvalues of the lattice Hamiltonian (minus the logarithm of the transfer operator, in physical units) lie below the energy E above the ground state, uniformly in N.
 *Proof.* Let E^(k) = log Z(Lam) - (c_X + b_X) v for the sides k_1 s, ..., k_4 s. The bound from above is in Step 4 (a). There one also finds |E^(k)| <= C L if all k_i are 1 or 2. log Z is convex in each side, so for k_1 >= 2: E^(k_1, ...) >= (k_1 - 1) E^(2, ...) - (k_1 - 2) E^(1, ...) >= -C L k_1. Then the same for k_2, k_3, k_4. The second statement is the difference of log Z(k_i = 1) and lim_k k^{-1} log Z(k_i = k). []
5. *Uniqueness is OPEN.* The release contains more than Theorem R: for a fixed period and a fixed level the data of the histories converge as N -> infinity (field `convergence` of `Winter`, `FullVolume/Glide/Vac.lean`; `july` and `activity_cauchy` in `FullVolume/Finale/Program.lean`. That this is so for the calendars used here, which have larger delays, I read off the proof, `freakFare` in `FullVolume/Fares/Fio.lean`; no single statement of the release says it). So on the periodic cube X the laws of all blocked fields converge for the whole sequence N -> infinity. It follows (ARGUED) that any two limit states om have the same conditional laws inside all regions smaller than X; both have a gap, and by (5.7) they are close to each other on boxes of bounded size.
 What I could not exclude is that they differ on events of very small probability. ARGUED: it would be enough to know that sup_N ( log Z(s,s,s,t_0) - f_N s^3 t_0 ) is finite for one t_0 < s, f_N the free energy per volume, at the couplings beta^(N) that belong to the period s. Then nothing in the traces at length s escapes to infinite energy, and the operators between two slices of X determine the transfer operators up to a unitary map. For this one needs to compare two periods at the same bare coupling. In the release each period has its own bare coupling, and I found no such comparison there. The draft does not have uniqueness either (its sections 665 to 668).
"""
open(p,'w').write(s)
print('ok',len(s))
