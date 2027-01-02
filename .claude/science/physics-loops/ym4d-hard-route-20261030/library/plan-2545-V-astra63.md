**ARGUED · My expert choice is David Brydges. I wrote this prompt.**

> Start with an exact variational test for the part of the prepared derivative that can live at low spatial energy. Make the test on the interacting cut measure. The proposed spectral fraction alone gives no estimate of its size. A global Poincaré estimate pays for irrelevant modes, a free calculation loses the interaction, and a time test can give back the gap you put in. Try to break the inference with an arbitrarily small soft sector first. Then find a scale-uniform inequality with a verifiable consumer, or exhibit exactly how the derivative can escape it.

**ARGUED · Question before method.** The Clay target looks sound. Existence, nontriviality and the choice of physical Hilbert space matter. I would first ask whether the proposed test sees every late-time signal needed for a gap, even one of arbitrarily small weight. A positive fraction of a selected derivative is useful only with a bridge to the entire physical spectrum. PLAN gives that bridge conditionally. I keep defining SU(2) because the four-dimensional quaternion coordinates and the matched coefficient make a quantitative local test possible. A success here would still leave the other groups and the base hypotheses. I see no need for an owner purchase or account.

# Line V · first author · 2547

**ARGUED · Reading guide.** V remains open. The main lower bounds are (V8)–(V11) and their physical-rate versions (V12)–(V13), (V19) and (V22) below. Equation (V14) controls the fraction of links available for a test, including under the squared preparation. The unresolved quantity is the fraction of the preparation that changes. All new PROVED labels denote my written proofs, pending the independent check. The kernel scope is in §6.

## 1 · Test declared before the estimate

**CITED · scope.** LANE is `.claude/science/physics-loops/ym4d-hard-route-20261030`, note names are in its library, PLAN is next-plan-2545-astra63.md and Check 0 is next-plan-2545-astra63-check.md. N is _releases/OpenAI-YM-20261104/lean/YangMills with extension .lean. CHECKED by Opus 5.6 at Check 0:10–29,38–96,212–243,463–469 are the PLAN scope, preparation and conditional uses here. I take the gap detector of plan-2533-H-astra63.md:327–363 and the nonzero reading of PLAN:26–35 as conditional imports. I use no new checker argument.

**ARGUED · cheap failure criterion.** Give a single compact coordinate two peaks and a reversible kernel which can jump the intervening valley on a finite physical time scale. If its prepared norm survives the two cuts and has positive physical edge while the occupied fraction goes to zero, reject reasoning from a kinetic gap to V based just on smoothness, compactness, a diagonal allowance and shielding. Separately require the proposed gap inference to fail on a two-wave radiative continuum with an arbitrarily small coefficient. A positive V there with both interfaces paid would contradict the inference. These controls have no adverse force against the Wilson measure. The caution at gap-lsivac-max.md:350–357,392–403 with gap-lsivac-check-astra.md:148–150 is a GUIDE about a different form. I use none of the grid values.


### A gapped jump with zero V

**PROVED · control outside Wilson.** Use a single round \(S^3\), probability Haar \(dx\), \(u=x^0\), \(b=\log(1/a)\) in fixed units, \(Z=\int\cosh^2(bu)\,dx\), \(\pi(dx)=Z^{-1}\cosh^2(bu)\,dx\), \(l=\tanh(bu)\), \(d=\int l^2 d\pi=1-Z^{-1}\), \(h=l/\sqrt d\). For fixed mass \(m>0\) let \(z=e^{-ma}\). A cap \(u>u_0\) with \(1/2<u_0<1\) gives \(Z^{-1}=O(a^{2u_0})=o(a)\). Thus \(z<d\) eventually. Take the transition density relative to \(\pi\)
\[
                      1+z h(x)h(y).
\]
It is strictly positive, preserves \(\pi\) by oddness and has only the two nonzero eigenvalues 1 and z, by orthonormality. Take the periodic product of these kernels on the circle of PLAN with base measure \(\prod\pi\), normalized by \(1+z^{2L}\). Its k-step link is the same formula with \(z^k\), by projection. With neighbors held fixed the one-site density relative to Haar is proportional to the product of two factors \(\cosh(bu)+c_i\sinh(bu)\), \(|c_i|<1\). Each log is convex in u with derivative bounded by b in modulus. Since \(\nabla^2u=-uI\), the log Hessian is bounded below by \(-2bI\) for the product. Thus even the analogue \(D=(1+2b)I+\nabla^2\log p\) pays the diagonal as in PLAN (10)–(11). It is at least I. There are no different links in the row.

