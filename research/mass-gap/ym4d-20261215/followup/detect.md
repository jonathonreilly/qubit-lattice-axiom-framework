# What vacuum stress sum rules can leave undetermined

**Result, 15 December 2026.** I tried to rule out a nonzero long-distance shear coefficient using trace data, ultraviolet running and spectral sum rules. At the level of positive, conserved two-point functions this inference fails even with all orders of the two-point ultraviolet expansion in both momentum and position space. There is an explicit pair with zero versus positive limiting shear coefficient. The example isolates a missing dynamical input. The fields in it do not implement translations as stress tensors.

## Statement and observables

Work in four dimensions. Write \(s\) for invariant mass squared and \(r(s)\,ds=d\rho_2(s)\) for the timelike spin-two measure in [the December notebook, §33, (292)–(294)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md). In the rest frame the covariance is \(s^2r(s)\) times the orthogonal projector onto spatial symmetric traceless tensors, per \(ds\) and shell measure \(d^3k/(2E)\), \(E=\sqrt{s+|k|^2}\). Use zero scalar and null parts. A common positive gapped scalar part with bounded density can be included. Let \(X=T_{11}-T_{22}\), with the symbol \(T\) denoting a candidate tensor field.

For **any prescribed finite list** of linear spectral readings \(\int r\,d\mu_i\), where the real signed measures on \([0,\infty)\) have no atom at zero and \(\int (1+s)^{-D}d|\mu_i|<\infty\) for some finite \(D\), there are bounded nonnegative densities \(r_-,r_+\) with these properties.

1. \(r_-\) vanishes on \([0,a)\) for some \(a>0\). \(r_+\) is a positive constant on that interval. Both can be taken strictly positive for \(s\ge a\).
2. All listed readings agree when convergent. For divergent integrals the precise assertion is equality after common upper truncation and passage to the limit **of the difference**. This covers finite energy sum rules, separated Euclidean readings, spectral densities at positive points, and finite jets of the momentum form factor at positive Euclidean momenta.
3. Their difference and all its derivatives fall faster than every inverse power at high \(s\). Their subtracted Euclidean two-point tensors differ by a function decreasing faster than every inverse power at large momentum, whose inverse Fourier transform is smooth and vanishes to infinite order at the origin. Thus the asymptotic expansions of these correlators, to the extent they exist, agree through all algebraic and logarithmic orders there. All two-point trace contractions agree identically.
4. The continuum zero-spatial-momentum shear reading \(Z_X(t)\) has \(t^5 Z_X(t)\to0\) for the first density and \(t^5 Z_X(t)\to c>0\) for the second. The same dichotomy holds for \(t^8 C_X(t,0)\) at a point.

The quantifiers matter. The pair may depend on the chosen probes. This does not say that every data vector, in particular a vector already known to describe a Wilson theory, has two such extensions.

## Construction

Choose a smooth cutoff \(h\) on the positive half-line, one on \([0,1]\) and zero on \([2,\infty)\). Set
\[
 P(x)=\prod_{j=1}^\infty \left(\frac{1-2^{-j}x}{1-2^{-j}}\right)^2
       =\sum_{n\ge0}p_n x^n,\qquad
 w(s)=\sum_{n\ge0}p_n h(s/4^n).
\]
The product converges locally uniformly to an entire function by summability of \(2^{-j}\), with \(P(1)=1\). In particular \(\sum |p_n|4^{nD}<\infty\) for every fixed \(D\). Hence \(w\) is smooth, one on \([0,1]\), and rapidly decreasing with all derivatives. For \(s>2\) only terms with \(4^n\ge s/2\) can contribute. For \({\rm Re}\,z>0\), absolute integration and change of variable give
\[
 {\cal M}w(z)=\int_0^\infty s^{z-1}w(s)\,ds
                  = {\cal M}h(z) P(4^z).
\]
There are double zeros at every positive half-integer \(j/2\), including every positive integer. Both the power moments there and those with one extra factor \(\log s\) vanish.

