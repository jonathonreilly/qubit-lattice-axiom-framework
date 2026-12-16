# Controlled continuous-time spatial-lattice matching inside CT21

16 December 2026, r21 OpenAI Codex continuous-transfer worker, same-lineage companion to [continuous21](continuous21.md). This note gives an actual nontrivial continuous-time **fixed spatial lattice** limit with a uniform finite-volume Hamiltonian gap throughout a small spatial-coupling interval. It does not send the spatial lattice spacing to zero, give a physical SU(2) Yang--Mills matching, or compare to isotropic weak coupling. No independent or formal verification.

## CH21.1: Hamiltonian and exact sequence

Keep even spatial side \(n\ge6\) and all spatial links fixed as \(\beta\to\infty\). Use \(\kappa\in(0,c]\) with the absolute \(c\) of CT21.1; set \(\gamma_\beta=\kappa/\beta\) for SU(2), or \(\zeta_\beta=\kappa/\sqrt\beta\) for SO(3) cosh. Put \(\tau=1/\beta\). Let \(\mathcal H=L^2(G^{3N},{\rm Haar})\), \(G=SU(2)\) or \(SO(3)\). The gauge and flat-sign neutral subspace for SU(2), and gauge subspace for SO(3), are denoted \(\mathcal H_0\). On product Peter--Weyl degrees \(l_e\), define nonnegative selfadjoint diagonal operators
\[
 K=\tfrac12\sum_e l_e(l_e+2),\qquad D=\sum_e l_e.
\]
For SO(3) take only even \(l_e\). Both operators commute with all the stated symmetries. Their bounded-energy spaces have finite rank at fixed spatial cutoff, and \(e^{-aD}\) is trace class for every \(a>0\). In fact a product bound on its trace is
\[
 \operatorname{Tr}e^{-aD}\le
       \bigg[\sum_{l\ge0}(l+1)^2e^{-al}\bigg]^{3N}.
\]
Let \(W_\beta\) be the full spatial weight of CT21.1 and set \(V_\beta=\tau^{-1}\log W_\beta\) as a multiplication operator. At fixed spatial cutoff,
\[
 V_\beta\ \longrightarrow\
 V=\begin{cases}
 \kappa\sum_p\chi_1(x_p),&SU(2),\\
 \tfrac{\kappa^2}{2}\sum_p(\operatorname{Re}x_p)^2,&SO(3),
 \end{cases}
 \qquad\text{in operator norm.}\tag{CH21.1}
\]
The first identity is exact; the second follows from \(\log\cosh t=t^2/2+O(t^4)\) uniformly for bounded \(t\) near zero, with finitely many plaquettes and \(|\operatorname{Re}x_p|\le1\). Constants independent of \(x\) could be subtracted from \(V_\beta,V\) without changing final heat normalization; they are not dropped in the raw convergence. The limit \(H=K-V\) is selfadjoint on \({\rm Dom}(K)\), bounded from below by \(-\|V\|_\infty\) and has compact resolvent (bounded perturbation of the diagonal selfadjoint \(K\)). It restricts to \(\mathcal H_0\).

For the unprojected anisotropic transfer \(T_\beta=W_\beta^{1/2}C_\beta W_\beta^{1/2}\) on \(\mathcal H\), the following limits hold for any integers \(u_\beta\) with \(u_\beta\tau\to t>0\):
\[
 T_\beta^{u_\beta}\ \longrightarrow\ e^{-tH}\quad\text{in norm},\qquad
 \operatorname{Tr}(T_\beta^{u_\beta})\ \longrightarrow\
        \operatorname{Tr}(e^{-tH}).\tag{CH21.2}
\]
Both limits also hold on \(\mathcal H_0\). We prove them including the tail necessary for the trace and the moving top.

## CH21.2: bounded perturbation product convergence, not only strong convergence

