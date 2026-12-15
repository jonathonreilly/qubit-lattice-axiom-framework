OpenAI gpt-6.3-astra (launch label per FINISH 2466), persistent (Codex persistent mode), not an audit

# What the cube test would prove

**CHECKED by the present run.** All three entries of `src/SHA256SUMS` match. Line references B refer to the unrefereed, previously unchecked `src/build.md`, SHA-256 `2ce0ef6088afe1bac6b57c647e949bfb5bfea3f6a06f8f60eac8e6c7f39f77d8`. A verdict on an implication does not certify its hypotheses.

**PROVED below, conditional on the stated data.** There is a way of avoiding the entire change of vacuum and boundary condition in B §§500–524, 665–676 for the ordinary cube test. In fact one can put the gap with the rate (2566) on the **original** selected matched Wightman theory, on a suitable subsequence. Key points are to extend the tail estimate to every *fixed* aspect ratio, propagate exterior powers of arbitrarily high fixed order back on the lattice, and test all reflected words. No control of a changing number of zero modes in Wightman reconstruction is needed on this route.

## The two kinds of input

**CITED, declarations CHECKED by this run.** N denotes the [November source at the requested commit](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean), Y its YangMills directory. The local copy is in `dl/november/src/lean`. The release manifest verified (log `scratch/november-manifest.log`). I read statements and proof entry points, did not build the release, and use its theorem as a citation.

* **M (matching).** Fix a compact matrix group with nonabelian simple Lie algebra (Y/Geometry.lean 25–45). Use **one** Wilson construction and MatchedRun from N/Comparators/Matching/Solution.lean 8–12, Y/WilsonProof/Construction.lean 26–103, Y/PerturbativeMatching.lean 17–59. Its mesh denominators and supplied integer periods strictly increase. The coupling can depend on **both** indices. Prescribed labels are continuous gauge invariant finite stencils, translated covariantly, with a fixed microscopic reflected adjoint. Separated moments converge first on the prescribed torus at fixed physical period as the mesh goes to zero, then on a subsequence of any increasing period sequence to the unselected table. This includes point returns under grid approximation. See Y/WilsonLattice.lean 20–77, LatticeFields.lean 49–83, FiniteVolume.lean 33–42, VolumeLimit.lean 9–16, Existence.lean 18–46, CorrelationHierarchy.lean 11–22,117–143.
* **M continued.** The unselected table is a full-support probability mixture with continuous character readings. Each phase has a cyclic Wightman realization with the same adjoints, translations trivial on labels, positive joint spectrum, strongly continuous Poincaré action and unique invariant vacuum. The joint tempered boundary values and strictly ordered imaginary-time values are related by a holomorphic tube with polynomial bounds. All physical labels are reached. See Y/VacuumReconstruction.lean 14–31,89–149 and Wightman.lean 84–100,125–204,213–277. The selected sector has the nonzero centered trace test (Y/CorrelationHierarchy.lean 145–197). The Ward stress, filtered fields, OPE and matching of the **same** theory are retained (Y/Existence.lean 27–37, VacuumReconstruction.lean 50–87, FreeFields.lean 20–56,99–110, ShortDistance.lean 12–20,97–108, PerturbativeMatching/{Reference.lean 11–45, GraphCoefficients.lean 15–49, Correlations.lean 28–71, OperatorProducts.lean 17–70}).
* **T (thermal data).** At the *unchanged* bare couplings of M one can take the common ordered representative B 18022–18026. The time powers at any one transverse section all refer to one transfer. One takes mesh limits at fixed tuning period, then an outer limit through unbounded tuning periods, for the **auxiliary** physical rectangles, kept fixed during both limits. Convergence can equivalently be on an ordered subfilter, so any finite open requirements on the limit hold for cofinally many tuning periods, at arbitrarily fine meshes at each. Thermodynamic subtractions are made at the same cutoff and coupling. I require finite normalized counts locally above a lower length, with the compactness and crossing justified below. In fact it suffices that there be a uniform normalized count at one shorter time on one cube in this order. Which physical lengths are in range matters for the quantitative onset. The thermal clause on auxiliary shapes is **not** a field in MatchedRun.

**CITED and ARGUED, scope.** [Jaffe–Witten, §§3–4, pp. 5–6 including footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=5) require nontriviality, positive **finite** mass and the gauge theory identification, for **every** compact simple group. They allow renormalization mixing of filtered fields. In particular an \(SU(2)\) proof alone would be one group. A lower bound just for a finite-volume singlet, a stress channel, or a theory of unspecified labels would not suffice. My direct implication retains M, including the specified perturbative reference and the invariant on-shell free jet description of its ultraviolet field spaces. Use for the Clay problem presumes the identification of this prescription with the intended gauge invariant local observables and perturbative singularities. I have not independently validated the graph evaluator against textbook perturbation theory. The argument needs no uniqueness across all limits, confinement or isolated particle shell.


## The thermal reduction

**PROVED • \(Z\), limits, §672.** At cutoff \(a\), on the untwisted rectangle use probability Haar per link and
\[
 Z_a=\int\exp[-\beta_{N,p}\sum_{\square}(1-\operatorname{ReTr}U_\square/d)]\,dU
     =\operatorname{Tr}T_{\bf L}^{\,t/a}.
\]
Here \(d\) is the representation dimension. Cutting in time gives the kernel with half spatial weights at each end, a tensor product of the time-plaquette convolutions, and averaging over site gauges. The convolution function is positive definite by expanding the exponential of the sum of a character and its conjugate (products are tensor characters). The gauge projection commutes with the convolutions and spatial weights. This gives a positive compact operator by sandwiching with the half weights, with positive top eigenvalue and trace formula by gluing. The kernel is continuous and strictly positive, so the cutoff top is simple (taking absolute values strictly improves an eigenfunction with nonconstant phase). Coordinate permutations preserve the integral. Compare B 7024–7033, 7265–7275, 10557–10572. B 7269 uses \(F=\log Z\), whereas B 39676–39685 uses \(F\) for a **mass**. Put
\[
 E_i=-a^{-1}\log(\lambda_i/\lambda_1),\quad M(t;{\bf L})=\sum_i e^{-tE_i},\quad E_1=0.
\]
Pad missing indices by infinity. In (2567) take limits of the ratios or use limiting \(M\), or the symmetric \(F\) below. No finite nonzero limit of the raw integrals is implied. Multiplication by \(e^{ct}\) cancels exactly, a constant multiplicative degeneracy does not. Round the first time and take its exact double and triple before cancellation.

Here are details of compactness, including a shortcut around much of B §§74–80 **when one count is supplied**. On fixing two spectators, write
\[
 \log Z(x;y)-\ell xy=xk(y)+g(x;y),\qquad g=\log M ,
\]
where \(\ell\) is the infimum of \(\log Z/(xy)\). Lengths in this proof are physical or all in lattice units. The density decreases in either length by monotonicity of power norms. The limiting log per time is convex in \(y\) by crossed log convexity, so \(k\) is nonnegative, convex and decreasing since \(k(y)/y\downarrow0\). For \(w\ge y>x\),
\[
 (y-x)k(x)\le g(x;y),\qquad g(x;w)\le \frac{w}{y-x}g(x;y).
\]
Indeed cross the first decomposition for the first inequality, then use \(g(x;w)\le w k(x)+g(y;x)\) and \(yk(x)+g(y;x)\le g(x;y)+xk(x)\). Thus a bound on \(M(q;u^3)\), \(q<u\), bounds \(\log M(q;{\bf L})\) by \(C L_1L_2L_3\) for \(L_i\ge u\), by three applications with changed spectators. Grid rounding with a fixed strict separation is harmless. Increasing one side \(x\ge u\) to infinity drops the four-volume log density by \(g(x;{\bf L})/(x\prod L_i)\le C/x\). This proves the required versions of (541)–(543) for large lengths. Uniformity even at infinite endpoints follows by first moving to arbitrarily large finite lengths. B 8998–9047 is another route, starting from fixed rectangle bounds.

Subtract the all-open density at this cutoff. Denote limiting excess densities with \(j\) finite periods by \(p_j\), \(p_0=0\) in this notation. They are nonnegative and decrease in each length. Opening a length after the limit agrees with opening it before by the \(C/x\) bound. With \(V=\prod L_i\),
\[
 F(t,{\bf L})=e^{tV p_4(t,{\bf L})}
 =e^{t\beta({\bf L})}M(t;{\bf L})=\sum_i e^{t\alpha_i({\bf L})},\quad
 \beta=Vp_3,\quad\alpha_i=\beta-E_i .
\]
The limiting \(\beta\) here is unrelated to the bare coupling. The log after subtraction is separately convex and locally bounded, hence equicontinuous on interior compact rectangles by secants, also for open-face logarithms per open volume by taking limits. Interpolate the grid separately, take a common dense-set extraction and extend. At fixed earlier time \(t'<t\) the ordered weights are bounded by \(M(t')/i\), so the tail at \(t\) converges uniformly to zero. The positive list at \(t\) is unique from its integer power sums by moments of \(\sum w_i\delta_{w_i}\) on \([0,1]\). This proves compact convergence and continuity of ordered weights with multiplicities, even along varying sections. The same argument works twice for ordered limits or on a refining subfilter. Derivatives in time exist by earlier-time domination and all partials of \(\log F\) are continuous by bracketing with secants. These are precisely the assertions needed at B 39692–39700. With just one count one can take any lower spatial threshold above \(u\), and time above that threshold, hence test on a sufficiently late ray. For the rate starting at the specified \(s_0\) use the data on the stated range \(s_0/8>Q\).

At fixed \(B,C\), \(k(y)=\beta(y,B,C)-yBCp_2(B,C)\). This is (654), B 10707–10712. On the projected pair of B 37913–37935 the same argument uses the *two-axis* infimum, a common positive crossed trace and (1016). In fact \(g(q;u)\le\log B_1\) bounds \(k(q)\le \log B_1/(u-q)\) and the subtracted log at \((q,u)\). Increasing either variable adds at most its increment times \(k(q)\). This suffices for the same compactness argument on \(x,y>q\), \(\max(x,y)>u\), using time \(>u\) for the lists. Crossing now gives \(g(t;L)=Lk(t)-t k(L)+g(L;t)\), and \(g(t;L)/L\to k(t)\) since \(g(L;t)\) decreases in time. The last monotonicity in (2433) is proved next. An ordinary projection is unnecessary. A magnetic application additionally requires the positive crossing and twist-cost inputs, not a substitution of magnetic values for ordinary ones.


**PROVED • motion of individual levels, B 16651–16759, 26662–26700.** This is a material constraint on a crossed trace. Here is a verification that also avoids the polynomial cluster approximation in B 16684. Take \(t>t_0,\ y>v\) inside the two-axis range, \(t_0\) sufficiently large. Put
\[
 D_i(y;v)=k(v)-k(y)+E_i(y),\qquad
 U(t,y)=e^{-yk(t_0)}\sum_i e^{-tD_i(y;v)} .
\]
This is bounded down to the corner, since the subtracted expression decreases separately. With the other variable real, the same bound holds in each right half-plane by the two positive sums. In log coordinates \(t=t_0+e^u,y=v+e^w\), multiply by the entire Gaussian centered at arbitrary real \(u_0,w_0\), \(e^{-(u-u_0)^2-(w-w_0)^2}\). Shifting the Fourier integral in the variable of larger frequency alone gives a uniform bound \(C_\delta e^{-(\pi/2-\delta)\max(|\xi|,|\zeta|)}\) for its transform. The Gaussian kills the ends. Fourier inversion, division and uniqueness give a joint holomorphic extension, bounded on \(|\arg(t-t_0)|+|\arg(y-v)|\le\pi/2-2\delta\) by taking centers at the log real parts.

Fix complex \(\operatorname{Re}\sigma>t_0\). In \(S_\sigma=\{|\arg(z-v)|<\pi/2-|\arg(\sigma-t_0)|\}\) define
\[
 {\cal P}_\sigma(w,z)=\exp\left[-\sum_{l\ge1}e^{zk(t_0)}U(l\sigma,z)w^l/l\right],\qquad |w|<1 .
\]
The coefficients in the exponent before division by \(l\) are locally uniformly bounded since the angles for \(l\sigma\) only decrease. The function has no zero there. The Taylor coefficients in \(w\) are locally \(O(2^j)\), and on real compact intervals are bounded by \(C^j/j!\), since there the function is \(\prod_i(1-w e^{-\sigma D_i})\). This factorial saving to a fixed positive power propagates to any compact subset of the sector. Indeed use the maximum principle on the log modulus in a half disk with positive harmonic measure of an interior subinterval of its diameter, then a finite chain of overlapping disks and the three-circles inequality, using the local exponential bounds on larger disks. Thus the Taylor series is entire in \(w\), locally uniformly in \(z\).

For real \(\sigma>t_0\) isolate any real zero at a real \(y\) in a small circle. The power sums of the enclosed zeros are holomorphic nearby by integrating \(w^j\partial_w\log{\cal P}_\sigma\) on the circle, hence give a monic analytic polynomial by Newton's identities. Its roots are real for real parameters and admit local analytic branches. To see this, split distinct clusters by the same contours, center a coincident cluster, and use that the sum of centered squares is either identically zero or vanishes to even order \(2l\). In the latter case each real centered root is \(O(|z-y|^l)\), so the coefficient of codegree \(j\) is divisible by \((z-y)^{jl}\). Dividing the roots by \((z-y)^l\) now gives at least two distinct roots at the center by the nonzero rescaled sum of squares and zero mean, and induction finishes. Local logarithms give analytic branches \(D_i\).

For *every* complex \(\sigma\) as above the identity \({\cal P}_\sigma(e^{\sigma D_i(z)},z)=0\) extends from the real interval to the intersection of the branch disk and \(S_\sigma\) by convexity of this intersection. Hence \(\operatorname{Re}(\sigma D_i(z))\ge0\). Sending \(\sigma=t_0+R e^{i\theta}\) to infinity at the two limiting allowed angles gives \(|\arg D_i(z)|\le|\arg(z-v)|\) when nonzero. At \(z=y+ih\) this yields \(|(y-v)D_i'(y)|\le D_i(y)\), also at a real zero by nonnegativity. Integrate on ordered pieces (analytic crossings are locally finite apart from identical branches). For \(v<y\le z,\ R=(z-v)/(y-v)\),
\[
                 R^{-1}D_i(y;v)\le D_i(z;v)\le R D_i(y;v).       \tag{1}
\]
A finite position cannot disappear at an interior endpoint by continuity and this bound. Use right limits for endpoint \(v\). This proves (1017) with the sign in (2556).

Put \(X'=v+(T/u)(X-v)\) for \(T\ge u\) in the heat range. Summing (1) gives \(g(T;X')\le g(u;X)+Tk(v)\). Divide by \(X\) and send \(X\to\infty\). Thus \(T k(T)\le u k(u)\). For ordinary \(p_j\), divide by \(BC\), open zero, one or two spectators using the previous uniform estimate and telescope the increments at \(s\) from \(p_0\) to \(p_3\). Each increment is \(O(s^{-2})\) by comparison to a fixed earlier length. In particular \(A(s)=s\beta(s^3)=O(s^2)\). The constant here need not be universal.