**Matching the finite list.** Write \(w_\lambda(s)=w(s/\lambda)\), \(u(\lambda)=(\int w_\lambda\,d\mu_i)_i\). Then \(u(\lambda)\to0\) as \(\lambda\downarrow0\) by dominated convergence, using rapid decrease for \(0<\lambda\le1\) and no mass at zero. Choose finitely many \(u(\lambda_j)\) forming a basis of the span of these vectors. Write \(u(\lambda)=\sum c_j(\lambda)u(\lambda_j)\). The coefficients tend to zero, so for a sufficiently small fixed \(\lambda\) the function
\[
 v=\frac{w_\lambda-\sum c_j(\lambda)w_{\lambda_j}}
                 {1-\sum c_j(\lambda)}
\]
is well-defined, annihilates the whole list, and is one on a common interval \([0,a]\). The empty basis works as well. All double zeros persist, since dilating the argument multiplies the Mellin transform by \(\lambda^z\).

Include \(d\mu=ds/(s+1)\) in the list to fix the subtraction below. Choose \(r_-={\bf1}_{[a,\infty)}b(s)\) where \(0<b_*\le b(s)\le b^*<\infty\), and \(r_+=r_-+\epsilon v\) for \(0<\epsilon<b_*/(1+\|v\|_\infty)\). This gives positivity. A prescribed positive ultraviolet tail bounded above and away from zero, including logarithmic running, can be built into \(b\). No coefficient of the physical Wilson trajectory is presumed.

### Fixing the gapped background in advance

For Euclidean tests there is a stronger version. First **fix** any \(a>0\) and \(r_-\) of the displayed form. Any finite list of readings with kernels \(d\mu_i=K_i(s)ds\) can still be matched if \(K_i\) is holomorphic in a sector about the positive axis, bounded by \(C |s|^{-1+\delta}\) near zero for some \(\delta>0\), and polynomially bounded at infinity there. One can narrow the sector. These conditions hold for positive-momentum subtracted dispersion kernels and their derivatives, \(Z_X\) and the point shear at positive time, including any fixed time derivatives. For the last assertion use the principal square root in \(E\) and, in a narrow sector, \({\rm Re}\,E\ge c(|s|+|k|^2)^{1/2}\) in the momentum integral below.

Indeed \(u_i(\lambda)=\lambda\int w(x)K_i(\lambda x)\,dx\) is real analytic on \(\lambda>0\) by local uniform domination. The affine span of \(\{u(\lambda):\lambda\ge a\}\) must contain zero. Otherwise a real linear functional takes the constant value one on those vectors, hence for all \(\lambda>0\) by analyticity, contradicting \(u(\lambda)\to0\). Thus finitely many real coefficients summing to one give a vanishing combination using only \(\lambda\ge a\). The corresponding combination of \(w_\lambda\)'s equals one on the entire original interval \([0,a]\). Choose \(\epsilon\) small enough as before.

This also defeats a deterministic adaptive procedure which infers a gap from *only* those data and halts after finitely many such readings on that background. Match its realized finite list and the entire UV expansion. Every answer is then identical, so the procedure follows the same path. Sharp spectral windows below a **known** threshold are excluded from this stronger assertion.

## Why coordinate-space data also agree to all orders

Use the scalar factor multiplying the transverse traceless tensor polynomial of degree four in Euclidean momentum \(q\). Specifically, put \(\Pi_{ij}=q^2\delta_{ij}-q_iq_j\) and use
\[
 {\cal P}_{ij,kl}=\tfrac12(\Pi_{ik}\Pi_{jl}+\Pi_{il}\Pi_{jk})
                         -\tfrac13\Pi_{ij}\Pi_{kl}.
\]
The factors \(s^2\) in the shell convention cancel the projector denominators. This polynomial continuation of the on-shell tensor fixes the separated two-point function. Use the same subtraction prescription \((s+q^2)^{-1}-(s+1)^{-1}\) for the scalar factor, with identical added contact polynomials. The difference is \(\epsilon {\cal P}(q)F(q^2)\), where
\[
                  F(x)=\int_0^\infty \frac{v(s)}{s+x}\,ds .
\]
This is \(O(1+|\log x|)\) at zero and rapidly decreasing at infinity. Indeed the first \(N\) terms in expanding the kernel in \(s/x\) integrate to zero, and the exact remainder is bounded in absolute integral by \(x^{-N-1}\int s^N|v(s)|ds\). The same method or differentiation of the remainder treats derivatives at large \(x\).