For each fixed \(l\), the CT20 one-link angle calculation (or the expansion in CTA20.1's proof) gives \(c_l=1-l(l+2)/(2\beta)+o(\beta^{-1})\). The uniform all-degree bound CT21.2 also gives \(c_l\le e^{-l/\beta}\) at large \(\beta\). Thus for every fixed \(0<a\le b\) the powers \(C_\beta^j\), with \(j\tau\in[a,b]\), satisfy
\[
 \sup_{j:\,j\tau\in[a,b]}
     \|C_\beta^j-e^{-(j\tau)K}\|\ \longrightarrow0.
 \tag{CH21.3}
\]
To see this, fix a degree-sum cutoff \(R\). On its finite-dimensional range \(\tau^{-1}\log c_l\to-l(l+2)/2\) for the finitely many labels, so power convergence is uniform for \(j\tau\le b\). On the complementary degrees the two operator norms are at most \(e^{-aR}\), since \(K\ge D\) and \(C_\beta\le e^{-\tau D}\) in the common diagonal basis. Let \(R\to\infty\).

Let \(S_\beta=C_\beta e^{\tau V_\beta}\), \(B_\beta=(e^{\tau V_\beta}-I)/\tau\), so \(B_\beta\to V\) in norm. The exact expansion of the product of \(u=u_\beta\) factors \(C_\beta(I+\tau B_\beta)\) is
\[
 S_\beta^u=\sum_{j=0}^u \tau^j
  \sum_{1\le i_1<\cdots<i_j\le u}
 C_\beta^{i_1} B_\beta C_\beta^{i_2-i_1} B_\beta\cdots
     C_\beta^{u-i_j} .\tag{CH21.4}
\]
The \(j=0\) term is \(C_\beta^u\). The \(j\)-term has norm at most \(\binom uj\tau^j\|B_\beta\|^j\le(u\tau\|B_\beta\|)^j/j!\). This controls the tail in \(j\) uniformly at fixed spatial cutoff and \(t\) in bounded intervals.

For any fixed \(j\ge1\), consider the ordered simplex \(0<s_1<\cdots<s_j<t\). Away from gaps of size less than \(\varepsilon>0\) (including its first and last gaps), CH21.3 and norm convergence of \(B_\beta\) give uniform norm convergence of the products in the sums to \(e^{-s_1 K}V e^{-(s_2-s_1)K}\cdots V e^{-(t-s_j)K}\), using \(s_a=i_a\tau\) and \(u\tau\to t\). The limiting integrand is norm continuous on this compact interior (diagonal exponential semigroup is norm continuous at positive time). Its Riemann sums converge in norm there. Regions where at least one of the \(j+1\) gaps is smaller than \(\varepsilon\) have simplex volume \(O_{j,t}(\varepsilon)\); their grid counts times \(\tau^j\) are \(O_{j,t}(\varepsilon+\tau+|u\tau-t|)\) by fixing the other \(j-1\) time indices and summing the remaining index in an interval of that length. Their integrands and sums have norm bounded by \(\sup_\beta\|B_\beta\|^j+\|V\|^j\). Taking \(\varepsilon\downarrow0\) after the limit proves norm convergence of each \(j\)-term to the Dyson time-ordered integral. Summing the factorially bounded terms gives \(e^{-t(K-V)}\) by the bounded-perturbation Duhamel expansion (iterate the integral equation \(U(t)=e^{-tK}+\int_0^t e^{-sK}V U(t-s)\,ds\); factorial tail gives uniqueness and the semigroup generated by \(-K+V\)). Finally \(T_\beta=e^{\tau V_\beta/2}S_\beta e^{-\tau V_\beta/2}\), so its powers differ from \(S_\beta^u\) by \(o(1)\) in norm, since the two similarity multipliers converge to identity and \(\|S_\beta^u\|\le e^{u\tau\|V_\beta\|}\). This proves the first limit in CH21.2. All spatial constants are permitted to depend on the fixed cutoff at this step.

## CH21.3: summable eigenvalue tail, normalization, and uniform finite-volume energy edge

The nonzero spectra of \(T_\beta\) and \(C_\beta^{1/2}W_\beta C_\beta^{1/2}\) coincide with multiplicities (the two products of \(C_\beta^{1/2}W_\beta^{1/2}\) with its adjoint). The latter obeys the Loewner bound
\[
 0\le C_\beta^{1/2}W_\beta C_\beta^{1/2}
 \le e^{\tau\|V_\beta\|}C_\beta
 \le e^{\tau\|V_\beta\|} e^{-\tau D}.
\]
For ordered eigenvalues \(\lambda_j\) of positive compact operators, min--max therefore gives
\[
 \lambda_j(T_\beta^u)\le e^{u\tau\|V_\beta\|}
                    \lambda_j(e^{-u\tau D}).
\]
For \(\beta\) large and \(u\tau\to t>0\), the right side is bounded by \(C_{n,t}\lambda_j(e^{-tD/2})\), a summable sequence independent of \(\beta\). Norm convergence of compact positive \(T_\beta^u\to e^{-tH}\) implies convergence of every ordered eigenvalue by min--max. Dominated convergence of their sums proves the trace limit in CH21.2. All operators commute with the symmetries, so the same argument applies to the restriction; the tail for the restricted trace is at most the full tail by min--max.

The actual top \(r_\beta^{u_\beta}=\|T_\beta^{u_\beta}\|\to\|e^{-tH}\|=e^{-tE_0}\), with \(E_0=\inf\operatorname{spec}H\). Hence
\[
 M_\beta(u_\beta)=\operatorname{Tr}T_\beta^{u_\beta}/r_\beta^{u_\beta}
       \ \longrightarrow\
 M_H(t)=\operatorname{Tr} e^{-t(H-E_0)} .
 \tag{CH21.5}
\]
This uses the actual moving Perron top and no guessed vacuum energy subtraction.

At each fixed \(n\), set \(u_\beta=m L\) for fixed integer \(m\ge8\) with \(L=\lceil A\beta\rceil\) as before. Then \(u_\beta\tau\to m A\); CT21.1 and CH21.5 imply
\[
 1\le M_H(mA)\le \exp(C_*N m\,2^{-m/2}).
 \tag{CH21.6}
\]
For \(t\ge mA\) the same upper bound holds by positive-energy spectral monotonicity. Sending \(m\to\infty\) *after this fixed-cutoff Hamiltonian limit* shows ground multiplicity exactly one, and each excited \(E>E_0\) satisfies \(E-E_0\ge(\log2)/(2A)\) by the same \(mA\)-root argument as CT21.1. This is a uniform finite-volume **continuous-time lattice** excitation bound with constant independent of \(n\). The symmetry restriction also contains that ground state: for each \(\beta\) the top vector of \(T_\beta\) is invariant (CT21.1), and the equality of full and restricted norms passes via norm convergence of powers. Therefore the bound is valid on \(\mathcal H_0\) with its genuine vacuum. Nontriviality on that fixed spatial lattice is not assumed from a partition ratio: \(\mathcal H_0\) is infinite-dimensional (powers of the fundamental spatial plaquette trace, or its even character for SO(3), furnish arbitrarily many independent functions since the continuous plaquette value takes all values in an interval with positive Haar density). The compact-resolvent restriction has excited eigenvalues of finite energy. Moreover \(H1=-V\) is nonconstant for \(\kappa>0\); the generator is a genuine spatial-plaquette interacting perturbation of the electric kinetic operator.

The order of quantifiers matters: fixed spatial box, \(\beta\to\infty\) with time scaled by \(1/\beta\), then arbitrary fixed \(m\), then \(m\to\infty\); the resulting bounds are uniform in all even \(n\ge6\). No estimate here establishes uniqueness of an infinite-spatial-volume ground state, the construction of its dynamics, a scaling limit as spatial lattice spacing vanishes, or convergence of this family to isotropic Wilson Yang--Mills. Those are separate obligations.

## Failure of the spatial-continuum shortcut and controls

At the level of the classical quadratic small-angle matching, take spatial lattice spacing \(a_s\) and temporal spacing \(a_t\). With common Wilson continuum coefficient \(\beta_{\rm iso}\), temporal plaquettes have \(F_{0i}\) area factor \(a_s^2a_t^2\) divided by cell volume \(a_s^3a_t\); spatial plaquettes have \(F_{ij}\) area factor \(a_s^4\) divided by that volume. Equal quadratic continuum coefficient therefore requires \(\beta_t\propto \beta_{\rm iso}a_s/a_t\) and \(\beta_s\propto \beta_{\rm iso}a_t/a_s\), with fixed common conventions. Their product is \(\beta_t\beta_s\propto\beta_{\rm iso}^2\), independent of time rescaling. In CT21 we have \(\beta_t\beta_s=2\beta\gamma_\beta=2\kappa\le2c\), not a divergent effective inverse coupling. For cosh spatial weight with \(\zeta_\beta\to0\), the small-angle stiffness is proportional to \(\zeta_\beta\tanh\zeta_\beta\sim\zeta_\beta^2\); with \(\beta\zeta_\beta^2=\kappa^2\), the same bounded-product caveat applies (temporal stiffness at large \(\beta\) asymptotic to \(\beta\)). This is only a **bare quadratic** comparison, not an RG theorem or no-go for a different matched construction. It shows that shrinking the time spacing alone does not transform these intervals into the required isotropic large-bare-coupling route.

A massless even oscillator on side \(n\) with frequency \(2\pi/n\) has excited energy \(4\pi/n\) and heat \((1-e^{-4\pi t/n})^{-1}\). A uniform continuous-time edge independent of \(n\) excludes that control; merely taking a time continuum at fixed \(n\) would not. Conversely a sign-trivial finite-dimensional operator with compact spectrum can have a gap at each spatial cutoff tending to zero, illustrating why the uniform \(A\) of CT21.1 is the useful result here.

The [finite diagnostic](continuous21-hamiltonian.py) tests Bessel-to-Casimir scaling at sampled labels, noncommuting finite matrix Duhamel/product and true-normalized trace convergence with summable ordered eigenvalue domination, and checks the anisotropy-product and massless controls. This is not an independently verified proof. Source and replication record as in [continuous21](continuous21.md): actual common-period coefficient cancellation is retained before time matching; each independent full replica carries its own normalizer and costs. OpenAI's Euclidean/arithmetic, adelic and simultaneous comparisons and Alpöge's November versus December work remain distinct (saved primary pin/mirror caveats unchanged). No number-theoretic theorem is imported into this lattice Hamiltonian limit. Next: either construct and compare a spatially interacting coarse reference that extends the uniform passing interval toward isotropic weak coupling, or attack a genuinely nontrivial spatial continuum matching and positive physical edge by an independent mechanism. The supplied four-dimensional isotropic problem and general group case remain open.

Diagnostic disclosure: the initial finite-matrix sample ending at \(\beta=500\) missed a provisional \(3\times10^{-4}\) final absolute-error threshold (trace error about \(3.1641\times10^{-4}\), normalized heat error about \(3.0385\times10^{-4}\)); all three errors were decreasing. The diagnostic was extended to \(\beta=1000\), without relaxing the threshold; it passes. No analytic convergence rate is claimed from the samples.