**PROVED • locking the band, B 39500–39526, 39702–39720, 39846–39918.** Put \(y_i=sE_i(s^3),\ x_i=e^{-y_i/8},\ m_j=\sum x_i^j,\ a=m_2/m_3\). The defect on the left in (2567) is exactly
\[
 {\cal D}=\frac{m_1}{m_2}\min_c\sum_i x_i(1-cx_i)^2
         =\frac{m_1}{m_2}\sum_i x_i(1-a x_i)^2.                    \tag{2}
\]
Both prefactor and minimizer are at least one. The ground term gives \(a-1\le\sqrt\epsilon\). Thus with \(r_s=\#\{x_i>1/2\}\),
\[
 \sum_{i>r_s}x_i\le C\epsilon,\quad
 \max_{i\le r_s}y_i\le C\sqrt\epsilon,\quad
 \sum_{i\le r_s}(y_i-\bar y)^2\le C\epsilon.                       \tag{3}
\]
Indeed on the upper part compare the logs with \(8\log a\), then minimize squared distance at the mean. The lower part is separated from the zero of \(1-ax\). No level can equal \(1/2\).

First suppose the test holds on the whole ray. Continuity locks \(r_s=r\). With \(G(s)=\log F(s,s^3)\), \(b=A-\bar y\), factor out the mean exponential in the first \(r\) terms and Taylor expand. The first-order centered sum vanishes. The tail, including one logarithmic time derivative, costs \(O(\epsilon)\) by \((1+y)e^{-y}\lesssim e^{-y/8}\). Symmetry gives
\[
 G=\log r+b+O(\epsilon/r),\qquad \dot G=4b+O(\epsilon/r)
\]
where dot means differentiation in log side. Integrate the derivative of \(s^{-4}(G-\log r)\) to infinity, where this quantity is zero by (543). Thus \(|b|\le C\epsilon/r\), \(A\le C\sqrt\epsilon\), and \(\sum_{i\le r}(s\alpha_i)^2\le C\epsilon\). This last bound uses \(r b^2\), not \(r A^2\).

For samples alone take \(h=(\log 2)/N\). In \(s\le u\le e^h s\), changing one length at a time with \(v=s/2\) in (1) gives
\[
 |y_i(u)-y_i(s)|\le Ch(y_i(s)+A(s/2)).
\]
Indeed \(R=1+O(h)\), \(0\le k(v)\le C A(s/2)/s\) by \(p_3\) monotonicity and the volume bound, and the variation of \(k\) is \(O(h k(v))\) by convexity with earlier point \(v\). Sum over the three changes and rescale time. Let \(B=\sqrt\epsilon+hA(s/2)\). The old first \(r_s\) have \(y_i(u)\le CB\). If both endpoints pass, new upper positions have \(y_i(s)\le CB\) by reversing this inequality for small \(h\). Either way (3) bounds the number changing sides by \(C\epsilon e^{ChA(s/2)}\). For arbitrary such \(u\),
\[
 |\log M(u;u^3)-\log r_s|+\mu(u)\le CB,\qquad
 \mu(u)=\frac{\sum y_i(u)e^{-y_i(u)}}{\sum e^{-y_i(u)}} .
\]
For the log, bracket the sum by \(r_s e^{-CB}\) and \(r_s+C\epsilon e^{CB}\). Above a sufficiently large multiple of \(B\) only old tail positions occur and \(y_i(u)/2\ge y_i(s)/8\), so the excess first moment costs \(O(\epsilon)\).

Let \(P(s)=\sup_{[s/2,2s]}A\) at sample \(s\). Add the **absolute count changes** over \(N\) intervals before taking a log. The log-rank change is bounded by \(CN\epsilon+ChP(s)\) using the smaller rank at least one. Throughout \([s,2s]\), \(G-\log r_s=A+O(N\epsilon+\sqrt\epsilon+hP)\) while \(\dot G=4(A-\mu)\). Integrating as above just to \(2s\) yields
\[
 A(s)\le 2^{-4}A(2s)+ChP(s)+C(N\epsilon+\sqrt\epsilon).
\]
For sample \(S\), set \(w(s)=\min((s/S)^3,(S/s)^3)\), \(D_S=\sup_{\rm samples}w(s)A(s)<\infty\) by the area bound. For \(s\ge2s_0\), \(w(s)P(s)\le C D_S\) by rounding each argument down to a sample and \(A(v)\le(v/u)^4 A(u)\) for \(v\ge u\). The doubled term costs at most \(D_S/2\). Choose \(N\) once so \(Ch<1/4\) after these comparisons. Taking the supremum leaves the maximum of the contribution from the initial interval, \(O_{s_0}((2s_0/S)^3)\), and \(C(N\epsilon+\sqrt\epsilon)\). Since \(w(S)=1\), this proves (2570), first on samples then everywhere by monotonicity of density. The absolute count change is eventually less than one. This proves Lemmas 1205–1206, including the possible delay of onset.


**PROVED • boxes and doubling, B 39726–39838, 39922–39938.** Choose \(a>\varphi=(1+\sqrt5)/2\), \(H=a^2\), with \(H^2<8\) (use \(\varphi^4=3\varphi+2<8\)), then \(\eta>0\) small and \(N\) large so \(H^2 e^{2h}/(1-\eta)^3<8\). From now on \(a\) in this argument denotes the aspect constant. Let \(p\ge p_0=s_0/\eta,\ {\bf L}\in[p,Hp]^3\). In the sampled case raise \(p_0\) so all lengths used, down to \(\eta e^{-h}p\), are on the controlled tail. Start at the cube \(s^3\) with \(s=\min L_i=q\) or the preceding sample. Apply (1) with \(v=\eta s\), changing all sides. Along the path, including shortened sides, \(\beta,k\le C\sqrt\epsilon/p\) by comparison of \(p_3\) with \(p_3(v^3)\). All \(R_i=(L_i-v)/(s-v)\) are bounded, and
\[
 s\prod R_i\le q(Hp)^2/[s^2(1-\eta)^3]<8p.
\]
Consequently individual energies on the initial band stay \(O(\sqrt\epsilon/p)\). For the tail \(pE_i^{\rm final}\ge(s/8)E_i^{\rm initial}-C\sqrt\epsilon\), which preserves the **sum** bound. This proves Lemma 1201 in both uses. Write
\[
 Q(p,{\bf L})=\sum_{i\le r}(p\alpha_i)^2,\quad T(p,{\bf L})=\sum_{i>r}e^{p\alpha_i}.
\]
Write \(J(X),D(X)\) for their suprema for \(p\ge X,{\bf L}\in[p,Hp]^3\). So \(D\le C\epsilon\) and initially \(J\le Cr\epsilon<\infty\).

For the shortest side \(t\) and fixed remaining sides \(B,C\), expand \((F(x,y,B,C)-r)/(xy)\) on \(x,y\in\{t,at,Ht\}\) as \(h(y)+xq_2(y)\), where \(h(y)=\sum_{i\le r}\alpha_i(y)/y\), \(q_2(y)=\sum_{i\le r}\alpha_i(y)^2/(2y)\). Error is \(O(\sqrt\epsilon\,xq_2(y)+D(X)/t^2)\) since \(x\ge t\) and all tail exponents are negative. Sum the forward minus reverse expressions around the triangle. Symmetry and telescoping eliminate the left side and \(h\). Dividing by \((a^2-a)t\) leaves \(q_2(t)-(1+1/a)q_2(at)+q_2(Ht)/a\) up to sign. Drop the last nonnegative term in bounding \(q_2(t)\). Multiply by \(2t^3\) and use \(p\le t\). This gives \(J\le[(1+1/a)/a+C\sqrt\epsilon]J+CD\). The coefficient is below one, giving \(J\le CD\) uniformly in \(r\).

To verify the squaring step put \(\delta=D(X)\), \(b=2^{1/3}\), \(u_j=b^jp\). In the boxes
\([u_j,2Hp]^j\times[u_j,Hp]^{3-j}\)
claim \(Q(u_j)\le C_j\delta,\ T(u_j)\le C_j\delta^{b^j}\). At the next step set \(u=u_j,\ x=bu\), keep the other sides in their next intervals and vary the new side \(z\). Up to \(Hp\) the estimates follow by time powers. Choose \(2(1+4\sigma)<H,\ \sigma>0\). For \(k=2,4\) consider
\[
 V_k(x,z)=\sum_i e^{x\alpha_i(z)}(1-e^{\sigma x\alpha_i(z)})^k
 =\sum_{l=0}^k(-1)^l {k\choose l}F((1+l\sigma)x,z).
\]
On \([2p,Hp]\), \(V_2\le C\delta,\ V_4\le C\delta^{b^{j+1}}\), by the time powers, square bound and its square. On \([2p,2Hp]\) cross each term to time \(z\). The new spatial lengths lie in the *old* box. Taylor expansion of the first \(r\) terms through degree three in \(z\) costs at most \(C Q(u)^2\), and the tail costs at most \((C_j\delta^{b^j})^{z/u}\le C\delta^2\). Each \(V_k\) therefore differs from a cubic by \(O(\delta^2)\). Interpolate at four fixed distinct points of the shorter interval in units of \(p\), extending both bounds. No coefficient bounds depending on \(r\) enter. Each summand of \(V_2\) at weight \(w=e^{x\alpha}=1/2\) costs a fixed positive amount, so continuity locks the rank. On \(w\ge1/2\), \((\log w)^2\lesssim_\sigma w(1-w^\sigma)^2\), and on \(w\le1/2\), \(w\lesssim_\sigma w(1-w^\sigma)^4\). This proves the induction. Thus \(D(2X)\le C_3D(X)^2\) by taking \(j=3\) and the supremum.

Choose \(C_4\) so \(C_3D(p_0)\le C_4\epsilon<1\) and \(C_3\ge1\). Iteration and monotonicity give \(C_3D(p)\le e^{-mp}\) with
\[
                    m=\frac1{2p_0}\log\frac1{C_4\epsilon}.          \tag{4}
\]
In particular the first \(r\) energies tend to zero and \(E_{r+1}\ge m\) since \(\beta\ge0\). This already proves (2443) on a diagonal for the ordinary choice, at the rate claimed. Missing entries mean diverging cutoff energies.


## A direct return with no loss of rate

**PROVED • extension in aspect.** For every fixed \(A>H\) and all sufficiently large \(p\),
\[
       \sup_{{\bf L}\in[p,Ap]^3}\{Q(p,{\bf L})+T(p,{\bf L})\}
                          \le C_A e^{-mp}.                         \tag{5}
\]
Enlarge one side at a time, now **without** increasing time. Use \(V_2\) at \(x=p\) with \(1+2\sigma<H\). In the old box \(V_2\lesssim Q+T\). On \(p\le z\le Ap\) the crossed sums have old spatial sides. Replace their first \(r\) terms by their degree-one Taylor polynomials in \(z\), at cost \(O_A(Q)\). The tail costs at most \(T\). Interpolation from two fixed relative positions in \([p,Hp]\) and the same rank argument give (5) on the enlarged box, since \(V_2\) bounds both \(Q\) and \(T\). Repeat for all sides. In particular the normalized tail \(U_r=\sum_{i>r}e^{-p E_i}\) satisfies (5) since \(\beta\ge0\).

**PROVED • propagation at fixed cutoff.** I include the ingredient from B 7024–7120 to make explicit what is uniform and why the apparent rank loss is removable. Use lattice units in this paragraph, write \(\mu_i=\lambda_i/\lambda_1\), and \(D_k(t;{\bf L})=e_{k+1}((\mu_i^t)_i)\) with \(e_j\) elementary symmetric. Then
\[
 U_k(t)^k/k!\le D_k(t),\qquad D_k(qt)\le D_k(t)^q,\qquad
 U_k(qt)\le U_k(t)^q\quad(q\ge1).
\]
For the first keep the leading index and draw \(k\) others without replacement, with at least \(U_k\) total weight still available at every draw. The rest follow by powers of sums. Newton's polynomial \(e_{k+1}={\cal N}(p_1,\ldots,p_{k+1})\) in power sums is homogeneous of weight \(k+1\), by logarithmically differentiating \(\prod(1+z\mu_i^t)\).

Fix two spectators. Suppose \(D_k(t;y)\le d_0\le1\) for every integer \(t\le y\le B,\ B\ge4(k+1)t\). For \(x=2t\), let \(e(y)=\log\lambda_1(y)\), \(W_j(y)=Z(jx;y)e^{-jy e(x)}\), \(1\le j\le k+1\). Cross to time \(y\) and truncate to \(k\) terms. Their bases are \(\le1\) since \(e(jx)\le j e(x)\) by time powers and crossing. For \(y\ge B/2\) the omitted part is at most \(U_k(t;jx)^{2k}\le(k!)^2 d_0^2\). Thus \({\cal N}(W)\) differs by at most \(C_k d_0^2\) from a sum of at most \(l=l(k)\) exponentials with bases in \([0,1]\). By homogeneity the exact polynomial equals
\[
 e^{(k+1)(x k_0(y)-y k_0(x))}D_k(x;y),\qquad k_0(y)=e(y)-\ell y .
\]
On \([B/2,B]\) this is at most \(d_0^2\) by monotonicity of \(k_0\). For any target in \([B,8B]\), take stride \(\lfloor B/(4l)\rfloor\) ending at that target, starting with the last \(l\) terms at or below \(B\). For \(B\ge8l\) all start inside \([B/2,B]\). The recurrence with roots the stride powers of the bases has coefficient sum at most \(2^l\) in absolute value, by expansion. At most \(O(l)\) steps suffice. Thus the polynomial is \(O_k(d_0^2)\) to \(8B\). The inverse exponential factor is bounded there since
\((B-x)k_0(x)\le g(x;B)\le\log(k+(k!)^{2/k})\).
Hence \(D_k(2t;y)\le C_k d_0^2\) for \(2t\le y\le8B\), using time powers also on the old part.

Take \(A_k=16(k+1)\). If \(D_k(n;\cdot)\le d_0\) on \([n,A_kn]^3\), with sufficiently large integer \(n\), enlarge one side after another as above, doubling time at each step. Before each step the side to enlarge still has upper endpoint \(A_kn\ge4(k+1)t\). After three steps repeat at \(8n\). Thus for \(t=8^j n\), \(C_kD_k(t;\cdot)\le(C_k d_0)^{t/n}\) on \([t,A_kt]^3\). At every integer cube \(L\ge n\), choose \(t\le L<8t\). For small enough \(d_0\),
\[
 U_k(L;L^3)\le e^{-cL/n},\quad \mu_{k+1}(L^3)\le e^{-c/n},\qquad
             c=k^{-1}\log(1/(k!C_k d_0)).                          \tag{6}
\]
This follows by the first inequality and raising the tail to power \(L/t\).

**PROVED • removing the loss in (6).** Fix \(0<\gamma<m\). Choose a *fixed* \(k\ge r\) so \((k+1-r)m/k>\gamma\). Each product in \(D_k\) uses at least \(k+1-r\) tail positions. Hence (5) gives
\[
 \sup_{[p,A_kp]^3}D_k(p;\cdot)\le
       \sum_{j=0}^r {r\choose j}U_r(p)_{\rm sup}^{\,k+1-j}/(k+1-j)!
       \le C_{k,r}e^{-(k+1-r)mp}.
\]
Choose \(p\) so large that (6) at twice this upper bound gives \(c/p>\gamma\). In the ordered limits this strict test transfers to the full **grid** box at \(n=\lceil p/a\rceil\) by compact convergence and the finite power-sum formula, enlarging the compact set slightly for the rounding. Failure of uniform transfer would give violating grid shapes with a convergent subsequence. Thus at cofinally many tuning periods \(P\), on arbitrarily fine meshes at each, (6) applies all the way to \(L=P/a\). There,
\[
 1\le M_a\le k+e^{-\gamma P},\qquad
 \sum_{i>k}\mu_i^{L}\le e^{-\gamma P},\qquad \mu_{k+1}\le e^{-a\gamma}.
                                                                    \tag{7}
\]
No convergence on a rectangle growing with the cutoff was used. If the hierarchy of M has not already been fixed, nest the cofinal choices for a countable sequence \(\gamma\uparrow m\) by imposing the first finitely many tests together on the common representative. Choose increasing periods and then use M's refinement on this sequence. At each selected period only arbitrarily fine meshes are required by the **full** fixed-period return. This produces one hierarchy for all rates.


**PROVED • every phase sees the gap.** Here are details to avoid assuming that one observable generates the theory. Under M, in any phase a point word \(W\) at strictly increasing positive Euclidean times defines a vector \(v_W\) with
\[
     S_\chi(\Theta W,\tau_t W)=\langle v_W,e^{-tH_\chi} v_W\rangle,
                              \qquad t\ge0,                       \tag{8}
\]
where \(\Theta\) reflects, reverses and takes adjoints, and \(\tau_t\) shifts the right word. These vectors are total.

For clarity, derive this consequence of Y/VacuumReconstruction.lean 89–149. Smear real spacetime variables with product Schwartz tests having compact **time Fourier** supports. A wave at ordered imaginary heights \(h\) is the tempered boundary wave with time frequencies multiplied by \(e^{-h\cdot\xi}\) on such tests (Fourier transform with negative sign). Indeed on a compact frequency set the Cauchy–Riemann equation along \(rh\) is \(\partial_r\widehat W=-h\cdot\xi\,\widehat W\). Cauchy estimates and the slice bound justify differentiation on compact interior \(r\)-intervals, and the simultaneous distributional boundary fixes the solution. On tests the multiplier is \(e^{h\cdot\xi}\) with the sign reversed. Thus the joint wave with left times conjugated and reversed and labels adjointed, right times at strictly increasing positive heights, gives exactly the Gram pairing of two Wightman words with the corresponding tests multiplied this way. Complex conjugation of the left test reverses frequencies. This uses only bounded frequency sets, so no growing exponential is applied to an arbitrary tempered distribution.

Approximate each real point by translated Schwartz approximate identities with compact frequency support. The Gram formula, continuity and uniform slice bound show norm convergence at every fixed strictly ordered complex time with increasing positive imaginary parts, by applying it also to unequal approximation indices. The point vectors have the wave kernel as mixed Gram matrix and are locally bounded and holomorphic in those times by testing against their closed span. They transform by \(e^{itH_\chi}\) under common real time translation by covariance. Continuing this common translation into the upper half-plane gives \(e^{-tH_\chi}\) at imaginary shift \(it\) by the spectral theorem and uniqueness (continuous boundary, reflection of the zero difference). This proves (8). A vector orthogonal at all purely imaginary ordered positive times is orthogonal throughout by analytic uniqueness. Integrating the point vectors at fixed heights against the original compact-frequency tests recovers the modified smeared words by the same Gram formula and Fubini, using the uniform slice bound. The test modification is invertible there. Such words span densely by Schwartz approximation, joint temperedness of their Gram pairings and vacuum cyclicity. Include the empty word.

Fix \(W\). On the original cube choose its microscopic tokens by coverage, inside a slab of width \(w\) steps starting at the reflection cut, with \(aw\) bounded, and call its transfer \(B\) divided by \(\lambda_1^w\). Half spatial weights at the ends are included. With \(R=T/\lambda_1\), a free gap \(j\) with \(aj\to t\) gives the exact normalized trace
\[
 C_a(t)=M_a^{-1}\operatorname{Tr}(R^{L-2w-j}B^*R^j B).
\]
Choose the convention for the kernel order accordingly. The adjoint is the required reflected token word by the link reflection law. For each fixed integer \(t\ge1\) these converge along a diagonal to the mixture of (8). Include also the doubled reflected products below, which are separated on compact regions after translating across the periodic seam. The diagonal exists by M, by imposing successively many such tests in (7).

Take a further subsequence for the first \(k\) outside powers \(\mu_i^L\). Keep just indices \(I\) with positive limit. The other indices have vanishing total outside weight by (7). To see why unbounded insertions cause no problem, for \(A=B^*R^j B,\ d=2w+j\), let \(Q\) project onto the omitted indices. With \(2b+2c=L-2d\), \(2b\) integral of fixed positive physical length up to rounding, Hilbert–Schmidt Cauchy–Schwarz gives
\[
 |\operatorname{Tr}(Q R^{L-d}A)|\le
 (\operatorname{Tr}Q R^L)^{1/2}(\operatorname{Tr}R^{2b}A R^{2c} A^*)^{1/2}.
\]
The second trace divided by \(M_a\) is a bounded separated return. The resulting error in \(C_a\) tends to zero. This is B 1681–1693 applied to a whole word.

For \(i\in I\), \(E_i=O(1/P)\). The remaining trace at \(t=1\) is a bounded positive sum of coefficients
\(M_a^{-1}\mu_i^{L-2w-j_1}\mu_l^{j_1}|B_{li}|^2\).
At \(t>1\) their multipliers are \((\mu_l/\mu_i)^{j_t-j_1}\). The terms \(l>k\) therefore contribute in the limit at most \(C_W e^{-\gamma(t-1)}\). The finitely many others have subsequential limits giving a finite sum of exponentials with nonnegative coefficients, allowing infinite energy. Equivalently one can extract the finite positive measures at \(t=1\) on \([0,1]\) with atoms at \(e^{-E_l}\). Their moments of degrees \(t-1\) give the limits, since \(a(j_t-j_1)\to t-1\) and the outside factors tend to one. Hence the representing measure has at most finitely many atoms and no other support inside \((e^{-\gamma},1)\).

By (8) and polynomial approximation this measure is the phase mean of the spectral measures of \(e^{-H_\chi}\) on \(e^{-H_\chi/2}v_W\). Integrals against continuous functions vary continuously in the character by the moment formula and bounded zeroth moment on the compact space. Full support therefore places **each** phase measure inside the same closed support. There are no positive-energy eigenvectors in any phase. Indeed a boost of an \(E>0\) eigenvector has squared projection back onto energy \(E\) given by its joint spectral measure on \(E\cosh u\pm p_1\sinh u=E\), by covariance of translations. For every \(p_1\) these rapidities have measure zero. Fubini and strong continuity at zero contradict a nonzero vector. Thus the finite exceptional set inside that interval contributes nothing. Remove the strictly positive tilt, use totality in (8), and take \(\gamma\uparrow m\). The full phase Hamiltonian has no spectrum in \((0,m)\).

The selected vacuum is unique by the cone and W0. Its mass is finite since a spectrum consisting just of zero would make (8) time independent, contrary to the nonconstant, singular centered trace two-point function in M (use the self-adjoint centered trace and a single letter). This concludes the direct proof of the physical gap under M and T plus the test. It preserves the original Wilson origin and calibration of the candidate. It does not identify every other cylinder construction with this phase.


**PROVED • a simplification of the hypotheses.** Even T can be dispensed with as a separate construction assumption for this ordinary implication if the first ratio at the first tested size has a **finite** limit. It dominates \(M_a(s_0/8;s_0^3)\), since \(m_2\le m_1\). Apply the one-count proof above. Here is a domain detail for retaining the stated onset. For spatial lengths \(>s_0\) one already has time domination from \(q=s_0/8\). For time \(>q\), \(\beta\) is obtained by opening time, and convergence of the log follows by the same secant argument on that interval in time. In space, upper bounds on this log hold locally for all these times and spatial lengths \(>s_0\), and the lower bound zero still holds. Thus time sums converge for \(s>s_0\) at \(s/8\). In the continuous proof start at \(s_0+\delta\), use (1) only with \(v>s_0\), and let \(\delta\downarrow0\) in the choice of tests for (7). In the sampled proof discard an initial segment. One can take a common further extraction and retain just **countably** many initial tests, dense in the continuous version. This argument requires the finite shape data in one ordered limit. A limsup of a difference between two potentially divergent cutoff terms does not by itself supply the first ratio.

## The two other spectral implications in the draft

**PROVED • the fixed spectator implication used in Corollary 1199.** This is a separate sufficient condition. Work at one pair \(A,B\), with \(d=k,\ \Phi(L)=Ld(L)\) as in (2432). Let \(K=48\) as in B 39478 and test (2) at \(t=L_j/(3K),\ L_j=2^j L_0\). Now use \(y_i=L_j E_i(L_j)\) and replace 8 in (3) by \(3K\). With \(r_j\) from that test, \(b_j=\Phi(L_j)-\bar y_j,\ e_j=\epsilon/r_j\),
\[
       \log F(x,L_j)=\log r_j+(x/L_j)b_j+O(e_j),
                  \qquad L_j/(3K)\le x\le4L_j .
\]
This is the same centered Taylor estimate as before. The \(b_j\) are bounded by (2433) and (3). Cross with the next two lengths. For \(\Delta_j=\log(r_{j+1}/r_j)\),
\[
 \Delta_j=2b_j-b_{j+1}/2+O(e_j+e_{j+1}),\qquad
 \Delta_j+\Delta_{j+1}=4b_j-b_{j+2}/4+O(e_j+e_{j+2}).
\]
Subtract twice the first and half its translate. Then \(\Delta_j=\Delta_{j+1}/2+O(e_j+e_{j+1}+e_{j+2})\). Iterate using boundedness to get first \(O(\epsilon)\), then \(O(\epsilon/r_j)\) since \(1/r_{j+l}\le e^{Cl\epsilon}/r_j\). The ranks agree by integrality, and iteration of the first equation gives \(b_j=O(\epsilon/r)\).

At \(L_j\le L\le 2L_j,\ j\ge1\), (1) with \(v=L_{j-1}\) has \(R\le3\), \(L_jd(v)=O(\sqrt\epsilon)\). Hence \(\max_{i\le r}|L\alpha_i(L)|\lesssim\sqrt\epsilon\), \(T(L)=\sum_{i>r}e^{(L/K)\alpha_i(L)}\lesssim\epsilon\), by \(L/(KR)\ge L_j/(3K)\). For \(X\ge2L_0\) let \(D(X)=\sup_{L\ge X}T(L)\). The triangle proof above at \(t,2t,4t\) gives \(\sup_{L\ge X} Q(L)\lesssim D(X)^{K/4}\), for \(Q=\sum_{i\le r}(L\alpha_i)^2\). Indeed the tail error there is at most this power of \(D\) since the time/length ratio is at least \(1/4\), and \(q_2(2t)\) costs only \(2^{-3}\) on multiplying by \(t^3\).

For \(L\ge2K L_0\) use \(V_8\) at \(x=L/K,\ \sigma=1\). For \(z=wL,\ 1/3\le w\le1/2\) it is bounded by \(C Q(z)^4+D(z)^{1/w}\). Across \(L/3\le z\le L\) the crossed sums \(F(z,jx),\ 1\le j\le9\), have degree-seven Taylor errors at most \(C Q(jx)^4\) on the band, and tails bounded by \(D(L/K)^{K^2/27}\le D(L/K)^K\). Interpolate as before, now with eight nodes, to \(z=L\), where \(V_8\gtrsim T(L)\). Hence
\[
 D(L)\le C_0\max\{D(L/K)^K,\sup_{1/3\le w\le1/2}D(wL)^{1/w}\}.
\]
Absorb \(C_0\ge1\) by bounding \(C_0 D\), as the powers are at least two. The bound \(C_0D(L)\le(C_2\epsilon)^{L/(2KL_0)}\) holds up to \(2KL_0\) by the initial estimate and propagates by doubling. This proves \(L E_r\to0\) and \(E_{r+1}\ge(2L_0)^{-1}\log(1/(C_2\epsilon))\), the exact bound needed in B 39654–39660. First take a long third side at each pair, then approximate **that** finite band and the next weight at cutoff. Arbitrarily growing finite ranks at successive pairs cause no loss. For the magnetic qualification, the fixed earlier \(D_0\) and the additional lower bound on \(A\) in B 39660 suffice for a common range, with the larger \(D\) for the cost in the final diagonal. Using just the growing threshold for the fixed \(L_0\) argument would be unjustified. The text at B 39478 suggesting any \(K\ge20\) needs \(K\ge27\) for B 39580 as written. The specified choice works.

**PROVED • the additional pressure assertion (2444) of Theorem 1153.** Here is a shortcut independent of existence of a limit of the edge. At a fixed pair take \(t_i\to\infty\) with \(\Phi(t_i)\le e^{-\rho t_i}\), \(\rho>m\). With \(x_l=e^{-tE_l(t)}\), \(W(t)=F(t,t)\), symmetry gives
\[
 \dot W=2\Phi W-2e^\Phi\sum x_l\log(1/x_l).
\]
As \(\Phi\downarrow0\), \(W_i=W(t_i)=t_i^{o(1)}\). Put \(k=\lceil 8W_i\rceil,\ n=e^{\rho t_i/2}\). For **all** \(n\le y\le16(k+1)n\), crossing gives \(M(t_i;y)\le e^{y\Phi(t_i)/t_i} W_i\le 2W_i\). Thus every weight beyond \(k\) is \(\le1/4\) at \(t_i\). The initial \(D_k(n;y)\) is bounded by \((2W_i)^{k+1}4^{1-n/t_i}\), by using at least one such weight. Use (6) in one changing direction with real strides and real time (take stride \(B/(4l)\), enlarge to \(2B\) each time). Its \(\log C_k\) is at most \(\exp(C k\log(2k))\). Indeed the absolute Newton coefficient sum is one by the expansion of \(\exp(\sum p_j z^j/j)\) at \(p_j=1\), the number of expanded terms is at most \(2^{k+1}k^{k+1}\) by compositions, the recurrence costs \(\exp(O(l^2))\), and the factorial, truncation and inverse exponential factors fit this bound. Therefore **one** sufficiently late \(i\) suffices for (6). It gives bounded \(W\) on the tail.

In this case \(W\) tends to an integer \(r\). Away from the integers the derivative is bounded strictly negatively at late times because \(W-\sum x_l=o(1)\) and \(\sum x_l(1-x_l)\ge\{\sum x_l\}(1-\{\sum x_l\})\) (fill ones first to maximize the square sum, then take limits). This forbids repeated upward crossings of any noninteger and forbids a noninteger limit. For \(1\le L/t\le K'\) fixed, \(M(L;L)\le M(t;L)\le e^{K'\Phi(t)}W(t)\). Crossing gives convergence to \(r\) also in the reverse range. Hence \(M(t;L)-M(2t;L)\to0\), giving (2550) eventually with any small fixed tolerance by (2) with \(c=1\). The preceding proof gives exponential decay of \(Q(L)\) and \(T(L)\) for this \(r\). Take \(Y_i=t_i^2\). Then
\[
 e^{-t_i E_{r+1}(Y_i)}
 \le e^{Y_i\Phi(t_i)/t_i}\big(r+O(e^{-cY_i})\big)
                - r+O(e^{-cY_i})
\]
for some \(c>0\), by crossing to time \(Y_i\) on the section \(t_i\), using the fixed gap there for its tail and \(Q(Y_i)\) for the subtracted first \(r\) terms. Thus the liminf **on these sections** is at least \(\rho\). This proves (2443) after choosing pairs, then sections, then cutoffs, with errors tending to zero as in B 38166. The inner limsup in (2444) causes no difficulty.


## What the original cylinder proof assumes and what passes the checks

**CHECKED by this run • scope of the verdicts.** “HOLDS” on a conditional theorem means with its actual input, including cited estimates. My checks of the longer route are mathematical checks using the indicated sources, not independent proofs of the November results. The ordinary direct proof above does not invoke a conclusion of the cylinder route.

**CITED • the matched choice in B, in addition to the reference theory.** Follow B 39816 → 38100,38107 → 37863–37874 → 30927–30938 → 30312,30322–30330 and 30431. The following are the material quantifiers.

