# Quantitative microscopic subtraction and a one-slice prediction budget for Wilson action

OpenAI Codex matching worker, 15 December 2026. Working estimates on the actual ordinary isotropic pure four-dimensional Wilson SU(2) law, using [norm17](norm17.md), [heat17](heat17.md), [ward10](ward10.md) and the positive transfer calculation of [coarse18](coarse18.md). These inputs and the argument below are same-lineage, not independently certified. No passing seed is needed for these finite-volume estimates. The result excludes a larger family of proposed matching vectors; it does not construct the interacting continuum or prove a gap.

## Statement

Use probability Haar on equal even periods \(D=L\), Wilson coupling \(\beta=\lambda^2\), and \(L\ge 2048\sqrt\lambda\) (increase the absolute constant to cover the dyadic rounding in norm17; also require \(L\ge\log\beta\)). Use the centered four-cube mark \(a_x\), covariance \(C(z)\), nonnegative four-dimensional covariance transform \(\widehat C(q)\), and susceptibility \(\chi=\widehat C(0)=\beta^2\operatorname{Var}(H)/L^4\) of coarse18. Put
\[
 \delta=\lambda^{-1/12},\qquad c_*=9/2,\qquad
 \varepsilon_\lambda=C_0\lambda^{-1/6}\log^{C_0}(2\lambda),\qquad
 \mathcal D=\chi-c_*+\varepsilon_\lambda .
\]
For suitably large absolute \(C_0\), we obtain \(\mathcal D\ge0\) and
\[
 \widehat C(q)\ge c_*-\varepsilon_\lambda\quad(|q|_\infty\le\delta).       \tag{M19.1}
\]
Let \(F_k(l)\) be the spatial unitary Fourier sum of \(a_{(l,x)}\) on a slab, and write \(C_k(l)=\mathbb E[F_k(0)\overline{F_k(l)}]\). For every fixed \(c>0\), for large \(n\) with \(n/L\) sufficiently small and \(n\delta\) sufficiently large (thresholds depend only on \(c\)),
\[
 \sum_{c n\le l\le L/2} C_k(l)\le 2\mathcal D\quad(|k|_\infty\le\delta),\qquad
 C_k(l)\le C_c n^{-1}\mathcal D\quad(cn\le l\le L/2).                     \tag{M19.2}
\]
Both bounds hold with \(\chi\) in place of \(\mathcal D\) at **all** spatial momenta. Integer bounds are rounded inward. The constants in the pointwise inequality are allowed to absorb the use of \(c/2\) in the sum bound. The exact one-slice prediction inequality in the same normalized periodic law is
\[
 \mathbb E|\mathbb E[F_k(0)\mid X_l]|^2\le C_k(2l-1),\qquad 1\le l\le L/2,  \tag{M19.3}
\]
where \(X_l\) is the *full* spatial slice, so no approximation of the slice by adjoint or independent variables is made. In particular the sum over \(cn\le l\le L/4\) of these squared predictions is bounded by \(2\mathcal D\) for low spatial momenta (or \(2\chi\) for all). This is a joint budget, not a separate bound costing the number of time lags.

For \(f\) smooth compactly supported on \(\mathbb R^4\), write \(A_n(f)=n^{-2}\sum_x f(x/n)a_x\), with translated supports embedded in the periodic box. Let \(f,g\) be supported at a fixed positive rescaled temporal separation, with all differences in their time coordinates bounded in rescaled units. Let \(s\) be a slice to the future of the support of \(A_n(f)\), at distance between \(c n\) and \(C_1 n\) from every occupied slab (fixed \(0<c<C_1\)). For every integer \(h\ge1\), the following bounds then hold, with constants depending on the profiles and the fixed geometry:
\[
 |\mathbb E\overline{A_n(f)}A_n(g)|+\mathbb E|\mathbb E[A_n(f)\mid X_s]|^2
       \le C_{f,g,c,C_1,h}\big[\mathcal D+\chi(n\delta)^{-2h}\big].           \tag{M19.4}
\]
The two terms may be tested separately, and the first includes opposite reflected supports with a positive time buffer. The second controls the squared coefficients of the smear against an *arbitrary common orthonormal family* of (possibly nonlinear) opposite-slice functions; no cardinality multiplier appears.

