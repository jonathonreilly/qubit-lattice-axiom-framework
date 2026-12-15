# A pressure bound from rare local energy transfers

**Scope.** I obtained a finite-section inequality for the entire detectable spectrum. It controls a *specific relative entropy* between two Gibbs states, including a subtraction of residual entropy. The exponent on each fixed energy band can be made arbitrarily close to its upper endpoint. This gives a criterion for a positive lower spectral edge. I have no Wilson estimate on the needed side of that criterion at large physical times. Degeneracy and the completeness of the observable sector are separate issues.

## Inputs and comparison

I first considered a dilute gas of unitaries made from energy-filtered local operators, each with a nearby detector that almost annihilates the vacuum. After checking the prior work I replaced the unitaries with a two-outcome quantum operation. It preserves the full entropy coefficient of a rare excitation even when the distribution of local fields is strongly correlated. The argument below uses neither independent spatial degrees of freedom nor decay of their correlations.

Using `ym4d-fresh-attack-astra63/build.md`, compare §100 (608), §124 (721)–(725), and §592 (2216)–(2218). Equation (724) has an additive error proportional to time times energy and bounds a squared weight. The bound here has a Boltzmann factor and a linear weight with a logarithmic loss in the spacing. It is useful even for a fixed band as the temperature goes to zero. The distinct stress tensor argument in §592 can turn much weaker pressure hypotheses into a qualitative gap if its extra hypotheses hold. Equations (348) and (750) of `ym4d-two-slab-astra63/solution.md` treat pressure rates at fixed cutoff. Here one may remove the cutoff at each fixed spatial size first. I use the locality and trace conclusions in (719)–(720) as hypotheses. I have not checked the construction leading to them.

## Finite-section estimate

Let the spatial side length be \(L\) in physical units. Let \(H\ge0\) have trace-class heat kernels for times larger than \(Q\), with bottom energy zero. Write \(M(t)=\operatorname{Tr}e^{-tH}\), \(\rho_b=e^{-bH}/M(b)\), \(\omega(X)=\operatorname{Tr}\rho_b X\) and \(\tau_s(A)=e^{isH}Ae^{-isH}\). Use natural logs. A bounded physical observable \(A\) has norm at most one and spatial radius \(r\). Assume that for any positive time radius \(u\) with \(L\ge C(r+u)\) one can choose at least \(c L^3/(r+u)^3\) translates with the following properties.

* Their one-site laws, including all time translates, are identical in \(\rho_b\).
* The von Neumann algebras generated at distinct sites by \(\tau_s(A),\tau_s(A)^*\), \(|s|\le u\), commute.

For instance the uniform real-time locality in (720) gives this packing for a time-slice observable, by using a grid and allowing twice the time radius for a relative time. The assumption is on the section after taking its continuum limit. No finite-spacing locality for \(-\log T\) is asserted.

Fix \(\lambda>0\), \(0<\eta<1/4\) and \(0\le Q<t<b\). Suppose the upward transition weight
\[
 W=\sum_{\lambda/2\le E_k-E_j\le\lambda}
       \frac{e^{-b E_j}}{M(b)} |A_{kj}|^2
\]
is positive. Define \(D=r+\lambda^{-1}(1+t\lambda+\log(1/W))\). Then for \(L,b\ge C_\eta D\),
\[
 \boxed{\displaystyle
 \frac{\log M(t)-\log M(b)-(b-t)\omega(H)}{L^3}
 \ \ge\ c_\eta\,\frac{W e^{-(1+\eta)t\lambda}}{D^3}.} \tag{1}
\]
Constants depend only on the packing constants and \(\eta\). The numerator equals \(D_{\rm rel}(\rho_b\Vert\rho_t)\). Convexity bounds it above by
\[
 \log \frac{M(t)M(2b-t)}{M(b)^2}. \tag{2}
\]
Indeed use the tangent inequality for \(\log M\) at \(b\) evaluated at \(2b-t\). The same ratio results for unnormalized partition functions with any common additive energy shift or fixed multiplicity. Exact matching of spatial size and couplings across the three time extents matters.

### A binary operation and its entropy gain

Let \(B\) be a contraction and let \(\sigma\) be a state. Set
\[
 w=\operatorname{Tr}\sigma B^*B>0,\quad
 K=(1-pB^*B)^{1/2},\quad
 \Phi(\sigma)=K\sigma K+pB\sigma B^*,\quad 0<p\le e^{-2}.
\]
Write \(d=\log(1/(pw))\), \(\delta=w/d\) and \(F=\mathbf 1_{[\delta,1]}(BB^*)\). Assume \(\operatorname{Tr}\sigma BB^*\le p w^2/d\). Then
\[
 S(\Phi(\sigma))-S(\sigma)\ge pw[\log(1/p)-5]. \tag{3}
\]
Only finite entropies, guaranteed in the application below, are needed.