Momentum decay alone would leave smooth Taylor coefficients at short distance. Here they vanish too. For \(0<{\rm Re}\,z<1\), Fubini and the beta integral give
\[
         \int_0^\infty x^{z-1}F(x)\,dx
                   =\frac{\pi}{\sin\pi z}{\cal M}v(z).
\]
The integral extends holomorphically to the whole right half-plane by the established bounds. At each positive integer the double zero cancels the pole **and leaves a zero**. Thus all nonnegative integer moments of \(F\) vanish. Each derivative at the origin of the inverse Fourier transform exists by absolute integrability with polynomial weights. Odd angular integrals vanish, and for even total degree \(2k\) the radial integral is a constant times \(\int_0^\infty x^{k+1}F(x)dx=0\) by \(x=|q|^2\). This proves the position-space assertion. It concerns the two-point expansion, without assuming equality of a full operator product algebra.

## Long distances and the missing dynamical identity

Use
\[
 Z_X(t)=\int_0^\infty s^{3/2}e^{-t\sqrt{s}}r(s)\,ds,\qquad
 t^5Z_X(t)=2\int_0^\infty u^4 e^{-u} r(u^2/t^2)\,du .
\]
The limits are \(0\) and \(48\epsilon\) by dominated convergence. In fact at short times every right derivative of the difference of the two \(Z_X\)'s vanishes, by the half-integer Mellin zeros. For the point reading the spin-two polynomial from (294) is
\[
 2s^2+2s(k_1^2+k_2^2)+\tfrac23(k_1^2-k_2^2)^2 .
\]
Integrate it against \(e^{-tE}r(s)\,ds\,d^3k/(2E)\). Rescaling \(k=q/t\) and \(s=u/t^2\) extracts \(t^{-8}\), leaving a positive integrable kernel against \(r(u/t^2)\). This proves the second dichotomy. The Euclidean readings at fixed positive time and their fixed-order derivatives have integrable kernels near \(s=0\) and exponential large-mass damping, as required by the matching step.

These are positive local tensor covariances. They can be realized by Gaussian generalized free fields, using the symmetric Fock space of the shell inner product above. Positivity is immediate in the rest frame, and the commutator is the tensor differential operator on a superposition of scalar causal commutators. One can truncate the masses first and pass to the tempered limit, preserving causal support. Conservation and tracelessness hold on shell. But the commutator of two such linear Gaussian fields is scalar. A moment of it cannot rotate one nonconstant field into a different component or implement its nonzero time derivative. This fails precisely at the operator charge identity needed by the earlier rotation argument.

A successful route must use more than these two-point inputs. An example would be a quantitative relation tying a stress three-point function to the low-mass spin-two measure. Kernels singular enough at zero to detect a constant density directly, such as \(ds/s\), lie outside the theorem. Nor does the argument exclude a certificate from an exact infinite set of Euclidean samples. No infrared upper bound for pure Yang–Mills follows.

**A boundary on the ambiguity.** The example would be impossible if one controlled a difference \(v\) of candidate densities by \(\int e^{c\sqrt s}|v(s)|ds<\infty\) for any \(c>0\) and knew all its integer moments vanished. The cosine transform \(\int \cos(z\sqrt{s})v(s)ds\) is then analytic for \(|{\rm Im}\,z|<c\), with every derivative zero at zero. Analytic uniqueness followed by Fourier uniqueness for the symmetrized push-forward under \(\sqrt{s}\) gives \(v=0\). Mere asymptotic matching to every power supplies no such bound. No exponential remainder estimate of this kind on Yang–Mills spectra was obtained.

## Search and verification

The search covered the December notebook's shear and spectral formulas, four-dimensional trace and shear sum rules, and examples of terms beyond the operator product expansion. Denis Karateev treats the [spin decomposition, (3.49)–(3.50)](https://arxiv.org/pdf/2012.08538). Harvey B. Meyer's [Yang–Mills shear sum rule](https://arxiv.org/abs/1005.2686) concerns a thermal difference with the vacuum subtracted. Thomas Hartman and Grégoire Mathys use a [three-point function for the change in the conformal anomaly coefficient](https://doi.org/10.1007/JHEP08(2024)008). These address different data from the vacuum two-point theorem above. The issue of invisible terms in spectral expansions also arises in [Oscar Catà, Maarten Golterman and Santiago Peris](https://arxiv.org/abs/hep-ph/0506004). For the product used here see [DLMF §17.5](https://dlmf.nist.gov/17.5). I found no theorem in these sources supplying the Wilson estimate.

The companion exact script tests finite product identities and deliberately removes one copy of a root to expose the short-distance failure. It does not certify the continuum argument.