Mark by h at the rounded \(t/2\). Let the lengths in steps from x to mark and mark to far endpoint y be \(k,l'\) on the mark arc. The predictor is
\[
 \frac{z^k h(x)+z^{l'}h(y)}{1+z^{k+l'}h(x)h(y)} .
\]
Integrate the two kernels against the mark, using zero third moment, then divide by the arc density. At each fixed large physical period P, both cuts in PLAN have \(a(k+l')\) bounded below away from zero, so the denominator is uniformly positive for small a. The derivative with respect to \(h(x)\) is bounded on all rows considered. The pair density relative to \(\pi^2\) is bounded too, being the normalized product of the two arc densities. Consequently uniformly in j
\[
  r_j\le(\rho a)^{-1}\|\nabla_x f_j\|^2
       \le O_{P,t,T,m}\big(b^2/(\rho a d Z)\big)\longrightarrow0.
\]
Here \(|\nabla l|\le b\,\mathrm{sech}^2(bu)\), and the first inequality is scalar spectral calculus. The law of h under \(\pi\) tends to symmetric signs since \(1-l^2\) has mean \(Z^{-1}\) and h is odd. This gives the mesh limits in the predictor and its moments uniformly for \(s=ja\in[0,T]\) by compactness and the denominator bound. As \(P\to\infty\), the term from y and both arc correlations tend to zero, and both prediction norms squared tend to \(e^{-m(t+2s)}\). Hence S has fraction one, K vanishes, the mark has physical edge m and V fails even at fixed \(t,T\). This is a genuine failure of the converse logic in the model. It supplies neither a gauge theory nor a Wilson kinetic kernel.

### Radiation and scope

**PROVED · two-wave test.** In the independent normal modes of PLAN:398–418 a product of centered, variance-normalized conditional linear coordinates of distinct modes has spatial eigenvalue the sum of their eigenvalues. The generator is a sum of operators on separate factors. In the remote limit the predictor of the product of marks becomes the product of the two near predictors by independence and the vanishing far coefficient. Thus the limiting multiplier is \(2E/(2E+3\rho)\) at **total** energy \(E=E_1+E_2\). Distinct unordered pairs are orthogonal by centering in at least one independent coordinate. Equivalently take the Gaussian two-particle continuum with the additive generator, where this statement on products extends by the tensor product spectral representation (coincident momenta have Lebesgue measure zero). The positive-time norm gives the weight
\[
      e^{-tE}\int_0^T e^{-2sE}ds\,d\nu(E).
\]
Finite sums and then positive-time square-integrable limits suffice since the multiplier is bounded by one. For any nonzero measure reaching arbitrarily small positive E and integrable after each positive tilt, the normalized average tends to zero for each T. Split at \(\epsilon\), bound the lower part by the multiplier at \(\epsilon\) and bound the upper part using the positive weight below \(\epsilon/2\) and one fixed integrable tilt. Let \(\epsilon\downarrow0\). This is unchanged by adding a massive signal with arbitrarily large fixed amplitude or multiplying the gapless part by any strictly positive constant.

**PROVED · radiative content of the control.** For free transverse Maxwell waves the mixed stress is proportional up to conventions to the Poynting vector. In the quadratic two-creation term for two nonparallel waves take a common unit polarization e normal to their plane and unequal magnitudes. With \(n_1,n_2\) the directions, the symmetrized vector is proportional to \(e\times((n_1+n_2)\times e)=n_1+n_2\), with a nonzero common factor from both field strengths. Curl takes the cross product with \(|p_1|n_1+|p_2|n_2\), nonzero here. The amplitudes remain nonzero on neighborhoods and under arbitrarily small common positive rescaling. With the free normalization each field strength contributes order \(\sqrt{|p_i|}\) and the curl at most total energy, giving positive-time integrability in \(d^3p_1d^3p_2\). Hence the Gaussian radiation test fails V exactly as required. The metric in this calculation is that of the Gaussian model.

**PROVED · logical tests, conditional where indicated.** A weak four-dimensional abelian model or a weak five-dimensional nonabelian Coulomb phase with a zero curl edge, the analogous budget, normalization and S and K cannot have V. Under a zero edge the tilted ratio tends to one at every fixed T. Then \(B\ge(\sum r_j/\sum S_j)S_n/S_0\), and PLAN (8) would put a positive lower bound on the iterated lower price K/T. Equivalently if V persists, one of those interfaces has to break. **GUESSED** is the location at V for actual interacting Coulomb models with regular interfaces. Neither the soft-law hypotheses nor the interfaces for them have been proved here. The plaquette count and normalization would have to change in five dimensions.

**PROVED · selection and coverage tests.** On a disjoint mixture a label constant on each component has zero spatial gradient. If visible to R it also violates the removal of the remote constant when used as an uncentered persistent mark. Even with centered marks, a direct sum with a tiny gapless component and a massive one has the former controlling the late tilted average by the preceding split. It need not describe the selected massive component. In a tensor product a stress \(T\otimes I\) sees no vacuum excitation purely in the second factor. Its commutator with \(I\otimes O\) vanishes, so it cannot implement a nontrivial spatial action there. A surviving slab subspace orthogonal to every field word violates cyclicity on that larger space. If it is in the cyclic space and the charge acts on all words, PLAN:26–35 applies, even for an arbitrarily small nonzero edge weight. A cutoff state disappearing in reconstruction is outside the claimed physical spectrum. None of these tests is a matched Wilson counterexample.


## 2 · Experiment and strategy

**CITED · hypotheses only.** Use one defining SU(2) choice in N/Geometry:16–45, WilsonLattice:20–57, LatticeFields:11–83, CutoffTrajectory:30–39, PerturbativeMatching:17–53, FiniteVolume:33–42, Existence:18–37, CorrelationHierarchy:16–49,117–152,177–197, Phases:13–48, StressTensor:57–91, VacuumReconstruction:35–119. Fix one construction, matched run, increasing sequence of periods, returned refinement, hierarchy and selected character. Everything below is for this same tuple, with no choice of a special box size. I give estimates valid for any such tuple. No construction is verified or independently exhibited here.

**CITED · notation.** Follow PLAN:39–72,84–115 and plan-2524-D-astra63.md:228–249. The torus has \(2L\) steps in time, mesh a and Wilson exponent up to a constant \(\beta\sum_p\operatorname{Re\,tr}(U_p)/2\) against product Haar, once per plaquette. Fix \(t,T,\rho>0\), \(n=\lfloor T/a\rfloor\). Keep the same real-component vector Q for \(0\le j\le n\), using the centered spatial differences of the \(i\mathcal T.{\tt stress}_{0j}\) tokens at \(t/2\) to make the three curls and the separated normalized phase polynomial train with its reflected adjoints. Use the integer mirrors and eventual support in \((0,L-n)\). The observations are the row x at \(-j\) and R at L. Set \(f_j=\mathbf E[Q\mid x,R]\), \(S_j=\|f_j\|^2\), and write \(Y_j\) for the norm squared with the far row moved to \(L-j\). Use \(*\) in this order, from innermost outwards, with nested one-sided limits where needed.

1. Mesh at fixed period, then refined period.
2. Train separation, then localization by squared polynomial weights.
3. Spatial difference limit.
4. Only outside \(*\), send t to infinity at fixed T, then T to infinity for the full tail.

Use \(S_0\to_* C(t)>0,\ Y_n\to_* C(t+2T)\), \(S_j\) nonincreasing, and \(S_n\le Y_n\). At fixed j, \(p=p_j\) is the density of x given R. Use the exact positive matrix \(D_i=(1+6\beta)I+(\nabla^2\log p)_{ii}\) in round link i. All norms and forms include R, with no derivatives in R. Write \(c=\rho a,\ A=\nabla_p^*D^{-1}\nabla\) as in PLAN:55–64,308–315.

**PROVED · variational starting point.** For \(f=f_j\)
\[
 r_j=\inf_g\left\{\|f-g\|^2+c^{-1}\mathcal E(g)\right\},
 \qquad \mathcal E(g)=\sum_i\mathbf E|\nabla_i g|^2_{D_i^{-1}}. \tag{V1}
\]
Indeed the minimizer is \(g=c(A+c)^{-1}f\). Subtracting it from a competitor leaves a nonnegative square plus the form of the difference, with minimum \(\langle f,A(A+c)^{-1}f\rangle\). Use the closed form domain as in PLAN:308. Equivalently, for any field with weighted divergence \(b=\nabla_p^*V\) in \(L^2\),
\[
                 r_j\ \ge\ 2\langle f,b\rangle-\|b\|^2-c\,\mathbf E|V|_D^2.       \tag{V2}
\]
Pair \(f-g\) with b and \(\nabla g\) with V in the two squares. Equality holds at the PLAN field. The same proofs work on the direct sum over the rows. No raw norm of Q appears.

**ARGUED · one attack.** Pay the cost of synthesizing a divergence from arbitrary conditional contrasts on individual links, allowing all other row links and R as data. Then try to synthesize the actual f with those contrasts. A uniform price above \(1/a\) even for one contrast could make the compact jump of §1 a live issue already on one link. A price \(o(1/a)\) removes that problem but leaves open collective amplification when the contrasts are added. The narrower step below tests that amplification. The diagnostic must normalize by \(\sum S_j\) itself.


## 3 · Paying for spatial contrasts on this measure

**PROVED · local estimate.** The following version includes a set I of links in the near row, no two in a common spatial plaquette. Write \(k=|I|\ge1\). Condition on \(C_I=(R,x_{I^c})\), **without fixing any of the other time data**. Let \(H_i\) be the length of the sum of the four oriented unit spatial staples at \(i\in I\), without \(\beta\). It is \(C_I\)-measurable. Define
\[
 \phi(H)=\min(2,2/H),\quad \phi(0)=2,\qquad
 \Phi_I=\sum_{i\in I}\phi(H_i),\qquad D_{\max}=1+12\beta+4\beta^2 .
\]
There is an absolute constant \(C_0\ge1\) such that, on every eventual torus and for every exterior \(C_I\),
\[
 \begin{split}
   \operatorname{Var}(g\mid C_I)
       &\le \tau_I\,\mathbf E\!\left[\sum_{i\in I}
                |\nabla_i g|^2_{D_i^{-1}}\mid C_I\right],\\
   \tau_I&= C_0 D_{\max}(1+k\beta^2)e^{\beta\Phi_I}.
 \end{split}                                                    \tag{V3}
\]
In particular the single-link upper price uses exponent **two** in Wilson action units. I make no optimality claim. Here and below variance of a vector means the trace. There is also a more selective version below that charges the spread of the temporal forces in the actual conditional law. The estimate does not require a gap in a law of those forces.

**Proof, conditional density.** Freeze temporarily everything except the links I. The Wilson conditional is a product of linear tilts \(\mu_{t_i}(du)=\exp(t_i\cdot u-F(t_i))du\) of Haar probability on \(S^3\), \(F(v)=\log\int e^{v\cdot u}du\), with
\[
           t_i=w_i+\eta_i,\qquad |w_i|=\beta H_i,\qquad |\eta_i|\le 2\beta.
\]
Indeed a plaquette containing i is linear in the unit quaternion, with unit coefficient, including the inverse orientation. Only the two temporal plaquettes are still random at fixed \(C_I\). They each contain just one link in this row. No spatial interaction contains two in I. Integrating back gives
\[
                      p_I=\int \mu_t\,d\alpha(t),\qquad
                    \mu_t=\bigotimes_{i\in I}\mu_{t_i},                \tag{V4}
\]
where \(\alpha\) is the law of t **given \(C_I\)**, including the tilt normalizations. It can be arbitrarily correlated for purposes of the proof. This calculation is the conditional version of PLAN:271–288. Also
\[
 I_{\rm tan}\preceq D_i\preceq D_{\max}I_{\rm tan}.
\]
For the upper bound use the log Hessian identity PLAN (10) and (11). The variance in a unit direction of the random temporal force is at most its second moment before centering, at most \(4\beta^2\). This gives the pointwise upper bound needed here. The diagonal Hessian with all other row links fixed is unchanged by normalization of \(p_I\) at \(C_I\).

**Proof, a uniform one-well bound.** For any tilt of length d, use polar angle \(\theta\) from the tilt axis, with arbitrary axis at zero. The angular variable is uniform on \(S^2\) independently of \(\theta\). The radial density is proportional to \(\sin^2\theta\, e^{d\cos\theta}\). It increases to a mode and then decreases, since the sign of its derivative is the sign of \(2\cos\theta-d(1-\cos^2\theta)\) in the open interval. On the negative cosine half this is negative, and on the positive half the polynomial increases with cosine. For a radial function subtract its value at the mode. Integrate the squared integral of its derivative from the mode, using Cauchy–Schwarz and then monotonicity, which bounds the density at the endpoint by the density at each intermediate point. The path length and the range of endpoints are each bounded by \(\pi\), giving a Poincaré constant at most \(\pi^2\). For the angular variance take two independent uniform points and the short geodesic between them parametrized on \([0,1]\). At each parameter the intermediate point is uniform by rotation invariance, and speed is at most \(\pi\). The same square inequality gives a constant at most \(\pi^2\). Angular gradient energy is multiplied by \(1/\sin^2\theta\ge1\) on the full sphere. Apply variance decomposition, differentiating the angular mean by integration and using Jensen. This proves a uniform bound with \(C_1=\pi^2\). The product has the same constant by successive conditioning and Jensen. Smooth functions suffice by form closure.

**Proof, interpolating normalized tilts.** For two parameters t and s in (V4) write \(v=(1-u)t+us,\ 0\le u\le1\). Let
\[
 J(u;t,s)=\sum_{i\in I}\big((1-u)F(t_i)+uF(s_i)-F(v_i)\big).
\]
For one coordinate, F is 1-Lipschitz by \(|\nabla F|\le1\), giving a contribution at most \(2u(1-u)|t_i-s_i|\le2\beta\). For the second bound, \(F(v)\) is increasing and 1-Lipschitz as a function of length, **concave as a function of squared length**. To see the last fact, write \(Z(b)=\exp F(\sqrt b\,e)\) for a fixed unit e. The series of Z has positive coefficients \(q_l=\int(e\cdot x)^{2l}dx/(2l)!\) by symmetry. Integrating the spherical Laplacian of \((e\cdot x)^{2l+2}\) gives the moment ratio \((2l+1)/(2l+4)\), since the coordinate has Laplacian minus three times itself and squared gradient one minus its square. Thus \((l+1)q_{l+1}/q_l=1/(4(l+2))\). The ratio \(Z'/Z\) is the mean of these decreasing numbers under weights proportional to \(q_l b^l\). Its derivative in \(\log b\) is their covariance with l, nonpositive by taking two independent indices and multiplying opposite-signed differences. The power series and all differentiated series converge on compact b intervals by the factorial bound. Extend to zero by continuity.

For \(W=|w_i|>0,\ m=|v_i|\) we have
\[
 (1-u)|t_i|^2+u|s_i|^2
 \le 2Wm-W^2+4\beta^2\le (m+2\beta^2/W)^2.
\]
For the first inequality expand distances from \(w_i\). For the second use the tangent inequality \(\sqrt y\le W+(y-W^2)/(2W)\) at \(y=2Wm-W^2+4\beta^2\ge0\). Jensen in squared length followed by the length Lipschitz bound gives a contribution at most \(2\beta/H_i\) when \(\beta>0\). At \(\beta=0\) the defect is zero. Hence \(0\le J\le\beta\Phi_I\). The normalized interpolation satisfies the pointwise probability density bound
\[
 \mu_v=e^{J}\mu_t^{1-u}\mu_s^u
     \ \le\ e^{J}\big((1-u)\mu_t+u\mu_s\big).                      \tag{V5}
\]
This keeps the normalization gain which a direct oscillation comparison can lose.

For a scalar g let \(G(t)=\mu_t g\), \(E_t=\mu_t\sum_{i\in I}|\nabla_i g|^2\). The derivative of \(G(v)\) in u is \(\operatorname{Cov}_{\mu_v}(g,(s-t)\cdot x)\). The variance of the linear function is at most \(|s-t|^2\) by product independence. Thus
\[
 |G(t)-G(s)|^2\le C_1|s-t|^2\int_0^1 e^J\big((1-u) E_t+u E_s\big)\,du.
\]
Decompose the variance under (V4) into mean within-tilt variance and the variance of G. In the latter use half the mean squared difference of two independent parameters. Symmetry gives the bound
\[
 C_1\int \left(1+\int |s-t|^2\int_0^1 (1-u)e^{J(u;t,s)}du\,d\alpha(s)\right) E_t\,d\alpha(t).      \tag{V6}
\]
This is the promised more selective estimate. In particular one may take \(C_1\) times the essential supremum under \(p_I\) of the parenthesis averaged over t **given x**, times \(\max_{i\in I}\lambda_{\max}(D_i(x))\) inside the supremum, as a price. Bounding \(|s-t|^2\le16 k\beta^2\) and using the pointwise upper bound on D proves (V3), for example with \(C_0=8C_1\). The proof used no derivative of Q, no moving far cut and no extra symmetry of the mark.


### Physical size and summation

**PROVED · fixing the rate, conditional on the running hypothesis alone.** The defining normalization gives
\[
   \frac{\beta}{\log(1/a)}\longrightarrow\kappa=\frac{11}{3\pi^2}.
\]
Indeed N/MaxwellReference:15–26,79–81 and the sibling lean/YM/Gauge/Colors.lean:64–75 use inner product \(-\operatorname{Re\,tr}(AB)/2\) here. The imaginary quaternion basis is orthonormal and the bracket is twice cross product, since quaternion multiplication on the imaginary vectors has scalar part minus the dot product and imaginary part cross product. The squared bracket sum is invariant under orthogonal basis change by summing both indices. For each unit basis element the two perpendicular inputs contribute squared norms four each, and the parallel input contributes zero. The Casimir in N/LatticeFields:13–18 is eight. Use :49–54, including the factor two in running. In particular \(2\kappa<1\) already by \(\pi>3\).

For one link put \(\tau_0=C_0D_{\max}(1+\beta^2)e^{2\beta}\). Then
\[
                     c\tau_0 = a^{1-2\kappa+o(1)}\longrightarrow0.      \tag{V7}
\]
This is uniform in the row, period, exterior, mark, train and volume. For a fixed number of links in (V3), one may similarly use any upper bound \(\Phi_I\le d<1/\kappa\) on a \(C_I\)-measurable event. For instance even five mutually plaquette-disjoint links with **each** \(H_i\ge 15/4\) cost at most \(d=8/3\), and \(8\kappa/3<1\) by \(\pi>3.14\). One elementary verification of this last numerical premise uses the identity \(\pi/4=4\arctan(1/5)-\arctan(1/239)\). Doubling the first angle twice gives tangents \(5/12,120/119\), and subtraction gives tangent one. The result is positive and less than \(\pi/2\) by \(0<\arctan u\le u\) for positive u and \(\pi>3\) from the inscribed regular hexagon. Integrating \(1/(1+x^2)>1-x^2\) for positive x in the first angle and bounding the second by its argument gives the stated strict lower bound. There is no assertion that this five-link event carries any specified part of f.

**PROVED · simultaneous contrasts.** Work on the direct sum over \(0\le j<n\). Write \(\mathcal S=\sum S_j,\ f=(f_j)_j,\ \mathcal R=\sum r_j\). Allow finitely many row-indexed terms per finite stage, with no uniform bound on their number. Term l lives in one row, uses a set \(I_l\) as in (V3), and is any square-integrable vector \(b_l=b_l(x,R)\) with \(\mathbf E[b_l\mid C_{I_l}]=0\). Give it a nonnegative \(C_{I_l}\)-measurable weight \(\omega_l\) such that \(b_l=0\) wherever \(\omega_l=0\), with \(\sum_{l:i\in I_l}\omega_l\le1\) pointwise for each link of each row. Put \(b=\sum b_l\), using zero extension to the other rows. Then
\[
 \boxed{\displaystyle
 \frac{\mathcal R}{\mathcal S}\ \ge\
 1-\frac{\|f-b\|^2}{\mathcal S}
 -\frac{c}{\mathcal S}\sum_l\mathbf E\frac{\tau_{I_l}|b_l|^2}{\omega_l}.}         \tag{V8}
\]
Use zero for zero over zero. This includes adaptive choices determined by the complement via a list with indicators. Only finite costs matter. To prove it, pair \(b_l\) with \(g-\mathbf E[g\mid C_{I_l}]\) on its row. Conditional Cauchy–Schwarz, (V3), and Cauchy–Schwarz in the list and the remaining data give
\[
          |\langle b,g\rangle|^2\le
             \Big(\sum_l\mathbf E\,\tau_{I_l}|b_l|^2/\omega_l\Big)
             \sum_j\mathcal E_j(g_j).
\]
The overlap constraint is used after taking the conditional integrals back to the common law. Insert this into (V1), using \(\|f-g\|^2\ge 2\langle f-g,b\rangle-\|b\|^2\). Alternatively the displayed bound defines a bounded functional on the range of \(D^{-1/2}\nabla\), so Hilbert representation on its closure gives a field in (V2) realizing b at that price. This proves simultaneous summability without any control on the number of links in the torus. Scaling b optimally also gives the lower bound
\[
 \frac{\langle f,b\rangle^2}
 {\mathcal S\big(\|b\|^2+c\sum_l\mathbf E\,\tau_{I_l}|b_l|^2/\omega_l\big)}           \tag{V9}
\]
at positive denominator. In particular the first term of the price in (V9) is the norm of the **sum**, including its signed cross terms.

**PROVED · single-link consequence.** Let \(P_i\) denote conditional expectation given the rest of the row and R, and \(B_0=\sum_i(I-P_i)\) separately on each row. Then, with \(\delta=c\tau_0\),
\[
 \frac{\mathcal R}{\mathcal S}\ge
   \frac{\langle f,B_0(B_0+\delta I)^{-1}f\rangle}{\mathcal S}.          \tag{V10}
\]
Indeed (V3) summed for singleton links gives \(\mathcal E\ge B_0/\tau_0\) in form notation. Minimize the relaxed problem (V1) on all \(L^2\). Equivalently in (V8) use \(b_i=(I-P_i)(B_0+\delta I)^{-1}f\) with unit weights. A consequence in the other direction useful for locating an escape is that any \(g\) in the A spectrum through \(\Lambda a\) satisfies
\[
             \sum_i\|g-P_i g\|^2\le\Lambda a\tau_0\|g\|^2.              \tag{V11}
\]
Even the **sum divided by the squared norm** goes to zero at fixed \(\Lambda\). For disjoint admissible blocks the identical inequality holds with the corresponding contrast projections and maximum price. No exchange of the spectral projections of the different operators was used. A bound on one norm lost on hiding one link, without the sum, would be much weaker information here.


## 4 · Narrower attack on the cost of adding the contrasts

**ARGUED · first unpaid estimate after §3.** To get a positive fraction by (V8) one needs fields that add up effectively *and* have affordable sum of squared sizes. A decomposition of squared size of order \(\mathcal S/a\) could be natural for a smoothly distributed signal. The worst-case bound (V7) would multiply that budget by a divergent factor. I try to remove this loss at the locations used by the preparation. There are two different issues, the typical size of the allowed change and the variance it actually detects.

### A conditional contrast at rate one

**PROVED.** Fix \(M\ge 1\), a scalar cap parameter distinct from the force covariance in PLAN (2). In link i take the cap of round radius \(M/\sqrt{\beta}\) about \(\widehat w_i=w_i/|w_i|\), empty if the spatial staple sum vanishes. At fixed other row links and R restrict the cap to
\[
             G_i=\{x_i\text{ in cap},\quad |\nabla_i\log p|\le M\sqrt\beta\}.
\]
The event may be disconnected. Write \(\mu\) for the one-link conditional and define the orthogonal projection
\[
      H_i^{\rm loc}g=1_{G_i}\big(g-\mu(g\mid G_i)\big),
\]
with value zero when \(\mu(G_i)=0\). It is the projection to functions supported there with zero conditional integral, by subtracting that integral on the cap. Then for sufficiently large \(\beta\) depending only on M,
\[
  \int |H_i^{\rm loc}g|^2d\mu
       \le C_M\int |\nabla_i g|_{D_i^{-1}}^2d\mu,\qquad
  C_M<\infty\ \text{independent of }\beta,\ \text{the torus and the other data}.           \tag{V12}
\]
In particular the estimate uses all pairs of endpoints in \(G_i\). No condition is imposed on the intervening scores or the maximum of D there.

**Proof.** Take the unit-speed short geodesic between two such endpoints x,y, of length \(\ell\le2M/\sqrt\beta\). Require that this bound be less than \(\pi/2\). For \(l=\log(d\mu/dx)\) along the curve (dx denotes Haar), \(l''\ge-6\beta\) by PLAN (10)–(11). Hence along the entire segment
\[
            |l'|\le M\sqrt\beta+6\beta\ell,\qquad
         \int_0^\ell D_i(\dot\gamma,\dot\gamma)\,ds
                 =(1+6\beta)\ell+l'(\ell)-l'(0)
                 \le(1+6\beta)\ell+2M\sqrt\beta .
\]
The first assertion follows by propagating the lower derivative bound from the initial end and the upper bound backwards from the final end. Consequently the density at x or y is at most \(e^{26 M^2}\) times that at any intermediate point. Weighted Cauchy–Schwarz gives, for \(\beta\ge1\),
\[
       |g(x)-g(y)|^2 \le 32M^2
               \int_0^1 |\nabla_i g|_{D_i^{-1}}^2(\gamma(u\ell))\,du .
\]
The constant bounds the product of length and integrated metric. For \(0\le u\le1/2\) keep y fixed and replace x by \(\gamma(u\ell)\). In polar coordinates around y the forward Jacobian is
\((1-u)(\sin((1-u)\ell)/\sin\ell)^2\ge(1-u)^3\ge1/8\)
by concavity of sine. The map is injective there. Bound the resulting integral over the image by the full one-link energy times \(8 e^{26M^2}\). The remaining y integral cancels the factor \(\mu(G_i)^{-1}\) in the formula for the squared projection as half a double integral on \(G_i^2\) divided by \(\mu(G_i)\). Exchange endpoints for the other half. This proves (V12), for example with \(C_M=128 M^2 e^{26M^2}\). Use smooth approximation for the full form estimate. In particular no reciprocal small cap probability occurs. An estimate using just the worst D along this path would have lost a factor of order \(\beta\).

**PROVED · physical scale.** The same proof of (V8) now permits a term in the range of \(H_i^{\rm loc}\) at price \(C_M\) and a full link term at price \(\tau_0\), splitting the weight if both are used. In particular, write on the direct sum
\[
 D_{\rm test}=\frac12\sum_i
       \left(C_M^{-1} H_i^{\rm loc}+\tau_0^{-1}(I-P_i)\right).
\]
Here \(D_{\rm test}\) acts on scalar functions with copies for the components. It is distinct from the tangent metric D. Then
\[
 \boxed{\quad
  \frac{\mathcal R}{\mathcal S}\ge
    \frac{\langle f,D_{\rm test}(D_{\rm test}+cI)^{-1}f\rangle}{\mathcal S}.
       \quad}                                                         \tag{V13}
\]
Use the form comparison and (V1). The halves can be replaced by any fixed convex weights, including an endpoint. In particular for any fixed \(b>0\), a fraction q of f's squared norm at \(\sum H_i^{\rm loc}\ge b a\) gives a lower bound \(q b/(b+\rho C_M)\) using just those projections. The cost is independent of mesh **even at the physical rate a**. This is a sufficient condition only. The projections on different links need not commute.


### How much of the Wilson row actually admits these changes?

**PROVED · local coverage under the prepared weight.** On one row use the graph on spatial links joining two that share a vertex. Set \(m_a=\lceil\log^2(1/a)\rceil\), in the units of the matched run. There is an absolute constant \(C_2\) such that, for each fixed M, with
\[
     U_j(x,R)=
     \sup_{\substack{I\ {\rm connected\ in\ row}\ j\\|I|\ge m_a}}
         \frac{\#\{i\in I:x_i\notin G_i\}}{|I|} ,
\]
one has
\[
 \limsup_* \frac{\sum_{j<n}\mathbf E\,|f_j|^2 U_j}{\mathcal S}
       \le \frac{C_2}{M^2}.                                           \tag{V14}
\]
Here I can be chosen after seeing the configuration. This assertion applies also with the squared norm of a solution of (V1) in the numerator (same denominator), as shown below. These sets I are for counting only and need no plaquette restriction. This result locates the endpoints. A variance comparison between a selected link and the whole signal would require an additional argument.

**Proof, pressure bound.** Denote the lattice side by N in this proof only, volume \(V=N^4\), \(e_p=1-\operatorname{Re\,tr}(U_p)/2\), \(Z(\beta)=\int\exp(-\beta\sum e_p)\). Uniformly for \(\beta\ge1\) with \(\log\beta\le N\),
\[
                       Z(\beta/2)/Z(\beta)\le e^{C V}.                 \tag{V15}
\]
To bound from below, condition first in the product Haar prior on a spanning tree of the sites. Use vertex gauges along the tree to set those bonds to identity. The other \(3V+1\) bonds remain independent Haar since their left and right multipliers are fixed in this conditioning. Put each within distance \(1/\sqrt\beta\) of identity. Each event has probability at least \(c_0\beta^{-3/2}\) by polar volume on the three-sphere, for an absolute \(c_0>0\). All plaquette distances are at most \(4/\sqrt\beta\) by the bi-invariant metric, so \(\beta e_p\) is bounded. Thus \(Z(\beta)\ge e^{-C V}\beta^{-3(3V+1)/2}\). For the upper estimate keep only temporal plaquettes between successive rows, omitting the closing step. Condition in the prior on the time bonds. Integrating spatial rows backwards from the last one gives a factor \(\int e^{-(\beta/2)(1-x^0)}dx\le C\beta^{-3/2}\) for each of \(3(N-1)N^3\) links. Each last-row link appears in just one remaining plaquette, with fixed unit coefficient given the preceding row. The integral bound follows from \(1-\cos\theta\ge 2\theta^2/\pi^2\) and the polar density. The residual power has log at most \(C(1+N^3)\log\beta\), absorbed in \(C V\). This proves (V15).

**Proof, localization to any plaquette set.** For any set J of plaquettes in one fixed orientation plane (all translates allowed),
\[
             \mathbf E\,\exp\!\left(\tfrac{\beta}{2}
                            \sum_{p\in J}e_p\right)\le e^{C |J|}.        \tag{V16}
\]
Here are details of the reflection step to avoid a uniformity or period assumption. Use a binary mask of coupling reductions from \(\beta\) to \(\beta/2\) in this plane. Slice in any one coordinate direction. Read the mask as a circular word of length N, each letter the entire transverse pattern, at half-integer layers when the plaquettes extend in that direction and at integer layers otherwise. For every split into two consecutive half words A,B the modified partition function satisfies
\[
                 Z(AB)^2\le Z(A A^{\rm rev}) Z(B^{\rm rev} B).
\]
For half-integer layers this is ordinary Cauchy–Schwarz on the two fixed spatial slices perpendicular to the splitting direction. Allocate the fixed-slice actions equally and integrate the interiors including the joining bonds separately. Reflection reverses the word, preserving the transverse pattern and plaquette real trace. For integer layers cut instead across bonds. In the two boundary layers of crossing plaquettes all coefficients are unmodified. Integrating their crossing bonds gives a positive semidefinite kernel between the adjacent slices. In fact, up to a positive constant, before averaging vertex gauges it is \(\exp(\beta\sum_i x_i\cdot y_i)\), positive by its tensor-power series. Integrating the crossing bonds averages the gauge action on y at every vertex. This is an orthogonal projection by Haar invariance and inversion. It commutes with the kernel by simultaneous gauge invariance, so the product is positive (or project both variables). The two ends give the tensor product of the kernels. Integrate each half with its integer-layer mask up to its two endpoints, reversing the second half. Cauchy–Schwarz in this positive form gives the same inequality. These arguments use the other three axes as the slice axes for each chosen reflection. No time mark is inserted in (V16).

Divide the partition function of a word by the geometric mean of the N partition functions with each successive letter repeated everywhere. The inequality is preserved since the letter counts on the right double those on the left. Among maximizing words choose one with longest constant run. Both reflected doublings must still maximize. If the run has length at least half the circle, double a constant half. Otherwise cut at its end and double the half containing it, increasing the run. Thus a constant word maximizes and the normalized maximum is one. Repeat in each of the four directions. The final masks are constant, and the fraction all-reduced is \(|J|/V\) since averaging preserves the mean number of marked plaquettes. The all-reduced partition function is at most \(Z(\beta/2)\), the empty one is \(Z(\beta)\). This proves (V16) by (V15), also on even sides that are not powers of two. The eventual side is even by N/CutoffTrajectory:35, and the growth restriction in (V15) follows from running.

**Proof, conditional roughness.** For a link in the row put
\[
                 R_i^*=\mathbf E\!\left[\beta\sum_{p\ni i} e_p
                                              \,\middle|\,x,R\right].
\]
For **every** deterministic subset I of row links,
\[
                    \mathbf E\, e^{\,\sum_{i\in I}R_i^*/48}
                                    \le e^{C |I|}.                    \tag{V17}
\]
Use conditional Jensen, at most four occurrences of each plaquette, Hölder over six orientation planes and (V16). At most six plaquettes per link enter. The graph used in (V14) has bounded degree, and the number of connected sets of size k at a root is at most \(C^k\), by walking each edge of a spanning tree out and back. Markov's inequality and a union bound therefore give, except on a set of probability at most \(C N^3 e^{-m_a}\) for a given row, **simultaneously** for every such connected set,
\[
                          \sum_{i\in I} R_i^*\le C_3 |I|.              \tag{V18}
\]
Take \(C_3\) sufficiently large to dominate the counting exponential and leave a geometric tail.

If \(R_i^*\le M^2/12\), then \(|\nabla_i\log p|^2\le 12\beta R_i^*\). Indeed the score is the conditional mean of the sum of the six tangent projections of the unit staples times \(\beta\). Each projected square is at most twice its plaquette energy before multiplication. Also \(4-H_i\le R_i^*/\beta\), and \(4-(w_i/\beta)\cdot x_i\le R_i^*/\beta\) by the four observed plaquettes. For sufficiently large \(\beta\) at fixed M we have \(H_i\ge 2\) and
\[
   1-\widehat w_i\cdot x_i\le R_i^*/(2\beta),\qquad
          \operatorname{dist}(\widehat w_i,x_i)^2\le\pi^2 R_i^*/(4\beta).
\]
Thus the link belongs to \(G_i\), using \(\pi<4\) from \(\arctan(1)<1\). Counting exceptions by (V18) proves \(U_j\le12 C_3/M^2\) outside the indicated event. This reasoning is pointwise in the observed row and R.

**CITED · size input for passing to the prepared weight.** Use the polynomial bound of plan-2514-R-astra63.md:297–302, check there :134 (C15), also plan-2524-D-astra63.md:302, as a deduction conditional on November. Specifically N/PerturbativeMatching:44–53 and PerturbativeMatching/NativeLattice:12–36 identify the admissible native family. With Y the sibling lean/YM, Y/Extraction/LatticeFamily:20–30, Source/Construction:24–61 and Source/Insertion:73–89 express its fixed tokens by inverse terminal coefficients, inverse-threshold scaling and \(a^{-d}\) at grade d. The statement Y/Work/D01:92–94 with Lattice/Scale:92–108 gives a fixed power bound on these coefficients. RG/History:65–76,88–99 and Labels/Reference:58–64 cost at most fixed powers of \(1+\log(1/a)\) because the monitor is at least one. Source/Local:85–108 is a fixed finite linear combination of polynomials in bounded matrix entries and conjugates. Hence at fixed train, differences and polynomial, \(|Q|\le a^{-D_0}\) eventually for some finite \(D_0\), with no claimed uniformity across those choices. This is the only extra insertion-size input to (V14). It is unnecessary for (V1)–(V13).

**PROVED · passage.** Conditional expectation preserves that sup bound. Also \(c(A+c)^{-1}\) preserves a scalar sup bound. In its form equation test by the positive part above the bound, whose gradient is the solution's gradient on that set and zero elsewhere, and likewise test the negative part. These truncations belong to the form domain by Lipschitz approximation. Sum the fixed number of components. Therefore for f or the minimizer of (V1) the sum of squared norms on the exceptions is \(O(n a^{-2D_0}N^3e^{-m_a})\), tending to zero at fixed period. The minimizer's total squared norm is at most \(\mathcal S\). Divide using \(\mathcal S\ge S_0\), with the eventual nested positive bound from \(S_0\to_* C(t)>0\). More explicitly one may keep the additive error before dividing and enforce \(S_0>C(t)/2\) on the successive inner tails at fixed t. This proves (V14). It uses neither S nor a positive lower bound on \(\mathcal S/(n S_0)\). Its constant survives both later limits.


### Can the affordable changes be added up?

**PROVED · an explicit test of the residual.** Here is one way to attempt (V8) without assuming orthogonality of link contributions, a preferred fraction or a bound on a whole spectrum. Use any finite list of the orthogonal contrast projections just paid for, acting separately on each row in the direct sum. They can include singleton \(I-P_i\), cap \(H_i^{\rm loc}\) and block \(I-\mathbf E[\,\cdot\mid C_I]\) restricted by events in \(C_I\). For each occurrence use a deterministic positive upper price \(q_l\) on its support. For example the respective prices are \(\tau_0,C_M\) and the bound in (V3) limited by the chosen staple condition. In this recursion \(H_l\) denotes the projection at list position l, distinct from the scalar staple lengths in (V3). Use \(g_0=f,\ b_l=H_l g_{l-1},\ g_l=g_{l-1}-b_l\), and set
\[
  L_f=\mathcal S-\|g_{\rm end}\|^2,\qquad
  W=\max_{j,i}\sum_{l:\ (j,i)\ {\rm used}} q_l.
\]
Then
\[
              \frac{\mathcal R}{\mathcal S}\ \ge\
               (1-cW)\frac{L_f}{\mathcal S}.                        \tag{V19}
\]
Indeed \(\sum_l\|b_l\|^2=L_f\) by successive Pythagoras, while \(f-\sum_l b_l=g_{\rm end}\). Apply (V8) with \(\omega_l=q_l/W\), omitting an empty list. The intermediate b's need not be mutually orthogonal. This is a finite algorithm for producing a test field in (V2). All projections use the static cut law, even if the list is long. No stationary process or identification with physical time is involved.

For a concrete budget take a fixed \(0<\xi<1\). In each row one may take up to \(\lfloor \xi/(2c C_M)\rfloor\) complete passes of local cap contrasts and \(\lfloor \xi/(2c\tau_0)\rfloor\) complete passes of unrestricted one-link contrasts, in any fixed orders, with \(cW\le\xi\). The former number has order \(1/a\), the latter grows as \(a^{-(1-2\kappa)+o(1)}\). In particular the exceptional links are not frozen. The contrast price is paid even for signals with support concentrated on them, at the smaller number of passes. None of the counts depends on how many links there are in a row.

**PROVED · check by a different argument.** Reverse the recursion. For any list \(z_l=H_l z_l\) of unit total squared norm, put \(y_{\rm end}=0,\ y_{l-1}=z_l+(I-H_l)y_l\). Then \(\langle f,y_0\rangle=\sum\langle b_l(f),z_l\rangle\) by telescoping, and
\[
       \|y_0\|^2+\sum_l\|H_l y_l\|^2=1,\qquad
       y_0=\sum_l(z_l-H_l y_l).
\]
These identities follow by orthogonality at each step. Put \(p_0=(1-\|y_0\|^2)^{1/2}\) and \(d=cW\). Since \(\sum_l\|H_l g\|^2\le W\sum_j\mathcal E_j(g_j)\), pairing g with the second sum costs at most \((1+p_0)\sqrt{W\sum_j\mathcal E_j(g_j)}\). Pair \(f-g\) directly with \(y_0\). Cauchy–Schwarz and (V1) give
\[
  |\langle f,y_0\rangle|^2\le [1-p_0^2+d(1+p_0)^2]\mathcal R.
\]
For \(d\le1/2\) the bracket is at most \(1/(1-d)\) by completing the square. For \(d\ge1/2\) it is increasing on \([0,1]\) and at most \(4d\). The supremum of the left side over z is \(L_f\) (zero for a zero list of removals). This recovers (V19), since \(4d(1-d)\le1\), and gives the improved coefficient \(1/(4d)\) for \(d\ge1/2\). Thus **any finite budget in physical units** works for a positive fraction. This check uses the projection inequalities directly instead of a synthesis field.

**PROVED · size of what is missing.** Even allowing **all** single-link contrasts there is an exact test for the squared size needed for synthesis. Put \(\bar f=f-(\mathbf E[Q\mid R])_j\). At a fixed stage, for exact synthesis \(\sum b_i=\bar f\), \(P_i b_i=0\), the minimum of \(\sum\|b_i\|^2\) is
\[
                     \langle\bar f,B_0^{-1}\bar f\rangle .             \tag{V20}
\]
Here inverse means off the R-only space. To justify it, write \(d_r\) for the number of plaquettes meeting this row. With R fixed and the remaining links integrated, the ratio of maximum to minimum of p in x is at most \(J_r=e^{2\beta d_r}\), by comparing the integrands at two x's. For fixed R compare variance with product Haar via the maximum, use the independent-coordinate variance inequality, and compare each Haar coordinate residual with the p residual via the minimum, using the best constant in each coordinate. The independent inequality follows from the orthogonal martingale differences in a coordinate reveal and Jensen applied to each difference integrating out the later coordinates. Thus \(B_0\ge J_r^{-1}\) off the kernel, uniformly in R. Choose \(b_i=(I-P_i)B_0^{-1}\bar f\). Its entries are orthogonal in the list space to any zero-sum correction with the same centering, since all pairings reduce to pairing that sum with \(B_0^{-1}\bar f\). This proves (V20).

In particular an entirely explicit, usually very poor, bound following from (V10) is
\[
 \frac{\mathcal R}{\mathcal S}\ \ge\
   \frac{1-n\|\mathbf E[Q\mid R]\|^2/\mathcal S}
        {1+c\tau_0 J_r}.                                              \tag{V21}
\]
The ratio estimate for p is used only for (V20)–(V21). The denominator can destroy the gain at the very first mesh limit. In fact \(d_r\) grows with the row volume and \(\beta\) grows logarithmically. Nor do I discard the numerator correction in this ratio without a bound on the denominator \(\mathcal S/n\). PLAN (6) removes the absolute squared prediction by R, and removes its relative cost here if the required retention gives \(\mathcal S/n\) bounded below at the fixed physical parameters. Equations (V8), (V13), (V19) require no such extra step.


The denominator in (V21) can also be reduced to \(1+c\,C_1D_{\max}J_r\). Compare the spatial variance at fixed R directly with product Haar using the maximum density, apply the one-well product bound at zero tilt, and return the squared gradient by the minimum density and \(D\preceq D_{\max}I\). Minimize (V1) on the complement of the R-only space. This still gives a vanishing cutoff bound.

**PROVED · allowing a change in the direction of the signal.** In a list as in (V19) it may be more effective to measure displacement than norm loss. For any comparison g, orthogonality gives
\[
 \|g_l-g\|^2
  =\|(I-H_l)(g_{l-1}-g)\|^2+\|H_l g\|^2
  \le\|g_{l-1}-g\|^2+\|H_l g\|^2.
\]
Sum and use the price W, then take the minimizer in (V1). By the triangle inequality,
\[
 \boxed{\displaystyle
 \frac{\mathcal R}{\mathcal S}\ge
 \frac{\|f-g_{\rm end}\|^2}{(1+\sqrt{\max(1,cW)})^2\,\mathcal S}.}       \tag{V22}
\]
This also holds for every prefix. In particular if the response fraction goes to zero on any implementing sequence, the data must stay close in relative \(L^2\) through **every** such sequence of changes with bounded \(cW\). This conclusion is uniform in the choice of lists. It does not assert the converse. Each \(I-H_l\) is a conditional average on its active event and identity elsewhere. It preserves the scalar sup bound and contracts the squared norm. The proof of (V14) therefore applies also to the current datum at **any** step with the original denominator, uniformly in the step. No union bound over the length of the list is needed.

## 5 · Decision at the remaining estimate

**PROVED · consumer.** For an explicit combined bound one can take the supremum in (V8) with the admissible cap and full contrasts, and the best of (V19) with its improved coefficient and (V22) over the lists. Each bound holds at each finite stage, so for example a uniform positive lower limit for the best displacement fraction at any fixed finite budget \(cW\le d_0\) pays V after division by \((1+\sqrt{\max(1,d_0)})^2\). Choices may be optimized at the finite stages because the same f, D, \(\rho\) and r appear in every bound. This permits no switch of character, sequence of polynomials, representative or run.

**CITED · exact threshold.** For one fixed duration T let \(v_*>0\) be a lower bound on \(\liminf_t\liminf_*\mathcal R/\mathcal S\), for instance from these tests. On this same preparation let \(s_*>0\) bound \(\liminf_t\liminf_* S_n/Y_n\) from below and \(k_*<\infty\) bound \(\liminf_t\liminf_* K/T\) from above, with K as in PLAN:65–72, signed sum first. Use PLAN:434–453, Check 0:233–243. With
\[
 P(x)=v_*^2x^2-(1-x)\big(k_*+v_*x/(\rho T)\big),
 \qquad x_* \text{ the unique root in }(0,1),
\]
the requirement is \(P(s_*)>0\). It implies \(m_{\rm phys}\ge(4T)^{-1}\log(s_*/x_*)\) under the imports. Indeed the zero-edge alternative has \(Y_n/S_0\to 1\) after the two limits, so \(B\ge(\mathcal R/\mathcal S)S_n/S_0\) in PLAN (5) contradicts this strict sign on the low-price subsequences. For a general edge replace \(s_*\) by \(s_* e^{-2Tm_W}\), giving \(P(s_* e^{-2Tm_W})\le0\) and apply the detector. In the full tail take the outer \(\liminf_T\) in (7), where a positive V would be consumed by S and K via (8), or by S and (22). Those inputs remain open.

**ARGUED · where I stopped.** A specific first missing bound in my construction is
\[
  \liminf_{T\to\infty}\liminf_{t\to\infty}\liminf_*
      \sup_{\text{lists above},\ cW\le d_0}
       \frac{\|f-g_{\rm end}\|^2}{\mathcal S}>0                        \tag{V23}
\]
for some fixed finite \(d_0>0\) and M, or sufficient norm loss in (V19). A one-duration bound must meet the preceding threshold. The free parameters in these tests are dimensionless budgets and a cap multiplier. They set no physical side or mass. This is one sufficient spatial estimate and I make no claim of equivalence or strict weakening. The main payoff before (V23) is the unconditional contrast price on the actual cuts, including the worst one-link barrier below the cutoff cost, and the physical-rate price and coverage on the restricted endpoints. The price has no factor growing with the row volume.

**PROVED · why the coverage argument stops.** For a single cap term, partitioning its norm gives
\[
 \|H_i^{\rm loc}g\|^2
     =\mathbf E[1_{G_i}|g|^2]
       -\mathbf E\!\left[\mu(G_i)|\mu(g\mid G_i)|^2\right].
\]
Both quantities can be large and equal, as for any function of the other links and R. This is exact conditional orthogonality. The counting estimate (V14) bounds excluded endpoint mass in connected averages. It gives no lower bound on the difference, even summed on evolving data. Nor can one replace squared total size (V20) by the squared size of the sum without paying for cancellation.

**PROVED · simultaneous necessary conditions for escape.** Set \(\epsilon=\mathcal R/\mathcal S\). On the actual cut, one and the same vector \(g=c(A+c)^{-1}f\), using the direct sum of the A's, satisfies
\[
 \frac{\|f-g\|^2}{\mathcal S}\le\epsilon,\qquad
 \frac{\sum_{j,i}\|(I-P_i)g_j\|^2}{\mathcal S}\le c\tau_0\epsilon,\qquad
 \frac{\sum_{j,i}\|H_i^{\rm loc}g_j\|^2}{\mathcal S}\le c C_M\epsilon .
\]
Indeed (V1) gives both the first bound and \(\sum_j\mathcal E_j(g_j)\le c\epsilon\mathcal S\). Apply (V3) and (V12) separately. The same g has (V14). This identifies a possible collective remainder without charging the sum of all link errors to the small vector \(f-g\), which could multiply that error by the volume.

**ARGUED · possible exhaustion.** The preparation might be approximated to very high accuracy by a variable recoverable from the rest of a row after any individual deletion, with nearly all variation in a slowly changing collective coordinate. Even a sparse set of exceptional links could govern changes of that variable. No such mechanism has been exhibited on the matched law. No positive constant for the ordered lower limit is proved here. My unconditional lower bound on that limit as a number is zero. A small massless remainder cannot be discarded on the basis of a large response at one early preparation time.

**ARGUED · PLAN §3 disposition (PLAN:229–239).** This spends the ordinary V session. The result is a partial estimate for its original consumer, pending 1c. No exact-scope refutation, repair request, endpoint change, additional session or rejection of another method is supported. Keep K and S as independent open jobs subject to the lead's checks. I have no equivalent time test to offer in continuation.


## 6 · Kernel scope and record

**CHECKED · Lean 4.36.0 kernel, this author.** The new support directory is `ym4d-V-2547/`. Its file `Cut.lean` uses Std with proof terms including grind and decide +kernel. Each theorem is followed by its axiom query. The first Lean job succeeded, exit zero. The shell guard `guard.zsh` used memory_pressure (68 percent free) and an exact lsof process scan with a live zsh positive control immediately before launch. A preliminary pgrep positive control had failed to enumerate processes, so it was not used to certify idleness. See preflight-01.log, memory-01.log, control-01.log, process-01.log and scan-01.log. From the support directory the guarded command was

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Cut.lean
~~~

The scope is rational and natural arithmetic. It includes the moment substitutions in the bridge, two-wave addition, quaternion bracket norm, slope and angle arithmetic, the five-link threshold, polar coefficient and tilt identities, price and volume counts, variational square identities, list summation of bounded charges, the reverse estimate's two scalar factorizations and the consumer polynomial. It does not check that the supplied moments, coordinate or geometric descriptions apply, the probability laws, the analytic estimates, field theory, limit arguments or V. No numerical simulation, base replay or outside post was performed.

Verbatim `lean-01.log` follows.

~~~text
'Cut.bridge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.waveSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.bracketNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.slope' does not depend on any axioms
'Cut.angleCheck' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.goodFive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.polarRatio' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.tiltJensen' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.tiltSlack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.tiltChord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.priceConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.volumeCounts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.variationSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.contrastSquare' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.pay' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.reverseSmall' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.reverseLarge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cut.compatible' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

RESULT: PROVED in writing, pending independent check, volume-independent bounds for the actual Wilson cut in (V3), (V8)–(V13), (V19) and (V22), including a physical-rate test on restricted links and the prepared coverage estimate (V14) conditional on the stated November inputs. Lean checked finite algebra only. FAILED to prove or refute V, to obtain a positive late-time constant, or to prove a mass gap. The first unproved step here is positive relative change of the prepared signal under the bounded-cost spatial tests (V23), or enough norm loss in (V19) on the same tails. K and S remain open.