To see the cancellation, purify \(\sigma\) with a reference system \(R\). The two operators \(K,\sqrt p B\) give a classical outcome \(J\) with success probability \(pw\) and pure conditional joint states of system and reference. The unconditioned reference is unchanged. By equality of the conditional entropies of the two halves of a pure state,
\[
 S(\Phi(\sigma))-S(\sigma)= I(J;\text{output})-I(J;R).
\]
The conditional reference states for success and failure are bounded in operator order by \(\sigma_R/w\) and \(\sigma_R/(1-pw)\), respectively. To check this, write their unnormalized matrices as the transpose of \(\sqrt\sigma\,pB^*B\sqrt\sigma\) and \(\sqrt\sigma K^2\sqrt\sigma\) in a Schmidt basis. By monotonicity of operator log, \(D_{\rm rel}(\alpha\Vert\beta)\le\log a\) when \(\alpha\le a\beta\). Thus
\[
 I(J;R)\le pw\log(1/w)+(1-pw)\log(1/(1-pw))
           =h(pw)-pw\log(1/p)
\]
where \(h\) denotes binary entropy.

Measure \(F\) on the output, recording a hit or miss in \(Y\). Data processing gives \(I(J;\text{output})\ge h(pw)-H(J\mid Y)\). The probability of a hit is at most \(4pw\). Indeed \(\operatorname{Tr}\sigma F\le pw\) by hypothesis, \(\operatorname{Tr}\sigma(1-K)^2\le p^2w\), so the failure branch contributes at most \(2pw+2p^2w\) by the squared triangle inequality and the success branch at most \(pw\). A missed success has probability at most \(p\delta\), since \(B^*(1-F)B\le\delta I\). The conditional entropy from hits costs at most \(4pw\log 2\) and that from misses at most \(h(p\delta)\le 2pw\), by concavity and \(d\ge2\). Together the costs are less than \(5pw\), proving (3). Keeping the hit and miss terms separate avoids charging false positives a factor of \(\log(1/w)\).

### A filter with compact time support

Let \(f\) be Schwartz with transform \(\widehat f(x)=\int f(s)e^{isx}ds\) smooth, supported in \([1/3,1+\eta/8]\) and equal to a positive constant throughout \([1/2,1]\). Scale so \(\|f\|_1\le1\). Let \(\chi\) be a smooth cutoff in \([-1,1]\), equal to one on \([-1/2,1/2]\), with \(0\le\chi\le1\). For \(R\ge1\) define
\[
 f_R(s)=f(s)e^{-s^2/(2R)}\chi(s/R),\qquad
 B=\int f_R(s)\tau_{s/\lambda}(A)\,ds.
\]
This is a contraction in the local algebra of time radius \(R/\lambda\). The integral can be taken weakly. Translation of the kernel gives a bounded commutator \(\|[H,B]\|\le C_\eta\lambda\), in the same algebra. The norm convergence of difference quotients follows from differentiability of the kernel in \(L^1\).

The multiplier \(m_R=\widehat f_R\) is uniformly bounded away from zero on the target band for large \(R\) by \(L^1\) convergence. Outside \(I=[1/4,1+\eta/4]\),
\[
          (1+|x|)|m_R(x)|\le C_\eta e^{-c_\eta R}.
\]
Before time truncation this follows by convolution with a normalized Gaussian of variance \(1/R\) across a fixed spectral margin. After truncation the discarded kernel and its first derivative both have \(L^1\) norm at most \(C_\eta e^{-cR}\), by the Gaussian at \(|s|\ge R/2\). Integration by parts supplies the factor \(|x|\).

Now take \(w=\omega(B^*B)\) and \(\|X\|_\omega^2=\omega(X^*X)\). Inserting eigenvectors with \(x=(E_k-E_j)/\lambda\) gives
\[
\begin{aligned}
 w&\ge c_\eta W,\\
 \omega(BB^*)&\le e^{-b\lambda/4}w+C_\eta e^{-c_\eta R},\\
 \omega(B^*[H,B])&\le \lambda[(1+\eta/4)w+C_\eta e^{-c_\eta R}],\\
 \|[H,B]\|_\omega^2&\le C_\eta \lambda^2(w+e^{-c_\eta R}).
\end{aligned} \tag{4}
\]
In the second line compare \(e^{-b E_k}\) with \(e^{-b E_j}\) on \(I\). Off \(I\), sum using the row norms of \(A\) against \(e^{-b E_k}/M(b)\), avoiding an exponentially bad factor at negative transfers. The other lines use column norms.