1. Use one compact connected matrix group with simple nonabelian Lie algebra, a Run, its family, period and mesh subsequences, the pupil of the chosen Vision with order \(f\), unselected table \(S\), local laws, OPE reader, measured frame and running coupling. The common extraction refines \(f\)'s ordered tails. Use the *same* literal Wilson insertions at \((N,p)\), with period-dependent coefficients, transported into other boxes. The new state uses infinite time **first at the cutoff**, then the common refinement and expanding sections. The hypothesis (1943) of 933 is **replaced**, not assumed again. See B 18022–18026, 30312–30318, 30431, 37633–37639. N/YM/Integration/WilsonGraphPaperCorrelations.lean 69–122, SignedWilsonExpansion/Warehouse/Wish.lean 14–31, Extraction/Orders.lean 34–50 give the witness structure. In this list paths after N/YM/ are relative to that directory.
2. The special selection in B 8725–8758, 14789–14839, 17281–17293 retains the finite-torus Taylor estimates (524)–(525), the block schedule with odd ratios and subpower overshoots, and companion choices for comparing periods. The needed outputs include (542)–(543) uniformly on the fine tails, even for arbitrarily large boxes above each fixed lower size, and B uses short positive lengths as well. (530) and the comparison at bounded bare offsets are the draft's way of obtaining this, **not** a consequence of the leading bare running formula. For the area version (1692) use \(G(2s)\le G(s)+C A(s)\) by lengthening the four sides in turn, each log increase at most the increment times the top exponent of the other three, bounded by \(8\beta(s^3)\) by density monotonicity. Sum over doublings using \(A(s)=O(s^2)\). At cutoff take the least allowed cube first, then bound larger densities by it and decrease time first for the normalized count, as at B 26702–26717.
3. On this family, besides signed lattice symmetries, there is the alternating reflected **root** seminorm (599) on interior functions, with product domination, placement inside larger chambers with clearance and the following estimates. At all sufficiently fine fixed chamber widths \(h\), uniform for bounded degree-\(d\) coefficients, root \(\le C_{d,\delta}h^{-d-\delta}\) for every \(\delta>0\). Each fixed list of literal normalized position differences has bounded root there. Each insertion can be approximated to arbitrary root accuracy on the ordered tails by uniformly bounded gauge-invariant interior functions. The bound may depend on accuracy and width. See B 9852–9877, 30322–30343, N/YM/FullVolume/Cross.lean 30–54,65–75 and MergeProof/South/FinalG.lean 47–81. The latter takes a real coefficient and an open stock level. Take the chosen level there and use real bases before complexification.
4. The same choice has bounded projections at each degree of rank at most the free rank, root-negligible kernels for the arrays specified at B 30440–30443, the corrected detecting rows (1952), the approximations and bounded projected outputs for literal derivatives and inclusions (1954)–(1955), and the single-cell **product minus output** estimates (1956). These are strong signed estimates. The last has exponent \(\sigma c+4s(c-a_0)-(D+1/16)(a_0-b)\) in log inverse scale, for \(0<b<a_0<1<c\), \(s\) inputs of total degree \(\sigma\), output degree \(D\), with arbitrary small loss. The output must be bounded only at fixed shape on the ordered tails. See B 30445–30491, 30503–30522, N/YM/FullVolume/Lit.lean 12–47, OPE/Prices/Circuit.lean 51–68. The reference rank, Ward, coefficient and scaling inputs in B 30556–30563, 30582, 30591, 30626–30632, 30654 are also required. E.g. Y/CorrelationHierarchy.lean 65–88 and PerturbativeMatching/Correlations.lean 31–71 are statements about **that hierarchy**.
5. In the flux version there is the central deck rule (2384), \(w'=1\) for the ground reading, and the expanding condition (2418), namely \(\min(A,B,Y)\to\infty\) and \(\delta_a=(\log\lambda_{1,1}-\log\lambda_{1,z})/(aABY)\to0\). Neutral means invariant under all spatial central cuts or, for the stronger spectral test on the larger space, just the 3 cut. Local word ends are neutral since one can slide cuts off contractible supports. In (2432) average the 03 twists to project. For \(z=1\) no projection is needed and \(\delta_a=0\).

**CHECKED by this run • status of the inputs.** M is a cited theorem. Items 1, 3 and 4 are obtained in B from internal November results combined with further arguments, not all fields in the public conclusion. Item 2 is a claim of proof in B with *additional choices in the proof of existence*. The logic of retaining extra predicates at election, rather than attributing them to an arbitrary previously chosen witness, checks out. In Y/WilsonProof/NativeSupport/PhysicalMatching/H7JointVisionWeakBookElection.lean 27–59 the extra prediction is an argument. The same witness can be carried through ContinuumConstruction/{PreElectedPublication.lean 125–138, PreElectedMeasuredPublication.lean 68–82, StageTemplateTariff.lean 166–171} under NativeSupport and N/YM/Integration/WilsonGraphPaper{ElectedShapeEstimates.lean 44–65, PublishedCorrelation.lean 167–215}. This uses the same premise of admissible extra prices. It does not prove equality with the bare path picked by an unconstrained choice. I have **not** reverified the full RG estimates, changes of schedule in their upstream proofs or the external formal development. I use these as inputs for the cylinder verdict. M alone would leave a gap already at the uniform auxiliary heat bound in (1938) and the signed insertion bounds. Item 5 is an assumption on a diagonal. For \(z\ne1\) B obtains examples using the separate simply connected fixed-range theorem (1000), B 16539–16561, which I have not independently established. No such theorem enters the ordinary reduction.

**CHECKED by this run • §672 magnetic qualification.** Reading in 0 changes only the spatial multipliers and the unitary on closing. The central cut commutes, fixes the simple positive top, and averaging its powers is a projection. Exchanging 0 and 3 inverts the averaged element. Reading in 1 bounds the unprojected mass by the ordinary one (B 37114–37134). If (1000) is used, at \(T=Y=D\) the norm of the nonleading trace in direction 1 divided by its top contribution is at most \(M(Q;D,B,D)e^{-(A-Q)m(P,\max(D,B)+1)}\) up to rounding. For sufficiently large \(A\) this gives \(Z_z/Z_1\ge1/2\). Twice the density at \(D\) minus the density at \(D/2\) lower bounds the opened density by convexity of log mass. Apply first in 3, then in 0, using ordinary upper bounds at the half sizes. This proves (2431) under that input and gives (1016) by \(M_z(t)\le M_1(t)e^{tABY\delta_a}\). The ordinary limit needs only the earlier one-count proof.

**CHECKED by this run • bridge to the changed state.** These were the critical checks behind my conditional verdict on 1147.

* B 7728–7758, 30238–30292. For an insertion slab the half-step factors combine to an actual unmarked link when abutted. Schatten Hölder and the strip bound (472) use alternating adjoint copies, retaining the **signed** root. In (1940) the power changes from \(p\) to \(P/h\) by the norm bounded by the latter Schatten norm. The log cost divided by the current copy count is \(O(h^4/B^2)\) by (1938), including when \(P\) is much shorter. Repeating also in time and taking the long-time root at fixed cutoff removes the initial heat trace and gives (1941).
* B 37664–37736. Under (2418) expand the product of \(1+uF\) on a positive density of placements of a bounded mark. Jensen costs \(\log(Z_1/Z_z)\) divided by the number of copies, tending to zero. Only **after** this take \(u\to0^\pm\). Process direction 1 first in Hölder, discarding the norm-one closing. This gives (2420) by changing the four counts to two, and (2421) by the finer placements. The former applies to a finite sum as a single mark. Telescoping through genuine insertions *on the ordinary side* gives Cauchy errors of order the root accuracy, since each of sixteen copies of the difference pays one such error. This proves (2422) and gives smoothness by simultaneous difference quotients in the sixteen independent variables. At \(z=1\) the ordinary signed bounds give the same readings directly. No direct convergence of unbounded magnetic marks was proved or needed.
* B 30431–30656, 30660–30760. The limiting projection kernel is null by (1944) and placement. Full rank follows by expanding (1952) back to the invertible free rows, so the derivative and inclusion limits are identified on the same quotient. In (1957) take \(b\) small and \(a_0,c\) close to one. Interpolate in each coordinate with \(q\) points, whose error is \(O(h_j^q\rho^{-\sigma-\sigma_B-q-1})\). Dependence of \(q\) on spectators is removed by solving on fixed nonsingular reference rows. Taking output cap \(n+1\) now transfers (1958) including the same coefficients. For nested products the entire smaller cluster error must stay in its cell until multiplied by the other factors, as in (1966)–(1969). In (1960) the integration costs are \(O(\rho^3), O(\rho^4)\), respectively, leaving the positive \(1/16\) gain for the two choices of cap. Invertibility on the fixed rows identifies the integrated charge exactly, then conservation removes the cutoff. Degrees below four consist of the unit, so (1959) and (1963) give every gain \(<4\) on measured differences, including differentiated shapes. This preserves (1965) and all fixed perturbative orders. It **does not** recalibrate the finite-radius position conditions in the new vacuum (B 30656).
* B 37742–37788. The padded bound has to multiply the state norm, not just a fixed constant depending on a representing word. The \(m\)-th moment of \(C^* C\) between bounded word ends costs the sup norm of the ends squared, independent of \(m\), times the single-mark bound to power \(2m\). The first spatial Hölder step removes the twist. The extra ordinary thermal factor on the unused time arc tends to one at the cutoff. Taking the spectral power-mean inequality before removing the end price, then \(m\to\infty\), gives (2423) even on null vectors. Take the central width using its own time clearance before shrinking the approximations at the ends. This gives (1972). B 30786–30857 then uses the positive-time Gram construction and energy blocks of unit width. On blocks \(i,j\) remove padding of order \(1/(1+i+j)\), costing polynomial growth. Integration by parts in real time gives arbitrary decay in \(i-j\), enough for all products on the power domain and the tempered boundary.
* B 30953–31040, 31741–31747, 37794–37832. At a tie the comparison needed is on a **polydisk**. The ordinary pair Gram construction separates four heights in both diagonal directions by choosing the reflected offset according to the spatial distance. The tilted evolution is a strip times its adjoint on the even heights, with unitary closing (B 9266–9276). Separate disk bounds imply a joint smaller disk, for instance by expanding on a real product of intervals in Chebyshev series. Shifting the cosine contour in just the largest-frequency coordinate gives exponential decay in the maximum index and hence convergence on a smaller product. The positive Gram coefficients implement the continuation between finite-energy endpoints. The log submean estimate (1980)–(1981) removes the endpoint cost. For use here one may extract just the padded matrix entries in energy bases on each fixed ordinary comparison cube. The bounds on literal spatial differences give equicontinuity on spatial grids, so momentum identification is unnecessary. Leave free gaps at strict times for truncation. The disk gives commutation between each pair of basis endpoints near equal real time, extending by the power bounds. In the periodic trace, smooth separately in each imaginary displacement. The orders glue by this commutation. The polynomial gap bounds have locally integrable logarithms, giving normal families across multiple ties. Apply (2422) to a Taylor remainder on the magnetic side. It applies the same remainder in **each** variable of the ordinary kernel, which tends to zero on a smaller disk. This proves a common speed independent of spectator count. The continuation of (1979) away from the field support then makes the charge jump equal to the local shell, with the factor \(-i\) from the order and \(iK_0\) in B 30917. This establishes (1985) before boost invariance.
* B 31051–31178, 37836–37859. Send free gaps to infinity to insert ground projections \(P\). Stationary averages on disjoint increasingly distant time intervals for **bounded** approximants converge in \(L^2\) to shift-invariant random variables. Their mixed moment is independent of ordering. Errors are uniform in the gaps by (2421). Thus the compressed words commute, act cyclically, and real words are self-adjoint by applying positivity of the classical square to their skew part. To take the norm by (2427) one must keep the constants per copy fixed. The reversal identity allows identical positions at every copy, translated by slot multiples. Only the original slots have to avoid forbidden margins. This proves (2428) also for local errors and supplies the compressed rank, derivative and OPE estimates in operator norm. Strict words suffice for Gram inequalities. Compressed real-time words belong to the same algebra by the tested series boundary.
* When the positive part of the \(T_{00}\) measure has a gap, the boost commutator (1991) tends to zero. The \(t T_{0j}\) part integrates to zero with even time test by the translation charge. The \(P\) terms cancel by commutativity. The rest is bounded by the norm of the energy-density vector smeared with multiplier \(O_N(R^4(1+R E)^{-N})\) on positive energy, tending to zero by (1989). The identical argument holds on \(C\Omega\) in the zero space by (1994). Thus the infinitesimal boosts and their brackets preserve the readings, giving the connected covariance, cone by positive energy in every frame, and physical locality by boosting to the already open commutation region. This applies on the zero space too. The character decomposition B 31185–31216 uses the norm bounds and the common identifying rows. Its simplicity check is important. The mean squared norm of a heated centered word tends to \(\|PB(V)\Omega\|^2-\|C(V)\Omega\|^2=0\), so almost surely the entire zero space is the vacuum line by a common countable dense set.


**PROVED • spectral end of 1147 and 1153 given the bridge.** In case 1 project off the leading vector on each neutral end. The norm of the translated remainder is at most \(e^{-(m-o(1))t}\) times its original norm. Pass to Gram forms first for bounded approximants, then remove the errors. This is (1971) with no extra zero space. In case 2 the second difference in (2429) is exactly the Laplace transform of the positive measure \((1-e^{-uE})^2\nu\) on \(E>0\). Positive mass on any compact subinterval of \((0,m)\) contradicts the bound even along the given subsequence. This proves the boost input above. Fatou applied to (1997) after weighting by \(e^{ct}\), rational \(0<c<m\), passes the threshold to almost every selected character. Use B 107–124, 130–195, 199–242, 244–293 (Theorem 1) for the factor two.

**CHECKED by this run • that factor.** Theorem 1 needs a **local commutator** implementing translations, supplied by (1985) at physical speed. Its contradiction for proposed detector threshold \(>2m_{\rm phys}\) uses a centered word with nonzero projection at energies below \(m_{\rm phys}+h\). The order with that word on the vacuum has transfer frequency bounded above by \(m_{\rm phys}-\sqrt{m_{\rm phys}^2+|k|^2}+o_h(1)\) by subtracting the excited spectral point, the other order has the detector threshold. The causal commutator time window has type \(s+O(1)\) in one spatial frequency. Converting a distribution estimate to a pointwise one costs arbitrarily small log rate by first taking an exponentially narrow bump, then sufficiently many vanishing moments (B 195). The semicircle majorant is strict on an interval away from zero since the offset \(c>m_{\rm phys}\). Subtract the harmonic extension of a bump on that interval on both half disks, then take a circle mean at zero. This strictly lowers the allowed rate at zero, contradicting the charge value (B 289–293). The strictness works also at zero physical mass. No assumption of a one-particle mass shell entered.

**PROVED • for (2443)** use the same bounded end, with a band starting at the bottom. Uniformly on its spectrum
\[
       \|K_t(1-K_u)\|\le
       \max\{u\,\sup_{\rm band}E,\ e^{-(m-o(1))t}\}
\]
up to grid rounding, \(K_t\) the normalized transfer. Use identical approximants for the shifted words. Both sides of the squared vector estimate pass by the Gram rule. Then remove approximation errors. For arbitrarily large \(t\) this excludes all of \((0,m)\) in the reconstruction, yielding the boost input. After selection the mean of the squared norm of the same filtered word is \(\le e^{-2mt}\|v\|^2\) by (1996). Apply Fatou with \(e^{2ct}\) for rational \(0<c<m\) on a countable common dense list to preserve the **full** gap. The positive spectrum in all these applications is nonempty by (1965).

### Verdicts

**CHECKED by this run**, with proofs and dependencies above. The extra inputs are part of the scope of each conditional verdict.

| Item in B | Verdict | What it establishes |
|---|---|---|
| \(Z\), 7024, 7269, 39676–39690 | HOLDS AFTER CORRECTION to a literal raw-limit reading | Use limiting ratios, normalized traces or symmetric bulk subtraction. This is the convention at 39831. |
| §672, 37895–37935 | HOLDS | Pairwise limits with crossed projection in flux, pair bulk, available heat bound. (2431) uses (1000) for nontrivial flux. |
| Matched hypotheses of 933, 1147, 1153 | GAP **if inferred just from the public MatchedRun** | One needs common auxiliary heat bounds, signed seminorm and calibration controls as specified above. B gives separate arguments and citations for them. |
| 1147, 37863–37880 | HOLDS, conditional | The new bounded-approximation prescription yields \(m\) in case 1, \(m/2\) in case 2. No assertion of equality to the original phase. |
| 1153, 38100–38166 | HOLDS, conditional | (2443) needs the whole initial band. Rank-free passage and (2444) work. |
| 1199, 39654–39668 | HOLDS, conditional | Fixed \(K=48\), common range or (2553). Not a premise of 1204. |
| 1200–1203, 39702–39814 | HOLDS | Absolute error, pressure restored before squaring. |
| 1204, 39816–39838 | HOLDS | Use (2555) in range. Gives (2566) and the indicated cylinder conclusion under its hypotheses. Direct proof gives the physical conclusion on M itself. |
| 1205–1206, 39854–39918 | HOLDS | Add rank changes in absolute units. Control the weighted supremum with the initial interval retained. |
| 1207, 39922–39938 | HOLDS | Some universal samples per doubling. The effective onset in the rate may be later. |

**ARGUED • precise answer about closure.** For a group to which M and its physical identification apply, a successful ordinary test is sufficient for the full gap, including finiteness. It need not first be shown on magnetic tori, in all phases of all possible runs or at every finite cutoff. To claim the Jaffe–Witten result by this route one still needs the test or a replacement for **each** group, and the existence/identification input at the stated standard. The reference project itself explicitly omits the gap (N/../README.md 5–15). I find no refutation of 1204 or 1207. I next treat the test as an infrared problem, not as part of the matching input.


## Attack on (2567)

**PROVED • a one-scale criterion and converse.** Fix **one** ordinary representative with the positive crossed limits above. Write \(\mathcal C\) for success of the small-tolerance test (2567) from some onset, with the absolute tolerance of the reduction. Fix any \(0<q<1\), for example \(q=1/8\). The following are equivalent.

1. \(\mathcal C\).
2. For some fixed \(r\ge1\),
\[
              \limsup_{s\to\infty}
           \frac{sE_{r+1}(s^3)}{1+\log M(qs;s^3)}=\infty .          \tag{9}
\]
3. At **one** \(s\) in range (\(qs>Q\)) and **one** finite \(r\ge1\), the quotient in (9) exceeds \(C(q,r)\) as specified below.
4. Along just a sequence \(s\to\infty\), \(A(s)=s^4p_3(s^3)\to0\) and \(M(s;s^3)\) is bounded.
5. On the ray, \(\limsup A(s)M(s;s^3)\) is below a sufficiently small **absolute** positive constant.
6. There is a positive integer \(r_0\) such that on each fixed compact range of aspect ratios the symmetric bulk-subtracted mass tends to \(r_0\), the first \(r_0\) scaled energies tend to zero and the remaining heat sum tends to zero, all exponentially in the shortest side.

The rank in 6 may be smaller than a trial rank in 2 or 3. In 2 and 3 one may replace \(\log M(qs)\) by the log of the first ratio \(Z(qs)^2/Z(2qs)\), between it and twice it. A useful special case of 2 is a bounded count at \(qs\) and just **one** ordered position escaping to infinity in units of \(1/s\) along the same subsequence. There is no required speed and no test at other lengths.

*Proof.* From 1 the box bounds (4)–(5) give 6 by taking time equal to the shortest length \(p\) and then any fixed multiple of \(p\). For spatial lengths comparable to \(p\), \(p\beta\le\sqrt Q\) with \(Q\) here the band square sum, and \(pE_i=p(\alpha_1-\alpha_i)\). This also proves exponential convergence of \(A\) to zero. Thus 6 gives 2, 4, 5 and 1. Clearly 2 gives 3.

To prove 3 suffices let \(h=\log M(qs;s^3),\ A_r=16(r+1),\ R=A_r/(1-q)\). At time \(qs\) after changing \(j\) sides from \(s\) to lengths in \([s,A_rs]\), the log count is \(\le R^j h\) by the one-count inequality. At the next change, \(s k(qs)\le R^j h/(1-q)\) and by (1) the old energy is at most \(R\) times the new one plus \(R k(qs)\). Therefore on that entire box, writing \(Y=s E_{r+1}(s^3)\),
\[
 s E_{r+1}({\bf L})\ge R^{-3}(Y-Bh),\qquad
              B=(R+R^3+R^5)/(1-q).
\]
This includes the missing-level case by persistence of finite positions. Consequently
\[
 \log D_r(s;{\bf L})
 \le r R^3 h+\log U_r(s;{\bf L})
 \le (r+1)R^3 h-(1-q)R^{-3}(Y-Bh).                              \tag{10}
\]
The first inequality uses at least one tail factor. Take for instance
\[
 C(q,r)= B+\frac{R^3}{1-q}\left[(r+1)R^3+\log(r!C_r)+1\right],
\]
where \(C_r\ge1\) is any common enlargement constant in (6) for the real-stride proof. Then (10) is a strict start for (6). In that proof the initial time \(n=s\) can now be real, with no lower bound except being in range, since one can land on any real target with stride \(B_{\rm box}/(4l)\).

At time \(t=8^js\), we now have exponentially small \(U_r(t;{\bf L})\) on \([t,A_rt]^3\). In particular for **every** large \(u\) the cube \(u^3\) has \(E_{r+1}\) bounded below by a fixed positive number and \(M(u/2;u^3)\le r+o(1)\), using \(t\le u/2<8t\) and \(A_r\ge16\). Repeat just the three changes above with \(s=u,\ q=1/2\) and **any** fixed enlargement \(J\). The energy lower bound remains strictly positive for that enlargement and \(M(u;{\bf L})\le r+o(1)\) uniformly on \([u,Ju]^3\).

For spectators \(u\le b,c\le 2u\) we conclude
\[
      (J-1)u k(u;b,c)\le g(u;Ju,b,c)\le\log(r+o(1)).
\]
First send \(u\) to infinity, then \(J\) to infinity. Hence \(u k(u;b,c)=o(1)\) uniformly. In lengthening any one spatial side from \(u\) to \(2u\), the drop of \(p_3\) is at most \(k(u;b,c)/(ubc)\) by its definition. Thus \(p_3(u^3)-p_3((2u)^3)=o(u^{-4})\). Sum dyadically to infinity, using \(p_3\to0\), to obtain \(A(u)\to0\). This proves 5 from 3. This step is needed since a gap above a trial rank alone says nothing immediate about the spread *within* that rank.

For 4, suppose \(M(s;s^3)\le H\). Lengthen the three spatial sides at fixed time \(s\) to sizes \(\ge s\). By crossing, the increase in log mass is at most \(A(s)\) times the increase in the product of their ratios to \(s\), using \(p_3\) monotonicity to bound each top exponent. Thus
\[
 M(s;{\bf L})\le H\exp\{A(s)L_1L_2L_3/s^3\}.                     \tag{11}
\]
Choose \(r>4H\) and \(n/s\to\infty\) so slowly that \(A(s)(A_r n/s)^3\to0\). At \(s\), each position above \(r\) has weight below \(1/2\) even on \([n,A_r n]^3\). At \(n\) their total is at most \(2H\,2^{1-n/s}\). This gives the same start for (6) and hence 5.

Lastly write \(W=F(s,s^3),\ M=M(s;s^3)\). Suppose \(AM\le\delta\) on a tail. Then \(W-M\le2\delta\) and
\[
       \dot W=4e^A(AM-\textstyle\sum x_i\log(1/x_i)),
                                   \qquad x_i=e^{-sE_i(s^3)} .
\]
At distance at least \(8\delta\) from the integers the derivative is bounded strictly negatively, by the fractional part argument above. In particular after entering one of the \(8\delta\)-neighborhoods it can leave only downwards, and each traversal of the intervening closed gaps takes finite log time. With \(W\ge1\), eventually \(|W-r_0|\le8\delta\) for one integer \(r_0\). At \(s/8,s/4\) on the section \(s^3\) both counts are \(r_0+O(\delta)\), by monotonicity from below and (11) from above applied at the shorter cube, since \(A\le C\delta/r_0\). By (2) at \(c=1\),
\[
        {\cal D}\le(m_1/m_2)(m_1-m_2)=O(\delta)
\]
with an absolute constant. Choose \(\delta\) sufficiently small for 1. This finishes the equivalences.


**CITED • external check on the scope of M.** The [Yang–Mills group's 25 November assessment](https://github.com/yang-mills-group/submissions/blob/main/docs/assessments/november-4-assessment.pdf) of the 4 November submission, p. 1 §§1–3 (local extraction scratch/november-assessment.txt 5–16, 25–44), reports formal successes including a common-witness check, and explicitly keeps the all-order conventional identification under review. In particular, identifying renormalized composite operators, subtraction of overlapping subgraphs, finite terms from dimensional continuation, diagram signs and multiplicities, and the conversion on OPE outputs are substantive comparisons. A match to a specified reference is a theorem with a specified right side. Establishing that right side is the intended one is a separate obligation. Neither off-shell contact identities nor uniqueness of the infinite-volume limit are extra Clay conditions I impose. This external assessment is context, not a premise of the thermal proofs.


### What one value of the defect controls

**PROVED • a rank-independent pressure estimate.** A single measurement at \(s,\ s/8>Q\), without any information at other cubes, satisfies
\[
                      A(s)\le C\sqrt{{\cal D}(s)}
                    \qquad({\cal D}(s)\le c) .                     \tag{12}
\]
Here and below \(C<\infty,\ c>0\) are absolute unless indicated otherwise. In particular a small liminf of the defect forces a small liminf of this pressure, even at unbounded ranks.

Work in units of \(s\), writing \(1\) for the tested length. Let \(r\) be the rank in (3), \(d={\cal D}(s)\), \(h=\log M(1/8;1^3)\le \log r+Cd\). Fix \(\lambda=1+\eta\) with \(\eta>0\) sufficiently small and absolute. For **every** section \({\bf L}\in[1,\lambda]^3\), (1) gives
\[
             E_i({\bf L})\ge \tfrac12 E_i(1^3)-\tfrac12 h .
\]
Indeed at each of the three changes the ratio is \(1+O(\eta)\), the one-count inequality bounds \(k(1/8)\) by \(C h\), and the error is \(O(\eta h)\). For the last statement use convexity to bound \(k(1)-k(1+\theta)\le \theta k(1/8)/(1-1/8)\), \(0\le\theta\le\eta\), in subtracting the shifts in (1). In particular
\[
       U_r(1;{\bf L})\le e^{h/2} (Cd)^4\le C\sqrt r\,d^4 .
\]
It is important that this error may be large in absolute units.

Take the successive sections with \(j=0,1,2,3\) sides equal to \(\lambda\), the rest 1. Initially \(\log M(1)\ge\log r-C\sqrt d\). The upper bound \(\log r+C d^4/\sqrt r\) holds throughout. Given a lower bound \(\log r-C_j\sqrt d\) at one section, delete the tail and use Jensen on the \(r\) remaining weights to obtain \(\log M(\lambda)\ge\log r-C'_j\sqrt d\) there. On crossing, this last log increases by \(\lambda k(1)-k(\lambda)\ge(\lambda-1)k(1)\) with the two unchanged spectators. Thus the lower bound continues, and
\[
            k(1;1,1)+k(1;\lambda,1)+k(1;\lambda,\lambda)
                    \le C\sqrt d .
\]

For each list \(B\) of zero, one or two spectators, \(H_B(t)=p_{1+|B|}(t,B)-p_{|B|}(B)\) satisfies \(H_B(\lambda)\le\lambda^{-2}H_B(1)\) by the two-direction monotonicity after (1), opening spectators as needed. For \(b=1,\lambda\),
\[
 (1-\lambda^{-2})[p_2(1,b)-p_1(b)]
 \le p_2(1,b)-p_2(\lambda,b)
 \le p_3(1,\lambda,b)-p_2(\lambda,b)
 = k(1;\lambda,b)/(\lambda b).
\]
Also \((1-\lambda^{-2})p_1(1)\le p_1(1)-p_1(\lambda)\le p_2(1,\lambda)-p_1(\lambda)\). Adding the resulting estimates and \(p_3(1^3)-p_2(1,1)=k(1;1,1)\) proves (12).

**PROVED • consequences with no new Wilson input.** One can replace condition 4 by bounded first ratio and \(\liminf{\cal D}=0\) along the same sequence. At a single size put \(R=m_1^2/m_2\). For some absolute \(C\) it suffices that
\[
                {\cal D}(s)<\exp[-C\lceil 2R\rceil^{C}] .         \tag{13}
\]
Indeed \(r\le 2R\) by (3), \(sE_{r+1}\ge8\log(1/(C'd))\) by the tail, but (10) with its crude recurrence alone would have a large cost. Instead apply (11) and (12). Put \(k=\lceil 8R\rceil,\ n/s=\exp(C_1 k\log(2k))\). Increase \(C_1\) first and then the constant in (13). On \([n,16(k+1)n]^3\) at time \(s\) the count is \(\le 2R\), so \(D_k(n)\le(2R)^{k+1}4^{1-n/s}\) as at (2444) above. This beats the cost in (6). The argument after (10) applies. Necessity of success somewhere in (13) follows from condition 6. Versions with much smaller costs can use more of the Wilson geometry.


**PROVED as a conditional comparison to two other routes.** If one also grants B Theorem 1022, specifically its implication (2164) with the hypotheses at B 33743–33755,33779, **gap failure** would imply
\[
                      {\cal D}(s)\ge c(1+\log s)^{-6}
                 \quad\text{at every sufficiently large }s .      \tag{14}
\]
Here \(c\) can depend on the matched data. Indeed \(s^4p_1(s)\le s^4p_2(s,s)\le A(s)\), so (12) bounds the full product in (2164) by \(C\sqrt d(1+\log s)^3\) whenever \(d\) is small. No separate boundedness of the pressure on the ray is needed. If one grants B Theorem 1045 (B 34502–34533), convergence of \(d\) to zero on any set of positive upper log density already suffices, by the same inequality for \(p_1\). These are comparisons with other **unverified** claims in B, for obtaining a physical gap, not proof of the whole-ray test on the representative. Neither theorem is used in (1)–(13).

**CHECKED by this run • a failed improvement.** For odd \(p\) I tried bounding a difference of shifts \(1/p\) and \(2/p\) by crossing. In (1022) (B 16791–16800), periods \((h,\ell v),(0,pv)\) change to \((p h,0),(\ell^{-1}h,v)\), with the inverse taken modulo \(p\). The second trace has time \(v\), spatial period \(p h\), and a shift. The momentum gap on the *short* circle \(v\) would have been useful at time \(p h\), but interchanging these lengths in the shifted trace is invalid. Thus this argument does not justify replacing the polynomial aspect cost of B 17243–17259 by a logarithmic one.


### An equivalent experiment for \(SU(2)\) on just one ordinary torus

**PROVED • input from a single probability law.** No ratio of partition sums needs to be an observable in this version, nor any estimate in a changed ensemble. Use the Wilson probability of time period \(t=s/8\), spatial sides \(s,s,s\), measuring two **opposite** slices \(X,Y\). At the cutoff take an even time length in steps. For the joint law \(p\) define
\[
\begin{split}
 J(p)&=\int\sqrt{p(x,y)p(x',y')p(x,y')p(x',y)}\,dx\,dy\,dx'\,dy',\\
 L_m(p)&=\sup_{\text{disjoint }B_1,\ldots,B_m}
       \lambda_{\min}\big[\Pr(X\in B_i,\ Y\in B_j)\big]_{i,j=1}^m .
\end{split}                                                       \tag{15}
\]
Here the base for densities is slice Haar, or its pushforward below. \(J\) is the affinity to swapping one end of two independent samples. Compare B 25561–25569. Write \(J_s\) for its ordered limit, \(L_m(s)\) for the upper limit in the same representative. One need not suppose pointwise convergence of optimizing sets or exchange the supremum with a limit. Put \(-\log 0=\infty\).

One has the equivalence
\[
 \boxed{\quad\mathcal C
   \quad\Longleftrightarrow\quad
    \exists m\ge2,\quad
   \limsup_{s\to\infty}\frac{-\log L_m(s)}{1+\log(1/J_s)}
                                      =\infty .\quad}              \tag{16}
\]
In fact exceeding a specified constant depending just on \(m\) at **one** \(s\) suffices. If \(\mathcal C\) holds, the least \(m\) in (16) is the final rank **plus one**.

The sets can use only the following real Wilson loops. Fix a spanning tree of the spatial lattice and take the holonomies \(U_i\) of the remaining edges transported to the root along the tree. Use the half traces of all words \(U_i,U_i U_j,U_i U_j U_k\). The \(B_i\) can be finite unions of boxes in these real coordinates. The number of edges and complexity of the sets may depend on the cutoff.

*Proof of the \(SU(2)\) specification.* Gauging the tree to identity leaves precisely simultaneous conjugation. Write the holonomies as unit quaternions \(a_i+\mathbf v_i\). Multiplication has scalar part \(ab-\mathbf v\cdot\mathbf w\) and vector part \(a\mathbf w+b\mathbf v+\mathbf v\times\mathbf w\). The given traces determine all \(a_i\), all scalar products, and all ordered triple products. The scalar products identify the configuration up to an orthogonal map on its span, and the triple products fix orientation in rank three. In smaller rank one can extend with either orientation. Conjugation by \(\cos(\theta/2)+\mathbf u\sin(\theta/2)\) for unit \(\mathbf u\) realizes the rotations by the multiplication formula. This proves separation of gauge orbits. The orbit space is compact and identified homeomorphically with its image. The joint density is invariant in the two arguments **separately** by the gauge projection, hence \(J\) is unchanged on the image. All events constructed below are functions of the orbit. Finite unions from the box algebra approximate their probabilities to arbitrary accuracy by regularity, and removing overlaps preserves convergence since both marginals coincide. This specifies all observables at bare cutoff without assuming any limit for thin Wilson loops.

*Proof of a quantitative lower bound.* If \(t/a=2l\), let \(B=T^l/\sqrt{Z_a(t)}\). The density \(p(x,y)=B(x,y)^2\) is a pointwise square by gluing, with positive square root \(B\). This is also a positive operator of Hilbert–Schmidt norm one. Use real normalized eigenfunctions \(\phi_i\), eigenvalues \(\sqrt{w_i}\),
\[
 w_i=e^{-tE_i}/M_a(t),\qquad
 J(p)=\operatorname{Tr}B^4=\sum w_i^2=Z_a(2t)/Z_a(t)^2 .
\]
Consequently \(M_a(t)\le 1/J(p)\le M_a(t)^2\). For comparison, the numerator of \({\cal D}\) when written as a fraction over \(J\) is \(1-\operatorname{Aff}(p,p_{3t})^2\), since the two square roots have inner product \(Z_a(2t)/\sqrt{Z_a(t) Z_a(3t)}\). Our event test avoids \(p_{3t}\) too.

For every \(m\)
\[
                   L_m(p)\ \ge\ c_m w_m ,\qquad c_m>0 .           \tag{17}
\]
This is a point where ordinary decay of each of a prescribed list of local correlations would not do. To prove it suppose \(w_m>0\). Write \(\Phi=(\phi_i)_{i\le m}\), \(u=\Phi/|\Phi|\) where nonzero, \(d\nu=|\Phi|^2 dx/m\). Thus \(m\int uu^T d\nu=I\). For a real function \(|f|\le1\) write \(H(f)=\int f\Phi\Phi^T dx\). For any bounded real \(f\) one has
\[
 \mathbb E f(X) f(Y)
      =\sum_{i,j}\sqrt{w_iw_j}\left(\int f\phi_i\phi_j\,dx\right)^2
      \ge w_m \|H(f)\|_{\rm HS}^2.
\]
Indeed the squares of the spectral truncations converge in \(L^1\). On the \(b=m(m+1)/2\) dimensional real symmetric matrices the operator
\(V\mapsto m\int (u^T V u)uu^T d\nu\)
has trace \(m\), is positive and has norm \(\le1\) since \((u^T V u)^2\le u^T V^2u\). Its first \(m\) eigenvalues are therefore at least \(1/(b-m+1)\). Take orthonormal eigenmatrices \(V_j\) for them and \(f_j=u^T V_j u\). The \(m\)-volume spanned by \(H(f_j)\) is at least \((b-m+1)^{-m}\).

Use \(f=\int_0^1({\bf1}_{f>q}-{\bf1}_{f<-q})dq\) and multilinearity of the exterior product. A supremum over \(m\) events loses at most \(2^m\) in this volume. Decomposing those events into their at most \(2^m\) disjoint atoms and expanding loses at most another \(2^{m^2}\). Repeated atoms give zero. The map with those \(m\) matrix columns has norm \(\le m\), since each is between zero and \(I\). Its least singular value is at least the volume divided by \(m^{m-1}\). The assertion follows, with
\[
            c_m=\big[2^{-m^2-m}(b-m+1)^{-m} m^{1-m}\big]^2 .
\]
Here and in this volume argument one can take suprema throughout. Nonzero eigenfunctions are gauge invariant. In particular the estimate uses **bounded events**, even when the eigenfunctions have arbitrarily high peaks.

With \(q=1/8\), (17) gives
\[
   -\log L_m(s)\le -\log c_m+q s E_m(s^3)+\log M(qs;s^3)
\]
if the position is finite. Thus a quotient in (16) greater than \(1-\log c_m+q C(q,m-1)\) suffices by (10), also in the missing-position case. This proves the difficult direction without a uniform count or a fixed prior choice of the events being tested.


*Proof of the converse and the rank.* In fact the two slices approach the following law exponentially in Hellinger distance. Draw one of \(r_0\) disjoint classes uniformly, then draw **independently** twice from the one-slice marginal conditioned on that class. Take infima over partitions before removing the cutoff. Here is a stability argument proving this assertion. Use squared Hellinger distance \(\int(\sqrt p-\sqrt q)^2\).

Let \(G=B/\sqrt{w_1}\), \(m(x)^2=\int G(x,y)^2\,dy\) (in this argument a row length), \(\pi=m^2/M_a(t)\) the one-slice marginal, \(P_x\) the conditional row with square root \(G(x,\cdot)/m(x)\), and let \(c(x,y)\in[0,1]\) be the inner product of two such unit rows. Then \(G^2(x,y)=m(x)m(y)c(x,y)\) for the **operator** square. Put \(\eta_x=\int d_H^2(P_x,P_y)P_x(dy)\), \(\eta=\int \eta_x d\pi\). Using \(d_H^2(P_x,P_y)=2(1-c)\), one obtains
\[
\begin{split}
 M_a(t)\eta
 &\le 4\|G-G^2\|_{\rm HS}^2+
       4\int m(x)^2m(y)^2c(x,y)(1-c(x,y))\,dx\,dy\\
 &\le 8[M_a(t)-M_a(2t)] .
\end{split}
\]
Indeed \(\|G\|=1\), the integral is \(\langle m,G^2m\rangle-\operatorname{Tr}G^4\), and \((z-z^2)^2\le z^2-z^4\) for \(0\le z\le1\).

Call rows good when \(\eta_x\le c_0\) for small fixed \(c_0>0\). Connect good rows at distance \(d=d_H(P_x,P_y)\le1/2\). The overlap of the two laws is at least \(1-d\) by Cauchy–Schwarz. Integrating the squared triangle bound against their common part shows
\((1-d)d^2\le 2(\eta_x+\eta_y)\).
Thus connected pairs have distance \(<1/4\), so this is an equivalence relation. The classes are measurable and countable by separability of the unit rows in \(L^2\). Drop null classes. Bad mass and flow between distinct classes are \(O(\eta)\) by Markov's inequality. Write \(\pi_i=\pi(\cdot\mid A_i)\) on the good classes. The joint law is within squared Hellinger distance \(C\eta\) of the subprobability \(\sum_i\pi(A_i)\pi_i\otimes\pi_i\). Indeed in each class replace \(P_x\) by its average there using convexity of squared distance in the second law and the within-class bound just proved. The average is within total variation \(\Pr(X\in A_i,Y\notin A_i)/\pi(A_i)\) of \(\pi_i\), by reversibility. Sum the costs with the class weights and include the bad mass.

The square root of this approximation has eigenvalues \(\sqrt{\pi(A_i)}\) by disjointness. In decreasing order their squared distance sum from the \(\sqrt{w_i}\) is at most \(C\eta\). To see this, expand the Hilbert–Schmidt inner product. Squared basis overlaps have row and column sums at most one, so the inner product is at most the ordered scalar product by writing both lists as integrals of indicators of initial segments. Under \(\mathcal C\), condition 6 makes \(\eta\) and the squared distance of \((\sqrt{w_i})\) from the uniform rank \(r_0\) list exponentially small in the ordered upper limit. This holds at \(t=s/8\) by (5). Consequently only exponentially small total mass lies outside the first \(r_0\) classes. Merge the leftovers into the first class and replace the class weights by \(1/r_0\). The former costs at most a constant times the leftover mass in total variation, the latter the squared distance of the square roots of the weights in squared Hellinger distance. All sets can be taken on the orbit space as above.

A matrix in (15) for this uniform product mixture has rank at most \(r_0\). Each entry changes by at most the total variation error, which is exponentially small. Thus \(L_{r_0+1}(s)\) decays exponentially, \(J_s\to1/r_0\), and (17) keeps \(L_{r_0}(s)\) bounded below. This proves (16) and the rank assertion.

**PROVED • simpler qualitative version.** Equivalently, on some unbounded sequence of these cubes the opposite-slice law approaches in total variation a mixture of a **bounded** number of products of two identical laws. The mixture may have unequal weights and overlapping components, and no speed is needed. Necessity was just proved. Conversely, with at most \(k\) products the swap affinity of the approximating law is at least \(1/k\) by keeping the common measure where both samples have the same component. Affinity is continuous under total variation by the square-root bound and Cauchy–Schwarz. The approximate rank also gives \(L_{k+1}\to0\), hence (16). This proof is in the ordered limiting sense, allowing approximations separately at each cutoff. Just measuring a finite collection of low-degree loops, or setting the number of products equal to the dimension of a chosen discretization, would not establish this condition.


### One translation in place of any count of low levels

**PROVED • quantitative obstruction.** In an ordinary Wilson representative no assertion about thermal momenta such as (1889) is needed for the following. At fixed \(s\), in the cutoff approximations translate **one** spatial direction by half its period. Use even lengths there, and equal spatial sides. Call the least excitation energy in the minus eigenspace \(E_-\), infinity if absent. Let \(X_s\) be any ordered cluster value of \(s E_-\), and \(H_s=1+\log M(s/8;s^3)\). Then
\[
                       A(s) X_s\le C H_s^2 .                      \tag{18}
\]
For infinite \(X_s\) this means \(A(s)=0\). This inequality quantifies what an anomalously high odd energy would buy, even at **one** size.

*Continuity of the odd list.* Again set \(s=1,\ q=1/8\) in the proof. Work above the common lower size and write \(H=H_s,\ X=X_s\). In the plane \((x,y)\) with two spectators remove just the pair bulk, writing
\[
       F_2(x;y)=e^{x k(y)} M(x;y)= e^{y k(x)} M(y;x).
\]
Use \(F_2^\tau\) when closing at time \(x\) by the half translation of the \(y\) circle, and \(F_2^-=(F_2-F_2^\tau)/2\). With even shifted length, the two bases \((x,y/2),(0,y)\) and \((2x,0),(x,y/2)\) generate the identical lattice of periods. At cutoff and then in the limit this gives
\[
                |F_2^\tau(x;y)|\le F_2(2x;y/2).
\]
More precisely the second reading closes time \(y/2\) by translation by \(x\) on a circle of length \(2x\). The determinant of the period lattice and the bulk subtraction agree.

Here are details ensuring that the minus list also obeys (1) when **any** spatial length is changed from 1 upwards. Start on an extraction giving \(X\). It suffices to have continuous shifted traces for the powers of one fixed, sufficiently long time (say 2) and the ordinary compactness. When changing the translated length \(y\), the second reading just given is a difference of two positive sums of time powers \(y/2\). Each sum is bounded on compact intervals around \(y\ge1\) by the corresponding unshifted mass, since \(y/2>q\), and is convex after the same time-linear subtraction. When changing a spectator, read **it** as time. Its spatial lattice now has two skew periods, with ordinary local plaquettes on their quotient. The transfer is positive by the same convolution and gauge argument. Its real trace is bounded by the ordinary one by dropping the original closing translation. These local bounds extend slightly to the left of 1 by taking the varied side as ordinary time there. One may use the all-open subtraction to keep the subtraction linear in this variable. Thus secants again give equicontinuity, with even steps when required. Take common further limits on the three paths changing successive sides, retaining their common endpoints. This argument only requires the paths to the particular final lengths in a comparison.

The power sums now identify a continuous minus sublist of the full list by the compact moment argument. Whichever full labels are used, a finite position in that sublist obeys (1). In a neighborhood of a point only a finite number of full branches can be near its value, and by continuity one can use only branches attaining that value at the point. Each satisfies the two inequalities from that point with the same ratio. Continue the inequalities along the interval by multiplying ratios and passing to endpoints by continuity. A finite value cannot terminate at infinity. This also covers emergence from the other end by reversing the path. There is no assumed global numbering by an integer momentum.

*Price of lengthening.* Put \(1\le b,c\le2\) for the spectators. Change them first and the translated length last, to \(J\ge2\). By (1) at \(v=1/4\) and the one-count estimate, the successive ratios are bounded by constants for the first two changes and \(C J\) for the last, and the shifts \(k(v)\) in all three comparisons are \(\le C H\). Hence
\[
       E_-(J;b,c)\ge c_1 X/J-CH .
\]
On this pair \(k(1/4)\le C H\), and \(M(z;u,b,c)\le e^{CH}\) for \(z\ge1,\ 1/2\le u\le2\). For \(u<1\) cross at \(z=1\) and use \(u k(1)\le k(u)\). Now for \(1/2\le u'\le u\le1\),
\[
\begin{split}
 e^{J k(u)}&\le F_2(u;J)
       \le F_2(2u;J/2)+2F_2^-(u;J)\\
 &\le e^{J k(u)/2+CH}+
       2 e^{J k(u')+CH-(u-u')c_1 X/J}.
\end{split}
\]
The odd term uses time powers from \(u'\), absorbing \(k(J)\) and the ground correction. At each \(J\) it suffices to extract anew. The pressures and \(X\) are unchanged.

If \(k(1)>0\), divide this half interval into bins \(\nu\le k(u)<2\nu\) for \(\nu=2^j k(1),\ j\ge0\). Within a nonempty bin set \(J=C_2 H/\nu\). For large fixed \(C_2\) this is at least 2 and the first exponential on the right costs at most half the left side. Taking \(u',u\) within the bin shows that its length is \(\le C H^2/(\nu X)\) for \(X>0\). Summing the geometric series gives \(k(1;b,c)\le C H^2/X\). Infinite \(X\) works by comparison with each finite lower bound. The final opening argument of (12) with \(\lambda=2\) proves (18).

**PROVED • equivalent one-direction and row tests.** One may round the spatial side to a multiple of \(2^{l(a)}\), where \(l(a)\to\infty,\ a2^{l(a)}\to0\), as well as taking even time. In (15) let \(\eta(s)\) be the ordered upper limit of the average squared distance between conditional rows at the two ends of a sample, as defined in the proof of (16). The following each characterize \(\mathcal C\) on a sequence \(s\to\infty\) with \(1/J_s\) bounded.
* \(X_s\to\infty\).
* The trace with the single half translation, divided by the ordinary trace at time \(s/4\), tends to 1.
* \(\eta(s)\to0\).

Indeed the second test gives the first since the odd heat sum is half the trace deficit times the normalized count. The first gives condition 4 by (18). For the third use the good-class construction above at the cutoff. Translation by \(1/2^{l(a)}\) of the spatial period permutes those classes exactly, preserving their weights, since it acts simultaneously on the two slices preserving the density and all row distances. The half translation fixes each class except in orbits of size \(2^{l(a)}\). Each exceptional weight is at most \(2^{-l(a)}\). The operator norm on the odd subspace of the square-root approximation is therefore \(\le 2^{-l(a)/2}\), including zero on the bad rows. Consequently
\[
   \sqrt{\exp(-tE_-)/M_a(t)}
              \le C\sqrt{\eta}+2^{-l(a)/2},\qquad t=s/8
\]
with cutoff lengths understood. This proves the first test from the third. Conversely condition 6 implies the third exponentially, and the same bound on the largest odd weight gives the second by taking one more power and summing. It is enough to take a favorable ordered sublimit for any of these tests. This avoids inferring an action of a connected group from a sequence of finite permutation groups.


**PROVED • additional consequence at a single passing size.** Even without a bound on \(M\), **every** one of the \(r\) positions in (3) is invariant under this half translation in the indicated roundings, for small enough absolute \(d\). More precisely the corresponding spectral subspace is invariant pointwise at all sufficiently good approximants for fixed \(s\). Choose at cutoff a unit eigenfunction \(f\) in the band, simultaneous for the cyclic group of order \(2^l\), \(l=l(a)\), of translations used above. The normalized positive-kernel transfer raised to \(s/8\) in physical units is a contraction with Rayleigh quotient at least \(1-C\sqrt d-o(1)\) on \(f\). The vector \(|f|e^{3i\arg f}\) has quotient at least \(1-9(C\sqrt d+o(1))\). Indeed its loss from the quotient on \(|f|\) is at most nine times the corresponding loss for \(f\), by the geometric sum inequality for the difference of two unit phases. Thus it has a nonzero projection onto the band by (3), retaining the tripled character. Repeat with an eigenfunction at that character. If the original residue is odd, the multiples by \(3^j\) give more than \(r\) distinct residues for large \(l\) since any fixed finite list of those distinct integers stays distinct modulo \(2^l\). This is impossible. This use of the phase-power device (compare B 17966–18018) requires neither a momentum cutoff nor an eigenvalue simplicity assumption at the limit. It bounds the entire odd heat weight at \(s/8\) by \(Cd\). By itself this bound does **not** bound the rank.


### The aspect required at one size

**PROVED • linear aspect test.** Take the ordinary Wilson limits with all fixed positive lengths available, as in B 17285–17293. Denote this version of T by T\({}^+\). I use the availability, not a bound uniform as a length tends to zero. Write \(R_s=1/J_s\). Each of the following at **one** size is equivalent, as an existence test, to \(\mathcal C\).
\[
  \begin{array}{ll}
     A(s)M(s;s^3)^3<c, & {\cal D}(s) R_s^{6}<c,\\
     X_s>C H_s^2 R_s^3,&
     L/u>C M(u;L^3).
  \end{array}                                                       \tag{19}
\]
The constants may be different absolute constants. The last test gives a physical gap under M of at least
\[
           \frac c u\,\log\frac{L/u}{M(u;L^3)} .
\]
Compare the quadratic cost at B 17214–17259. The change here is to shift an additional spectator and take its **individual Fourier coefficients**. A cube gives the same geometry after the exchange, and orthogonality in the other shift is unnecessary. I include the proof of the momentum estimate this uses. Propagation uses a fixed prime, with a refinement of B §§231–235, 416 (B 16940–17250, 26508–26586) to avoid losing the rate.

Necessity of the aspect test follows by condition 6, fixing sufficiently large but **constant** \(L/u\) once the final rank is known. The first test gives the last by (11), taking \(u=s,\ L/s=C'M(s;s^3)\) with large fixed \(C'\). The second and third give the first by (12), (18) and \(M(s;s^3)\le R_s\). All three are necessary somewhere under condition 6 and the half-translation result.

*Propagation with one prime.* This part needs only T. Fix \(k=4\), a small constant \(\sigma>0\), a much smaller \(\delta>0\), then a sufficiently large **fixed prime** \(p\), and finally \(R\) sufficiently large in terms of all these constants. Set \(n=p t,\ B=R n\) where \(t>Q\). Write \(I_d\) for the normalized heat weight of all nonzero residues under translation by \(1/p\) of spatial side \(d\), taking limiting readings with step lengths divisible by powers of \(p\) tending to infinity. It suffices to have
\[
        U_r(t),\ I_d(t)\le e^{-D}\quad
        \text{on }[n,B]^3,\ \text{all such readings and all }d,
        \qquad D\ge C_* r                                           \tag{20}
\]
for any finite \(r\ge1\). This yields \(\mathcal C\) with rate at least \(cD/t\).

Here is a more flexible iteration also used in (22). Enlarge one spatial axis at a time from \([n,B]\) to \([n,k^3B]\), using \(w=k^j t,\ j=0,1,2\) at the three steps. After a round rescale \(t,n,B\) by \(k^3\). Relabel the current exponent as \(D\). Use the induction conditions
\[
   I_d(w)\le e^{-D},\quad M(w)\le r+1,\quad
                     \#\{E_i\le\delta D/w\}\le r .
\]
They follow initially from (20). Take \(D\) a sufficiently large multiple of \(H_r=1+\log r\). A step uses \(m\) interpolation nodes specified below. It replaces \(w,D\) by
\[
         x=k w,\qquad D'=kD-C(m+H_r),
\]
whenever the loss is at most \(kD/2\). The constant \(C\) is fixed and sufficiently large.

Keep two spectators \(b,c\) in their current ranges, use the pair subtraction and denote its residual by \(\kappa\) as distinct from \(k\). Set, for \(x\le h\le4x\),
\[
 P_h(y)=e^{-hy\kappa(x)/x}F_2(h;y),\qquad
 Q_h(y)=e^{-hy\kappa(x)/x}F_2(y/p;p h).
\]
Read in \(y\), both are positive sums of powers with bases at most one by crossing and decrease of \(\kappa\). For \(B/2\le y\le k^3 B\), both \(v=y/p\) and \(p h\) are in \([n,B]\), and \(v/w\ge R/(2k^2)\). Truncating \(Q_h\) in its displayed orientation to \(E_i(p h)\le\delta D/w\) costs at most \((r+1)\exp[-(v/w-1)\delta D]\le e^{-2kD}\).

On \([B/2,B]\) use the reciprocal shift \(l/p\leftrightarrow l^{-1}/p\) of B 16791–16800. The period lattice generated by \((h,l v),(0,pv)\) has the basis \((p h,0),(l^{-1}h,v)\) for \(l\ne0\bmod p\). Remove both shifts at cost at most \(4 e^{-kD}\) by time powers on the two nonzero-residue lists. This comparison holds also for \(P_h\) with any multiple of \(1/p\) in **a spectator**, by first dropping that shift at cost \(2e^{-kD}\). These spectator versions are still positive moments in \(y\). Read the skew spatial quotient as after (18). Its top base is at most the ordinary one at \(h\) by dropping the original closing in the other orientation and taking arbitrarily long \(y\)-roots at cutoff. This proves the base bound also after normalization.

Take moments starting at \(B/2\) with stride \(B/(8m)\). Write \(z\in[0,1]\) for a stride power. For the truncated \(Q_h\) measure choose \(m\) nodes \(z_i\in[0,1]\), repetitions allowed, satisfying
\[
              \int\prod_{i=1}^m(z-z_i)^2\,dQ_{\rm tr}\le e^{-kD}.
\]
Here the measure includes the starting power. For (20) take \(m=r\) and use every atom, padding as needed. The zeroth through \(2m\)-th moments differ from those for \(P_h\) and each spectator version by at most \(7e^{-kD}\), so the analogous product integral on them costs at most \(e^{-kD}(1+7\cdot4^m)\). For \(B\le y\le k^3 B\) interpolate \(z^a\), \(a=(y-B/2)8m/B\), at the nodes with double multiplicities. The polynomial of degree below \(2m\) has coefficient sum at most \(e^{2a}\) by Newton's formula and the derivative bounds \(a^j\). Rolle's theorem bounds its error by \(a^{2m}\prod(z-z_i)^2/(2m)!\). Thus
\[
      |P_h(y)-Q_h(y)|\le e^{-kD+C m}
\]
also for each spectator version. The constants do not use the dimension of the skew transfer.

For precision on grids, start with any target rounding of increasing divisibility, keep its spectators for the nodes and its shift if any. Use \(h\) of increasing divisibility. Each basis change or division loses at most finitely many powers of \(p\). For the positive moments take any further weak limit of the measures on \([0,1]\), whose masses are bounded by ordinary traces. The starting mass and all positive-order integrals used here pass, since the actual first length and all limiting positive differences can be rounded with vanishing physical errors. Thus the assertion applies to all indicated readings and any fixed finite number of steps.

For fixed new \(y\) read the two sums as powers of orders \(h/x\) on
\[
 Z_i=e^{-x E_i(y)-\rho},\qquad W_i=e^{-p x E_i(v)-\rho'},
 \qquad \rho=y\kappa(x)-x\kappa(y),\quad
 \rho'=y\kappa(x)-p x\kappa(v).
\]
The shifts belong to \([0,C H_r]\) since \(y,v\ge x\) and
\((n-w)\kappa(w)\le\log(r+1)\). At \(h=x\), subtract the average over the \(p\) shifts in each direction from \(P_x\). The difference is \(e^{-\rho} I_d(x)\). For the growing direction itself use the reciprocal identity **at the target** and remove the reciprocal shift at cost \(\le 2e^{-kD}\), since the other reading is on the old box. For the spectators use the extension just proved. This gives \(I_d(x)\le e^{-D'}\).

*Counting with a polynomial.* Use \(q=\lfloor \sigma kD\rfloor,\ z=Z_i^{1/q}\) or \(W_i^{1/q}\). Test
\[
       B_q(z)=z^q\sum_{j=0}^q{q+j-1\choose j}(1-z)^j .
\]
It lies in \([0,1]\) by the binomial series and is \(1+O(e^{-c q})\) for \(z\ge15/16\) by bounding omitted coefficients by \(2^{q+j}\). At \(z\le1/256\) it costs at most \(8^q z^q\le 2^{-q} z^{q/2}\). All powers come from \(1\le h/x\le 2\) and the coefficient sum is at most \(e^{C_1 q}\) with numerical \(C_1\). Thus testing both lists gives error \(\le e^{-cD}\) by small \(\sigma\), since \(C m\) in the interpolation error can be taken at most \(kD/2\). On the new list \(E_i(y)\le\delta D'/x\) implies \(z\ge15/16\) by \(\delta\ll\sigma,\ H_r\ll D\). On the old list \(z\ge 1/256\) implies \(E_i(v)\le\delta D/w\) by large \(p\). The sum of \(W_i^{1/2}\) is at most \(r+1\). Thus the new count is at most \(r+O((r+1)e^{-cD})\), hence at most \(r\) by integrality. Moreover \(M(x/2;y)\le(r+1)^{C}\) by the one-count bound from \(w\) at length \(n\). Thus
\[
              U_r(x;y)\le(r+1)^C e^{-\delta D'/2}\le 1,
\]
which gives the new count bound for \(M(x;y)\). On the old part just use time powers and the decrease of the cutoff energy. This proves the induction.

An extra rule is useful. Let \(V\) denote spatial volume, fix a subtraction coefficient \(c_*\), and put
\(S=\sum_{E_i\le\delta D/w}(\alpha_i-c_* V)^2\)
on each current section. In units fixed for a run of steps, assume \(x\ge1\) and
\[
        1+|C_0|\le e^{\nu D},\qquad
        C_0=y\kappa(x)+x V(p_2(b,c)-c_*),\qquad V=ybc ,
\]
for sufficiently small fixed \(\nu>0\). Then
\[
                  S_{\rm new}(y)\le p^2 S_{\rm old}(v)+e^{-cD}.
\]
To see this use the same test multiplied by
\[
        x^{-2}\left(C_0-q\sum_{j=1}^q (1-z)^j/j\right)^2 .
\]
The logarithm series inside approximates \(-q\log z\) before subtraction to \(O(e^{-c q})\) on \(z\ge1/256\). Thus the squared multiplier there is within \(O(e^{-c' D})\) of \((\alpha_i-c_*V)^2\) on the first list and \(p^2(\alpha_i-c_*V/p)^2\) on the second by the common subtraction. On \(z<1/256\) use \(B_q\)'s small bound and \(q\sum_{j\le q}1/j\) for the log term. Positivity permits dropping unwanted terms on the new side. There are at most \(r\) terms needing approximation on each side by the count just proved and the old bound. The degrees now use \(1\le h/x\le4\), the coefficient sum is \(\le e^{C_2q+2\nu D}\) with numerical \(C_2\). Choose \(\sigma\) small also for this, then \(\nu\ll\sigma\), and \(D/H_r\) sufficiently large throughout. This proves the rule. Dividing by spatial volume squared cancels the factor \(p^2\) **exactly**.

With \(m=r\), (20) follows by iteration without the extra rule. The loss is \(O(r)\) per step, so all exponents are at least a constant times the initial \(D\) multiplied by the growth factor in time, for large \(C_*\). At successive starting cubes \(E_{r+1}\) stays above a constant times the initial \(D/t\) and \(M(n/8)\le r+1\). This proves (9). The eventual rank is at most \(r\), so the rate in (30) is at least the same lower bound by its **all fixed positions** assertion. The qualitative implication uses no field input.

*Starting (20). A Fourier estimate on the cube.* Put \(L=1\) by choice of units, \(N=L/u,\ M_0=M(1/N;1^3),\ H_0=1+\log M_0\). For a prime \(l\le N\) take time \(1/l\). In one spatial direction make a closing translation by \(d/l\), and in a spectator by \(a/l\). Denote the top-normalized trace by \(f(d,a)\). For \(d\ne0\) one has
\[
           f(d,a)=f(d^{-1},ad^{-1}),\qquad
   f(d,a)=\sum_{b,s\bmod l} w_{b,s} e_l(bd+sa),
   \qquad e_l(z)=e^{2\pi i z/l}.
\]
The \(w\)'s are **positive or zero**, sums of the ordinary excitation weights at these two residues. Indeed on the grid with equal sides divisible by \(l\), in the plane and spectator the periods include \((1,d,a)/l,(0,1,0),(0,0,1)\). They equally have the basis \((1,0,0),(d^{-1},1,ad^{-1})/l,(0,0,1)\), with the second vector reduced modulo integer periods as needed. Exchange the time and active axes. The top normalization is identical. This is an exact Wilson identity.

For \(s\ne0\), Fourier transformation in \(a\) gives
\[
       \left|\sum_b w_{b,s} e_l(bd)\right|
                      \le \sum_b w_{b,ds}\quad (d\ne0).
\]
Each nonzero spectator class occurs once on the right as \(d\) varies. Include \(d=0\) at cost at most \(M_0\), then invert. Thus
\[
                    l w_{b,s}\le 2M_0\quad(s\ne0).
\]
No bound on the number of terms in a cell is needed. The argument already works before refinement with \(M(1/l)\) there. In particular **each** energy with a nonzero spectator residue is at least \(l\log(l/(2M_0))\) in these units. Any axis can be the spectator.

*Why simultaneous divisibility is harmless.* I verify the following weak momentum estimate using the ideas of B 9266–9276, 17297–17395, 17859–17897. On this cube the limiting rational translations have integer labels \(k_i\). When \(N\) is large, \(M_0\le N\), every label at \(E_i\le N\log N\) has \(|k_i|\le N^C\) for an absolute \(C\). No control on the actual integer representatives of discarded mesh momenta is being assumed.

Use the two pairs of axes \((1,0),(0,1)\) and \((1,1),(1,-1)\), leaving two spectators fixed at 1. Write \(A_0(t,b;r),D_0(t,b;r)\) for the masses with period vectors \(t e+rb f,b f\) in the respective frames \((e,f)\), with the all-open density subtracted using area \(tb,2tb\), respectively. Both have positive time transfers and unitary closing. For the diagonal cut by height \(x_0+x_1\), retain spectator links and a Gaussian variable for each face having two opposite corners at that height. If \(U,V\) are the path matrices along those two halves from one corner to the other, the face weight is \(e^{-\beta\|U-V\|^2/(2d)}\) in the real Hilbert–Schmidt metric, \(d\) the matrix dimension. It factors by averaging \(e^{\sqrt{\beta/d}\langle g,U\rangle-\beta\|U\|^2/d}\) times the same expression for \(V\) over a standard Gaussian \(g\). This follows by completing the square. Put half spectator weights at the cuts and integrate the crossing links in each strip. The strip kernels are Hilbert–Schmidt by bounded change of Gaussian linear terms. Reflection exchanges the two paths in the same traversal order. Thus the step of two heights, identified by \((1,1)\), is a strip times its adjoint and commutes with \((1,-1)\) translations.

Unshifted diagonal log masses are bounded on compact rectangles. On the grid \(D_0(w,mw;0)\le A_0(w,2mw;0)\) for integers \(m\) by reading the first axis and dropping the shift. Upper bounds away from zero follow by decrease of log density in both directions. For a lower bound \(D_0(w,2w;0)\ge A_0(2w,2w;0)\) by adding the half shift before changing axes. Separate convexity then gives local lower bounds by bracketing this point with the target and an outside point in each coordinate. T\({}^+\) suffices here. For any fixed rational shift the identity (1022) holds in both frames within the frame. Uniform local derivative bounds in time follow by using an earlier time on the unshifted list and bounding the leading exponent by an unshifted sum. The reciprocal identity gives continuity in space, using times divided by that fixed denominator.

Extract both traces on rational shifts by compactness. On a section, round to a multiple of slowly growing factorials. At each finite position retain all the residues along a subsequence. They give a character of \(\mathbb Q/\mathbb Z\). Positive powers and the earlier-time tail identify at each energy the sum of the characters, hence their finite multiset by Fourier inversion at all denominators. At a separated finite cluster that multiset is locally constant in the section. Indeed each fixed denominator gives local constancy by continuity and discreteness. On a connected interval where the cluster stays separated it is therefore constant at every denominator. This also proves continuity of any ordered sublist by label, as after (18).

The pure lattice comparison
\[
                A_0(t,b;t/b)=D_0(b/2,t;b/(2t))
\]
holds for rational \(t/b\), by the negative shift on the left and reflection symmetry. It forces ordinary integer labels. Here are details since mere compatibility of residues is insufficient. Set \(y=t/b\) near 1 rational holding \(b\) fixed. To any precision the two sides are finite sums of characters at \(y\) and \(1/(2y)\) with constant **positive** weights, by truncation at separated clusters and continuity near 1. If a label on the first side has character \(\chi\) which is not an ordinary integer frequency, include it and take approximation error smaller than a quarter of its weight. Multiply by \(\bar\chi(y)\), set \(y=xD/m\) with \(D\le m\le(1+\delta)D\) integers and \(x\) uniform on \(1+\{0,\ldots,\lfloor\delta n!\rfloor\}/n!\). Use small fixed \(\delta>0\). A nonordinary character at \(c x\) has mean tending to zero for fixed nonzero rational \(c\). Otherwise its angle in turns at \(c/n!\), reduced to \([-1/2,1/2]\), times \(n!\) has a bounded subsequence by geometric summation. A limit there gives a real frequency on every rational, hence an integer frequency for the original character. Thus in the limit \(n\to\infty\) the real average on the first side is at least the chosen weight. Other surviving differences have ordinary frequencies, so are nonnegative in real part for sufficiently small \(\delta\).

For a single character on the second side its value is \(z(x)^m\). The polynomial \(\sum_m\bar\chi(xD/m)z^m\) has expected supremum over the unit circle \(O(D^{3/4})\) in upper limit. Indeed square its modulus and use Cauchy–Schwarz in the \(O(D)\) Fourier coefficients. The mean fourth integral on the circle counts at most twice the squared number of terms, since integration forces equality of the two pair sums of indices, and averaging \(x\) in the limit forces equality of reciprocal sums. These determine the unordered pair. Divide by the number of terms and take \(D\to\infty\) for a contradiction. Fixing \(t\) and using \(y=b/(2t)\) proves the same for the second frame. The traces now extend continuously to real shifts by truncation.

For the quantitative bound take \(j=\lfloor N/8\rfloor,\ h=1/j+x,\ 0\le x\le d_0=1/(2j)\). The periods \((h,x),(0,1)\) give
\[
 A_0(h,1;x)=D_0(1/(2j),jh;\phi(x)),\qquad
             \phi=1/j-1/(2j^2h).
\]
Indeed \(j\) times the first period plus the second is \((jh,jh)\). The identity extends from rational ratios. For \(K=k_i\ne0\) integrate both sides against
\((1-x/d_0)e^{-C_0 H_0 x} e^{-2\pi i Kx}\) and take the real part. The cube top exponent satisfies \(\beta\le C H_0\). To see this, increase the four lengths one at a time to infinity. Each density drop is bounded by \(C H_0\) by the one-count bound from time \(1/N\), also at opened spectators. Choose \(C_0\) large. Every term on the left contributes nonnegatively since a convex decreasing exponential times the positive part of the triangle is a positive mixture of \((a-x)_+\) on \(x\ge0\) by its second derivative, with nonnegative cosine transform. The \(i\)-th term contributes at least
\[
                     c\,e^{-E_i/j}/(j+H_0+E_i).
\]

On the right the heat weights, grouped by tangential momentum, have summed suprema and total variations at most \(e^{C H_0}\). For detail, on \(1\le b\le3/2\) the diagonal unshifted masses at \(1/(2j),1/(4j)\) are bounded by \(e^{C H_0}\) by density decrease from \(D_0(1/(4j),1/2;0)\le A_0(1/(4j),1;0)\). For \(t,b\ge1/2\) subtract \(C H_0 tb\) so the masses decrease separately, using \(D_0(1/2,1/2;0)\le A_0(1/2,1;0)\). The proof of (1) thus applies with \(D_i=C H_0 b-\alpha_i^\circ(b)\), where \(\alpha_i^\circ\) is the diagonal exponent before this last subtraction. It gives \(|(\alpha_i^\circ)'|\le C(H_0+|\alpha_i^\circ|)\) on the indicated interval, also on each ordered sublist at fixed momentum. Integrating the derivative of the weights and paying with the earlier time proves the variation assertion.

For every integer \(h'\), the unweighted integral on every subinterval with phase \(2\pi(h'\phi-Kx)\) costs \(C/\sqrt{|K|}\). For \(|h'|<|K|\) use \(\phi'\le1/2\) and monotone phase derivative. Otherwise \(|h'\phi''|\ge c|K|\). Remove the portion with derivative smaller in modulus than \(\sqrt{|K|}\), of length \(O(1/\sqrt{|K|})\), then integrate by parts on each remaining interval. Partial integration with the amplitudes bounds the whole right side by \(e^{C H_0}/\sqrt{|K|}\). Comparison gives the claimed polynomial bound.

*Using the primes.* There are primes in \([c_0 N,N]\) with product \(\ge e^{c_1 N}\) for large \(N\), with small fixed \(c_0,c_1>0\). Indeed the log least common multiple through the integer part of \(N\) is \(O(N)\) by summing costs of doublings. Prime powers in \((i,2i]\) each add a factor of their prime to the central binomial coefficient by the factorial valuation formula. Conversely the least common multiple through \(2i\) contains that coefficient by the same formula, giving a linear lower bound on the log by \(4^i/(2i+1)\). Powers other than primes cost \(O(\sqrt N\log^2 N)\). Subtract at \(c_0 N\).

Consequently for \(N>C M_0\), with \(C\) large, all nonzero momentum positions on the cube satisfy
\[
                     E_i\ge c N\log(N/M_0).
\]
Otherwise every integer component is divisible by every one of those primes by the Fourier estimate, so all vanish by the polynomial bound. For \(r=\lceil\sqrt{N M_0}\rceil\) the same energy bound holds above rank \(r\) by counting at time \(1/N\).

Use the **fixed** prime \(p\) and \(R\) from (20), with \(n=1,\ t=1/p\). For the ordinary position \(r+1\) and each first nonzero residue modulo \(p\), apply (1) on \([1,R]^3\) with \(v=1/N\). The count and shift estimates of (10) with fixed enlargement bound the final log count at \(v\) and the additive losses in energy by \(C_R H_0\). Thus the energy lower bounds persist up to a constant factor, and taking powers from \(1/N\) gives (20) with \(D=c' N\log(N/M_0)\), as large a multiple of \(r\) as required. For the readings at noncube sections use the projected-list comparison starting at the cube. A given reading can be further extracted on the relevant path. Its fixed-denominator labels at the equal cube agree with those obtained above, by the single-shift continuity and uniqueness argument. Restoring units proves (19).

### A check against overclaiming from positivity

**PROVED • an obstruction with all four directions crossed.** Even a simple leading position, unit multiplicities, positive time sums in every axis, the openness bounds, (1), and bounded counts at *every fixed aspect* will not prove the small-error conclusion. Here is an explicit massless table. This is **not** an \(SU(2)\) counterexample.

Write the four periods as \(l=(t,L_1,L_2,L_3)\), \(V_4=\prod l_i\), \(V_3=\prod L_i\). Set \(H_d(u;l)=\sum_{n\in\mathbb Z^d}\exp[-u\sum(2\pi n_i/l_i)^2]\), using only the specified \(d\) lengths. Put \(\theta(a)=\sum_{n\in\mathbb Z}e^{-\pi a n^2}\),
\[
\begin{split}
 I(l)&=\int_0^\infty[H_4(u;l)-V_4/(4\pi u)^2-(1-e^{-u})]\,du/u,\\
 J(t)&=\int_0^\infty[H_1(u;t)-t/\sqrt{4\pi u}-(1-e^{-u})]\,du/u,\\
 F(l)&= V_4^{1/2}\,e^{I(l)-J(1)}
                       \prod_{i<j}\theta\big(V_4/(l_i l_j)^2\big).
\end{split}
\]
The Gaussian Fourier series on a circle gives
\(H_1(u;t)=t(4\pi u)^{-1/2}\sum_{m\in\mathbb Z}e^{-m^2t^2/(4u)}\)
by periodizing the Gaussian, hence also \(\theta(a)=a^{-1/2}\theta(1/a)\). This proves convergence at zero. At infinity use the original sums. Substitution \(u=t^2 v\) gives \(J(t)-J(1)=-2\log t\), by integrating the difference of exponentials in their rate.

Split \(H_1H_3\) into its zero image \(t H_3/\sqrt{4\pi u}\) and the rest, and in the latter take out the spatial zero mode giving \(J(t)\). The zero image with volume subtraction contributes \(t C({\bf L})\), where
\[
 C({\bf L})=(4\pi)^{-1/2}\int_0^\infty
       [H_3(u;{\bf L})-V_3/(4\pi u)^{3/2}]\,du/u^{3/2}>0 .
\]
This scales as inverse length. The remaining terms give
\(-2\sum_{n\ne0}\log(1-e^{-t\omega_n})\)
where \(\omega_n^2=\sum (2\pi n_j/L_j)^2\). Indeed the integral of
\(u^{-3/2}e^{-b^2/(4u)-a^2u}\) is \(2\sqrt\pi e^{-ab}/b\) for \(b>0,a\ge0\). Substitute \(z=b/(2\sqrt u)\) and differentiate the resulting Gaussian integral in \(ab/2\), inverting \(z\) to see that the derivative is minus twice the integral. Use monotone summation, then the log series.

Invert just the three theta factors involving \(t\). Their joint prefactor \(t^{3/2}/\sqrt{V_3}\) exactly cancels \(\sqrt{V_4}/t^2\). Thus
\[
 F=e^{t C({\bf L})}
       \prod_{n\ne0}(1-e^{-t\omega_n})^{-2}
       \prod_{j=1}^3\theta(t L_j^2/V_3)^2 .
\]
Both products expand with unit state weights, a simple top and strictly positive excitations. The same representation holds in every direction by symmetry. At uniform scaling all normalized energies scale inversely and the count is constant for each fixed aspect. The log density opens to zero with all sides large by power monotonicity and scaling, and a single heat bound gives the compactness estimates above. The defect is a strictly positive constant by (2), since two distinct positive weights already forbid zero. For tensor powers \(F^n\) the defect is \(R^n-S^n\), where \(R>S>0\) are the two ratios for \(F\), \(R>1\). Thus it can exceed any fixed tolerance. This calculation keeps the zero modes in the table. Dropping them from a determinant without checking the time-dependent prefactor would not give the asserted integer trace model.


### Finitely many geometric samples, with only a lower cutoff on lengths

**PROVED • strengthening of 1207.** Use just ordinary cubes. Fix **any** factor \(b\ge2\). For \(0<\epsilon\le\epsilon_b\) sufficiently small, test \(s_j=b^j s_0\) in range. After the first success put \(R_0=Z(s_0/8)^2/Z(s_0/4)\) on that cube. It suffices to keep passing the test **only up to and including the first sample** with
\[
                  s_j\ \ge C_b\left(1+\frac{R_0}{\log(1/\epsilon)}\right)s_0 .
                                                                     \tag{21}
\]
This implies \(\mathcal C\), with gap at least \(c_b\log(1/\epsilon)/s_0\). For a qualitative conclusion one can also stop at \(s_j\ge C_{b,\theta} R_0^\theta s_0\) for any \(\theta>1/8\), as shown after (28). Existence of such a finite run is also necessary under \(\mathcal C\). In particular one sample per doubling works on the infinite ray. Here is a further one-size improvement under T alone, without integer momentum labels or T\({}^+\). For **any fixed** \(\xi>0\), the single test
\[
                       {\cal D}(s) R_s^{1+\xi}<c_\xi                   \tag{22}
\]
suffices. Under T\({}^+\) the gap is at least \(c'_\xi\log(1/{\cal D}(s))/[s(1+\log R_s)]\). In particular with the squared first ratio this is at least \(c/s\). The constants in these statements are existence constants. Gap assertions here and in (19) use M.


**Proof, local control from two samples.** The following use of the triangle is helpful. At the second size \(p\) of a passing pair \(p/b,p\) we have \(A(p/b)\le C\sqrt\epsilon\) by (12). Thus by density monotonicity and (1), for a fixed small absolute \(a>0\), on \([(1-a)p,(1+a)p]^3\) the original rank \(r\) at \(p\) satisfies
\[
   p E_r+p\beta\le C_b\sqrt\epsilon,\qquad
                U_r((1-a)p)\le C_b\epsilon .
\]
Use \(v=p/b\) in each change and take \(a\) small enough that the accumulated factor on the energies is \(<2\) in either direction. The first step of rank locking starts at the **second** sample. Below we give the required comparison of its rank with \(R_0\).

Temporarily subtract one more multiple of the four-volume in the log, so the new exponents \(\alpha'_i({\bf L})=\alpha_i({\bf L})-c\prod L_i\) have first \(r\) mean zero on \(p^3\). Thus \(|c|p^4\le C\sqrt\epsilon\). The new square sum \(Q'\) at time \(p\) is \(O(\epsilon)\) there by (3). It has the same bound with a \(b\)-dependent constant throughout the indicated small box. Indeed with two spectators fixed, take the three lengths \(l<z<u\) there and put \(q_2(y)=\sum_{i\le r}\alpha_i'(y)^2/(2y)\). The triangle gives
\[
 \left|q_2(z)-\frac{u-z}{u-l}q_2(l)-\frac{z-l}{u-l}q_2(u)\right|
   \le C_b\sqrt\epsilon\sum_{y=l,z,u} q_2(y)+C_b\epsilon/p^3.        \tag{23}
\]
There is no inverse small spacing needed in this estimate, even for a much shorter interval. In each occurrence with second coordinate \(y\), subtract the two Taylor remainders **before** dividing by \(u-l\). The derivative in the first coordinate of the band remainder after division by \(xy\) is bounded by \(C \max |p\alpha'_i|\, q_2(y)\), by the exponential series. For the tail reserve slightly earlier time, say \(p/2\), in the preceding application of (1), so its derivative costs \(O_b(\epsilon/p^3)\) by exponential domination. This proves (23). First take \(z=p\) and the two endpoints. Positivity bounds both endpoint values by \(C_b(q_2(p)+\epsilon/p^3)\). Then use the same inequality for every intermediate \(z\). Repeat in three coordinates. The \(V_2\) argument of (5) now extends \(Q'+T'\le C_{b,J}\epsilon\) at time \(p\) to **every fixed** \([p,Jp]^3\). It only needs the initial small box and a fixed smaller increment in \(V_2\).

For rank control from the first sample, (11) and (12) there give
\(M(p/b;p^3)\le R_{p/b} e^{C b^3\sqrt\epsilon}\).
Thus \(r\le C_b R_0\) at the second sample by (3). In subsequent comparisons from \(p\) to \(bp\) the above extension with \(J\ge b\) locks the rank. Equivalently use (1) with \(v=p/b\), with a bounded factor in both directions, so the first \(r\) stay close and the next is separated. No equality to the very first rank is required. Between a sample \(p\) and \(bp\) one may keep that sample's subtraction. For any intermediate \(P\), \(Q'\) at time \(P\) is still \(O_{b,J}(\epsilon)\) on \([P,JP]^3\), and \(U_r(P)\le C_{b,J}\epsilon\), by extension and time powers.

This already proves the **infinite** sampling claim. For any late tested length \(s\) or length between tests choose \(p\le s/8<bp\) a sample with a predecessor. Take \(J=8b\) (or larger), use the weights \(e^{(s/8)\alpha'_i(s^3)}\) in (2) and test \(c=1\) there. On the band the cost is \(O_b(\epsilon)\), the tail costs as much, and the prefactor is bounded. Thus \({\cal D}(s)\le C_b\epsilon\) at all \(s\ge8b s_0\). This second proof of sampling does not require (2570).


**Proof, entering (20).** Fix its \(k,p,R\). Use a scale \(P\) with an ordinary tail \(U_r(P)\le e^{-D}\) on \([P,H P]^3\), for fixed \(1<H<p\). Here \(D\ge L r\), with \(L\) a sufficiently large absolute constant depending on the fixed choices including \(H\). Suppose on the larger box through \(R p P\) we have the following bounds, with \(\zeta>0\) as small a fixed constant as needed:
\[
  P E_r\le\zeta D,\qquad \log M(P/2)\le C+\log r,\qquad
  P k(v)\le\zeta D
\]
for the changes from \(H P\) upwards in each direction with some \(v\le P\) in (1). From \((HP)^3\), (1) gives \(P E_{r+1}\ge cD\) on \([pP,RpP]^3\), with ratios bounded in terms of \(H,p,R\). Hence \(U_r(P)\le e^C r e^{-cD/2}\) there. The first \(r\) are stationary modulo \(p\). At the cutoff use the normalized transfer power nearest physical time \(P/D\). Its first \(r\) eigenvalues are at least \(e^{-\zeta}-o(1)\), the others at most \(e^{-c}+o(1)\). Use the phase argument after (18), now **doubling** on a generator of order \(p^l\). A character nonzero modulo \(p\) would produce more than \(r\) different residues for large \(l\), impossible by the Rayleigh bound for small \(\zeta\). This short power needs no separate trace limit. Thus (20) applies with \(t=P\) and a smaller constant times \(D\), giving a rate at least \(c'D/P\).

In the sampling proof these assumptions hold at any intermediate scale \(P\ge 2b s_1\) up to the last sample once the tail exponent reaches \(Lr\). Use (12) at a sample in \([P/(2b),P/2]\), and (11) for the count. Its rank is \(r\). The local control, including on \([P,RpP]^3\), applies with the needed fixed constants.

**Proof, amplifying the tail.** Fix \(1<H\le16\). Start with \(U_r(P)\le e^{-D}\) on \([P,HP]^3\). Enlarge the three spatial sides in turn at **fixed** time, then raise the time power once. The step for \(B>1\) is
\[
         P\mapsto BP,\qquad D\mapsto B[D-3m(\log B+C_H)].           \tag{24}
\]
Here \(m\ge1\) is integral, \(C_H\) fixed and \(3m(\log B+C_H)\le D/2\). Choose one volume subtraction throughout \([P,HBP]^3\), set \(a_i=HBP|\alpha'_i|\), and require there
\[
   \max_{i\le r} a_i\le m,\qquad
   \sum_{i\le r}e^{C a_i}\left[(C a_i/m)^{2m}
                     +(C a_i)^{m+1}/(m+1)!\right]\le e^{-D}          \tag{25}
\]
for \(C\) sufficiently large.

At one step let \(D'\) be the current exponent. Apply \(V_{2m}(P,z)\) to the primed exponents with \(\sigma=(H-1)/(4m)\). On \(P\le z\le HP\), the band costs at most \(e^{-D}\) by (25), and the tail at most \(e^{-D'+m}\) including the top correction. On \(P\le z\le HBP\) cross to time \(z\), so the new spatial sides are in the old box. The crossed band Taylor polynomial through degree \(m\) has error at most \(e^{-D}\) by (25), and each crossed tail costs at most \(e^{-D'+m}\), since its exponents are negative. The difference coefficients cost \(4^m\). Interpolating from the old interval costs \((C_H' B)^m\) by the Lagrange formula at equally spaced points, with denominators proportional to \(i!(m-i)!/m^m\). Thus \(V_{2m}\le e^{-D'+m(\log B+C_H'')}\).

On the old part every tail term has \(-P\alpha'_i\ge D'-m>m\). At equality to \(m\) its cost in \(V_{2m}\) is \(e^{-m}(1-e^{-(H-1)/4})^{2m}\), larger than the last bound by taking \(C_H\) large enough. Continuity thus keeps the entire tail on the same side. The factor \((1-e^{\sigma P\alpha'_i})^{2m}\) on the tail is at least \(e^{-C_H'''m}\). Undoing the top correction costs at most \(e^m\). This gives the next exponent \(D'-m(\log B+C_H)\). After three such extensions use powers from \(P\) to \(BP\), proving (24).

**Proof of (21).** Use \(P_0=s_1\) as the length unit, \(H=16\), \(1<\omega<3/2\). Denote the last tested length in these units by \(Y\). Use the last sample's subtraction \(c\) throughout. For consecutive samples \(p,bp\) from the second on, \(\sqrt r\,|c_p-c_{bp}|(bp)^4\le C_b\sqrt\epsilon\) by the local square estimates at \((bp)^3\) for both subtractions. The geometric sum gives, for any fixed \(J\) used here,
\[
              Q'(P;{\bf L})\le C_{b,J}\epsilon\qquad
        (1\le P\le Y,\ {\bf L}\in[P,JP]^3).
\]
This holds also through a fixed multiple of \(Y\) by increasing \(J\). Also \(P k(v)\le C_b\sqrt\epsilon\) for the needed changes by (12).

In (24) use \(B=\omega\), fixing \(\rho>0\) so small that \(3\rho(\log\omega+C_H)\le 1-1/\sqrt\omega\) and \(\le1/2\). On the grid \(P=\omega^j\le Y\), start at 1 with \(D_0=\tfrac12\log(1/\epsilon)\), using the local tail estimate. First use \(m=\lfloor\rho D\rfloor\). Condition (25) follows for small enough \(\epsilon\) by taking out \(\sum a_i^2\), using \(\max a_i\le C_b\sqrt\epsilon\) for the remaining powers and the factorial bound. Thus we have exponent \(D_0\sqrt P\) throughout the grid. In particular \(T'(t)\le C e^{-c D_0\sqrt t}\) for \(1\le t\le Y\) on \([t,8t]^3\) by rounding down and using time powers.

We improve the square bound to
\[
  Q'(P;{\bf L})\le C_b\left[\epsilon (P/Y)^8+
                e^{-c D_0\sqrt P}\right],
       \qquad {\bf L}\in[P,\omega H P]^3,\quad 1\le P\le Y .        \tag{26}
\]
Take \(P,2P\le Y\). For \(y,b',c'\in[P,2P]\), compare the sections \((2y,b',c')\) and \((y,b',c')\). For \(1\le z\le 3/2\), the centered band sums
\[
  \sum_{i\le r} e^{z P\alpha'_i(2y,b',c')},\qquad
  \sum_{i\le r} e^{2z P\alpha'_i(y,b',c')}
\]
differ by \(O_b(e^{-c D_0\sqrt P})\). In fact insert the half shift on the first section at time \(zP\), exchange to time \(y\) with spatial side \(2zP\), remove the shift and exchange back. This preserves the subtraction. Both removals cost at most twice the corresponding tail by the phase argument after (18), since the band energies in units of \(1/P\) are \(O_b(\sqrt\epsilon)\) and the other weights at time \(P\) are small. All lengths used lie in \([P,4P]\).

The degree-two coefficients of these two sums agree to the same precision with a possibly smaller \(c\). Indeed truncate both at degree \(l=\lfloor c_0 D_0\sqrt P\rfloor\) with small fixed \(c_0>0\). The remainders cost at most \(C_b^{l+1}/(l+1)!\) by taking out the square sums in the exponential series. Interpolate their polynomial difference at \(l+1\) equally spaced points of the comparison interval. Each coefficient costs at most \(C^l\) times the data bound by the Lagrange formula as in (24). This proves the assertion without a factor of \(r\).

Consequently each spatial doubling multiplies the square sum by four up to the indicated error, and time doubling multiplies it by four exactly. Starting at the cube and iterating simultaneous doublings backwards from the last length below \(Y\) gives (26) on cubes. Do the same doublings from any \({\bf L}\in[P,(3/2)P]^3\), since during a change the spectators can be anywhere in \([P,3P]\) by the identical comparison. This gives (26) in that small box. Use the fixed \(V_2\) extension in (5) and the weak tail bound for the remaining fixed aspects.

Repeat (24) starting at 1 with \(D_0\), now with
\[
 V=\min\{D_0\sqrt P,\ D_0+\log(Y/P)+\log D\},
          \qquad m=\max(4,\lceil A D/V\rceil)
\]
for large fixed \(A\). Inductively \(D\ge D_0\sqrt P\), so \(m\le\rho D\) for large \(D_0\). By (26),
\(\log(m/\max a_i)\ge c V\). Indeed if \(\log D\) supplies at least half of \(V\), use \(\log m\ge\log D-\log V\). Otherwise (26) supplies the bound. Zero maxima are automatic. Taking out \(\sum a_i^2\) as before proves (25) by \(mV\ge A D\). The losses satisfy
\[
 \sum_{P=\omega^j\le Y}m/D
  \le C\sum_{P=\omega^j\le Y}
      \left[\frac1{D_0\sqrt P}+
            \frac1{D_0+\log Y}\right]\le C',
\]
using \(\log D\ge(\log P)/2\). Thus the product of the retained fractions in (24) is bounded below, giving \(D\ge c_b D_0 P\). Consequently (21) reaches the fixed-prime entrance with \(D\ge Lr\) since \(r\le C_b R_0\). Its rate proves the claim.

**Proof of (22).** Use units \(s=1\) and write \(d={\cal D}(s)>0\) (see (29) under M, or use a positive upper bound). Put \(\Lambda=\log(1/d)\), \(r\) as in (3). We may assume \(d r^{1+\xi}\le1\) and \(\Lambda\) arbitrarily large by decreasing \(c_\xi\). There was no earlier measurement. For a **fixed** small \(c_0>0\) we first prove
\[
                         \beta(v,1,1)\le C\sqrt d,\qquad v=1-c_0.   \tag{27}
\]
In changing one side from 1 into \([1-c_0,1+c_0]\), use (1) with earlier length \(1/4\). We have \(k(1/4)\le C(1+\log r)\). By convexity and (1) the new energies are bounded below by \((1-Cc_0)E_i-Cc_0(1+\log r)\). Hence the tail above \(r\) at time \(1/2\) costs at most \(C r^{C c_0}(Cd)^3\le C d\) by powers from \(1/8\).

Use the centering of (23) at 1, with coefficient \(c_*=O(\sqrt d)\) by (12). Expand a symmetric interval about 1 up to radius \(c_0\) or the first time an individual centered band exponent in absolute value reaches a fixed small cap. Up to this time the primed tail and its derivative for (23) cost \(O(d)\), since the first exponent is capped. Apply (23) with middle 1 and small coefficient \(C\) times the cap. It bounds both endpoint square sums by \(C d\) by absorption, with **no** inverse radius. Thus the cap cannot be reached. Undo the subtraction to obtain (27).

For the changes with other lengths \(\ge1\), (27) bounds \(k(v;b,c)\le C\sqrt d\,bc\) by density monotonicity. Thus in varying one side through a smaller interval around 1, with the others between 1 and its right endpoint, (1) bounds band energies by \(C\sqrt d\) and the tail at \(1/2\) by \(Cd\), by taking the interval so small that the accumulated ratios are below two. Apply (23) successively, then the fixed \(V_2\) extension as in (5). It gives, for each fixed \(J\) on \([1,J]^3\),
\[
              \sum_{i\le r}(\alpha_i-c_* V)^2+U_r(1)\le C_J d.       \tag{28}
\]
In particular the band energies are \(O_J(\sqrt d)\). The phase argument at (20)'s entrance after (23) shows that the entire band is stationary modulo its fixed prime. One can just use time 1 for the Rayleigh comparison in this case.

*Opening just one side first.* Take \(t_0\ge1\) sufficiently large and fixed, \(D_0=t_0\Lambda/3,\ J=R p t_0\), with the constants of (20). This starts its three induction conditions by (28) and time powers. Use its extra rule for all three directions up to a round beginning at \(T\), chosen as the first grid value \(t_0 k^{3j}\ge K_\xi H_r\), where \(K_\xi\) is a large constant to be chosen. Thus \(T=O_\xi(1+\log r)\). Write \(n=pT\).

Now **freeze two spectators** \(b,c\) anywhere in \([2n,4n]\). Starting with the active interval \([n,R n]\), continue (20) on this one axis only. Use \(w=t\) in each step, enlarge \([p t,R p t]\) to \([p t,k R p t]\), then restrict to \([p k t,Rp k t]\). Retain \(I\) for the active direction. All the estimates still apply since the proof with \(j=0\) does not require either spectator to be comparable to \(w\). It uses the current count on that pair, its own \(\kappa\), and for \(C_0\) the fixed \(p_2(b,c)\).

In both stages we show \(D/w\ge c'_\xi \Lambda\) throughout, uniformly in the choice of \(K_\xi\) once \(\Lambda\) is taken sufficiently large depending on that choice. Once \(D\ge C_*r\) one can use \(m=r\) nodes forever with the summable losses of (20). The variance rule need only run up to that point. Until then work provisionally up to \(w\le r\), assuming \(D/w\ge c'_\xi\Lambda\) and at least doubling of \(D\) per step. Throughout,
\(\log(1+|C_0|)\le C(1+\log r)\)
because all lengths are \(O(w)\), \(y\kappa(x)\le C H_r\), and \(p_2,|c_*|\le C\sqrt d\) by (12) and monotonicity. This meets the extra rule by large \(t_0\). The normalized quantity \(S/V^2\) stays below \(C_J' d\). On extension the spatial volume ratio is exactly \(p\), on the old part the energy threshold only decreases, and the errors sum to \(O(e^{-c D_0})\le d\) by the choice of \(t_0\).

Let \(\eta=\xi/(1+\xi)\), so \(d r\le e^{-\eta\Lambda}\). Choose
\[
           a=e^{-\eta\Lambda/8},\qquad
           m=\left\lceil C_3 D/(\eta\Lambda)\right\rceil
\]
with large absolute \(C_3\). In the truncated list for \(Q_h\) at spatial side \(p h\), use one exact node per outlier \(|\alpha_i-c_*V|>a\), now with \(V=p h b c\). There are at most
\[
            C_J' d V^2/a^2\le C d w^2 T^4/a^2\le w e^{-\eta\Lambda/2}
\]
for large \(\Lambda\). Indeed the two spectators in **both** stages are \(O(T)\), and \(T^4=O_\xi((1+\Lambda)^4)\) for fixed \(K_\xi\). This is less than \(m/2\). Use the remaining nodes at the central exponent \(c_*V\) with the same subtraction as in \(Q_h\), clamping to base one if necessary. Every non-outlier stride power is within \(C w a/m\) of this node, since the stride in \(Q_h\)'s time is \(B/(8pm)\) and the exponential is 1-Lipschitz on the negative half-line. Thus the required product integral costs at most
\[
                 (r+1)(C w a/m)^m\le e^{-kD}.
\]
Indeed \(w/m\) is bounded in terms of \(\xi,c_\xi'\) and \(\log(Cwa/m)\le-\eta\Lambda/10\) for large \(\Lambda\).

The relative losses in \(D/w\) are at most \(C(H_r/D+1/(\eta\Lambda))\). The first sum is bounded by geometric growth, and the second is bounded in terms of \(\xi\) since at most \(1+\log_k r\) steps are needed to exceed \(w=r\). Each loss is below \(1/2\) by large \(t_0,\Lambda\). The product of retained fractions, also including the subsequent \(m=r\) steps, has a positive lower bound depending only on \(\xi\), independent of the provisional \(c_\xi'\) and of \(K_\xi\). Choose \(c_\xi'\) smaller than a third of that bound. This closes the induction and reaches \(C_* r\) by the first crossing of \(w=r\), or at the start if \(t_0>r\) and \(\Lambda\) is sufficiently large. In particular **every** active nonzero residue on every \(y\ge n\), with these spectators, has energy at least \(c_\xi' \Lambda\), by its individual heat weight in the bound on \(I\).

*The return from long sections.* For \(n\le u\le 2n\) write \(\kappa(u)=k(u;b,c)\). We have \((n-T)\kappa(T)\le\log(r+1)\) and \(M(T;u,b,c), M(T;pu,b,c)\le r+1\) by the first stage, using \(R\ge2p\). For \(n\le u'\le u\le 2n\) with \(0<\kappa(u)\le\kappa(u')\le2\kappa(u)\), take \(Y=K H_r/\kappa(u)\) with a large absolute \(K\). This is at least \(2n\). By the reciprocal shift, dropping the shift in the other orientation, and bounding the active nonzero residues at time \(u\) from \(u'\),
\[
 \begin{split}
   e^{Y\kappa(u)}\le F_2(u;Y)
     &\le F_2(Y/p;p u)+2 e^{u\kappa(Y)} I(u;Y)\\
     &\le (r+1)e^{Y\kappa(u)/p}
        +2(r+1)e^{(u-u')\kappa(Y)+Y\kappa(u')-c'_\xi\Lambda(u-u')}.
 \end{split}
\]
The first term costs at most half the left side. Since \((u-u')\kappa(Y)\le C H_r\), this bounds \(u-u'\le C_\xi H_r/\Lambda\). Partition into dyadic bins of \(\kappa\) as in (18), now each of length at most that bound. Thus
\[
          n\kappa(2n;b,c)
              \le C H_r\exp(-c''_\xi n\Lambda/H_r)
\]
including the case of a zero value. The opening argument of (12) with ratio 2 works at \(2n\) for all the required spectator choices. Hence for any large fixed \(J_1\), taking \(K_\xi\) sufficiently large and then \(\Lambda\) sufficiently large,
\[
                   A(2n)\le e^{-J_1\Lambda},\qquad
                          M(2n;(2n)^3)\le r+1 .
\]
Under T\({}^+\) use (11) at \(2n\) and \(L/(2n)=e^{J_1\Lambda/4}\), then (19), giving the rate claimed after restoring units. With T alone use the polynomial variant below. The fixed pair here changes only **after** the one-axis induction. There is no uniform gap assumption on two opening spectator periods.

*Polynomial variant, with only T.* For completeness \(N=L/u>C M_0^{10},\ M_0=M(u;L^3),\ u>Q\) also suffices without short-period control. Use units \(L=1\), \(r_1=\lceil 2M_0\rceil\), a prime \(p\asymp r_1\) sufficiently large that \(p>4r_1\) and meeting the fixed lower bounds in (20), then \(R=C_4'p\) with large fixed \(C_4'\). The prime interval argument for (19) applies. The self-dual Fourier estimate with \(l=p\) works without integer labels. In its proof both contributions to \(p w_{b,s}\) can be bounded by the **total nonzero spectator weight** \(I(1/p)\) instead of \(M_0\), since \(ds\ne0\) for units \(d\). Hence
\[
            I(1/p)\le (2r_1/p) I(1/p)+U_{r_1}(1/p).
\]
Here \(U_{r_1}(1/p)\le M_0\,2^{1-N/p}\) by powers. Thus the first nonzero-residue energies and \(E_{r_1+1}\) are \(\ge cN\) on the cube. For varying the shifted length \(\ge1\) the only divided lengths needed for continuity at this denominator are \(\ge 1/p>1/N\). The projected-list proof after (18) therefore still applies.

Change three lengths in \([1,R]\) using (1) with \(v=1/N\). The final log count at \(v\) is \(\le C R^3 H_{r_1}\) and the energies in question are \(\ge c N/R^3\), by the three inequalities used in (10), with additive loss before division at most \(C R^5 H_{r_1}\). Thus at \(1/p\) we have starting bounds (20) with \(D=c_1 N/(pR^3)\). To check the constants when \(p\) grows, use only the \(m=r_1\) version. In the proof the costs \(\rho,\rho'\) and the earlier log count on the enlarged part are now \(O(R H_{r_1})\) instead of \(O(H_{r_1})\), by \((n-w)\kappa(w)\le\log(r_1+1)\) and the one-count inequality. All shape requirements \(v,p h\in[n,B]\) persist, the earlier tail margin only improves, and the Hermite target order is still \(O_k(m)\). Thus \(D'=kD-C(r_1+R H_{r_1})\) suffices throughout, with numerical \(C\), and the required initial multiple is available. This proves the variant, which applies at the end of (22) for sufficiently large \(J_1\).

**PROVED • a shorter finite run.** For **any** \(\theta>1/8\), (21) can be replaced for existence by
\[
                         s_j\ge C_{b,\theta} R_0^\theta s_0 .
\]
Under T\({}^+\) this gives a rate at least \(c_{b,\theta}\log(1/\epsilon)/[s_0(1+\log R_0)]\). In the proof above \(D\ge c_b D_0 P\) on the grid up to \(Y\) did not use (21). So (26) also holds with \(\sqrt P\) replaced by \(P\), by the identical argument with the improved tail. At any \(8P\le Y,\ P\ge1\), (2) at \(c=1\) on the primed weights gives
\[
       {\cal D}(8P)\le C_b[\epsilon (P/Y)^8+e^{-c_b D_0 P}],
                  \qquad R_{8P}\le C_b r .
\]
Here the tail estimate at time \(P\) on \((8P)^3\) follows by rounding down on the grid. Choose \(0<\xi<8\theta-1\) and \(P=K(1+\log R_0/D_0)\) with \(K\) sufficiently large. Then \(8P\le Y\) for large enough \(C_{b,\theta}\). Both terms meet (22) with slack since \(r\le C_b R_0\), and the positive excess power \(8\theta-1-\xi\) absorbs \((1+\log R_0)^8\). The log of the inverse defect is at least \(c_{b,\theta}(D_0+\log R_0)\) by the same estimates. Restore the length unit \(s_1=b s_0\) in (22) for the rate.

### What the test exponent measures

**PROVED • restriction from nontriviality, even before (2567).** With M and the ordinary limiting data, for each fixed \(k\ge1,\ 0<q<1\),
\[
             \sup_{s,\ qs>Q}\frac{sE_{k+1}(s^3)}
                          {1+s+\log M(qs;s^3)}<\infty .            \tag{29}
\]
Indeed otherwise (10) with \(r=k\) gives starts for (6) with \(c/s\) arbitrarily large. Transfer the tests with strict slack even when the initial tail vanishes. Enforce successively many on the same representative. The proof of (7)–(8) would exclude all positive spectrum on a **single** hierarchy, contradicting M. Thus all positions are finite on every interior cube, hence on every interior section by (1). In particular \({\cal D}(s)>0\) by (2) and summability. No use of B (1000) is made.

**PROVED • limiting edge.** If \(\mathcal C\) holds let \(r\) be the eventual rank. On this same representative there is \(0<\Delta<\infty\) such that uniformly on \({\bf L}\in[s,Js]^3\) for each fixed \(J>1\)
\[
 \begin{split}
 E_{r+1}({\bf L})&=\Delta+O_J((\log s)/s),\\
 E_{r+j}({\bf L})&\longrightarrow\Delta\quad\text{for every fixed }j\ge1,\\
 -8\log{\cal D}(s)&=\Delta s+O(\log s).
 \end{split}                                                       \tag{30}
\]
The gap on the original theory can be taken at least \(\Delta\). I do not prove equality to the physical gap.

*Proof.* Use the rate \(m>0\) from (5). The edge \(e=E_{r+1}\) is between \(m\) and some finite \(B\) on such boxes, by (29) at cubes and (1) with \(v=s/2\). Its oscillation under changing one side by at most one is \(O_J(1/s)\), since the pair shifts even at \(v\) are exponentially small by (5). On the box \(M(C\log s;{\bf L})\le C_J\) for sufficiently large fixed \(C\), by (11) and \(A(u)\le C'e^{-mu/2}\). Thus for \(t\ge C\log s\)
\[
      e^{-t e({\bf L})}\le U_r(t;{\bf L})
             \le C_J s^{CB} e^{-t e({\bf L})}.                     \tag{31}
\]
For \(t=\theta s\) with \(0<B\theta<m/4\), \(F(t;{\bf L})-r\) is within \(O_J(e^{-ms/2})\) of this tail by (5). Cross to time \(y=L_1\). For \(s\le y\le Js\),
\[
 F(t;y,b,c)-r=\sum_{\ell=1}^n\frac{y^\ell}{\ell!}
                 \sum_{i\le r}\alpha_i(t,b,c)^\ell
      +O_{J,\theta,n}\big(e^{-ms}+e^{-(n+1)mt/2}\big).               \tag{32}
\]
Indeed apply (5) at \(t\) and use time powers to \(y\). Fix \(n\) with \((n+1)m/2>2B\). On a unit subinterval containing an arbitrary starting point \(y\), the polynomial is bounded by \(C s^{C'}e^{-te(y,b,c)}\) by (31) and the oscillation estimate. Lagrange interpolation to the full interval costs \(O(s^n)\). The lower bound (31) therefore puts the edge at every target above the initial one minus \(O_J((\log s)/s)\). Reverse and repeat in three coordinates. Sum these oscillations over doublings to prove the first assertion.

By (31) the old tail supremum \(D(X)\) in the proof of (4) is now \(O(X^{C'}e^{-\Delta X})\). The triangle there bounds the square supremum \(J(X)\) at the same rate. Use these square bounds at \(s\) and (31) for the tail at \(s/8\). The choice \(c=1\) in (2) with the \(\alpha\) normalization gives \({\cal D}\le C s^{C'}e^{-\Delta s/8}\). The position \(r+1\) in (2) gives the matching lower bound up to powers since its weight tends to zero and \(m_2/m_3\to1\). Finally (31) on every \([s,A_k s]^3\) allows the high exterior argument for (7) with any \(\gamma<\Delta\). It remains to justify the assertion about **all** positions. We prove more.

**PROVED • size of the edge population.** In fixed units let
\(N_s=\#\{i>r:E_i({\bf L})\le\Delta+1/\log s\}\) for the same sections. For sufficiently large \(s\),
\[
              \frac{s^3}{(\log s)^C}\le N_s\le s^6(\log s)^C .       \tag{33}
\]
For \(r=1\) the upper power improves to three. Also
\[
 s^{-C}e^{-\Delta s}\le A(s)\le s^C e^{-\Delta s/2}.                \tag{34}
\]
For \(r=1\) the upper exponent improves to \(\Delta\). These statements concern the transfer lists, without assuming isolated particles.

First, on fixed aspect ranges with shortest length \(u\),
\[
                 |F-r|\le C u^C e^{-\Delta u}.                     \tag{35}
\]
On cubes repeat the derivative argument after (3) with the new square and tail bounds. The latter covers the time derivative by reserving one unit of time in (31). Explicitly with \(b=\sum_{i\le r} u\alpha_i/r\), \(G-\log r=b+O(u^C e^{-\Delta u})\), \(\dot G=4b+O(u^C e^{-\Delta u})\). Integrate to infinity. For fixed aspects the new square bound extends by the two-point interpolation in (5). Thus \(F(x;{\bf L})-r=x\sum_{i\le r}\alpha_i({\bf L})+O(u^C e^{-\Delta u})\). Enlarge one period at a time in this formula, multiplying earlier estimates by at most the fixed aspect plus errors of the same order.

For sufficiently small \(\delta>0\), and \(t\le L_i\le S\le e^{\delta t}\),
\[
              |F(t;{\bf L})-r|\le C (S/t)^6 t^C e^{-\Delta t}.      \tag{36}
\]
To enlarge one side read the mass \(f(y)\) in that direction. Its top exponent \(\beta'\) satisfies \(S\beta'\le(S/t)^3 A(t)=o(1)\). If \(|f-r|\le D\) on \([t,2t]\), convexity gives \(|f'|\le C D/t\) on the middle half. Since \(e^{-y\beta'} f''(y)\) is nonnegative decreasing term by term and \(\int f''\le C D/t\) on that half, \(f''\le C D/t^2\) from its right end up to \(S\). This costs \(C(S/t)^2\). Enlarge three times from (35), taking \(S\ge 2t\) and keeping each needed period through \(2t\). The proof allows the original time in \([t,2t]\). For \(r=1\) the cost per step is linear, since at \(t\) the top excess \(e^{t\beta'}-1\) and the remaining sum are each \(\le D\), and at \(y\) their increases are by factors at most \(e^{S\beta'}y/t,\ e^{S\beta'}\), respectively.

Apply \(V_2\) with fixed \(0<\sigma<1/2\) to (36), decreasing \(\delta\). The right side tends to zero, so continuity locks the rank from \(t^3\) and bounds \(Q(t)+T(t)\) throughout the box by a constant times that right side. Take \(S=Js,\ t=C_0\log s\) with large \(C_0\), and multiply the resulting bound on \(U_r\) by \(e^{t(\Delta+1/\log s)}\) to obtain the upper bound of (33).

Conversely, put \(v=K t\) for large fixed \(K\). By (31) and the first part of (30),
\(F(t;v^3)-r\ge t^{-C} e^{-\Delta t}\), since the band error is \(O(v^C e^{-\Delta v/2})\). Enlarge each side from \(v\) to the target, \(Js\le e^{\delta t}\). Read the side as time. The sum \(f_0(y)\) of its first \(r\) terms is convex with \(f_0(0)=r\). The tail at \(v\) costs at most \((C(Js/t)^6 t^C e^{-\Delta t})^K\) by the \(V_2\) estimate and powers, hence is negligible. Thus \(f(y)-r\ge(y/v)(f_0(v)-r)\). The three changes give
\(F(t;{\bf L})-r\ge c(s/v)^3 t^{-C}e^{-\Delta t}\).
At \(t=C_1(\log s)^2\) the band error on the final box is negligible and this lower bound applies up to constants to \(U_r\). Higher positions than the specified window contribute at most \(C e^{-(t-C_0\log s)(\Delta+1/\log s)}\) by (11), negligible for \(C_1>C_0\Delta+2\). Each other term costs at most \(2e^{-\Delta t}\) by the first part of (30). This proves (33), completing (30). Finally read \(F(t;v^3)\) with time \(v\). The tail is again negligible and the band contributes at most \(r e^{v\beta(t,v,v)}\). The starting lower bound and \(v\beta(t,v,v)\le K^3 A(t)\) prove (34).

**PROVED • observable exponent.** At \(t=s/8\) let \(b_r(s)\) be the ordered upper limit of the best **squared** Hellinger error for (15) against a uniform mixture of \(r\) independent pairs with disjoint class supports and the same law on the two sides of each class. For the eventual rank, \(-8\log b_r(s)=\Delta s+O(\log s)\). The approximating square root has operator rank at most \(r\). Projection onto its range captures at most the first \(r\) squared eigenvalues in sum, so error is at least \(U_r(t)/M(t)\). Conversely (30)–(31) and the improved square sum at \(s\) bound \(M_a(t)\eta\) in the ordered limit by \(Cs^C e^{-\Delta s/8}\), and similarly the squared distance from the uniform list of square roots, by Taylor expansion on the first \(r\) positions. Apply the class approximation proof following (17).


### An equivalent binary decision with no separate count

**PROVED • (37).** Use the one law of (15), with no measurement of \(J\). Take \(m\ge2\) independent pairs. Randomly permute the \(Y\)'s uniformly and keep the two resulting ordered lists. Try to tell **even from odd**. Write \(S_m\) for the total variation distance of the two conditional laws, so the optimal probability of being right is \((1+S_m)/2\). Write \(S_m(s)\) for its ordered upper limit. Then
\[
            \boxed{\quad\mathcal C\ \Longleftrightarrow\
                  \exists m\ge2,\quad\liminf_{s\to\infty}S_m(s)=0.\quad}      \tag{37}
\]
The smallest working \(m\) is \(r+1\). A sufficiently small value depending only on \(m\) suffices at **one** size. This requires an upper bound on the advantage of *every* rule. There is no rate requirement or prior count. Only the \(SU(2)\) orbit readings specified at (15) need be used.

Indeed at cutoff \(S_m(p)=\frac1{m!}\int|\det[p(x_i,y_j)]|\prod_i dx_i\,dy_i\) by the alternating sum formula. This vanishes for a mixture of fewer than \(m\) products. It decreases under separate probability kernels at the two ends, the same across samples. Changing the law of one pair by TV distance \(e\) changes \(S_m\) by at most \(2me\) by telescoping. Moreover
\[
                    L_m^m\le m! S_m,\qquad 1-S_m\le(m!/2)J .        \tag{38}
\]
For the first integrate the signed determinant on the product of the prescribed events, once per position on each side, and use positivity of the event matrix by (17). For the second bound the common mass of the two permutation mixtures by their affinity and expand by subadditivity of square roots. For a cross pair of permutations the relative permutation is nonidentity. Its affinity factors over cycles: a cycle of length \(l\) gives \(\operatorname{Tr}B^{2l}=\sum_i w_i^l\) by integration around an alternating polygon. One cycle has length at least two and costs \(\le J\), the others at most one. There are \(m!/2\) terms in each mixture.

Thus if \(S_m<1/2\) then \(1/J\le m!\), and the first inequality and (16) give the assertion. For example require also
\[
 (m!S_m)^{1/m}<
 \exp\{-(1+\log(m!))(1-\log c_m+C(1/8,m-1)/8)\}.
\]
Use strict slack in limiting tests. A favorable ordered cluster of **one** experiment suffices since the heat list is fixed. Conversely the class approximation after (17) gives exponential convergence under \(\mathcal C\) to \(S_m=r(r-1)\cdots(r-m+1)/r^m\) for \(m\le r\) and to zero above. Different class labels allow perfect matching, and repeated labels permit a transposition preserving the conditional law.

**PROVED • whole slabs on the necessary side.** Under \(\mathcal C\) two congruent opposite bare slabs of widths below \(t/4\) have \(S_m\to0\) exponentially for \(m>r\), even including the internal links. Enlarge to width \(t/4\) leaving equal gaps, rounding in multiples of eight. The top-normalized transfer \(G\) over \(t/4\) is within exponentially small Hilbert–Schmidt error of a projection \(\Pi(x,y)=\sum_{i\le r} f_i(x)f_i(y)\) with nonnegative orthonormal functions of disjoint supports. Use the class approximation at period \(t/2\) on this section and multiply the square roots by \(\sqrt{M_a(t/2)}\). The estimates follow from (5).

The four boundary slices have density the cyclic product of four \(G\)'s divided by \(M_a(t)\). Replacing by \(\Pi\) costs exponentially small \(L^1\) error. In the telescoping terms bound the cycle integral on the absolute kernels by the product of Hilbert–Schmidt norms by Cauchy–Schwarz. The new normalizer is \(r\). For \(\Pi\) the sites are independent with density \(f_i^2\) given one common uniform \(i\). Restore the slab interiors by independent conditional bridges given their ends. This proves the claim by TV contraction. Neighboring rounded transfer powers have vanishing Hilbert–Schmidt differences at fixed lengths by convergence of the heat sums.

**PROVED subject to additional inputs from B • fixed finite alphabet.** The inputs here are **CITED, not independently certified**. Use a matched choice with the reference transitions of B 16157–16178, 18410. Fix a large reference period and sufficiently high but **fixed** level \(j\). On aligned boxes the last outputs \(U_j\) are conditionally independent on bonds given the finer history and predictors, with densities translated from a uniformly positive, equicontinuous family at fixed \(j\) (B 16226). After the tree changes use the local factorization, lists \(C_v\) and costs (974), (981) of B 16043–16055, 16157–16180, with the stated small reference means. Use the separated product bound (979), B 16128–16146, which needs the uniform reference pressure bounds. These are extra inputs even when M is granted.

There is a **fixed finite partition** of the group, independent of size, refinement and tuning period, such that (37) holds for two bands of the discrete \(U_j\) readings. Use aligned \(t=s/8\) tending to infinity, e.g. multiples of eight in physical units, and both half-widths \(C_j(1+\log s)^2\). These are laws of finite strings of length \(O_j(s^3(1+\log s)^2)\), irrespective of the original cutoff. For \(SU(2)\) one may bin the real quaternion coordinates, ignoring Haar-null bins.

In the local experiment of B 16045 of fixed radius \(R_0\), at most \(n_j<\infty\) final observations enter. Choose bins so each final log noise density varies by at most \(\epsilon/n_j\) within a bin, fixing \(j\) first. Binning replaces the final factors by integrals on individual bins. Given pins and collar, the remaining history densities with the binned and exact observations in them differ by a likelihood factor between \(e^{-2\epsilon}\) and \(e^{2\epsilon}\), by dividing bin integrals by their Haar volumes, comparing before normalization, then dividing normalizers. Zero factors from earlier history are common. Average the comparison kernel of (974) over independent Haar in the bins. TV comparison and the upper likelihood bound give a common cost for all pins
\[
          h^{\rm bin}=e^{2\epsilon}\,\mathbb E_{\rm bins} h_{R_0}
                                       +e^{2\epsilon}-1 ,
\]
with actual finer history held fixed. Its reference mean is at most \(e^{3\epsilon}\mathbb E_{\rm ref} h_{R_0}+e^{2\epsilon}-1\), since given that history, within-bin replacement changes density on the used bonds by at most \(e^\epsilon\). The cost has the same forward scope and bound two for small \(\epsilon\). Its mean can be made arbitrarily small by choosing \(j\) and then the bins, **before** considering the large volume.

I verify the amplification (B 16057–16123). The local rule permits pinning any earlier lists and fixing the remaining collar as boundary. TV error from a law depending on local observations and pins only is bounded by the local conditional cost mean. Each list contains its cell and extends at most one cell, with factor diameter one. Fix \(k\) large, \(n=2k,\ K=8(n+1)\) with \(\log k/\log K>1/2\). At radius \(KR\), from radius \(R\ge R_0\ge20\), one may take the cost
\[
 3\cdot4^n\sum_{v_i\in L_i,\ 1\le i\le n}
              \sum_{|J|=k}\prod_{i\in J} h_R(v_i),
           \qquad L_i=\{v:8iR\le |v-u|_\infty\le8iR+4\}.             \tag{39}
\]
To see this, take independent large-ball experiments with common pins and observations but different boundaries. Start with \(W=1\) and \(F=f(C_u)-f(C'_u),\ 0\le f\le1\). At each shell the weight is nonnegative symmetric, the bounded test antisymmetric, both inside with clearance \(2R\). Given the two shell lists \(S,S'\), replace the test by \(\mathbb E[WF\mid S,S']/\mathbb E[W\mid S,S']\), zero at zero denominator. The bounded ratio is antisymmetric by the common interior specification, since the shell separates. It preserves the weighted integral.

In the weighted shell marginal replace successive pair draws of lists **last first**, using the smaller comparison kernels given earlier lists as pins. The all-replaced integral vanishes by symmetry. In each difference integrate the later replacements into the bounded antisymmetric test. Condition further on the two smaller collars and exterior at the current site. The old weight is outside so the true local conditionals are the two unweighted local laws with earlier pins. The conditional difference of test integrals is antisymmetric and bounded by \(2(\min(1,a)+\min(1,a'))\), where \(a,a'\) are the local cost means. Divide the difference by this bound (zero convention), and multiply the weight by
\(2(h_R/\max(1,a)+h'_R/\max(1,a'))\).
Conditioning again proves exact preservation of this term. Both new functions are supported within radius \(8iR+4+R+2\), giving the next clearance. Use identical defaults respecting pins on incompatible histories and zero ratio for invalid interior laws.

After the shells take absolute values. Retain \(k\) factors on one copy in each expanded product. The other normalized factors can be dropped **in the integral** since their conditional means are \(\le1\) and the remaining factors lie outside their respective balls. Bound retained factors by their costs. This gives a pairwise TV bound by the sum of two boundary-dependent means of (39) divided by three. For a single comparison kernel average over boundaries with mean below twice the essential infimum if positive, using the admissible collar base. For zero infimum the averages for means below \(1/l\) form a TV Cauchy sequence. This accounts for the factor three, with measurable choices by integration and rational thresholds. TV may be taken over a countable generating algebra.

After \(l\) steps each term contains \(k^l\) costs separated by at least \(4R_0\). The log sum of coefficients is \(O(k^l)\), since height-\(i\) nodes cost \(O(1+i)\) in log and there are \(k^{l-i}\) such nodes. Apply (979) to the base costs divided by two. The powers of two and coefficients are absorbed for small enough initial means, yielding mean at most \(e^{-k^l}\). Thus for each central slice cell the mean TV error is \(\le C e^{-c\sqrt w}\) at band radius \(w\), using the largest \(K^l R_0\le w/20\) and physical cells of sides between one and two. Reveal the \(O(s^3)\) lists covering a slice in order, earlier lists as pins. In each error one may first give the whole collar and exterior, then average them out. This applies even with the other distant slice given. Replacing draws last first as at B 16199–16203 gives separate kernels reconstructing the two bare slices in joint TV error \(\le C s^3 e^{-c\sqrt w}\). Use the stated \(w\) with large constant.

Now (37) passes to bare slices by reconstruction and the \(2me\) bound. Conversely the forward scopes fit inside disjoint slabs and use independent randomizations, so use the slab result. This proves the finite-alphabet version with the named inputs. The missing estimate concerns the output probabilities themselves.


**PROVED • two pairs suffice if the aspect is free.** Under T\({}^+\), take a period \(u>Q\) on a cube of side \(pu\), now with *any integer* \(p\ge2\). Let \(e(u,p)\) denote any ordered cluster value of the **optimal error probability** for guessing whether the two \(Y\)'s were swapped, using the orbit readings. In particular one may use the lower limit. Then
\[
             \boxed{\quad\mathcal C\quad\Longleftrightarrow\quad
                 \sup_{p,u}\ p\,e(u,p)=\infty .\quad}
\]
One value \(p\,e(u,p)>C\) suffices with an absolute \(C\). Indeed \(2e=1-S_2\le J\le1/M(u;(pu)^3)\) by (38), and (19) applies. Conversely, at every fixed \(p\) the class approximation from (17) and condition 6 give \(e(u,p)\to1/(2r)\) exponentially as \(u\to\infty\). Thus under failure the optimal error must be \(O(1/p)\) at **all** periods and aspects. Under the extra inputs for (39) the equivalence also holds for two binned bands of half-width \(C_j(1+\log(pu))^2\), restricting to large aligned \(u\) with this width \(<u/16\) and forward scopes inside opposite slabs of widths \(u/4\). Indeed choose \(C_j\) large enough that reconstruction costs \(O((pu)^{-2})\) in TV. This bounds the extra error from above by the same order by (38)'s contraction and telescoping argument. The converse uses the slab approximation. This reduces the number of independent draws to two without knowing the final rank. It leaves open the uniform bound against all decision rules.

**PROVED • mutual information of one pair.** With the same aspect freedom one can instead use
\[
           \sup_{p,u}\{\log p-\mathcal I(u,p)\}=\infty,
\]
where \(\mathcal I\) is *any* ordered limit point of the mutual information of \(X,Y\) in natural units. Again one success above an absolute constant suffices. There is no extra binned reconstruction input. For the full orbit law at cutoff, write \(\pi\) for the marginal and use \(B=\sqrt{p(x,y)}\) as in (15), here with time \(u\). Then
\[
  \log M_a(u)\le -2\log\langle\sqrt\pi,B\sqrt\pi\rangle
     \le \mathcal I_a
     \le 2\log\operatorname{Tr} B=2\log M_a(u/2)-\log M_a(u).
\]
The first inequality uses the operator norm. For the next apply Jensen under the joint law to \(\sqrt{\pi(x)\pi(y)/p(x,y)}\). For the upper bound use \(p(x,y)\le B(x,x)B(y,y)\) by kernel positivity, then Jensen on \(B(x,x)/\pi(x)\) under the marginal. The trace is its diagonal integral by gluing. Use \(u/2>Q\), or T\({}^+\) throughout. Now (19) suffices, and conversely at every fixed aspect \(\mathcal I=\log r+O_p(e^{-c_p u})\) by condition 6. This shows precisely the relevant entropy is between two *distant* time slices. Neither marginal entropy nor a count of microscopic variables gives this bound.

### Where a local Wilson estimate would suffice

**PROVED • isolating the unsolved coupling range.** Use T\({}^+\) for (19). Let \(P_{n,l}(b)\) be the mean half trace of the elementary plaquette at bare coefficient \(b\), averaged over coordinate planes at one site of \((n,l,l,l)\) in steps. Use fundamental \(SU(2)\), or the same normalized real character throughout if choosing another Wilson representation. Fix \(b_0>0\) small with \(18(e^{4b_0}-1)<1\). For fixed \(u>Q\) and integer \(p>1\), round \(na\to u,\ l=pn\). Set
\[
       I(u,p)=\lim_{\rm ord}2{4\choose2} n l^3
                    \int_{b_0}^{\beta_{N,P}}
                  (P_{n,l}(b)-P_{2n,l}(b))\,db .                    \tag{40}
\]
Use the same tuning for both tori with \(P\) the tuning period. Take the limit of the integral.
* Under \(\mathcal C\), for every fixed \(p\), \(I(u,p)=\log r+O_p(e^{-c_p u})\) as \(u\to\infty\).
* Otherwise, at **every** such \(u,p\),
\[
                       I(u,p)\ge\log p-C.                   \tag{41}
\]
Thus it is necessary and sufficient to beat \(\log p\) by an unbounded additive amount on some sequence. It suffices to beat it once by a sufficiently large absolute constant.

Indeed integrating instead from zero gives exactly \(\log[Z_a(n,l)^2/Z_a(2n,l)]\) by differentiation and \(Z_a|_{b=0}=1\), writing step arguments. Compare B 11081 for a related derivative. The part from zero to \(b_0\) tends to zero **absolutely**, including the volume factor. One link belongs to \(2(4-1)\) plaquettes with three other links each, counted with multiplicity. Changing one neighboring variable changes the single-link log weight by at most \(2b\) per occurrence before normalizing. Thus the TV influence per occurrence is at most \(e^{4b}-1\), telescoping even if duplicated. The sum is at most \(\rho=18(e^{4b_0}-1)<1\).

Identify the common patch of link bases at distance below \(n/4\) from the tested site. Couple the two torus laws, successively making same-site conditional updates in the patch with maximal coupling. The torus marginals stay fixed. After \(j\) sweeps a site's disagreement probability is at most \(\rho^{\min(j,\mathrm{depth})}\) using graph depth by shared plaquettes with exterior depth zero. Start at \(j=0\). Each neighbor has depth at worst one lower, so an update maintains the current bounds and achieves the next one for that site by the influence sum. The tested plaquette has depth at least \(cn\) for large \(n\) by bounded range. Thus the expectation difference is at most \(C\rho^{cn}\) by the union bound. This proves the assertion without differentiating a continuum limit.

Consequently \(I=\log R\) for the first ratio at time \(u\) on \((pu)^3\), between \(\log M(u)\) and \(2\log M(u)\). Condition 6 gives the first case. The last test of (19) gives (41) by contraposition. No sign of the integrand was assumed. The estimate for fixed strong coupling leaves the part up to the tuned coupling unresolved.


### A logarithmic pressure test using only the ordinary heat sums

**PROVED • a stronger endpoint.** There exists an absolute \(a_*>3/4\) such that
\[
            \limsup_{s\to\infty}(\log s)\, A(s)< a_*
                   \quad\Longrightarrow\quad \mathcal C .          \tag{42}
\]
Here \(A=s^4p_3(s^3)\), without an opening of the last three periods. This is an equivalence by (5). Compare B 32723–32814 for the coefficient \(1/4\) in an envelope test, B 39417–39465 for the two-axis smoothing idea. No field or shift bound, or integer momentum labels, enter (42). I give details because even at \(3/4\) the first differential inequality would allow growth. The contradiction is between an inverse-volume law for the excited energies and symmetry in **four** periods.

Put \(x=\log s,\ W=F(s;s^3),\ M=M(s;s^3),\ y_i=sE_i(s^3),\ H=\sum y_i e^{-y_i},\ h=H/M\), and use \(x\) as argument. Omit infinite entries. Suppose \(\mathcal C\) fails and on a tail \(A\le a/x,\ 3/4<a\le1\). From (4)–(11), \(M\) must tend to infinity, since \(A\to0\). In fact \(W\gtrsim x\). To see this put \(m=W e^{-a/x}\), \(z_i=e^{A-a/x-y_i}\). Then
\[
    (\log W)'=4(A-h),\qquad
    m'=(4a/x+a/x^2)m-4\sum_i z_i\log(1/z_i).
\]
At the first later hit of the next half-integer strictly above \(m(x)\), \(m'\ge0\) and the entropy sum is at least \(1/4\) by the fractional-part argument in (9). This gives the asserted lower bound already at \(x\).

For \(w=x^{-1/4}\), the one-axis inequalities (1) imply a.e.
\[
             -2y_i-Cw(1+y_i)\le y_i'\le 4y_i+Cw(1+y_i).          \tag{43}
\]
In fact use \(v=ws\), so \(s k(v)\le w^{-3} A(ws)\le Cw\) with either unchanged spectator at least \(s\). The variation of \(k\) costs at most \(k(v)/(s-v)\) per length by convexity. Thus each spatial change costs at most \((1+O(w))y_i+Cw\) per unit log change, while time contributes exactly \(y_i\). Local absolute continuity follows from the same secants in both directions. Differentiation after summation on compact intervals follows by heat domination from earlier times.

For \(0<\delta<1/4\), define
\[
 \begin{split}
   f_\delta(y)&=\int_y^\infty e^{-z}\min(1,z/\delta)\,dz,\quad
   R_\delta=\sum_i f_\delta(y_i),\qquad b_\delta=f_\delta(0),\\
   h_{\le u}&=M^{-1}\sum_{y_i\le u}y_i e^{-y_i},\qquad
   d_{\ge u}=M^{-1}\sum_{y_i\ge u}e^{-y_i}|y_i'+2y_i|.
 \end{split}
\]
Then \(1-\delta\le b_\delta\le R_\delta/M\le1\). By (43),
\[
    (\log R_\delta)'\le (2+C\delta+Cw/\delta)h
                       -c(h_{\le\delta/2}+d_{\ge\delta}).           \tag{44}
\]
Indeed the derivative is the sum with weights \(e^{-y_i}\min(1,y_i/\delta)\) of \(2y_i-(y_i'+2y_i)\). The negative part of the bracketed residual costs at most \(CwH/\delta\) after weighting, and the multiplier is at most half on \(y_i\le\delta/2\).

Use averages \((\log X)^{-1}\int_{x_0}^X\) for any sufficiently late \(x_0\). The upper limit of the average of \(h\) is \(\le a-1/4\) by \(\log W\). That of \(w h\) is zero by cutting at a large fixed point. Since \(R_\delta\gtrsim x\), (44) gives lower limit at least \(1/2\) for the average of \(h\) by letting \(\delta\to0\). Consequently
\[
 \limsup_{X\to\infty}\frac1{\log X}
  \int_{x_0}^X(a/x-A+h_{\le\delta/2}+d_{\ge\delta})\,dx
                    \le C(a-3/4+\delta).                           \tag{45}
\]
Already this excludes any coefficient below \(3/4\), by running the same bounds with such an envelope (or using its better bound on the average of \(h\)).


*Excluding approach to saturation.* Otherwise there are counterexamples with \(a=a_n=3/4+2^{-8n}\) on their respective tails. Choose \(x_n\to\infty\) on those tails. Write \(\mathcal N_n=W(x_n)/x_n\). We can arrange on each \(|t|\le K\), with all functions evaluated at \(x_n+t\),
\[
 \begin{split}
  x_n A&\to3/4\text{ in }L^1,\qquad
   x_n\!\int_{-K}^K h\,dt\le C_K,\qquad x_n h(x_n)\le C,\\
  x_n\!\int_{-K}^K d_{\ge\delta}\,dt&\to0\quad(\delta>0),\qquad
   \lim_{\delta\downarrow0}\limsup_n x_n\!\int_{-K}^K h_{\le\delta}\,dt=0 .
 \end{split}                                                       \tag{46}
\]
Indeed average centers \(x\) with weight \(dx/(x\log X)\) on \([2x_0+2n,X]\). Include \(x h(x)\) and the integrals in \(|t|\le n\) with weight \(x e^{-|t|}dt\) of
\[
 h+2^n\big[a_n/(x+t)-A+d_{\ge\delta_n}\big]
           +\sum_{j=1}^n 2^j h_{\le\delta_j/2},
                         \qquad \delta_j=2^{-4j}.
\]
By (45) and Fubini the upper average is bounded absolutely, for each \(n\) as \(X\to\infty\). A center with bounded total gives (46).

In particular \(W(x_n+t)/W(x_n)=1+O_K(1/x_n)\) by its log derivative, and the same holds for \(M(x_n+t)/W(x_n)\). Hence \((W-M)/\mathcal N_n\to3/4\) in local \(L^1\). We claim
\[
        H/\mathcal N_n \ \rightharpoonup\ 1/2,\qquad
        (W(x_n+t)-W(x_n))/\mathcal N_n\longrightarrow t.             \tag{47}
\]
The weak limit is of local measures in \(t\). Pass to a subsequence with such a limit \(H_*\), possible by (46). In distributions \(W'/\mathcal N_n\to3-4H_*\). On the other hand
\[
 0\le R_\delta-b_\delta M
       \le C\sum_i e^{-y_i}\min(y_i,\delta)
       \le C M(h_{\le\sqrt\delta}+\sqrt\delta\,h).
\]
The first bound follows by translating the integral in \(f_\delta\). Also
\[
        |R_\delta'-2H|
         \le C M(d_{\ge\delta}+ h_{\le\delta}+w h/\delta).
\]
This follows by the derivative formula above, using (43) below \(\delta\). Divide by \(\mathcal N_n\), take local integrals, then take \(n\to\infty\) in upper limit and \(\delta\downarrow0\). These estimates identify \(2H_*\) with the same distributional derivative \(3-4H_*\), since the limit of \((W-M)/\mathcal N_n\) is constant. Thus \(H_*=1/2\). Integration of \(W'\) gives (47), locally uniformly since the limiting positive measures have no atoms.

The energy moment in (47) cannot escape to infinity. Use a smooth nondecreasing cutoff \(\chi(y)\), zero below \(R\ge1\), one above \(2R\), \(\chi'\le C/R\). Then
\[
 \left|\left(\sum_i e^{-y_i}\chi(y_i)\right)'
             -2\sum_i y_i e^{-y_i}\chi(y_i)\right|
                         \le C H/R+C M d_{\ge R}.
\]
The undifferentiated sum is at most \(H/R\). Integrate against a smooth time cutoff equal to one on the chosen compact interval. This gives \(O_K(1/R)\) in upper limit for the time-integrated normalized tail, as required. Escape to zero was excluded in (46).

Extract a vague limit \(\nu\) on \((0,\infty)\) of \(\mathcal N_n^{-1}\sum_i\delta_{y_i(x_n)}\), using the point bound for \(h\). On every compact range of positive energies and \(|t|\le K\), the spectrum is transported by \(y\mapsto e^{-2t}y\) in this limit. Indeed any position meeting that range stays in a larger compact range in \((0,\infty)\) throughout the time window by (43). Over all such positions the sum divided by \(\mathcal N_n\) of the maximum errors in this transport tends to zero, by integrating \(|y_i'+2y_i|\) with the bounded integrating factor and using (46). This proves the assertion on compactly supported Lipschitz tests. By both tail controls and (47),
\[
                 \int z a e^{-za}\,d\nu(a)=1/2,\qquad z=e^{-2t}.
\]
This holds first for almost every \(t\), then for all \(z>0\) by domination from any smaller admissible positive \(z\). Thus \(\nu(da)=da/(2a)\) by Laplace uniqueness (use the moments of \(e^{-a}\) under the finite measure \(ae^{-a}d\nu\)).


Write \(s_n=e^{x_n}\), and use fixed positive shape arguments \(l_0,l_1,l_2,l_3\). In the list for \((s_n l_1,s_n l_2,s_n l_3)\), the scaled energies \(s_n E_i\) are, in the same summed-error sense on compact energy ranges,
\[
                      y_i(x_n)/(l_1l_2l_3).
\]
Indeed bracket the three lengths by the two cubes at \(x_n\pm K\) and use (1) with \(v=s_n x_n^{-1/4}\). The additive errors per position in scaled units are \(O_K(x_n^{-1/4})\), as in (43). The lower bound from the small cube divides \(e^K y_i(x_n-K)\) by \(e^{3K}l_1l_2l_3+o(1)\). The upper bound from the large cube multiplies \(e^{-K}y_i(x_n+K)\) by \(e^{3K}/(l_1l_2l_3)+o(1)\). Both agree by the transport just proved. The two-sided comparison ensures that positions in either compact test range stay in larger compact ranges, and their number is \(O_K(\mathcal N_n)\) for each such range. In particular the vague limit on this section is again \(da/(2a)\), invariant under multiplication by positive constants.

Consider the symmetric functions
\[
       B_n({\bf l})=\frac{F(s_n{\bf l})-W(x_n)}{\mathcal N_n}
\]
in **four** arguments. They are bounded on compact shape ranges. Indeed on such ranges \(s_n\beta\le C_K/x_n\) by monotonicity of \(p_3\) and the envelope. Thus lengthening any period increases the log mass by at most \(C_K/x_n\). Compare both ways using the bounding cubes and (47). Separate convexity gives equicontinuity by secants. Pass to a locally uniform limit \(B\). Its second partial in \(l_0\) is
\[
        \int_0^\infty a^2 e^{-l_0 a}\frac{da}{2a}=\frac1{2l_0^2}.
\]
For detail, the first derivative of \(B_n\) is locally bounded by secants. Its formula and \(s_n\beta=O_K(1/x_n)\) bound \(\mathcal N_n^{-1}\sum_i s_n E_i\, e^{-l_0 s_n E_i}\) locally. This controls the small-energy end of the second derivative by \(O_K(\delta)\) below \(\delta\), and controls its tail by using \(l_0/2\). Restoring the top exponent in the second derivative changes it by \(o(1)\) using the same bounds and the total normalized mass \(O_K(x_n)\). This proves the assertion by vague convergence and bounded convergence for distributional derivatives.

Consequently \(B+\frac12\sum_{j=0}^3\log l_j\) is affine in each variable separately, hence a polynomial by successive two-point interpolation. On the diagonal \(l_j=e^t\) it equals \(3t\) by (47). No polynomial in \(e^t\) can do this. This contradiction proves (42).


### A nonnegative single-link test at the actual \(SU(2)\) coupling

**PROVED • another form of the first missing estimate.** This version uses T\({}^+\) and just one Wilson law per cutoff. There is no integral over other bare couplings, sign cancellation or optimization over a class of loop functions. The observable is local. Its **conditioning is not local**. The orbit or binned approximation input of (39) is unnecessary.

Use time \(u\), spatial side \(pu\), integer \(p\ge2\), step counts \(n,l=pn\) as in (40), \(n\) even. Denote the opposite slices by \(X,Y\). Order the positive spatial links of \(X\) as follows, once for all \(l\).

* Take a tree rooted at the origin, consisting of all nonwrapping links in direction 1, the nonwrapping links in direction 2 on \(x_1=0\), and those in direction 3 on \(x_1=x_2=0\). Next close the three straight coordinate circles through the origin.
* Each of the remaining \(b_l=2l^3-2\) links can be taken as the last missing link of an elementary plaquette. In the plane \(x_1=0\) propagate the links in direction 3, including its wrapping link, successively in coordinate 2, using the nonwrapping links in direction 2. Propagate the wrapping link in direction 2 in coordinate 3. Now propagate all links in directions 2 and 3 to successive \(x_1\) planes. Finally propagate the wrapping link of direction 1 over the transverse grid, along any spanning tree there.

Choose \(e\) uniformly from these last \(b_l\) links, independently. Write \(P\) for \(e\) and the earlier link values. Identify \(SU(2)\) with the round unit 3-sphere of quaternions, and let \(D^1,D^2,D^3\) differentiate by left multiplication of \(U_e\) along the three unit imaginary generators. Define the three-component observable
\[
       J_e=\beta_{N,P_{\rm tune}}\sum_{\square\ni e}
                      D\big(\tfrac12\operatorname{ReTr}U_\square\big).
\]
The sum has six terms. For another faithful Wilson realization differentiate the actual normalized real character instead, using the same \(SU(2)\) coordinates. Let \(Z_v\) be \(U_e\) passed through independent heat noise on that unit sphere for time \(v\) with generator \(\sum (D^i)^2\), so \(Z_0=U_e\). This is an observation, leaving the underlying Wilson law unchanged. Form
\[
 \begin{split}
 L_{\rm loc}(u,p)=\lim_{\rm ord} b_l\int_0^{2\log l}
       \mathbb E\left|
          \mathbb E[J_e\mid P,Z_v,Y]
             -\mathbb E[J_e\mid P,Z_v]\right|^2\,dv .
 \end{split}                                                       \tag{48}
\]
Allow either ordered lower or upper limits. The squared norm is invariant under site gauges by orthogonality of conjugation and the bi-invariance of the heat noise. Given \(P\), observing the noisy link is equivalently observing a noisy elementary plaquette matrix, since the other three links are given and inversion and left and right translations are isometries.

The following alternatives hold with \(M\) on this section.
\[
 \begin{split}
      &\log M(u)\le L_{\rm loc}(u,p)\le 2\log M(u/2)-\log M(u),\\
      &\mathcal C\quad\Longrightarrow\quad
         L_{\rm loc}(u,p)=\log r+O_p(e^{-c_p u})
                          \quad(u\to\infty,\ p\text{ fixed}),\\
      &\neg\mathcal C\quad\Longrightarrow\quad
         L_{\rm loc}(u,p)\ge\log p-C
                            \quad\text{at every }u,p .             \tag{49}
 \end{split}
\]
In particular it is **necessary and sufficient** that \(\log p-L_{\rm loc}(u,p)\) be unbounded above. A single value above a sufficiently large absolute constant suffices. The test is in physical lengths, without increasing \(p\) during refinement.

*Proof of the reduction to (48).* At cutoff use the mutual information estimate following (39), for the full-link law. It is unchanged on passing to orbits, since the densities of the pair and marginals are gauge invariant and the pushforward uses the same base measure. The chain rule expands the mutual information into a sum over the links of conditional mutual informations given the earlier links. This follows directly by factoring the joint-to-marginal density ratio and integrating its log. The tree has zero cost. Gauge transformations on \(X\) fixing the root are transitive on its tree configurations, using transport along the unique paths, and preserve both the rooted holonomies and \(Y\). Averaging those transformations gives independent Haar on the tree, independent also of the rooted holonomies and \(Y\). Given the tree, the three extra links are equivalent to the three whole rooted circles. Their joint cost is thus the information of these circles about \(Y\).

**PROVED • why the circle cost tends to zero.** Condition on the complement of the middle halves of the three coordinate lines, choosing links with longitudinal coordinate between \(l/4\) and \(3l/4\). No two chosen links occur in a common plaquette, for large \(l\). For links on the same line this uses collinearity. The three lines' chosen parts are far apart. Therefore the chosen variables are conditionally independent. Their individual densities are exponentials with log Lipschitz constant \(C\beta\), since only six smooth character functions enter, where \(\beta\) here is the bare coefficient. In particular at radius \(d=c/(1+\beta)\) about a maximum the density is bounded below by a positive constant, and the supremum is \(\le C d^{-3}\) by normalization. Ball volumes at such radii are comparable to \(d^3\) in smooth coordinates.

Averaging translations over a ball of radius \(d\) contracts the mean-zero subspace of Haar \(L^2\) by a factor at most \(1-c d^2\). To see this, center the ball at the identity by a unitary translation. The loss in squared norm is half the average of \(\|\tau_g f-\tau_h f\|_2^2\) over two independent draws. By intersecting the balls this is at least
\(c d^{-3}\int_{|z|\le d/2}\|\tau_z f-f\|_2^2\,dz\),
with lengths geodesic. This expression controls the corresponding squared difference for **every** \(|z|\le d/4\) up to a constant, by inserting an intermediate translate in the \(d/4\) ball and averaging the squared triangle inequality. Every element is a product of \(O(1/d)\) such increments along a great circle. Thus the mean squared difference over the group, \(2\|f\|_2^2\) for mean-zero \(f\), is at most \(C d^{-2}\) times the loss. This proves the contraction.

Each chosen density contains such a ball average with weight at least \(c d^3\), hence contracts by \(1-c' d^5\). Fixed factors between draws act unitarily. Starting with the first density on a line, the conditional density of the circle therefore differs from one in \(L^2\) by at most \(C d^{-3}e^{-c l d^5}\). This tends to zero since \(\beta=O(\log l)\) for fixed \(u,p\) by M (Y/LatticeFields.lean 50–54). The three conditional laws multiply, so the entropy relative to three independent Haar variables tends to zero uniformly, by \(\log q\le q-1\) under density \(q\). Mixing over the complement given \(Y\) can only reduce this upper bound by convexity. The resulting mean relative entropy bounds the circle mutual information, by subtracting the nonnegative entropy of the unconditional circle law relative to Haar. This proves the claim. The tree was removed **before** conditioning on the complement.


**PROVED • the local identity.** At fixed \(e,P\) use Haar densities \(f\) given also \(Y\), and \(g\) without \(Y\), for \(U_e\). Both are positive smooth by integration on a compact product. Differentiating through that integral shows
\[
        (D\log f)(U_e)=\mathbb E[J_e\mid P,U_e,Y],
        \qquad (D\log g)(U_e)=\mathbb E[J_e\mid P,U_e] .
\]
No normalization derivative enters because the evidence does not prescribe this link. The score of the heat-smoothed density \(f_v\) at \(Z_v\) is \(\mathbb E[J_e\mid P,Z_v,Y]\), since the heat kernel commutes with the three generators and the formula follows by conditioning. The other score follows identically. By integration by parts, with \(g_v\) also evolving,
\[
 -\frac d{dv}\int f_v\log(f_v/g_v)
     =\int f_v\,|D\log f_v-D\log g_v|^2 .
\]
Indeed the term from \(\partial_v f_v\) gives the product of the first score with their difference, and that from \(\partial_v g_v\) subtracts the corresponding product with the second score. The left primitive at zero, averaged over \(Y,P\), is precisely the conditional information.

Here are details of the heat facts and the error at the upper end. The frame is orthonormal and divergence-free by Haar invariance, so the sum of its squares is the spherical Laplacian. On restrictions of harmonic homogeneous polynomials of degree \(j\) the eigenvalue is \(-j(j+2)\) by the radial Laplacian formula. These spaces span a dense subspace, since every homogeneous polynomial is a sum of harmonics times powers of the squared radius (induct on degree by applying the Laplacian and lifting each term using the same radial formula), and polynomials are uniformly dense. The orthogonal projection kernel has constant diagonal by rotations, equal in probability measure to its dimension, at most \({j+3\choose3}\). The same upper bound holds in modulus off diagonal by Cauchy–Schwarz. Multiplying by \(e^{-vj(j+2)}\) and summing gives the heat kernel. This operator preserves constants and positivity by the heat maximum principle on polynomial data (add an arbitrarily small positive increasing function of time at a putative first zero), then by uniform approximation. It commutes with translations by rotation invariance, hence with their derivatives on smooth inputs. The series and its time derivatives converge uniformly away from zero, and it tends strongly to the identity on continuous functions by polynomial density and contraction. In particular at time \(v\ge1\) the kernel is \(1+O(e^{-3v})\) uniformly. Thus for \(v=2\log l\) the remaining relative entropy is \(O(l^{-6})\) even with all conditioning, negligible after summing over \(b_l\). This establishes (48) up to an error tending to zero in the mutual information. The latter's bounds and (19) give (49).

In particular neither exact gauge independence of the tree nor loss of information along the winding lines gives the required bound on the **other** \(2l^3-2\) conditional contributions. The unresolved estimate concerns the integrated squared change of the conditional mean under revealing a distant slice, on the scale \(1/l^3\) per link.