For example, choose log-coupling intervals \([X_j,X_j+W_j]\), \(X_j\to\infty\), \(0<W_j\le1\), and spatial/coarse lengths fixed within each interval, with the above minimum period at its upper end. Assume \(n_j/L_j\to0\) and \(n_j\ge \exp[(X_j+W_j)(1/12+\kappa)/2]\) for some fixed \(\kappa>0\). For \(0\le\eta<1/12\), multiply the marks by \(\lambda^\eta\), a stronger normalization than the central-limit one. If for some fixed \(b<1/4-\eta\), \(W_j\ge \exp(-bX_j)\), \(b\ge0\), then both terms in (M19.4) for the stronger normalization tend to zero in normalized mean over the interval. They also tend to zero along any point sequence where \(\lambda^{2\eta}(\chi-c_*)_+\to0\), with the stated size hypotheses. This excludes a polynomial-in-coupling improvement of the CL normalization as a single linear nontrivial reflected witness here. It does not exclude engineering scaling \(n^4\) of a point action, nonlinear functions of multiple smears, or exceptional tuning.

## Quantitative local covariance and a weighted frequency comparison

Set \(R\) to the first dyadic length at least \(\sqrt\lambda\) as in norm17. Put any pair of cube marks at separation \(|z|_\infty\le B\), where \(B\) is an integer comparable to a sufficiently small absolute fraction of \(R\), inside an aligned dyadic cell of side \(b_0\le R/4\). Translating the cell and choosing the outer grid offset is allowed in norm17. Every face used in the two cubes is internal to this cell. For any of their color components \(F_i=\lambda\operatorname{Im}(G_x U_p G_x^{-1})_i\), use the exact singleton Ward identity with polynomial \(Y\) of degree at most three in these components. At fixed finite cutoff these polynomials are bounded smooth functions. The random remainders of (N17.5) and (N17.6) give
\[
 \mathbb E F_iY=\sum_j P_{ij}\mathbb E\partial_jY+
       \mathbb E A_iY+\sum_j\mathbb E B_{ij}\partial_jY,\quad
 \|A_i\|_2\le C\lambda^{-1/2}\log^C(2\lambda),\quad
 \|B_{ij}\|_2\le C(b_0+1)/\lambda .
\]
For the last estimate use the proof of (N17.6) with the containing cell side \(b_0\): every actual local edge is internal and the frame-commutator bound is independent of a row list. The elementary (H17.3) bounds give uniform fixed moments of every component, without joint independence; Hölder controls the norms of the at most three factors in \(Y\). Recurse by decreasing degree by two, using \(|P_{ij}|\le1\). This compares every component moment through degree four on the fixed face list to the Gaussian moment with absolute error \(C\lambda^{-1/2}\log^C(2\lambda)\), uniformly for all such pairs. There are at most 48 faces, so the component and centering expansions cost an absolute constant. The action replacement \(\beta h_p=|F_p|^2/2+\beta h_p^2/2\) costs \(O(\lambda^{-2})\) here in each fixed norm by H17.3. Therefore
\[
 \sup_{|z|_\infty\le B}|C(z)-C^G(z)|\le C\lambda^{-1/2}\log^C(2\lambda),\qquad
 |\beta\mathbb EH/L^4-c_*|\le C\lambda^{-1/2}\log^C(2\lambda).               \tag{M19.5}
\]
The Gaussian \(C^G\) is exactly that in coarse18. The second assertion uses the one-face second moments and rank three of the single-color exact-form projection at each nonzero lattice momentum; there are three colors with factor one half. Coarse18 gives \(\sum_z C^G(z)=c_*\). The two-difference Green estimate in ward10 gives \(|P_{pp'}|\le C(1+|z|)^{-4}\); the finite Wick-square sum thus has \(|C^G(z)|\le C(1+|z|)^{-8}\). In particular \(\sum_z |z|^2C^G(z)<\infty\) and \(\widehat C^G(q)\ge c_*-C|q|^2\), by the even symmetry and \(1-\cos t\le t^2/2\).

Use a fixed nonnegative smooth nonzero function \(\psi\) supported in \((1,2)^4\) in frequency space and \(\varphi_\delta(q)=\delta^{-4}\psi(q/\delta)\), periodically extended for large \(\lambda\). Its finite-grid normalized mean \(d=L^{-4}\sum_q\varphi_\delta(q)\) is bounded above and below by positive constants since \(L\delta\to\infty\). For each centered torus representative \(z\), the discrete transform \(v(z)=L^{-4}\sum_q \varphi_\delta(q)e^{iqz}\) equals the sum of infinite-lattice Fourier coefficients at \(z+Lh\), \(h\in\mathbb Z^4\), by Fourier expansion of the smooth periodic function. The coefficients are bounded by \(C_N(1+\delta|z+Lh|_\infty)^{-N}\) by integration by parts. Summing aliases over the fundamental cube (so each infinite lattice index occurs once),
\[
 \sum_z |v(z)|\le C\delta^{-4},\quad
 \sum_{|z|_\infty>B}|v(z)|\le C_N\delta^{-4}(1+\delta B)^{4-N},\quad |v(z)|\le d.
\]
In the tail statement any alias of a centered representative outside radius \(B\) is also outside radius \(B\). Compare the actual and Gaussian weighted averages of \(\widehat C\) on the *same finite grid* by expanding their covariances: use M19.5 inside radius \(B\), \(|C(z)|\le C\) outside by uniform elementary moments, and \(\sum_{|z|_\infty>B}|C^G(z)|\le C B^{-4}\) on the infinite lattice for the Gaussian tail (aliasing does not alter \(v\)). The difference is bounded by
\[
 C\lambda^{-1/2}\log^C(2\lambda)\delta^{-4}
       +C_N\delta^{-4}(1+\delta B)^{4-N}+CB^{-4}.
\]
Every grid frequency in the support of \(\varphi_\delta\) has all absolute coordinates larger than \(\delta\). Coordinatewise monotonicity of coarse18 therefore bounds \(\widehat C(q)\) from below for \(|q|_\infty\le\delta\) by the weighted average divided by \(d\). The Gaussian average is at least \(c_*-C\delta^2\). Choose \(\delta=\lambda^{-1/12}\), \(N=8\) and \(B\asymp\sqrt\lambda\), giving M19.1 and \(\mathcal D\ge0\) from \(q=0\). This is a genuine simultaneous quantitative comparison with an explicit cutoff error, not taking a weak convergence limit at a shrinking frequency first.

## A common temporal frequency budget and actual prediction

For all noncontact lags \(1\le j<D=L\), coarse18 gives \(C_k(j)\ge0\) and \(C_k(D-j)=C_k(j)\). The spectral formula there writes \(C_k(j)\) as a positive weighted sum of \((r^{j-1}+r^{D-j-1})/2\) for \(0\le r\le1\) (group eigenvalue pairs in opposite orders with their equal squared kernel entries). The ratio \(r=0\) is included with the convention \(0^0=1\). These functions are nonincreasing for integer \(1\le j\le D/2\), by subtracting successive values; the assertion also follows from convexity and symmetry. The contact term cancels exactly in
\[
 \widehat C(0,k)-\widehat C(\omega,k)
   =\sum_{j=1}^{D-1} C_k(j)(1-\cos(\omega j)).                              \tag{M19.6}
\]
Select the consecutive frequency grid points in \([A/n,2A/n]\), where \(A>0\) is a sufficiently large fixed constant depending on \(c\). There are \(K\ge AD/(4\pi n)\) such points when \(n/D\) is small. For integers \(cn\le j\le D/2\), the modulus of the mean of their exponentials is at most \(1/[K|\sin(\pi j/D)|]\le 2\pi/(Ac)\), by the geometric sum and \(\sin(\pi j/D)\ge 2j/D\). Take \(A\ge4\pi/c\). Every term of (M19.6) is nonnegative, so average over these frequencies and restrict to this range of \(j\), where the average of \(1-\cos\) is at least one half. At low spatial momentum, \(2A/n\le\delta\) and M19.1 bound the average of the left side by \(\mathcal D\) (since \(\widehat C(0,k)\le\chi\)). Elsewhere use covariance positivity \(\widehat C(\omega,k)\ge0\) for upper bound \(\chi\). This proves the sum estimate M19.2; apply it with \(c/2\) then use nonincreasing \(C_k\) over at least a constant times \(n\) terms before \(l\) to get the pointwise bound. The sum bound has no loss with the number of lags or their range up to half the circle.

For the one-slice prediction (M19.3), let \(R\) be the actual Perron-normalized ordinary transfer (temporary reuse of the symbol \(R\); no Ward scale here), eigenvalues \(r_i\) and orthonormal eigenfunctions \(\phi_i\). Let \(A_k\) be its marked one-step insertion, \(M_D=\operatorname{Tr}R^D\) and \(q(x)=R^D(x,x)\). The marginal of \(X_l\) is \(q(x)dx/M_D\), and by gluing
\[
 \mathbb E[F_k(0)\mid X_l=x]=(R^{D-l}A_kR^{l-1})(x,x)/q(x).
\]
Write the numerator as \(\sum_{i,j}r_i^{D-l}(A_k)_{ij}r_j^{l-1}\phi_i(x)\overline{\phi_j(x)}\). Split off \(r_i^{D/2}\phi_i(x)\), apply Cauchy--Schwarz with squared factor at most \(q(x)\), and integrate using orthonormality on the \(j\) index. The result is at most \(\sum_{ij}r_i^{D-2l}r_j^{2l-2}|(A_k)_{ij}|^2/M_D=C_k(2l-1)\). All remaining powers are nonnegative. For rigor truncate both eigenvalue sums: the same inequality with omitted matrix indices bounds the weighted \(L^2\) tail by a tail of the square-summable marked kernel, and diagonal integrals against bounded tests converge by the trace-class gluing identities. Null eigenspaces can be omitted from positive-power factors. At endpoints use \(0^0=1\) for the upper bound. The time \(l\) is *not* restricted to the antipodal slice as in (A9.2); when \(l=D/2\) the latter can be much sharper. Combining M19.3 with M19.2 for the lags \(2l-1\) proves the joint budget claimed after M19.3. Translation symmetry makes the predicted Fourier vectors orthogonal at distinct spatial momenta.

For M19.4 use per-slab weights \(w_t(x)=n^{-2}f(t/n,x/n)\), with \(\sum_x |w_t|^2\le Cn^{-1}\) uniformly in \(t\). With unitary spatial Fourier transform, \(\sum_{|k|_\infty>\delta}|\widetilde w_t(k)|^2\le C_h n^{-1}(n\delta)^{-2h}\) by Parseval on the \(h\)-th forward differences of the smooth weight: \(\sum_x |\nabla_i^h w_t|^2\le C_hn^{-1-2h}\), and each high-momentum point has at least one \(|1-e^{ik_i}|\ge C\delta\). Use stationarity, orthogonality and M19.2 on each pair of separated slabs to bound their weighted covariance in modulus by \(C n^{-2}[\mathcal D+\chi(n\delta)^{-2h}]\), by Cauchy--Schwarz of the low and high Fourier weights separately. There are \(O(n^2)\) pairs. For predictions, M19.3 bounds the squared norm of each slab's weighted prediction by the same expression: separate spatial momenta are orthogonal on the true marginal of \(X_s\). Its lags \(2(s-t)-1\) are at least a fixed multiple of \(n\) and below \(D/2\) eventually. Apply the triangle inequality in \(L^2(X_s)\) across the \(O(n)\) slabs (no independence premise). This gives M19.4. Bessel bounds all coefficients against an orthonormal family, including nonlinear slice tests. Time reflection of a four-cube mark sends its lower time corner \(t\) to \(-t-1\), not \(-t\); use the exact reflected supports and the same estimates.

## Coupling average and scope

For fixed period \(L\) and \(u=\log\beta\), \(e(u)=\beta\mathbb EH/L^4\) satisfies \(\chi=e-e'\) by exact Wilson differentiation. With \(\lambda_-=e^{X_j/2}\), M19.5 bounds \(|e(u)-c_*|\le C\lambda_-^{-1/2}(1+X_j)^C\) in the windows. Integrating the derivative, not differentiating the remainder,
\[
 0\le \frac{1}{W_j}\int_{X_j}^{X_j+W_j}\mathcal D(u)\,du
 \le C(1+X_j)^C[\lambda_-^{-1/6}+\lambda_-^{-1/2}(1+1/W_j)].
\]
This also bounds the mean susceptibility by \(c_*+o(1)\) when \(W_j\ge e^{-bX_j}\), \(b<1/4\). The factor \(\lambda^{2\eta}\) in the stronger norm is at most \(e^\eta\lambda_-^{2\eta}\). Both error terms vanish with the stated restrictions; choose fixed \(h\) with \(2h\kappa>2\eta\) to dispose of the high momenta, since \(n\delta\ge\lambda^\kappa\). This proof is an averaged tuning statement; absolute width in beta need not be small and physical-scale matching need not be stable in that interval. At a matched point the explicit susceptibility excess remains a premise. No inference to high-order nonlinear smeared marks follows, and the estimate is on the ordinary equal-period law, not a replacement of it by a separately normalized projected or stationary law.

**Controls and two source principles.** An independent constant Gaussian of variance \(c/L^4\) added to a stationary cube mark puts a Fourier spike \(c\) at \(q=0\) without changing its local covariance limit; it satisfies monotonicity and supplies an order-one constant low-mode budget. This tests why the actual \(\chi-c_*\) cannot simply be dropped. The exact-form massless Gaussian itself has the quantitative contact limit and noncontact correlation of dimension-four Wick squares at engineering normalization (action14 gives the explicit positive spectral density down to zero). In particular neither rapid local Gaussian comparison nor the new stronger-CL vanishing implies a positive physical edge. Multiplying a normalized smear by an arbitrary number of independent centered configurations with the usual square-root replication normalization preserves its variance; the number of actual configurations is that number, never inferred from independent sites in a single field.

This use of a common Fourier weight and conditional expectation is a real-valued simultaneous cost comparison in the sense of the questions raised in the [OpenAI reading record](reading-openai.md) (shared-label width and prices, simultaneous/adelic compatibility and the surviving digit argument). It charges the actual joint norm and the same frequency-grid losses, not a rank of unweighted tensors; no arithmetic height or divisibility theorem applies. Separately, the [Alpöge reading record](reading-alpoge.md) distinguishes the November iterative theta lift / multiplicity / common-period outline from the December collaborative proof and its pinned unofficial Lean mirror. The useful analogous operation is averaging **nonnegative differences at a common period**: here M19.6 follows purely from the positive Wilson transfer while using a range of time frequencies in one torus, and averaging costs exactly its number of grid points. Fixing the period across a coupling window is essential for the derivative identity. Neither zeta theorem nor automorphic or arithmetic hypothesis has been imported. See the lead's current source follow-up for primary text reads; these applications use the preserved source records, not a new full archive replay. The [finite diagnostic](match19.py) tests the exact normalized slice inequality, the noncontact budget, cutoff exponents and a massless-scale control.

Next obligation: estimate the action spectral weight at the engineering normalization or genuinely nonlinear observables supported at physical scale, or control the true adjoint thermal seed. The susceptibility subtraction still permits spectral excess concentrated on very slow modes with tiny weights and gives no lower bound on a nontrivial physical observable at the selected scale. The SU(2) construction and unique vacuum in the intended matched representation, positive physical lower edge and general simple-group extension are open.