### Energy cost and packing

Take \(p=p_0 e^{-(1+\eta)t\lambda}\), where \(p_0\le e^{-6}\) will be chosen small depending only on \(\eta\). Set \(R=C'_\eta[1+t\lambda+\log(1/W)]\). By increasing \(C'_\eta\) and the required lower bound on \(b/D\), (4) ensures \(\omega(BB^*)\le pw^2/d\) and \(C_\eta e^{-c_\eta R}\le \eta w/4\). This follows since \(d\le C_\eta+ (1+\eta)t\lambda+\log(1/W)\) and \(w\ge c_\eta W\).

The change of energy in the Gibbs state under this operation is
\[
 \omega(K[H,K])+p\,\omega(B^*[H,B])
      \le C_\eta p^2\lambda w+p\lambda(1+\eta/2)w. \tag{5}
\]
For the first term, \(\omega([H,K])=0\) by stationarity, and \(\|K-1\|_\omega\le p\sqrt w\). Write \(X=B^*B\). Both \(\|[H,X]\|\le C_\eta\lambda\) and \(\|[H,X]\|_\omega\le C_\eta\lambda\sqrt w\) follow by the product rule and (4). In \([H,X^n]\), every term with a positive power of \(X\) at the far right uses \(\|X^j\|_\omega\le\sqrt w\) for \(j\ge1\), and the remaining term uses \(\|[H,X]\|_\omega\). The binomial series therefore gives \(\|[H,K]\|_\omega\le C_\eta p\lambda\sqrt w\), proving (5). These bounded commutators also justify energy differences for finite mean energy states, by first working on the operator domain and then extending the quadratic forms. All output and branch states have finite energy and hence finite entropy by the Gibbs bound.

Choose \(p_0\) so \(C_\eta p_0\le\eta/2\) in (5). Apply the operation successively at all packed sites. Each earlier operation preserves expectations of every later local algebra because the earlier operators commute with it and \(K^2+pB^*B=1\). This includes \(K[H,K]+pB^*[H,B]\) for the later site. Thus (3) and (5) hold unchanged at every step, even when the current state is no longer Gibbs. Per site we gain at least
\[
 \Delta S-t\Delta E\ge pw[\log(1/p)-5-t\lambda(1+\eta)]\ge pw .
\]
Finally \(\log M(t)\ge S(\sigma_{\rm final})-t\operatorname{Tr}(H\sigma_{\rm final})\), whereas the initial value of this functional is \(\log M(b)+(b-t)\omega(H)\). The packing gives at least \(c_\eta L^3/D^3\) sites. This proves (1).

## Passing to a local spectrum

Choose \(b=L\), with the cutoff removed on each section first and a common matched sequence of sections. Define the nonnegative function
\[
 \mathcal R(t)=\liminf_{L\to\infty}\frac{1}{L^3}
       \log\frac{M_L(t)M_L(2L-t)}{M_L(L)^2}. \tag{6}
\]
For each fixed observable, assume contractions of a fixed physical radius as above realize its continuum Euclidean autocorrelation in the chosen vacuum representation, in the sense that for all fixed \(s>0\)
\[
 \lim_{L\to\infty}
 \sum_{j,k}\frac{e^{-LE_j}}{M_L(L)}e^{-s(E_k-E_j)}
               |A_{kj}^{(L)}|^2
       =\langle A\Omega,e^{-sH_\infty}A\Omega\rangle . \tag{7}
\]
This is an assumption on the matching, not an identification of a vacuum from a thermal trace. The following conclusion applies to any family for which it holds.

The transition measures have total mass at most one, and their negative energies below \(-a\), weighted by \(e^{-sx}\), cost at most \(e^{-(L-s)a}\) by reversing the Gibbs weight and using row norms. Hence any vague subsequential limit is supported on the nonnegative half-line, and its Laplace transform at positive times is given by (7). For passage to this transform, the positive tails beyond \(a\) cost at most \(e^{-sa}\). Uniqueness of the Laplace transform identifies this limit with the spectral measure of \(A\Omega\). In particular any open band \((\lambda/2,\lambda)\) charged by that measure has \(W\ge w_0>0\) eventually. Apply (1)–(2) at each fixed \(t\), then open the section. For some positive constants depending on the band, observable and \(\eta\),
\[
 \mathcal R(t)\ge c\,(C+t)^{-3}e^{-(1+\eta)\lambda t}. \tag{8}
\]
No convergence rate in (7) enters the constants. Choose \(\lambda\) arbitrarily close above any positive spectral support point, and then take \(\eta\downarrow0\). Consequently
\[
 \gamma=\limsup_{t\to\infty}\frac{-\log\mathcal R(t)}t
 \quad\Longrightarrow\quad
 \mathbf 1_{(0,\gamma)}(H_\infty)A\Omega=0. \tag{9}
\]
Take \(-\log 0=+\infty\). If the vectors span densely, the projection vanishes on the whole space. Bounded multipliers or a single stress tensor channel would need a separate density or detection argument. If the approximating family has a spectral edge and nonzero positive-energy weight, the rate in (9) cannot surpass that edge. Degenerate zero modes remain possible. For a dense family, the additional Cesàro condition
\[
 \lim_{S\to\infty} S^{-1}\int_0^S
 \langle A\Omega,e^{-sH_\infty}A\Omega\rangle\,ds
 =|\langle\Omega,A\Omega\rangle|^2
\]
would give a one-dimensional kernel by the spectral theorem. It has not been proved here for the Wilson limit.

**What is missing.** A positive rate in (6) on the matched Wilson trajectory has not been established. The energy and residual entropy cancel in this particular combination, but that by itself supplies no rate. At fixed high temperature the filter gives no mechanism to exclude a massless infrared phase. The argument also does not establish (7) for a dense family, or ground-state uniqueness. In (6) the time \(t\) is fixed while \(L\) tends to infinity. The estimates do not permit setting \(t=L/8\) and claiming control of (2567). Working on a fixed-cutoff Hamiltonian in place of the extracted sections would require a fresh proof of the packing assumption or a quantitative replacement.

## Falsification controls

* **Sharp exponent and undetected multiplicity.** On a spatial lattice of unit density with packing radius \(r=1\) take one independent two-level system per site of energy \(0,m\), \(m>0\). The single-site raising operator has limiting weight one in any tested band containing \(m\). One finds \(\mathcal R(t)=\log(1+e^{-mt})\), hence \(\gamma=m\). A universal exponential lower bound at an exponent strictly below the detected energy would already fail. Now tensor the system with a single classical bit of zero energy, observable as the same central sign in every region, in its equally weighted state. Commutation and packing still hold. Every \(M_L\) doubles, (6) is unchanged, yet that sign has a centered unit vector of energy zero. Thus (6) alone cannot certify a unique vacuum.
* **Failure without locality.** Replace all spins by just one shared two-level quantum system observed at every point. Its upward spectral weight still tends to one but the ratio per unit volume vanishes identically in the limit. Translates of the raising operator fail to commute with translates of its adjoint. This tests the packing step.
* **Entropy cancellation.** In the three-state example in `tests/outside.py`, the source level is occupied with small probability \(w\) and the remaining probability is on an inert level. A transition to a vacant level has exact entropy gain \(w h(p)\), so using \(h(pw)\) as an unconditional lower bound would fail. The script also checks the detector assumption and its failure on a filled target. These are deterministic checks, separate from the proof.

## Sources and provenance

The literature search preceded the comparison with the local notes. I used the following sources to test the scope of the proposed argument.

* [Hao Shen, Anisotropic lattice Yang–Mills: mass gap at semi-strong couplings, Theorem 1.2](https://arxiv.org/pdf/2611.39042). Four-dimensional paired orientations can have arbitrary finite inverse couplings under smallness of the other couplings. The ordinary isotropic weak-coupling trajectory leaves that regime.
* [Bhattacharjee et al., Proof of the Yang–Mills Mass Gap from a Finite-Volume Bound, v4](https://www.preprints.org/manuscript/202611.1282). The abstract reports a conditional finite-torus route and an open weak-coupling step. I use no claim of that preprint as a theorem.
* [Dybalski and Gérard, Towards asymptotic completeness of two-particle scattering in local relativistic QFT](https://arxiv.org/abs/1211.3393). Background on energy-selective detectors. The filter and entropy estimates above require no particle interpretation or mass-shell assumption.
* [Péter E. Frenkel, Integral formula for quantum relative entropy implies data processing inequality](https://arxiv.org/abs/2208.12194). The measurement form of the Holevo bound is the information inequality used in (3). For separable spaces the binary version also follows by finite-rank compression of the two finite-entropy output states, assigning leftover trace to an extra flag. Entropies of each compression converge by eigenvalue interlacing and summability of the original entropy tail, and the binary measurement probabilities converge by trace-norm approximation.
