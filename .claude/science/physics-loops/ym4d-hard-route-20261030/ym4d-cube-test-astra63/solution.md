OpenAI gpt-6.3-astra (launch label per FINISH 2466), persistent (Codex persistent mode), not an audit

# What the cube test would prove

**CHECKED by this run • FINISH 2466, outcome (c).** The gap implication in 1204 and the sampling implication in 1207 hold conditionally. I could neither prove nor refute (2567) for four-dimensional \(SU(2)\). Even a success for \(SU(2)\) would leave the other compact simple groups in Jaffe–Witten. The construction and the interpretation of its perturbative reference are separate dependencies.

**PROVED below • what would close.** Grant the matched Wilson and Wightman data M. Work at the same bare couplings in one ordered limit of the ordinary partition ratios. If the first ratio has a finite limit even just at the first size, a sufficiently small absolute tolerance in (2567) on the ray gives the **full physical gap** with (2566), on an **original matched theory** from a suitable subsequence. Equations (1)–(5) prove the thermal estimate. Arbitrarily high fixed exterior powers in (6)–(7) return it to the original tori without rate loss. Reflected words in (8) reach the whole Hilbert space. This avoids the change of state in B §§500–524, 665–676.

**PROVED below • what the cube test amounts to.** Write \(M(t;{\bf L})=\sum_i e^{-t E_i({\bf L})}\) for the trace divided by its largest weight, \(d(s)\) for the left side of (2567), \(R_s\) for its first ratio. Use \(\mathcal C\) for success with small absolute tolerance on some whole late ray. On one ordinary representative each of the following is equivalent to \(\mathcal C\).

* For some fixed \(r\), \(s E_{r+1}(s^3)/(1+\log M(s/8;s^3))\) is unbounded along \(s\to\infty\). This is the short spectral answer (9).
* On **one** in-range cube, \(d(s)R_s(1+\log R_s)^L<c\), for absolute \(L,c>0\). A rank-independent tolerance works for a **finite** run of doublings through \(C R_{s_0}^{1/8}(1+\log R_{s_0})^C s_0\). See (20)–(28) and the cutoff version (63).
* At one aspect \(p\ge2\), \(M(u;(pu)^3)<p/C\) with \(C\) sufficiently large and absolute. Equivalently one may use the information between two opposite slices, requiring it to be \(<\log p-\log C\), with \(u/2\) in range. See (19), (39)–(41), (61).
* There is the bounded-energy test (67), with no requirement on the number of states above its fixed cutoff. In fact (69) characterizes success by a polynomial law in spatial volume for smooth counts at every fixed energy.

**CHECKED by this run • first missing step.** For a concrete version under M alone take fundamental \(SU(2)\), two opposite time steps of the ordinary Wilson torus of time \(u\) and side \(pu\), and \(m=6l^3\) spatial links on the two faces of each step (\(l\) spatial steps per side). In temporal gauge on those steps add the random **linear** fields (64). Write \(C_{ij}\) for the resulting connected correlation of the half traces of two uniformly chosen links, one on each step. I cannot show
\[
     \sup_{u>0,\ p\in\mathbb N,\ p\ge2}
         \left\{\log p-\liminf_{\rm ord}32\beta^2 m^2\,
                              \mathbb E C_{ij}^{\,2}\right\}=\infty .
\]
Here \(\beta\) is the bare coefficient and the expectation includes the random fields. This is **equivalent** to some ordered ordinary representative passing (2567). A sufficiently large constant saving once suffices. The proof is at (60)–(66), and needs no thermal bound on any other shape. The external fields depend in law on the underlying Wilson sample. A bound on the signed mean would not control the square. Positive ordinary crossed traces alone cannot settle the question, as shown by the explicit model after (20).

**Reading guide.** For closure use the [verdicts](#verdicts), [reduction](#the-thermal-reduction) and [direct return](#a-direct-return-with-no-loss-of-rate) through (8). See also the [spectral checks](#the-two-other-spectral-implications-in-the-draft) and [cylinder assumptions](#what-the-original-cylinder-proof-assumes-and-what-passes-the-checks). The [short attack](#attack-on-2567) through (12) is independent of the remaining refinements. The main additional steps for the [local test](#a-simpler-local-test-without-any-pins) are (18)–(20), Gaussian differentiation in (57) and (61). See also [finite sampling](#finitely-many-geometric-samples-with-only-a-lower-cutoff-on-lengths), [bounded energies](#a-criterion-involving-only-bounded-energies), the [spectral law](#equivalent-spectral-law-at-every-fixed-energy) and [observable rates](#what-the-local-link-test-measures-if-it-passes). No inference from a mass gap in a chosen phase back to \(\mathcal C\) is made.

**CHECKED by the present run.** All three entries of `src/SHA256SUMS` match. Line references B refer to the unrefereed, previously unchecked `src/build.md`, SHA-256 `2ce0ef6088afe1bac6b57c647e949bfb5bfea3f6a06f8f60eac8e6c7f39f77d8`. A verdict on an implication does not certify its hypotheses.

## Verdicts

**CHECKED by this run**, with derivations below. Each conditional verdict uses the extra inputs specified in the section on the original cylinder proof.

| Item in B | Verdict | What it establishes |
|---|---|---|
| \(Z\), 7024, 7269, 39676–39690 | HOLDS AFTER CORRECTION to a literal raw-limit reading | Use limiting ratios, normalized traces or symmetric bulk subtraction. This is the convention at 39831. |
| §672, 37895–37935 | HOLDS | Pairwise limits with crossed projection in flux, pair bulk, available heat bound. (2431) uses (1000) for nontrivial flux. |
| Matched hypotheses of 933, 1147, 1153 | GAP **if inferred just from public MatchedRun** | One needs common auxiliary heat bounds, signed seminorm and calibration controls specified below. B gives separate arguments and citations for them. |
| 1147, 37863–37880 | HOLDS, conditional | The new bounded-approximation prescription yields \(m\) in case 1, \(m/2\) in case 2. No assertion of equality to the original phase. |
| 1149, 37939–37981 | HOLDS | Small pressure times log length locks the rank. |
| 1150, 37987–38037 | HOLDS | Three lengths control the centered variance. |
| 1151, 38039–38041 | HOLDS | The eventual rank may be smaller. |
| 1152, 38045–38094 | HOLDS | All fixed omitted positions converge to the same edge. |
| 1153, 38100–38166 | HOLDS, conditional | (2443) needs the whole initial band. Rank-free passage and (2444) work. |
| 1199, 39654–39668 | HOLDS, conditional | Fixed \(K=48\), common range or (2553). Not a premise of 1204. |
| 1200, 39702–39720 | HOLDS | Use absolute error and keep the mean correction divided by rank. |
| 1201, 39738–39756 | HOLDS | Compare a whole tail by (1), keeping the factor strictly below eight. |
| 1202, 39758–39776 | HOLDS | The triangle absorbs the square sum independent of rank. |
| 1203, 39780–39814 | HOLDS | Restore pressure before the two positive differences and interpolate. |
| 1204, 39816–39838 | HOLDS | Use (2555) in range. Gives (2566) and the indicated cylinder conclusion under its hypotheses. Direct proof gives the physical conclusion on M itself. |
| 1205, 39854–39878 | HOLDS | Count rank changes in absolute units. |
| 1206, 39880–39918 | HOLDS | Control the weighted supremum with the initial interval retained. |
| 1207, 39922–39938 | HOLDS | Some universal samples per doubling. The effective onset in the rate may be later. |

**ARGUED • precise answer about closure.** For a group to which M and its physical identification apply, a successful ordinary test is sufficient for the full gap, including finiteness. It need not first be shown on magnetic tori, in all phases of all possible runs or at every finite cutoff. To claim the Jaffe–Witten result by this route one still needs the test or a replacement for **each** group, and the existence/identification input at the stated standard. The reference project itself explicitly omits the gap (N/../README.md 5–15). I find no refutation of 1204 or 1207.

## The two kinds of input

**CITED, declarations CHECKED by this run.** N denotes the [November source at the requested commit](https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317/lean), Y its YangMills directory. The local copy is in `dl/november/src/lean`. The release manifest verified (log `scratch/november-manifest.log`). I read statements and proof entry points, did not build the release, and use its theorem as a citation.

* **M (matching).** Fix a compact matrix group with nonabelian simple Lie algebra (Y/Geometry.lean 25–45). Use **one** Wilson construction and MatchedRun from N/Comparators/Matching/Solution.lean 8–12, Y/WilsonProof/Construction.lean 26–103, Y/PerturbativeMatching.lean 17–59. Its mesh denominators and supplied integer periods strictly increase. The bare coefficient can depend on **both** indices. Its ratio to \(\log(1/a)\) tends to the same strictly positive constant uniformly in the period index (Y/LatticeFields.lean 50–54), so it is positive on the tails. Prescribed labels are continuous gauge invariant finite stencils, translated covariantly, with a fixed microscopic reflected adjoint. Separated moments converge first on the prescribed torus at fixed physical period as the mesh goes to zero, then on a subsequence of any increasing period sequence to the unselected table. This includes point returns under grid approximation. See Y/WilsonLattice.lean 20–77, LatticeFields.lean 49–83, FiniteVolume.lean 33–42, VolumeLimit.lean 9–16, Existence.lean 18–46, CorrelationHierarchy.lean 11–22,117–143.
* **M continued.** The unselected table is a full-support probability mixture with continuous character readings. Each phase has a cyclic Wightman realization with the same adjoints, translations trivial on labels, positive joint spectrum, strongly continuous Poincaré action and unique invariant vacuum. The joint tempered boundary values and strictly ordered imaginary-time values are related by a holomorphic tube with polynomial bounds. All physical labels are reached. See Y/VacuumReconstruction.lean 14–31,89–149 and Wightman.lean 84–100,125–204,213–277. The selected sector has the nonzero centered trace test (Y/CorrelationHierarchy.lean 145–197). The Ward stress, filtered fields, OPE and matching of the **same** theory are retained (Y/Existence.lean 27–37, VacuumReconstruction.lean 50–87, FreeFields.lean 20–56,99–110, ShortDistance.lean 12–20,97–108, PerturbativeMatching/{Reference.lean 11–45, GraphCoefficients.lean 15–49, Correlations.lean 28–71, OperatorProducts.lean 17–70}).
* **T (thermal data).** At the *unchanged* bare couplings of M one can take the common ordered representative B 18022–18026. The time powers at any one transverse section all refer to one transfer. One takes mesh limits at fixed tuning period, then an outer limit through unbounded tuning periods, for the **auxiliary** physical rectangles, kept fixed during both limits. Convergence can equivalently be on an ordered subfilter, so any finite open requirements on the limit hold for cofinally many tuning periods, at arbitrarily fine meshes at each. Thermodynamic subtractions are made at the same cutoff and coupling. I require finite normalized counts locally above a lower length, with the compactness and crossing justified below. In fact it suffices that there be a uniform normalized count at one shorter time on one cube in this order. Which physical lengths are in range matters for the quantitative onset. The thermal clause on auxiliary shapes is **not** a field in MatchedRun.

**CITED and ARGUED, scope.** [Jaffe–Witten, §§3–4, pp. 5–6 and notes 1–2](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=5) require nontriviality, positive **finite** mass and the gauge theory identification, for **every** compact simple group. They allow renormalization mixing of filtered fields. Footnote 2 rules out bare compactness without the required properties of the resulting limit. In particular an \(SU(2)\) proof alone would be one group. A lower bound just for a finite-volume singlet, a stress channel, or a theory of unspecified labels would not suffice. My direct implication retains M, including the specified perturbative reference and the invariant on-shell free jet description of its ultraviolet field spaces. Use for the Clay problem presumes the identification of this prescription with the intended gauge invariant local observables and perturbative singularities. I have not independently validated the graph evaluator against textbook perturbation theory. The argument needs no uniqueness across all limits, confinement or isolated particle shell.

**CITED • external check on the scope of M.** The [Yang–Mills group's 25 November assessment](https://github.com/yang-mills-group/submissions/blob/main/docs/assessments/november-4-assessment.pdf) of the 4 November submission, p. 1 §§1–3 (local extraction scratch/november-assessment.txt 5–16, 25–44), reports formal successes including a common-witness check, and explicitly keeps the all-order conventional identification under review. In particular, identifying renormalized composite operators, subtraction of overlapping subgraphs, finite terms from dimensional continuation, diagram signs and multiplicities, and the conversion on OPE outputs are substantive comparisons. A match to a specified reference is a theorem with a specified right side. Establishing that right side is the intended one is a separate obligation. Neither off-shell contact identities nor uniqueness of the infinite-volume limit are extra Clay conditions I impose. This external assessment is context, not a premise of the thermal proofs.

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


**CHECKED by this run • the draft's alternative for (2444), B 37939–38094.** For 1149 integrate the same differential inequality for \(\log W\) with \(\Phi(t)\le c/\log t,\ c<1/2\), to get \(\Phi W\to0\). This suffices in the integer and comparable-length argument above, even before bounding \(W\), since it already forbids upward crossings of large half-integers. The one-axis version of (6) or the proof for 1199 gives the fixed positive gap. For 1151, if the gap is initially just above \(s\) positions, the tail beyond them is exponentially small at each fixed aspect, as follows by reserving fixed time \(u\) and using \(g(u;L)\le Ld(u)+g(L;u)\) with \(d(u)\to0\). Thus \((K-1)\Phi(t)\le\log(s+o(1))\) for every fixed \(K>1\). Send \(K\) to infinity after the limsup, giving the alternate premise of 1149.

For 1150 let \(b=\liminf E_{r+1}\). The same reserved-time bound costs \(O(e^{-ct})\) at every rate \(c<b\) on comparable rectangles. The triangle at \(t,2t,4t\) used above can be applied directly to the **uncentered** squares of \(\alpha_i=d-E_i\) since \(L\max|\alpha_i|\to0\). Thus \(\sum(L\alpha_i)^2=O(e^{-cL})\), and symmetry after division by the two lengths now gives
\(\left|\sum\alpha_i(t)/t-\sum\alpha_i(2t)/(2t)\right|=O(e^{-ct}/t^2)\).
Summing gives (2437), which suffices also at \(b=\infty\).

For finite \(b\), (2441) follows by crossing with \(8t\le L\le Kt\), keeping two powers of \(L\) from the band at side \(t\) and using \(c\) close enough to \(b\) for the cubic error. The quadratic coefficient is nonnegative. Evaluate also at \(L/2\) to bound its contribution at \(L\ge16t\) by twice the tail plus the same error. Thus between \(L\) and \(kL\) for fixed bounded \(k\ge1\) the tail at \(t\) grows by a factor between \(k\) and \(2k^2\) up to additive \(O_K(e^{-6bt/5})\). At time \(H\log L\) the count on \([L,2L]\) is bounded for large \(H\) by crossing and (2437). With \(t=L/16\) a first omitted energy below \(11b/10\) therefore bounds all such energies on \([L,2L]\) from above by itself plus \(O((\log L)/L)\). Summing on doublings from points approaching the liminf gives actual convergence. With \(t=L/64\) the comparison at \(t,3t\) gives \(T(t,kL)^3/T(3t,kL)\ge(1-o(1))k/2\) for the normalized tail \(T\). The first sum can be restricted through \(b+\epsilon\) at relative cost \(o(1)\) by the reserved-time estimate. Hölder then bounds its cubed ratio by the square of the restricted count. Taking arbitrary fixed \(k\) proves 1152 for all positions. Finally the argument with \(Y_i\) above works also with \(Y=16t\) and the improved errors from (2437), giving \(\limsup(-\log\Phi)/t\le b\). The other side of (2440) follows from (2437).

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

**PROVED • linear aspect test.** Use T with \(u>Q\) in the aspect test. Write \(R_s=1/J_s\). Each of the following at **one** size is equivalent, as an existence test, to \(\mathcal C\).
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
Compare the quadratic cost at B 17214–17259. The change here is to use a prime power and all three spatial translations. The two directions used to exchange periods save a logarithmic cost when the first two residues have a common divisor. Propagation uses a fixed prime, with a refinement of B §§231–235, 416 (B 16940–17250, 26508–26586) to avoid losing the rate.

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

*Starting (20). Why the aspect cost is linear.* Put \(L=1\) by choice of units and \(N=L/u,\ M_0=M(1/N;1^3),\ H_0=1+\log M_0\). Suppose \(N>C M_0\) for a sufficiently large absolute \(C\). Use the **same fixed** prime \(p\) as in (20). Let \(q\) be the largest power of \(p\) with \(q\le N/2\), so \(q>N/(2p)\). Take time \(1/q\) on the unit spatial cube. Use three closing translations by fractions \(d_1/q,d_2/q,a/q\). The top-normalized trace has the form
\[
   f(d_1,d_2,a)=\sum_{b_1,b_2,s\bmod q} w_{b_1,b_2,s}
                                 e_q(b_1d_1+b_2d_2+sa),
              \qquad e_q(j)=\exp(2\pi i j/q).
\]
The \(w\)'s are nonnegative sums of excitation weights in the indicated joint residues. Work on any further limit with these readings, using equal grid sides divisible by \(q\) and exact fractions. The key bound is
\[
                      q w_{b_1,b_2,s}\le C_1 M_0
                                \qquad(p\nmid s).                  \tag{19a}
\]
In particular a position moving under the \(1/p\) translation in the third side has energy at least \(q\log(q/(C_1 M_0))\), and similarly in the other sides.

For detail normalize first by the pair bulk in directions 0 and 1, writing \(F_2(x;y)\) with the remaining lengths 1. Its unshifted value on any rectangle with sides \(1/P,1/Q'\), \(P Q'=q\) positive integers, is at most \(C M_0\). Indeed put \(v=1/N\), use the shorter side \(x\) as time, the longer \(y\) as space. Then \(x(y-v)/(1-v)\ge v\). By (1)
\[
 F_2(x;y)= e^{x\kappa(v)}\sum_i e^{-x D_i(y;v)}
                \le e^{x\kappa(v)}M_0,\qquad
 (1-v)\kappa(v)\le\log M_0.
\]
The factor is bounded since \(x\le1/\sqrt q\). All lengths needed are in range. Top normalization in the original reading just costs a factor \(e^{-\kappa(1)/q}\le1\) on the masses in this proof.

Take the \(s\)-th Fourier coefficient in \(a\), calling the result \(c(d_1,d_2)\), with \(p\nmid s\). For \((d_1,d_2)\ne(0,0)\) write \(P=\gcd(d_1,d_2,q)\), \(Q'=q/P\). At least one reduced coordinate is a unit modulo \(Q'\). Say \(d_1=P u',\ d_2=P v'\), \(u'\) a unit. Write \(a=b+P j,\ 0\le b<P,\ 0\le j<Q'\), and choose \(h u'\equiv1\bmod Q'\). The period lattice, generated by
\((1,u'P,v'P,a)/q\) and the three spatial unit vectors, also has basis
\[
 (1/P,0,0,b/P),\quad
 (h/q,1/Q',h v'/Q',h a/q),\quad
 (0,0,1,0),\quad (0,0,0,1).
\]
These vectors are in the lattice and the covolume agrees. Read direction 1 as time \(1/Q'\). The spatial section is skew by \(b/P\) and is independent of \(u',v',j\). Varying \(j\) adds just translation by \(h j/Q'\) in the last axis to the closing. All translations commute.

Averaging over \(j\) with the Fourier factor now projects onto one last-axis residue modulo \(Q'\), namely \(u's\) up to the sign convention. Its contribution in modulus is bounded by the ordinary heat weight of that residue on this skew section, by unitarity. As \(u'\) varies over the units, these residues are distinct. The total at fixed \(b\) is thus bounded by the unshifted-in-time mass on the skew section, at most \(F_2(1/P;1/Q')\) by reading in direction 0 and dropping the \(b/P\) closing. All these comparisons hold directly at cutoff before limits, including the projection on the skew section. Only the ordinary upper bound needs to pass to its limit. Average over \(b\), with its remaining unit-modulus factor. For each fixed \(v'\) we have obtained \(\sum_{u'\ {\rm unit}}|c(Pu',Pv')|\le C M_0\).

Interchange axes for the other unit case. This yields a bound \(2 C Q'M_0\) for the whole shell of common divisor \(P\). At zero use \(M_0\). Since the \(Q'\)'s sum to at most \(2q\), Fourier inversion in **both** first directions gives (19a) with divisor \(q^2\). The second direction here is important. With just one direction this argument pays separately for every divisor.

Consequently every nonzero residue modulo \(p\) has energy \(\ge c N\log(N/M_0)\) on the cube, for large enough \(N/M_0\). With \(r=\lceil\sqrt{N M_0}\rceil\) the same bound holds above rank \(r\) by counting at time \(1/N\). Use \(R\) from (20), with \(n=1,\ t=1/p\). For the ordinary position \(r+1\) and each first nonzero residue modulo \(p\), apply (1) on \([1,R]^3\) with \(v=1/N\). The count and shift estimates of (10) bound the final log count at \(v\) and the additive losses in energy by \(C_R H_0\). Thus the energy lower bounds persist up to a fixed factor. Taking powers from \(1/N\) gives (20) with \(D=c' N\log(N/M_0)\), as large a multiple of \(r\) as required. For projected lists use the continuity argument following (18) at denominator \(p\), since the divided lengths are \(\ge1/p>1/N\). Any given readings can be further extracted on the path to an equal-sided cube of increasing divisibility, where the projection bound just proved applies. Restoring units proves (19). Neither a momentum estimate nor identification of arbitrary compatible rational characters with integer frequencies is required.

**PROVED • removing stationary weights from (19a).** Here is a refinement already valid at cutoff. Continue to use spatial unit lengths, time \(1/q\) and *one common divisor* for partition sums, the original cube's top heat weight at this time. Write \(M_*=f(0,0,0)\), \(J\) for the sum of \(w\) off the all-zero triple, and \(A_P\) for the unshifted partition sum on \((1/Q',1/P,1,1)\) in this normalization. Thus \(A_1=M_*\). For any prime power \(q\), put
\[
 {\cal J}=J+\sum_{1<P<q,\ P\mid q}\frac{(A_P-M_*)_+}{P}.
 \qquad q\, w_{b_1,b_2,s}\le C {\cal J}\quad(p\nmid s).             \tag{19b}
\]
Indeed \(\operatorname{Re}f\ge M_*-2J\) at **every** closing. In the proof of (19a), averaging in \(j\) without a Fourier factor therefore gives a lower bound \(M_*-2J\) on the unshifted heat weight in last-axis residue **zero** on the skew section, since the remaining closing is unitary. The other residues together weigh at most \(2J+A_P-M_*\). Use this bound instead of the whole mass when summing over \(u'\), since \(u's\) is never zero modulo \(Q'\). At the origin of the first two shifts use \(J\). After inversion, each shell costs at most \(2(2J+A_P-M_*)/P\) on the left of (19b). This proves the estimate by geometric summation. Even the excess in (19b) is bounded by twice a moving weight. Use \(d_1=P,d_2=a=0\) in the basis change. The new closing is by \(1/Q'\) of the \(1/P\) side, so \(A_P-M_*\) is at most the loss from this closing.

For a prime \(q\) one has more. Write \(J_3\) for the heat weight with \(s\ne0\), and \(m_s\) for the weight with prescribed \(s\). Then \(q\sum_{b_2} w_{b_1,b_2,s}\le m_s+J_3\) for \(s\ne0\). In fact keep \(d_2=0\). The \(s\)-th Fourier coefficient in the third shift costs \(m_s\) at \(d_1=0\) and at most \(m_{d_1s}\) at every nonzero \(d_1\), since the reciprocal cube is the same up to permutation. Invert in \(d_1\). Thus conditional on moving in direction 3, no individual state has probability above \(2/q\), regardless of the number of stationary levels.

One application under T is an alternative single measurement with a count only through a specified energy. Use the fixed prime of (20), \(q\ge p^2\) a power of it with \(1/q\) in range, \(H=1+\log M_*\). It suffices that for some \(r\ge1\)
\[
        \min\{E_{r+1}(1^3),\, q\log(q/(C{\cal J}))\}
                         > C'(r+H)
\]
in these units, for sufficiently large absolute \(C,C'\). Use the upper limit of \({\cal J}\) over the indicated readings and \(+\infty\) for the log at zero. Indeed the minimum bounds both the omitted and the moving energies from below by (19b). Repeat the last paragraph of the proof of (19), using \(v=1/q\), losing a constant factor and \(O_R(H)\) in motion and paying \(O_R(H)\) in the log count before taking powers to \(1/p\). This reaches (20) with \(D\) a fixed fraction of the minimum. Conversely under \(\mathcal C\) take a fixed such \(q\) and let the physical unit go to infinity. The first \(r\) positions are stationary modulo \(q\) by the phase argument, \(J\) and all the excesses decay exponentially by (5), and the minimum diverges at bounded \(r,H\). This refinement still costs rank in (20). I cannot drop the shape excesses for general prime powers by the prime argument, since the shorter skew sections need not be the original cube.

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
This implies \(\mathcal C\), with gap at least \(c_b\log(1/\epsilon)/s_0\). For existence one can also stop at \(s_j\ge C_b R_0^{1/8}(1+\log R_0)^{C}s_0\), as shown after (28). Existence of such a finite run is also necessary under \(\mathcal C\). In particular one sample per doubling works on the infinite ray.

**PROVED • a single test under T alone.** For absolute \(L,c>0\), it suffices that
\[
                   d(s) R_s(1+\log R_s)^L<c.                          \tag{22}
\]
This is also necessary **somewhere** if \(\mathcal C\) holds. Put \(\Lambda=\log(1/d(s))\), \(r\) as in (3), and set
\[
       \tau_*=\Lambda-\log r,\qquad
       \mu=\Lambda(\tau_*/\Lambda)^{L_0}
\]
for an absolute \(L_0\ge1\) chosen below. A positive upper bound can replace a zero defect. The rate is at least \(c'\mu/[s(1+\log R_s)]\). In particular for any fixed \(\xi>0\), a single \(d(s)R_s^{1+\xi}<c_\xi\) gives at least \(c'_\xi\Lambda/[s(1+\log R_s)]\). Gap assertions here and in (19) use M. All constants are existence constants.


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


**Proof, entering (20).** Fix its \(k,p,R\). Use a scale \(P\) with an ordinary tail \(U_r(P)\le e^{-D}\) on \([P,H P]^3\), for fixed \(1<H<p\). Here \(D\ge L r\), with \(L\) a sufficiently large absolute constant depending on the fixed choices including \(H\). Suppose on the larger box through \(R p P\) the estimates below hold with \(\zeta>0\) a sufficiently small fixed constant.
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

**Proof of (22).** Use units \(s=1\) and write \(d={\cal D}(s)>0\) (see (29) under M, or use a positive upper bound). By (3), \(r\le 2R_s\). Thus we can require \(\Lambda\) arbitrarily large and \(\tau_*\ge L_1\log\Lambda\) with any fixed \(L_1\), by first taking \(L\) large and then \(c\) small. Indeed if \(\log r>\Lambda/2\) use \(\log R_s\ge\Lambda/2-\log 2\). Otherwise the assertion is immediate. There was no earlier measurement. For a **fixed** small \(c_0>0\) we first prove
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

*Opening just one side first.* Take \(t_0\ge1\) sufficiently large and fixed, \(D_0=t_0\Lambda/3,\ J=R p t_0\), with the constants of (20). This starts its three induction conditions by (28) and time powers. Use its extra rule for all three directions up to a round beginning at \(T\), chosen as the first grid value \(t_0 k^{3j}\ge K_0 H_r\Lambda/\mu\) where \(K_0\) is a large constant to be chosen. Write \(n=pT\).

Now **freeze two spectators** \(b,c\) anywhere in \([2n,4n]\). Starting with the active interval \([n,R n]\), continue (20) on this one axis only. Use \(w=t\) in each step, enlarge \([p t,R p t]\) to \([p t,k R p t]\), then restrict to \([p k t,Rp k t]\). Retain \(I\) for the active direction. All the estimates still apply since the proof with \(j=0\) does not require either spectator to be comparable to \(w\). It uses the current count on that pair, its own \(\kappa\), and for \(C_0\) the fixed \(p_2(b,c)\).

We show \(D/w\ge c_4\mu\) throughout, with \(c_4>0\) independent of \(K_0\). Once \(D\ge C_*r\) use \(m=r\) nodes forever with the summable losses of (20). Until then assume provisionally \(D/w\ge c_4\mu\) and at least doubling of \(D\) per step. This gives
\[
  w\le C_* r/(c_4\mu)\le r\Lambda^{L_0+1},\qquad
  \tau=\Lambda-\log w\ge\tau_*/2
\]
for large \(\Lambda\), provided \(L_1\) is sufficiently large compared with \(L_0\). The extra rule applies since \(\log(1+|C_0|)\le C(1+\log w+\log H_r)\), using \(y\kappa(x)\le C H_r\), \(p_2,|c_*|\le C\sqrt d\) by (12), and all lengths \(O(w)\). Moreover \(D\ge D_0(w/t_0)^{1/2}\). The normalized \(S/V^2\) stays below \(C'_J d\). On extension the spatial volume ratio is exactly \(p\), on the old part the energy threshold only decreases, and the errors sum to \(O(e^{-c D_0})\le d\) by large \(t_0\).

Take
\[
            a=e^{-\tau/8},\qquad m=\left\lceil C_3 D/\tau\right\rceil
\]
with large absolute \(C_3\). In the truncated list for \(Q_h\) at spatial side \(p h\), use one exact node per outlier \(|\alpha_i-c_*V|>a\), now with \(V=p h b c\). There are at most
\[
            C'_J d V^2/a^2\le C d w^2 T^4/a^2\le w e^{-\tau/2}.
\]
Indeed both spectators in **both** stages are \(O(T)\) and \(T\le C K_0\Lambda^{1+L_0}\). Choose \(L_1\) a sufficiently large multiple of \(1+L_0\), then take \(\Lambda\) large given all constants. Since \(w/m\le C\Lambda^{L_0}/c_4\), the outliers cost less than \(m/2\). Use the remaining nodes at the central exponent \(c_*V\) with the same subtraction as in \(Q_h\), clamping to base one if necessary. Every other stride power is within \(C w a/m\) of this node, since the stride in \(Q_h\)'s time is \(B/(8pm)\) and the exponential is 1-Lipschitz on the negative half-line. Thus the product integral costs at most
\[
                 (r+1)(C w a/m)^m\le e^{-kD},
\]
since \(\log(Cwa/m)\le-\tau/10\) and \(D\gg H_r\).

The relative losses in \(D/w\) are at most \(C(H_r/D+1/\tau)\). The first sum is bounded geometrically. The second is \(\le C(1+\log(\Lambda/\tau_*))\), since \(\tau\) decreases by \(\log k\) and stays above \(\tau_*/2\). Each loss is below \(1/2\) by large \(t_0,\Lambda\). Thus \(D\) at least doubles and the retained fraction, including any subsequent \(m=r\) steps, is at least \(c_5(\tau_*/\Lambda)^{C_5}\) with absolute constants independent of \(L_0,L_1,c_4,K_0\). Choose \(L_0\ge\max(1,C_5),\ c_4<c_5/3\), then \(L_1\) as above. This closes the induction. In particular **every** active nonzero residue on every \(y\ge n\), with these spectators, has energy at least \(c_4\mu\), by its individual heat weight in the bound on \(I\).


*The return from long sections.* For \(n\le u\le 2n\) write \(\kappa(u)=k(u;b,c)\). We have \((n-T)\kappa(T)\le\log(r+1)\) and \(M(T;u,b,c), M(T;pu,b,c)\le r+1\) by the first stage, using \(R\ge2p\). For \(n\le u'\le u\le 2n\) with \(0<\kappa(u)\le\kappa(u')\le2\kappa(u)\), take \(Y=K H_r/\kappa(u)\) with a large absolute \(K\). This is at least \(2n\). By the reciprocal shift, dropping the shift in the other orientation, and bounding the active nonzero residues at time \(u\) from \(u'\),
\[
 \begin{split}
   e^{Y\kappa(u)}\le F_2(u;Y)
     &\le F_2(Y/p;p u)+2 e^{u\kappa(Y)} I(u;Y)\\
     &\le (r+1)e^{Y\kappa(u)/p}
        +2(r+1)e^{(u-u')\kappa(Y)+Y\kappa(u')-c_4\mu(u-u')}.
 \end{split}
\]
The first term costs at most half the left side. Since \((u-u')\kappa(Y)\le C H_r\), this bounds \(u-u'\le C H_r/\mu\). Partition into dyadic bins of \(\kappa\) as in (18), now each of length at most that bound. Thus
\[
          n\kappa(2n;b,c)
              \le C H_r\exp(-c' n\mu/H_r)
\]
including the case of a zero value. The opening argument of (12) with ratio 2 works at \(2n\) for all the required spectator choices. Hence for any large fixed \(J_1\), taking \(K_0\) sufficiently large and then \(\Lambda\) sufficiently large,
\[
                   A(2n)\le e^{-J_1\Lambda},\qquad
                          M(2n;(2n)^3)\le r+1 .
\]
Use (11) at \(2n\) and \(L/(2n)=e^{J_1\Lambda/4}\), then (19) with sufficiently large \(J_1\), giving the rate claimed since \(\Lambda/n\ge c\mu/H_r\) before restoring units. The fixed pair changes only **after** the one-axis induction. There is no uniform gap assumption on two opening spectator periods.

**PROVED • a shorter finite run.** As announced one can replace (21) for existence by
\[
                        s_j\ge C_b R_0^{1/8}(1+\log R_0)^{1+L/8}s_0 .
\]
Indeed \(D\ge c_b D_0 P\) on the grid up to \(Y\) did not use (21). So (26) holds with \(\sqrt P\) replaced by \(P\), by the identical argument with the improved tail. At any \(8P\le Y,\ P\ge1\), (2) at \(c=1\) on the primed weights gives
\[
       {\cal D}(8P)\le C_b[\epsilon (P/Y)^8+e^{-c_b D_0 P}],
                  \qquad R_{8P}\le C_b r .
\]
Here the tail estimate at time \(P\) on \((8P)^3\) follows by rounding down on the grid. Choose \(P=K(1+\log R_0/D_0)\) with \(K\) sufficiently large. Then \(8P\le Y\) by taking the threshold constant large enough. Both terms meet (22) since \(r\le C_b R_0\). If using \(s_j\ge C_{b,\theta}R_0^\theta s_0\) for any fixed \(\theta>1/8\), take \(0<\xi<8\theta-1\) in the power version. Then \(8\theta-1-\xi>0\) absorbs \((1+\log R_0)^8\). The inverse defect log is at least \(c_{b,\theta}(D_0+\log R_0)\). Restoring the length unit \(s_1=b s_0\), this gives a rate at least \(c_{b,\theta}\log(1/\epsilon)/[s_0(1+\log R_0)]\).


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

**PROVED • a low-energy counting law and a sharper edge.** Write \(S\le L_i\le JS,\ V=\prod_i L_i,\ N_{\bf L}(h)=\#\{i>r:E_i({\bf L})\le\Delta+h\}\). Put \(b=3\) if \(r=1,\ b=6\) otherwise. For small fixed \(h_0>0\), sufficiently large \(S\) and suitable constants, one has
\[
 \begin{split}
  |E_{r+1}({\bf L})-\Delta|&\le C(\log S/S)^2,\\
     c S^3 h^{3/2}/(\log S)^3
             &\le N_{\bf L}(h)\le C S^b
           \qquad \big[C(\log S/S)^2\le h\le h_0\big].
 \end{split}                                                       \tag{33}
\]
Thus each fixed \(E_{r+j}\) obeys the first bound with a \(j\)-dependent constant. An equivalent rate assertion for the defect, with more information about the prefactor, and bounds for the pressure are
\[
 \begin{split}
   c\,s^{3/2}/(\log s)^3
      &\le e^{\Delta s/8}{\cal D}(s)\le C s^b,\\
   c\,s^{3/2} e^{-\Delta s}/(\log s)^3
      &\le A(s)\le C s^3 e^{-\Delta s/2}.
 \end{split}                                                       \tag{34}
\]
For \(r=1\) the last upper bound improves to \(C s^3 e^{-\Delta s}\).

The main fact used is the following local spectral expansion. There are distributions \(\nu_1,\nu_2\) on a fixed open interval about \(\Delta\) such that for every smooth test supported compactly in that interval, for every \(N\),
\[
    \sum_{i>r}\phi(E_i({\bf L}))=
           V\nu_1(\phi)+V^2\nu_2(\phi)+O_{N,J,\phi}(S^{-N}).       \tag{35}
\]
They vanish below \(\Delta\). The second is a positive measure, identically zero if \(r=1\). The first is a positive measure off the support of the second. In particular on sufficiently small **fixed** windows at the edge, either the count has order \(V^2\) (if \(\Delta\) is in the support of \(\nu_2\)) or it has order \(V\). This follows by smooth bracketing, since if \(\nu_2\) vanishes near the edge then \(\nu_1\) must charge every neighborhood by the first line of (30). I do not assume or conclude existence of an isolated particle.

*Proof of the dependence on volume.* Take \(t\in [S/K,5S/K]\) with fixed large \(K\), and a fixed \(J\ge8\), enlarging it as needed. For some \(\eta>0\),
\[
         U_r(t;{\bf L})=a_1 V+a_2 V^2+O_J(e^{-(\Delta+\eta)t}).       \tag{36}
\]
The coefficients here may depend on \(t,S\). To prove this, the square bound obtained after (32) holds on every fixed aspect by the \(V_2\) extension in (5). Thus \(F(t;{\bf L})-r\) differs from \(U_r\) by \(O_J(S^C e^{-\Delta S/2})\). Read any long coordinate \(y\) as time. The tail costs \(O_J(S^C e^{-\Delta S})\) by (31). The band minus \(r\) is a polynomial in \(y\) with powers 1, 2, up to \(O_J(S^C e^{-3\Delta t/2})\), by expanding through degree two. When \(r=1\) use just degree one. Indeed on cubes the estimates with \(b'=t\sum_{i\le r}\alpha_i/r\) are \(G-\log r=b'+O(t^C e^{-\Delta t}),\ \dot G=4b'+O(t^C e^{-\Delta t})\), by (31) reserving a unit of time for differentiation. Integrate as after (3), so \(b'=O(t^C e^{-\Delta t})\). For \(r=1\) this is \(A(t)\), bounding \(t\beta\) on these sections by density monotonicity up to a fixed factor.

In each long coordinate interpolate from \(S,2S\) in the span of the two powers (one power for rank one). The interpolation operators have uniformly bounded norms and commute. Telescoping gives one polynomial in the three coordinates with error as in (36), for instance taking \(\eta=\Delta/4\) and large \(K\). To exclude mixed powers compare \((y,z)\) with \((2y,z/2)\) in two long directions, leaving \(t\) and the other side fixed. Use the reciprocal half shift as in (18). The band has zero cost for each shift by the phase argument there, since at time \(t\) on either section its energies times \(t\) tend to zero and the tail vanishes. The cost from each tail at the actual long time is \(O_J(S^C e^{-\Delta S})\). Thus the polynomial difference on the common subbox costs at most the error in (36). In coordinates divided by \(S\) each coefficient in this difference costs as little, by interpolation on fixed intervals of positive width. Each monomial with unequal powers in that pair has a nonzero factor \(1-2^{i-j}\) in the difference. Doing this for all pairs proves (36), with \(a_2=0\) for \(r=1\).

*Local inversion.* Fix a large stride \(\tau\) and \(d_0<\Delta\) so close that \(z_*=\exp[-\tau(\Delta-d_0)]>15/16\). Use
\[
       z=e^{-\tau(E-d_0)},\quad q=\lceil S/(K\tau)\rceil .
\]
Only positions \(i>r\) enter, so \(0<z\le1\) eventually by (30). For a polynomial \(P\) of degree \(\le q\) with coefficient sum in modulus \(\le C_0^q\), test \(B_q(z)P(z)\) with the binomial filter of (20). Its sum over positions has the form \(A V+B V^2+O(e^{-c S})\), with \(B=0\) for \(r=1\). Indeed its powers have indices \(q\) through \(3q\). Multiply (36) at those times by \(e^{j\tau d_0}\), so each error is \(O_J(e^{-\eta \tau q})\). First fix \(C_0\) a sufficiently large numerical constant, then choose \(\tau\) large enough. The coefficient bounds below only use Chebyshev polynomials in \(2z/Z-1\) with \(Z\in[1/2,1]\), at cost \(C_0^q\) by the three-term recurrence for bounded sums of \(O(q)\) such polynomials or a square of half the degree.

There are at most \(C S^C\) positions with \(z\ge1/256\), by the count at time \(C\log S\) before (31), and \(\sum z^{q/2}\) is bounded by (31). For a fixed \(\phi\) supported where \(15/16<z<1\), approximate it on \([0,1]\) as a function of \(z\) by the first \(q+1\) cosine terms after \(z=(1+\cos\theta)/2\). Uniform error is \(O_{m,\phi}(q^{-m})\) for every \(m\), by integration by parts on the circle. The coefficient bound holds up to a constant depending on the test. The filter is exponentially close to one on the support and \(\le2^{-q}z^{q/2}\) for \(z\le1/256\). Thus the unfiltered sum of the test has a volume polynomial with error \(O_{N,J,\phi}(S^{-N})\) for every \(N\).

Fit the two coefficients exactly at cubes of sides \(S,2S\). Their changes under any scale increase by a factor in \([1,2]\) are \(O_{N,J,\phi}(S^{-N-3j})\) for coefficient \(j=1,2\), by fitting at the new cubes in the old box. Sum over doublings and use the intermediate comparisons. This gives (35), with distributional continuity because any one of the summable estimates uses only finitely many smooth seminorms on each compact support. Divide by \(V^2\), and by \(V\) where the quadratic term vanishes, for the positivity assertions (a positive functional on smooth tests is locally bounded in the sup norm by a positive cutoff). The upper count in (33) follows by a fixed smooth majorant, using (30) for positions below \(\Delta\).

*Resolution at the edge.* For a threshold \(D\) between \(\Delta\) and \(\Delta+o(1)\), set \(z_D=e^{-\tau(D-d_0)}\). Take
\[
              P(z)=T_m(2z/z_D-1)^2,\qquad m=\lfloor q/2\rfloor
\]
with \(T_m(\cos\theta)=\cos(m\theta)\). Keep this polynomial fixed on dyadic scales \(R\) from \(S\) through the first \(R\ge S^3\), using \(q_R=\lceil R/(K\tau)\rceil\) in the filter. The statistic \(H({\bf L})=\sum_{i>r,\ E_i<D}P(z_i)\) has a local volume polynomial on each such box with error at most \(C S^C\). In fact for \(z\le z_D\) the polynomial is bounded by one. For \(z> z_D\) it is at most \(\exp(o(q_R))\) uniformly by (30) and \(T_m(\cosh v)=\cosh(mv)\). Thus the filter can be deleted there at exponentially small cost. The remaining errors use the two count bounds just given. Constants in the polynomial error may be taken independent of \(D\) in this argument, for \(D-\Delta\le S^{-1}\).

A polynomial bound for \(H\) on any one whole box propagates to all these boxes. Indeed fit from the two cubes in each overlap. Passing up or down costs a fixed multiplicative constant and \(C S^C\) additively, for \(O(\log S)\) steps. For \(D=\Delta\) start on the largest box, where \(m\sqrt{(\Delta-E)_+}=o(1)\) for all positions by (30), and the count is polynomial. A single energy below \(\Delta\) at the original scale now gives \(e^{c m\sqrt{\Delta-E}}\le C S^C\), proving the lower edge estimate.

Conversely suppose \(E_{r+1}\ge\Delta+\epsilon\) at a section of the original box with \(\epsilon=B_0(\log S/S)^2\). Take \(D=\Delta+\epsilon/2\). At that section and one with a side increased by a fraction \(c_J\epsilon\), \(H=0\), by (1) with \(v=S/2\) and the exponentially small shifts. Enlarge the fixed box if necessary. Solving from those two volumes costs \(O_J(1/\epsilon)\), so gives a polynomial bound on the full first box and hence the largest box, with exponent independent of \(B_0\ge1\). There (30) supplies an energy \(\le\Delta+\epsilon/4\). Its cost is at least \(c e^{c' m\sqrt\epsilon}\), a contradiction for large enough fixed \(B_0\). This proves the edge estimate.

*Every residue occurs.* We prove the lower bound in (33) with more structure. For every prime power \(2\le p\le c_0 S\sqrt h/\log S\), **every triple** of spatial momentum residues modulo \(p\) occurs in this low window, for sufficiently small \(c_0>0\). Here use translations by \(1/p\) of the three sides with step counts divisible by increasing powers of \(p\). The assertion holds on every such cluster reading at fixed lengths. There is no assumption of integer labels on the continuum.

First \(|F-r|\le C t^C e^{-\Delta t}\) at fixed aspects with shortest side \(t\). On cubes this follows from the estimate for \(b'\) in (36). Elsewhere read each successively enlarged length as time. The band excess is that time times the sum of the band exponents, up to the same type of error by the squares. The tail has the same bound, so lengthening at each step costs a fixed factor plus errors. Also
\[
          |F-r|\le C(S'/t)^6 t^C e^{-\Delta t}
             \quad\text{on }[t,S']^4,\qquad S'\le e^{\delta t}
\]
for small enough \(\delta>0\). To see this enlarge one side at a time from \([t,2t]^4\). If \(|f(y)-r|\le D\) on \([t,2t]\) in that side, convexity gives \(|f'|\le C D/t\) on the middle half. Its top exponent \(\beta'\) has \(S'\beta'\le(S'/t)^3 A(t)=o(1)\). Since \(e^{-y\beta'}f''(y)\) is decreasing and nonnegative and \(\int f''\le C D/t\) on the middle half, \(f''\le C D/t^2\) from its right end up to \(S'\). This costs \(C(S'/t)^2\) per enlargement. Enlarge just three sides, keeping the shortest in \([t,2t]\). More generally for all four in \([t,S']\) apply the resulting bound at the actual minimum, increasing \(C\) if necessary. Using \(V_2\) with fixed short stride on the same bound (allow \(2S'\), decrease \(\delta\)) now bounds \(Q(t)+T(t)\) by that right side on spatial boxes \([t,S']^3\), by the same continuity argument as in (5). In particular all band residues are zero by the phase argument following (18), using the multiplier 2 for odd prime powers and 3 for powers of 2. Any nonzero character modulo a fixed prime power has order tending to infinity on the finer cyclic groups in these roundings.

Let \(q=\lceil S/(p K\tau)\rceil\) in this paragraph, with \(K,\tau\) as in (36), increasing them as needed. Use times \(x=j\tau,\ q\le j\le3q\). Then \(x\ge B_1\log S/\sqrt h\) with \(B_1\) arbitrarily large by choosing \(c_0\). Consider a closing by \((d_1,d_2,d_3)/p\) in fractions of the three sides, with at least one nonzero fraction. Reduce by the common divisor of the four integers, if necessary, and permute so that \(d_1\) is a unit for the reduced denominator. In just this basis change use \(p\) and the \(d_i\)'s to denote the reduced quantities. The same basis change as in (19a) gives time \(L_1/p\), spatial lengths \(p x,L_2,L_3\), closing by \((d_1^{-1},d_1^{-1}d_2,d_1^{-1}d_3)/p\). All periods in this reading are \(\ge2x\), since \(x\le4S/(pK)\). On both sides the low band is stationary. Round the base time to increasing divisibility as well, so each basis change loses at most finitely many factors of \(p\). All comparisons use fixed \(S,p\) before increasing \(S\).

In the second reading all lengths are in \([2x,JS]\), and the ordinary trace is \(r+O(S^C e^{-2\Delta x})\) by the extended bound. The shifted trace obeys the same estimate, since the shift costs only the tail by stationarity, using powers from \(2x\). In the original reading the band is \(r+O(S^C e^{-\Delta S/2})\). Thus for the joint character \(\chi_i\) of this nonzero closing,
\[
                  \left|\sum_{i>r}\chi_i e^{-x E_i}\right|
                            \le C S^C e^{-2\Delta x}.
\]
The argument uses the symmetric bulk subtraction, unchanged by the basis change. Taking \(p\)-residue readings on one common grid identifies the same lists for all these powers by ordinary heat domination.

Construct a polynomial \(P\) of degree \(\le q\), between zero and one on \([0,Z]\), \(Z=e^{-\tau(\Delta-h-d_0)}\), i.e. \(E\ge\Delta-h\). Take \(h_0\) small enough that \(Z<1\) and the entire energy window through \(\Delta+h\) has \(z>15/16\). The edge is within \(h/8\) of \(\Delta\) by increasing the constant in (33). Require \(P\) within \(S^{-M_0}\) of one for \(E\le\Delta+h/4\) on that interval, and \(\le S^{-M_0}\) for \(E\ge\Delta+h\), where \(M_0\) is an arbitrarily large fixed constant chosen first.

Here are details of that approximation. In \(z=Z(1+\cos\theta)/2\) the transition has angular width \(\ge c\sqrt h\) by \(1-\cos\theta\asymp\theta^2\) and the mean value theorem. Convolve the indicator of the centered arc ending at its midpoint with the normalized kernel
\[
           \left(\frac{\sin(k\theta/2)}{k\sin(\theta/2)}\right)^{2m},
                \quad k=\lceil C/\sqrt h\rceil,\quad
                m=\lceil C'\log S\rceil .
\]
The unnormalized integral is \(\ge c^{2m}/k\) by \(|\theta|\le1/k\). Outside half the transition width the ratio in modulus is \(\le C''/(k\sqrt h)\) for \(|\theta|\le\pi\). Choose \(C\), then \(C'\), large enough since \(k=O(S)\). The even trigonometric polynomial has degree \(m(k-1)\), admissible by large \(B_1\). It meets the coefficient bound above by its bounded cosine coefficients.

Consequently the weighted count with \(B_q P\) has all nonconstant Fourier sums \(O(S^{-10})\), by the shifted bound and coefficient estimate used for (35), with large \(B_1\). The total is at least \(1-o(1)\) by the edge. Fourier inversion gives at least \(1/(2p^3)\) in every cell. The total outside the window is \(O(S^{-10})\) for large \(M_0,B_1\), by the polynomial count down to \(1/256\), the accuracy of \(P\) and the filter bound below \(1/256\) with \(\sum z_i^{q/2}\) bounded by (31). Every cell therefore occurs **inside** the window. Taking \(p\) the largest power of 2 through the allowed upper bound proves (33), increasing the constant in the minimum \(h\).


*Consequences.* For \(t\) a fixed positive multiple of \(S\), (33) with \(h=1/S\) gives \(U_r(t)\ge c S^{3/2} e^{-\Delta t}/(\log S)^3\). The upper bound \(C S^b e^{-\Delta t}\) follows from the fixed-window count and lower edge, with the higher tail exponentially negligible by the count at \(C\log S\). Apply (2) at \(t=s/8\), where all positions above the band have \(1-a x_i\ge1/2\) eventually and the band error costs only \(O(s^C e^{-\Delta s})\) in the upper bound with primed weights. This proves the defect estimates.

For the lower pressure bound use \(F(t;(K t)^3)-r\) with large fixed \(K\). The band error is negligible compared with the lower tail just proved. Read in a long direction, where the tail is negligible and the band contributes at most \(r e^{K^3 A(t)}\) by density monotonicity. This proves the lower bound. For the upper bound the improved tail \(C S^b e^{-\Delta S}\) passes to the square bound by the triangle after (3), giving \(A(s)\le C s^3 e^{-\Delta s/2}\). For \(r=1\) the derivative argument for \(b'\) above now has errors \(O(s^3e^{-\Delta s})\) in \(G\) and \(O(s^4 e^{-\Delta s})\) in \(\dot G\), reserving one unit of time. Integration gives the stated improvement. This completes (30)–(35).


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
For the first integrate the signed determinant on the product of the prescribed events, once per position on each side, and use positivity of the event matrix by (17). For the second bound the common mass of the two permutation mixtures by their affinity and expand by subadditivity of square roots. For a cross pair of permutations the relative permutation is nonidentity. The affinity is the product over its cycles. Each cycle of length \(l\) gives \(\operatorname{Tr}B^{2l}=\sum_i w_i^l\) by integration around an alternating polygon. One cycle has length at least two and costs \(\le J\), the others at most one. There are \(m!/2\) terms in each mixture.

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


**PROVED • two pairs suffice if the aspect is free.** Under T, take a period \(u>Q\) on a cube of side \(pu\), now with *any integer* \(p\ge2\). Let \(e(u,p)\) denote any ordered cluster value of the **optimal error probability** for guessing whether the two \(Y\)'s were swapped, using the orbit readings. In particular one may use the lower limit. Then
\[
             \boxed{\quad\mathcal C\quad\Longleftrightarrow\quad
                 \sup_{p,u}\ p\,e(u,p)=\infty .\quad}
\]
One value \(p\,e(u,p)>C\) suffices with an absolute \(C\). Indeed \(2e=1-S_2\le J\le1/M(u;(pu)^3)\) by (38), and (19) applies. Conversely, at every fixed \(p\) the class approximation from (17) and condition 6 give \(e(u,p)\to1/(2r)\) exponentially as \(u\to\infty\). Thus under failure the optimal error must be \(O(1/p)\) at **all** periods and aspects. Under the extra inputs for (39) the equivalence also holds for two binned bands of half-width \(C_j(1+\log(pu))^2\), restricting to large aligned \(u\) with this width \(<u/16\) and forward scopes inside opposite slabs of widths \(u/4\). Indeed choose \(C_j\) large enough that reconstruction costs \(O((pu)^{-2})\) in TV. This bounds the extra error from above by the same order by (38)'s contraction and telescoping argument. The converse uses the slab approximation. This reduces the number of independent draws to two without knowing the final rank. It leaves open the uniform bound against all decision rules.

**PROVED • mutual information of one pair.** With the same aspect freedom one can instead use
\[
           \sup_{p,u}\{\log p-\mathcal I(u,p)\}=\infty,
\]
where \(\mathcal I\) is *any* ordered limit point of the mutual information of \(X,Y\) in natural units. Again one success above an absolute constant suffices. There is no extra binned reconstruction input. For the full orbit law at cutoff, compare B 8050–8062 for the lower bound on a cube. Write \(\pi\) for the marginal and use \(B=\sqrt{p(x,y)}\) as in (15), here with time \(u\). Then
\[
  \log M_a(u)\le -2\log\langle\sqrt\pi,B\sqrt\pi\rangle
     \le \mathcal I_a
     \le 2\log\operatorname{Tr} B=2\log M_a(u/2)-\log M_a(u).
\]
The first inequality uses the operator norm. For the next apply Jensen under the joint law to \(\sqrt{\pi(x)\pi(y)/p(x,y)}\). For the upper bound use \(p(x,y)\le B(x,x)B(y,y)\) by kernel positivity, then Jensen on \(B(x,x)/\pi(x)\) under the marginal. The trace is its diagonal integral by gluing. Use \(u/2>Q\) for this version. Now (19) suffices, and conversely at every fixed aspect \(\mathcal I=\log r+O_p(e^{-c_p u})\) by condition 6. This shows precisely the relevant entropy is between two *distant* time slices. Neither marginal entropy nor a count of microscopic variables gives this bound.

### Where a local Wilson estimate would suffice

**PROVED • isolating the unsolved coupling range.** Use T for (19). Let \(P_{n,l}(b)\) be the mean half trace of the elementary plaquette at bare coefficient \(b\), averaged over coordinate planes at one site of \((n,l,l,l)\) in steps. Use fundamental \(SU(2)\), or the same normalized real character throughout if choosing another Wilson representation. Fix \(b_0>0\) small with \(18(e^{4b_0}-1)<1\). For fixed \(u>Q\) and integer \(p>1\), round \(na\to u,\ l=pn\). Set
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


### A pressure test averaged over scales

**PROVED • a stronger endpoint.** There are absolute \(a_*>3/4,\ K_*<\infty\) such that, using \(x=\log s,\ A(x)=s^4p_3(s,s,s)\) in this section,
\[
 \liminf_{X\to\infty}
 \frac1{\log X}\int_{x_0}^X A(x)[1+K_*\min(1,A(x))]\,dx<a_*
                  \quad\Longrightarrow\quad\mathcal C.             \tag{42}
\]
This is an equivalence by (5). When \(A(x)\to0\), the extra term inside the brackets is dispensable. In particular \(\limsup_{s\to\infty}(\log s)s^4p_3(s,s,s)<a_*\) suffices. Compare B 32723–32814 for a pointwise envelope with coefficient \(1/4\), B 39417–39465 for a smoothing idea. Here the finite sampling implication under T is used for one growth bound. The rest uses ordinary heat sums. The strict improvement at \(3/4\) comes from mixed fourth derivatives in the **four** periods.

Put \(W=F(s;s^3),\ M=M(s;s^3),\ y_i=sE_i(s^3),\ H=\sum y_i e^{-y_i},\ h=H/M\). Omit infinite entries. As before
\[
                         (\log W)'=4(A-h).
\]
Suppose \(\mathcal C\) fails. Take arbitrarily large \(X\) with the integral in (42) \(\le a\log X\), \(a\le1\). Then \(\int_{x_0}^X h\le a\log X+O(1)\) and \(W\le C X^4\) there. In \([X/2,X]\) some interval of length \(20\log X\) has \(\int(A+h)\le C(\log X)^2/X=:\eta\) by averaging. Write \(Y\) for its midpoint. On it \(W/W(Y)=1+O(\eta)\). Except in its first unit, \(A\le C\eta\) since \(e^{-4x}A\) decreases. Hence at each length with \(x\) at least four units from the ends, \(M(s/8;s^3)\le W(Y)(1+C\eta)\) by (11) applied at the shorter cube, and \(M(s;s^3)\ge W(Y)(1-C\eta)\). By (2) at \(c=1\), \(d(s)\le C W(Y)\eta,\ R_s\le C W(Y)\). If the first bound were below the fixed tolerance in (21) for \(b=2\), we could fit all required doublings in the interval, since \(\log R_s\le4\log X+O(1)\). Thus
\[
             \log W(Y)\ge(1-o(1))\log X .
\]
In particular the integral of \(h\) through \(Y\) is at most \((a-1/4+o(1))\log X\). This also proves an unweighted average test at coefficient \(1/4\) without any bound on peaks.

*The cost of growth.* Work by contradiction with counterexamples numbered \(n\), \(a=3/4+2^{-8n}\), \(K_*=2^{120n}\). All large-\(X\) choices can depend on \(n\) and its example. Put \(\epsilon_n=2^{-32n},\ w=2^{-8n}\). Flag unit intervals in \([x_0,Y]\) containing \(A>\epsilon_n\), and include initial and final partial intervals. Their number is at most \(C(1+2^{-56n}\log X)\), since in the preceding unit of length before a high point \(A\ge e^{-4}\epsilon_n\), with bounded overlap. Exclude the intervals and their \(20n\)-neighborhoods, calling the remainder good. Even with \(40n\)-neighborhoods the total excluded \(A\) is at most \(C 2^{-20n}\log X+O_n(1)\), using the penalty for \(A>\epsilon_n\), and counting the lengths for the rest.

On good intervals (1) gives almost everywhere
\[
              -2y_i-Cw(1+y_i)\le y_i'\le 4y_i+Cw(1+y_i).          \tag{43}
\]
Indeed use \(v=ws\), so \(s k(v)\le w^{-3} A(x+\log w)\le w\) with unchanged spectators at least \(s\). The variation of \(k\) costs at most \(k(v)/(s-v)\) per length by convexity. Thus each spatial change costs at most \((1+O(w))y_i+Cw\) per unit log change, while time contributes exactly \(y_i\). Local absolute continuity follows by the same secants in both directions. Differentiation after summation on compact intervals follows by heat domination from earlier times.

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
Indeed the derivative is the sum divided by \(R_\delta\) with weights \(e^{-y_i}\min(1,y_i/\delta)\) of \(2y_i-(y_i'+2y_i)\). The negative part of the bracketed residual costs at most \(CwH/\delta\) after weighting, and the multiplier is at most half on \(y_i\le\delta/2\).

Integrate this bound on each good component, using \(|\log W-\log R_\delta|\le\epsilon_n+2\delta\) at its ends. On excluded intervals just use \((\log W)'\le4A\). Hence for \(\delta=\delta_j=2^{-4j},\ 1\le j\le n\), the growth bound and the integral of \(h\) above imply
\[
 \limsup_{X\to\infty}
   \frac1{\log X}\int_{\rm good}(h_{\le\delta/2}+d_{\ge\delta})\,dx
                    \le C(2^{-4n}+\delta).                         \tag{45}
\]
All upper limits use the selected \(X\)'s. The integral of \(A\) through \(Y\) is at least \((1/4-o(1))\log X\) by the log derivative, even after dropping the larger excluded sets up to \(C2^{-20n}\log X\).

*Excluding approach to equality.* Choose centers \(x_n\to\infty\) with \(|t|\le n\) contained in good intervals for \(x=x_n+t\). Set \(z_n=\int_{-1}^1 A(x_n+t)\,dt\). We may require \(0<z_n\le2\epsilon_n\) and
\[
 \begin{split}
 &h(x_n)+\int_{-n}^n e^{-|t|}\left(A+h+2^n d_{\ge\delta_n}
                +\sum_{j=1}^n 2^j h_{\le\delta_j/2}\right)(x_n+t)\,dt\\
 &\hspace{45mm}\le C z_n .                                         \tag{46}
 \end{split}
\]
Indeed integrate the left side over all eligible centers, restricting also to \(x_n\ge n+x_0\). It costs \(O(\log X)\) by (45) and Fubini. The integral of the right side without \(C\) is at least \(c\log X\) by including all points outside the larger excluded sets, for large \(n,X\).

Write \(s_n=e^{x_n},\ {\cal N}_n=W(x_n)z_n\). On bounded \(t\)-intervals \(A=O_K(z_n)\) by monotonicity of \(e^{-4x}A\) and (46), and both \(W,M\) at \(x_n+t\) are \(W(x_n)(1+O_K(z_n))\). Pass to local weak limits
\[
    A/z_n\to A_*,\qquad H/{\cal N}_n\to H_*,\qquad
    (W-W(x_n))/{\cal N}_n\to W_* .
\]
The first limit has locally bounded density and integral one on \([-1,1]\). The first two are integrable against \(e^{-|t|}\) by (46), initially as measures. We have in distributions
\[
        W_*'=4(A_*-H_*),\qquad (W_*-A_*)'=2H_* .                   \tag{47}
\]
For the second assertion note \((W-M)/{\cal N}_n\to A_*\) and
\[
 \begin{split}
 0\le R_\delta-b_\delta M
       &\le C\sum_i e^{-y_i}\min(y_i,\delta)
        \le C M(h_{\le\sqrt\delta}+\sqrt\delta\,h),\\
 |R_\delta'-2H|&\le C M(d_{\ge\delta}+h_{\le\delta}+w h/\delta).
 \end{split}
\]
The first bound follows by translating the defining integral, the other by the derivative formula and (43). Divide by \({\cal N}_n\), test locally, take \(n\to\infty\) then \(\delta\downarrow0\), using (46) and \(b_\delta\to1\). This proves (47).

No first energy moment escapes to zero by (46). For infinity use a smooth nondecreasing cutoff \(\chi(y)\), zero below \(R\ge1\), one above \(2R\), \(\chi'\le C/R\). Then
\[
 \left|\left(\sum_i e^{-y_i}\chi(y_i)\right)'
             -2\sum_i y_i e^{-y_i}\chi(y_i)\right|
                         \le C H/R+C M d_{\ge R}.
\]
The undifferentiated sum is at most \(H/R\). Test against a nonnegative smooth time cutoff equal to one on the chosen compact interval. This gives \(O_K(1/R)\) in upper limit for the time-integrated normalized tail.

Extract a vague limit \(\nu\) on \((0,\infty)\) of \({\cal N}_n^{-1}\sum_i\delta_{y_i(x_n)}\), using the point bound in (46). On compact positive energy ranges and \(|t|\le K\), the spectrum is transported by \(y\mapsto e^{-2t}y\) in this limit. Indeed any position meeting the range stays in a larger compact range in \((0,\infty)\) throughout the time window by (43). Over all such positions the sum divided by \({\cal N}_n\) of the maximum errors in this transport tends to zero, by integrating \(|y_i'+2y_i|\) with the bounded integrating factor, using (46). This proves transport on compactly supported Lipschitz tests. By the two tail controls,
\[
       H_*(t)=g(-2t),\qquad
       g(z)=\int e^z a\,\exp(-e^z a)\,d\nu(a).
\]
The integral is finite almost everywhere, hence finite and smooth everywhere by domination from any smaller admissible \(z\). In particular (47) gives a continuous \(W_*\) with \(W_*(0)=0\), since convergence of the integrated derivatives is locally uniform when the positive limiting measures have no atoms.

Use fixed shape arguments \(l_0,l_1,l_2,l_3>0\). In the list for \((s_n l_1,s_n l_2,s_n l_3)\), the scaled energies \(s_n E_i\) are, in the same summed-error sense on compact positive energy ranges,
\[
                       y_i(x_n)/(l_1l_2l_3).
\]
Indeed bracket the lengths by cubes at \(x_n\pm K\) and use (1) with \(v=s_n w\). The errors per position in scaled units from the additive terms are \(O_K(w)\) as in (43). The lower bound from the small cube divides \(e^K y_i(x_n-K)\) by \(e^{3K}l_1l_2l_3+o(1)\). The upper bound from the large cube multiplies \(e^{-K}y_i(x_n+K)\) by \(e^{3K}/(l_1l_2l_3)+o(1)\). Both agree by transport. Two-sided comparison ensures that positions in either compact test range stay in larger compact ranges, and their number is \(O_K({\cal N}_n)\) there.

Consider the symmetric functions
\[
       B_n({\bf l})=\frac{F(s_n{\bf l})-W(x_n)}{{\cal N}_n}.
\]
On compact shape ranges \(s_n\beta\le C_K z_n\) by monotonicity of \(p_3\) and the local bound on \(A\). Thus lengthening any period increases the log mass by at most \(C_K z_n\). Comparing to the two bounding cubes gives local boundedness of \(B_n\). Separate convexity gives equicontinuity by secants. Pass to a locally uniform limit \(B\). In each coordinate
\[
 l_i^2\partial_i^2 B=f(v_i),\qquad
 v_i=\log\frac{l_i}{\prod_{j\ne i}l_j},\qquad
 f(z)=\int(e^z a)^2\exp(-e^z a)\,d\nu(a).
\]
Indeed the first partials are locally bounded by secants. Their formula and \(s_n\beta=O_K(z_n)\) bound \({\cal N}_n^{-1}\sum_i s_n E_i e^{-l_0 s_n E_i}\) locally. This controls the small-energy end of the second derivative by \(O_K(\delta)\) below \(\delta\), and controls its tail by using \(l_0/2\). Restoring the top exponent in the second derivative changes it by \(o(1)\) using those bounds and total normalized mass \(O_K(1/z_n)\). This proves the claim by vague convergence and bounded convergence for distributional derivatives.

Now \(l_i^2\partial_i^2\) and \(l_j^2\partial_j^2\) commute for distinct coordinates. They are the second minus the first derivatives in log coordinates. Hence
\[
                   (f''+f')(v_i)=(f''+f')(v_j).
\]
The two arguments vary independently, since the two rows of their linear map in log lengths are independent in four dimensions. Thus \(f(z)=a z+b+c e^{-z}\). Since \(g'=g-f\), we have \(g(z)=a(z+1)+b+(c/2)e^{-z}+d e^z\). Nonnegativity and integrability of \(g(-2t)\) against \(e^{-|t|}\) force \(c=d=a=0\). Then (47) and the same integrability give \(A_*=3b/2,\ W_*=2bt,\ b>0\). But \(B+b\sum_j\log l_j\) is separately affine, hence polynomial by successive two-point interpolation. On the diagonal \(l_j=e^t\) it equals \(6bt\). No polynomial in \(e^t\) does this. The contradiction proves (42).


### A nonnegative single-link test at the actual \(SU(2)\) coupling

**PROVED • another form of the first missing estimate.** This version uses T with \(u>2Q\) and just one Wilson law per cutoff. There is no integral over other bare couplings, sign cancellation or optimization over a class of loop functions. The observable is local. Its **conditioning is not local**. The orbit or binned approximation input of (39) is unnecessary.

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


**PROVED • a smaller interval in (48).** One can use just
\[
                  (1+\log l)^{-5}\le v\le\log(1+\log l)             \tag{50}
\]
without changing either ordered limit. Even a fixed sufficiently large upper endpoint works for an equivalence if a fixed multiplicative loss in (49) is allowed. This uses the size of the **whole** mutual information at that fixed physical shape, so the number of links need not multiply the relative losses.

For the upper end, the heat channel for large \(v\) is a mixture of a Haar replacement and a channel of weight at most \(C e^{-3v}\), by the uniform kernel estimate. Hence each remaining information is at most \(C e^{-3v}\) times its value at zero by the log-sum inequality applied to this mixture and to the channel. The sum of the initial informations is bounded for fixed \(u,p\) by the mutual information estimate. For the lower end, put \(F=f_v,\ G=g_v,\ J=(F-G)/\sqrt{F+G}\), \(D_0=\int F\log(F/G)\). Uniformly over the evidence and \(v\ge0\),
\[
             \int F|D\log F-D\log G|^2
                   \le C(1+\log l)^4 D_0 + O(l^{-8}).              \tag{51}
\]
Indeed each density is a positive mixture of single-link conditional densities, also after heat smoothing by random translations. Each component is the exponential of a sum of six character terms times \(\beta\), normalized. Along any of the three one-parameter circles of period \(2\pi\), its ratio to its real value at an imaginary increment of modulus at most \(c/(1+\beta)\) differs from one by less than \(1/4\) for small fixed \(c\). This follows by integrating the derivative of the exponent on the complex segment, bounded there by \(C\beta\) by the matrix exponential and unitarity of all real matrices in the products. The same ratio bound holds for a mixture. Thus \(J\) extends holomorphically along that circle to this strip with squared modulus at most \(C(F+G)\) evaluated at the real part. Its real directional derivative can be estimated in Haar \(L^2\) by taking Fourier series on the circle through each point. At height \(\pm c/(2+2\beta)\) Parseval and invariance bound the sum of the integrated squared coefficients weighted by \(e^{c|j|/(1+\beta)}\) by an absolute constant. The derivative therefore has squared norm at most
\[
                  m^2 \|J\|_2^2+C(1+\beta)^2 e^{-c m/(2+2\beta)}
\]
by splitting at \(m\). Use \(m=\lceil C_0(1+\beta)(1+\log l)\rceil\) for large \(C_0\), and \(\beta=O(\log l)\).

Now \(\|J\|_2^2\le2\int(\sqrt F-\sqrt G)^2\le 2D_0\) by Jensen. The integrand in (51) is at most \(C(|DJ|^2+\beta^2 J^2)\). On \(F\ge G/2\) differentiate \(F-G=J\sqrt{F+G}\) and use both log derivative bounds \(C\beta\). On the remainder \(J^2\ge c F\) suffices. This proves (51). Since each smoothed divergence is no larger than its initial value, integrating up to the lower endpoint of (50) costs at most \(C/(1+\log l)\) times the total initial information plus \(o(1)\). This proves the truncation. It also allows an arbitrary real sequence of sufficiently fine cutoff refinements for the noise prescription, with the original physical order of limits unchanged.


**PROVED • one prescribed site and direction.** An equivalent prescription in (48) takes \(e\) to be the link from the origin in direction 1, multiplies by \(3l^3\) instead of \(b_l\), and uses
\[
   P=(\lambda,S,(U_d)_{d\in S}),\qquad
   \lambda\text{ uniform on }[0,1],\qquad
   S\subseteq X\setminus\{e\}\text{ by independent inclusion at rate }\lambda .
\]
Here the set difference refers to links. The randomness in \(P\) is independent of the Wilson field before recording the values. Indeed give all links independent uniform priorities and expand the chain rule in their order. Given the priority of one link, the earlier set has exactly this distribution. All terms agree after averaging by translation and permutation of axes. This proves (49), (50) for the new prescription without needing any tree removal.

In this version even the region \(\lambda\le l^{-3/4}/\log l\) contributes \(o(1)\). To check this, if the endpoints are in different pinned components and either component is a tree, gauges preserving all pins can act arbitrarily at that endpoint, transported along the tree. This makes the link Haar even given \(Y\). Otherwise the endpoints are joined by a path of at least three pinned edges, or both components contain a cycle. For large \(l\) either requires a connected set of three pinned edges touching a prescribed endpoint. There are only a bounded number of such sets by bounded degree. Conditional information is bounded by \(C\beta\) by the log range of the conditional link densities. Thus at inclusion rate \(\lambda\) the mean information costs \(O(\beta\lambda^3)\), giving the stated estimate upon integration. One cannot simply discard all disconnected endpoints, since cycles within the two components can constrain both gauge rotations. The estimate only removes a shrinking range of pin densities.


### A bounded binary observable, with no assumptions on the reference history

**PROVED • the same missing estimate in finite alphabets at the bare cutoff.** In (49) one can replace \(L_{\rm loc}\) by
\[
   \lim_{\rm ord} N_l^2\,{\mathbb E}\,
         D\big(P_{ij}\,\big\|\,(P_{ij})_1\otimes(P_{ij})_2\big),
           \qquad N_l=\lceil C l^3\rceil .                           \tag{52}
\]
Here the integrand is in \([0,\log 2]\). Take two strings of \(N_l\) bits from **three time slices each** in the Wilson law at the actual coefficients. Choose \(i,j\) uniformly and independently. \(P_{ij}\) is the \(2\)-by-\(2\) table of the two bits given their indices and both strictly earlier strings of bits, with its two marginals on the right. Use the ordinary finite relative entropy in nats. The string construction below is explicit and independent of the unknown rank. Its length grows with the cutoff, unlike (39). It uses no cancellation of large terms, continuous conditioning values, heat flow, or data about the law to generate its symbols. The prediction probabilities in (52) do require the law.

**Construction.** Take the central slice and each immediate neighbor. Gauge fix its spatial tree as in (48), and both sets of intervening temporal links to identity. Use only these local changes, independently in the two disjoint slabs. These links are a forest, with the included trees rooted on the central slices. The values on any such forest can be set to identity for computing the other, transformed links in law. Indeed sample the old forest links as Haar parameters, and use left and right multiplication on the other links with these parameters fixed. The action in the new variables is independent of them.

Use \(q(g)=1-\operatorname{ReTr}(g)/2\) for the fundamental representation. For another fixed faithful realization take its corresponding loss. In either case \(q(g)\) is comparable with \(|g-1|^2\) in quaternion coordinates, by injectivity, the positive quadratic term at the identity and compactness. Each temporal plaquette in the two gaps now has weight
\[
                 k(v,w)=e^{-\beta q(vw^{-1})}
\]
for two corresponding spatial links. For \(\beta\ge1\) take nested cubical partitions of the four quaternion coordinates with initial mesh \(1/\lceil\sqrt\beta\rceil\), halving thereafter, with deterministic boundary conventions. Let \(m_j(v,w)\) be the infimum of \(k\) in the pair of cells of level \(j=0,1,\ldots\), with \(m_{-1}=0\). Draw the level \(j\) with probability \((m_j-m_{j-1})/k(v,w)\), independently over these plaquettes conditional on the links. These are probabilities by continuity. Record \(j\) and both cells there. This gives one string of symbols per slab.

Given the full two strings, the central slices can be sampled by **separate** kernels. Multiplying the probabilities into the action replaces each temporal plaquette weight by a constant times the two cell indicators. Thus each central slice has only its own spatial action restricted to the indicated cells and its fixed tree. There are no omitted factors involving its links. This also proves that one such kernel, given just its own string, works in the presence of arbitrary evidence in the opposite slab outside it. Restore independent random site gauges for full slice laws. Averaging over them gives precisely the original joint distribution by gauge invariance, since the tree prescriptions depend on the original central slice alone.

**Length bound.** The following estimates use constants independent of \(l\) for each fixed representation. In the full torus with \(V_4=nl^3\) sites,
\[
                         \log[Z(\beta/2)/Z(\beta)]\le C V_4 .
\]
To see this extend the tree order in (48) by one more coordinate. Start on a three-dimensional hyperplane, add the nonwrapping links of the new coordinate everywhere to the tree, and include the extra winding circle at the origin. Propagate the old directions over successive layers, then the new wrapping links over a spanning tree of the transverse grid. After gauge fixing, each of the \(3V_4+1-4\) links after the four extra links completes one distinct face. For an upper bound retain only those faces and integrate the links in reverse order, at cost at most \(C\beta^{-3/2}\) apiece at \(\beta/2\), by the quadratic comparison. For a lower bound restrict all \(3V_4+1\) non-tree links to a ball of radius \(1/\sqrt\beta\), paying at most a constant in the exponent per face, and using Haar mass \(\ge c\beta^{-3/2}\) per link. The unmatched powers cost \(O(\log\beta)\) in the log, harmless by M.

Let \(A_h\) be \(\beta\) times the temporal face losses of one step and the two half spatial sums on its boundaries. Then
\[
        {\mathbb E}e^{A_h/2}
          =\frac{\operatorname{Tr}(T_{\beta/2} T_\beta^{n-1})}
                    {\operatorname{Tr}T_\beta^n}
          \le (Z(\beta/2)/Z(\beta))^{1/n}\le e^{C l^3}
\]
by trace Hölder. Thus the sum of the two step actions is \(\le C' l^3\) except with probability \(O(e^{-c l^3})\).

Encode the coarse cells first. The tree is fixed and the three extra cells cost \(O(1+\log\beta)\) bits. Predict each other central cell by completing its prescribed plaquette with the earlier cell representatives, and each neighboring cell by the corresponding central representative. Round predictions on the ambient coordinate grid. The integer corrections in four coordinates are bounded in absolute value by \(C(1+\sqrt{\beta q_f})\) for the corresponding face loss \(q_f\), by invariance of distance under multiplication and the triangle inequality. Encoding signs and unary magnitudes therefore costs \(O(l^3)\) bits on the indicated action event. The faces used have bounded multiplicity. For each draw then record the level in unary and the cell refinements in \(8j\) bits. Conditionally,
\[
  {\mathbb P}(\text{level}>j\mid v,w)
       \le C 2^{-j}(1+\sqrt{\beta q(vw^{-1})}) .
\]
Indeed \(q\) has derivative bounded by \(C\sqrt q\) by smoothness and the quadratic comparison, so the right side bounds the oscillation of \(\log k\) on the cell pair. This tail bounds the conditional exponential moment at a small positive parameter by \(C(1+\sqrt{\beta q})\). Multiply over draws and use the action bound again to get a total length \(\le C l^3\) except with probability \(O(e^{-c l^3})\), increasing \(C\). Reserve a failure flag and pad to \(N_l\) bits. The order, format and grids are known, so the encoding is invertible on success.

**Information check.** The following gives equality with (48) to \(o(1)\), for fixed \(u,p\). It is useful since TV approximation without an entropy estimate would be insufficient. Read the joint law of the two full slabs before the local changes, with end slices \(x_0,x_1\) and \(y_0,y_1\). Interiors use independent bridges given the ends. With top-normalized transfer take \(L\) its two-step power and \(G\) its \((n/2-2)\)-step power. Set
\[
   w(x)=\sqrt{G(x,x)},\quad
   r(x)=G^{1/2}(x,\cdot)/w(x),\quad
   \rho(dx_0,dx_1)=c_0^{-1} L(x_0,x_1)w(x_0)w(x_1)\,dx_0 dx_1 .
\]
The rows are unit vectors by gluing. One may round \(n\) to a multiple of four. By Cauchy–Schwarz and contraction,
\[
    \operatorname{Tr} LG\le c_0\le\operatorname{Tr}G,\qquad
    \mathbb E_\rho\|r(x_0)-r(x_1)\|^2
                     =2(1-\operatorname{Tr}LG/c_0)=o(1),
\]
since both bounding traces tend to \(M(u/2)\). The joint density relative to \(\rho\otimes\rho\), extending by the same independent bridges, is
\[
     (c_0^2/M_a(u))\,\langle r(x_1),r(y_0)\rangle
                           \langle r(y_1),r(x_0)\rangle .
\]
It is bounded by a constant \(C_{u,p}\) and within \(o(1)\) in reference \(L^1\) of a function of \(x_0,y_0\) alone, by replacing the two last endpoints by the first ones in the rows. Thus it differs from its conditional mean given \(x_0,y_0\) by \(o(1)\) in that norm. The same holds for either marginal using the corresponding first endpoint. Since \(z\log z\) is uniformly continuous on this bounded interval, subtracting both marginal divergences from joint divergence proves that the slab information differs from that of the two first endpoints by \(o(1)\). This last information equals that of the two central slices by translation.

Hence the string information is at most the slice information plus \(o(1)\) by data processing, which follows by conditional Jensen for relative entropy. For the reverse bound decode separately, returning an erasure on failure. This gives exactly the joint law of the slices erased on those events by the factorization above. Each erasure of probability \(e\) loses at most \(e\log(C_{u,p}/e)\) in information. Indeed add the erased variable back alongside the decoded one and use the chain rule. Its conditional cost vanishes on success. On failure the conditional joint law with the other observation is dominated by \(C_{u,p}/e\) times a product, by the slab density bound, also after separate channels including the independent randomizations. Its information is bounded by the divergence from that product. This gives the reverse bound. Applying the chain rule to each of the two finite strings proves (52).

The same construction works in (37) instead of the two slices. One direction follows by decoding with vanishing TV error, the other by the slab result there. Thus the finite strings retain the unsolved question even for the fixed-aspect parity experiment. In (52) the unresolved part is an upper bound, for suitable \(u,p\), on the **mean** information of a single pair of bits with both prefixes given, on the scale \((\log p)/l^6\). A bound on the memory required for the strings does not supply it.

### A consequence for the bulk pressure with just one compact direction

**PROVED • the thermal exponent.** Still assume success of the test. Put \(f(t)=t p_1(t)\), now opening **all** spatial periods. There is a limit
\[
             m_{\rm th}=\lim_{t\to\infty}-t^{-1}\log f(t),
             \qquad \Delta/2\le m_{\rm th}\le\Delta.                \tag{53}
\]
It equals \(\Delta\) if \(r=1\). Equality at the **lower** end occurs exactly when \(\Delta\) is in the support of \(\nu_2\) of (35). There is also a formula without spectral test functions. On sections of volume \(V=L^3=e^{\lambda t}\), \(0<\lambda<m_{\rm th}\),
\[
    \lim_{t\to\infty}\frac{\log U_r(t;L^3)}{t}
                =\max\{\lambda-\Delta,\,2\lambda-2m_{\rm th}\}.     \tag{54}
\]
For \(\lambda>m_{\rm th}\) one has \(\log M(t;L^3)\sim V f(t)\). All statements are on the limiting heat lists. In particular no rate of return on boxes growing during refinement is required.

*Uniformity with a fixed compact direction.* Keep \(t\) as spectator. Take the other two spatial lengths \(b,c\ge t\). Uniformly at large \(t\),
\[
 \begin{split}
       E_{r+1}(t,b,c)&\ge c_1>0,\qquad
       M(\max(b,c)/p;t,b,c)\le r+1,\\
       0\le p_3(t,b,c)-p_1(t)&\le C e^{-c_2\min(b,c)}
                                        \qquad(b,c\ge2t).          \tag{55}
 \end{split}
\]
Here \(p\) is the large fixed prime in (20). Start there with \(n=t,\ w=t/p\), \(b,c\in[n,Rn]\), and \(D=c_3 w\), using (5), (31) and stationarity. Apply the exact-node induction to the two varying sides only, then raise time by the third factor \(k\) by powers before restricting both sides to \([k^3 n,k^3 Rn]\). Neither step needs to move the fixed spectator. At any round one can freeze another spectator in the starting interval and continue with just one active direction as after (28). In all cases \(D/w\ge c_4>0\) by the same geometric sum. Thus to cover \(b\le c\) take the round with \(n\le b< k^3 n\), freeze \(b\) and continue to \(c\). The final induction time is \(\le c/p\). This proves the first line, and gives the same positive lower bound up to constants for every nonzero active residue on \(Y\ge n\) with that pair of spectators.

For \(d\ge2t\) use a round with \(n\le d/2< k^3 n\). For spectators \(t,b\), \(d\le b\le2d\), the starting interval through \(Rn\) includes all these \(b\)'s, taking \(R\ge4k^3\). Repeat the bin proof after (28) on \([n,2n]\) with \(c_4\mu\) there replaced by the fixed active gap. It needs \(M(n/p;u,b,t)\) and \(M(n/p;p u,b,t)\) for \(n\le u\le2n\), supplied by the round. This gives \(k(d;t,b)\le k(2n;t,b)\le C e^{-c_2 d}\), decreasing \(c_2\). As in (12), \(p_2(t,d)-p_1(t)\) is bounded by a constant times \(p_2(t,d)-p_2(t,2d)\), in turn bounded by \(p_3(t,d,2d)-p_2(t,2d)\). Add \(p_3(t,d,d)-p_2(t,d)\), then use density monotonicity. This proves (55).

Read \(F(t;L^3)\) in a long direction. Equations (55) and (34) give
\[
 -C e^{-cL}\le \log M(t;L^3)-V f(t)\le\log r+C e^{-cL}
                                                        \quad(L\ge2t),
\]
by powers from \(L/p\) in the long reading. Also at \(L=K t\) for sufficiently large fixed \(K\), \(F(t;L^3)-r\ge c t^{3/2}e^{-\Delta t}/(\log t)^3\) by (33), with exponentially smaller band error. Comparing with the long reading gives
\[
       c\,t^{-3/2}(\log t)^{-3}e^{-\Delta t}\le f(t)
                              \le A(t)/t^3.
\]
Thus \(m=\liminf(-\log f)/t\) is in the range asserted, already giving (53) for \(m=\Delta\).

*Two terms before the crossover.* For \(L\ge 2K t,\ V=L^3\le e^{2\Delta t},\ V f(t)=o(1)\) we have, at large \(t\),
\[
  c\,[t^{-C}V e^{-\Delta t}+V^2 f(t)^2]
         \le U_r(t;L^3)\le
  C\,[t^C V e^{-\Delta t}+V^2 f(t)^2] .                           \tag{56}
\]
Here is a proof controlling the errors in such long boxes. Let \(Y=K t\), \(y,b,c\in[Y,L]\), \(v=ybc\). On these boxes, even allowing one length down to \(Y/2\), \(F(t;y,b,c)\) is bounded by a constant. Read the longest of \(y,b,c\), using (55) for the count and the top, since \(v f(t)=o(1)\). Thus in the reading at time \(y\) the tail beyond \(r\) is \(O(e^{-c' y})\) by (55) from time \(y/2\). In the reading at time \(t\) the band differs from \(r\) by \(O(e^{-c'Y})\), using the square estimate on growing boxes in the proof of (33) at the minimum long length. Take \(K\) sufficiently large that \(L\) is in that range and all these errors are \(\le e^{-10\Delta t}\), also for \(v\) times the pressure error in (55). In particular \(F-r\ge-e^{-10\Delta t}\) and \(F-r=U_r(t;y,b,c)+O(e^{-9\Delta t})\).

Read in \(y\) again. Every band exponent times \(y\) is bounded above by \(v f(t)+e^{-10\Delta t}\) by (55). It is bounded below by \(-C(v f(t)+e^{-10\Delta t})\) since the full sum is \(\ge r-e^{-10\Delta t}\), the tail negligible, and \(r\) fixed. So the band excess is linear in \(y\) up to \(O(v^2 f(t)^2+e^{-9\Delta t})\). Its linear part bounds the excess from below by convexity. Lengthen one side at a time from \(Y\) to \(L\), using the lower bound for the linear approximation at the old endpoint and the upper bound at the new one. The multiplicative cost is \(L/Y\) in each side. Each quadratic error carried to the final box costs \(O(V^2 f(t)^2)\). This proves the upper bound from (31) and (30).

For the first lower term, the band has value \(r\) at zero and is convex in the lengthened variable. Thus its excess at \(L\) is at least \(L/Y\) times its excess at \(Y\). Start with the fixed-aspect lower bound above and enlarge successively, subtracting the negligible tails each time. For the second lower term the band excess at \(L\) minus twice that at \(L/2\) is
\(\sum_{i\le r}(e^{L\alpha_i(t,L,L)/2}-1)^2\ge V^2 f(t)^2/4\)
by its first term. The excess at \(L/2\) is bounded below by minus the negligible errors. These errors are absorbed by the first lower term. This proves (56).

*Why an exponential rate exists.* If \(m<\Delta\), fix \(2m-\Delta<\lambda<m\), and choose \(a>1\) near one and \(\epsilon>0\) small enough that \((2m+2\epsilon-\Delta)a<\lambda\). On \([T,aT]\) keep **one** volume \(V=e^{\lambda T}\). By (56)
\[
             g(t)=\log(f(t)+e^{-(m+\epsilon)t})
\]
differs by a bounded amount, uniformly for large \(T\), from
\[
    \tfrac12\log\big(U_r(t;L^3)+V^2e^{-2(m+\epsilon)t}\big)-\log V .
\]
Indeed \(V f(t)=o(1)\) by the liminf, and \(t^C V e^{-\Delta t}\) is absorbed by the added term. This last function is convex by positivity of the heat sum. Thus \(g\) satisfies every chord upper bound up to an absolute additive cost on these intervals (fixed data).

Take a geometric grid with ratio \(b>1,\ b^3<a\). The slopes of \(g\) on successive grid intervals cannot drop by more than \(O(1/t)\), with \(t\) the left endpoint, by the chord bound on the union. These losses sum, and the slopes are bounded by the linear bounds on \(g\), so they have a limit. It is also the limit of \(g(t)/t\), first at grid points by summing slopes, then between them by the chord bound from above and the chord bound at the left grid point between the preceding point and the target from below. The limit is \(-m\) by the defining liminf. The added exponential can now be removed. This proves (53) and (56) gives (54).

Lastly, if \(\Delta\) belongs to the support of \(\nu_2\), every fixed sufficiently small window supplies \(c_h V^2\) states. If \(m>\Delta/2\), choose \(h<\lambda<m\) with \(h<2m-\Delta\). Their contribution contradicts (54). Conversely if \(\nu_2\) vanishes near \(\Delta\) and \(m=\Delta/2\), fix a window through \(\Delta+h\) containing at most \(C V\) states by (35). Choose \(0<\theta<1\) with \((1-\theta)(\Delta+h)>\Delta\), then \(0<\lambda<\theta m\). At \(V=e^{\lambda t}\), \(M(\theta t;L^3)\) is bounded by the long reading above. Therefore
\[
 U_r(t;L^3)\le C V e^{-\Delta t+o(1)}
                      +C e^{-(1-\theta)(\Delta+h)t}
\]
by (33) and powers. This contradicts (54), finishing the equivalence. These exponents do not by themselves identify the energy of the lightest **physical** state.


### Two elementary plaquettes at separated times

**PROVED • a connected correlation version of the missing estimate.** In particular one can avoid even the six-plaquette scores in (48). Take the two ordered lists in its tree construction, independently choose a uniform one of the last \(b_l=2l^3-2\) indices in each, and let \({\cal P}\) include the indices and the two **strict** prefixes of link values. Let \(U,V\) be the two elementary plaquette matrices completed there, in real unit quaternion coordinates. They are at times \(0,u/2\). Put
\[
 \begin{split}
    Z_a&=\sqrt a\,U+G,\qquad Z'_b=\sqrt b\,V+G',\\
    C_{ab}&=\mathbb E[UV^{\mathsf T}\mid{\cal P},Z_a,Z'_b]
     -\mathbb E[U\mid{\cal P},Z_a,Z'_b]\,
                         \mathbb E[V\mid{\cal P},Z_a,Z'_b]^{\mathsf T},
 \end{split}
\]
where \(G,G'\) are independent standard normals in four real coordinates, independent of the Wilson sample. In this paragraph \(a,b\) are signal powers. Write \(d_l=1+\log l,\ w_l=1+\log d_l,\ H_l=d_l^2 w_l^3\). Then in (49) one can take
\[
 \boxed{\displaystyle
    L_{\rm pair}(u,p)=\lim_{\rm ord}\frac{b_l^2}{2}
         \int_{1/w_l}^{H_l}\int_{1/w_l}^{H_l}
                   \mathbb E\|C_{ab}\|_{\rm HS}^2\,da\,db .}          \tag{57}
\]
The same is true on \([0,\infty)^2\). The observable inside the integral lies in \([0,1]\), by Cauchy–Schwarz on the centered vectors. Its mean is gauge invariant by simultaneous rotation of the Gaussian noises. The posteriors just pin earlier links and multiply the weights by \(\exp(\sqrt a\,Z_a\cdot U+\sqrt b\,Z'_b\cdot V)\) before normalizing. This characterization uses **two local observables** but nonlocal, random conditioning. An unconditioned plaquette correlation estimate would not establish it.

*Information identity.* Given the prefixes, each of the two links is determined by its plaquette and conversely. The chain rule on both slices gives the sum over the indicated pairs of the conditional mutual informations \(I(U;V\mid{\cal P})\), with the indices fixed, up to \(o(1)\). Indeed the rows and columns discarded cost at most the sum of the tree and circle informations against the entire opposite slice, already bounded in (48).

Fix the prefixes. Then
\[
      \partial_a\partial_b I(Z_a;Z'_b)=\tfrac12\mathbb E\|C_{ab}\|_{\rm HS}^2.
\]
Here is a derivation. In the joint density \(q\), differentiating the Gaussian in the first variable gives
\(\partial_a q=-(2\sqrt a)^{-1}\operatorname{div}_z(q\hat U)\),
where hats denote conditional means given the observations. Also \(\nabla_z\log q=-z+\sqrt a\,\hat U\). Integrating by parts gives the first derivative of the joint entropy as \((\mathbb E|U|^2-\mathbb E|\hat U|^2)/2\). For the first marginal entropy the corresponding formula uses just \(Z_a\). Thus only the joint mean square, with sign plus and coefficient \(1/2\), needs differentiating in \(b\). In
\(2\hat U\cdot\partial_b(q\hat U)-|\hat U|^2\partial_b q\)
use the same divergence rule in \(z'\), now with \(q\widehat{UV^{\mathsf T}}\) in the first term. Integrating gives the mean inner product of \(\nabla_{z'}\hat U=\sqrt b\, C_{ab}\) with \(C_{ab}/\sqrt b\). All these operations at positive powers are justified by bounded signals and Gaussian tails. Information vanishes on either axis and tends to the original information at infinite powers. For the latter, use data processing above and finite continuity-set partitions of the two directions after division by the square roots of the powers below. Partitions of arbitrarily small diameter recover the information by continuity and strict positivity of the two-link density at fixed cutoff. The same argument works with either variable alone observed without noise. Integrate the identity, then average, to obtain (57) with infinite intervals.

*Uniform truncation.* At small power \(a\) the channel has a common subdensity of mass \(1-O(\sqrt a)\) for all inputs, by taking the standard normal density times \(\exp(-\sqrt a\,|z|-a/2)\). The information retained is at most \(C\sqrt a\) times the original by the mixture argument at (50). Thus the two omitted low strips cost \(o(1)\) in total by the fixed-shape information bound.

For the high strips it suffices to bound the loss of divergence between two densities \(F,G_0\) of one plaquette when passed through the channel of power \(a=H_l\). These are the laws given prefixes with and without the other plaquette, and the roles can be reversed. They are positive mixtures of single-link conditional laws composed with isometries, since the other three edges are fixed. I give details of the accuracy to keep the power cutoff close to \((\log l)^2\). First, writing \(\ell=\log(F/G_0)\),
\[
        \int F |D\ell|^2
          \le C d_l^2 w_l^2\,D(F\|G_0)+O(l^{-10}).                 \tag{58}
\]
This also improves (51). Both log gradients are bounded by \(C\beta\). Set \(W=F+G_0,\ P=F-G_0\). As in (51) the left integrand is bounded by \(C(|DP|^2+\beta^2 P^2)/W\), and \(\int P^2/W\le 2D(F\|G_0)\).

On any generator circle truncate \(P\) at degree \(m=\lceil C_0d_l\rceil\). Indeed \(F,G_0\) and \(1/W\) on the real circle are bounded by \(e^{C d_l}\), and \(F,G_0\) in a fixed complex strip are bounded by \(e^{C d_l}\) by the same character formula as in (51), bounding the full complex exponent. Thus truncation costs \(O(l^{-A})\) even with one derivative for any fixed desired \(A\) by increasing \(C_0\). For a trigonometric polynomial \(P_m\) of this degree, write \(K_y\) for normalized circle Poisson convolution at radius \(e^{-y}\). Subharmonicity on each side gives
\[
  |P_m(\theta\pm i y)|^2
    \le e^{2my}\exp(K_y\log W(\theta))\,
                       K_y(|P_m|^2/W)(\theta).
\]
Indeed multiply by the frequency shift of order \(m\) to give a disk polynomial, take the Poisson upper bound for its log modulus and apply Jensen to the quotient on the boundary. One may regularize zeros by a decreasing positive addition to the squared boundary modulus. Since \(\log W\) is \(C\beta\)-Lipschitz, \(K_y\log W-\log W\le C\beta y\log(2/y)\) for \(0<y<1/2\), by integrating the Poisson kernel bounded by \(Cy/(y^2+\theta^2)\) on \([-\pi,\pi]\). On the circle of complex increments of radius \(c/(d_l w_l)\) the exponential costs after division by \(W(\theta)\) are bounded, including the horizontal displacement. Apply the Cauchy derivative formula, squared Jensen, and integrate in \(\theta\). Poisson convolution and real translations preserve integrals, so
\[
     \int |P_m'|^2/W\le C d_l^2 w_l^2\int |P_m|^2/W .
\]
Undo truncation with \(A\) large enough for the weight, then average over base points by Haar invariance. This proves (58).

For clarity the Gaussian observation at \(a\ge C(1+\beta)^2\) loses at most
\[
                 (C/a)\int F|D\ell|^2                              \tag{59}
\]
of the divergence. To prove this let \(K(x,dy)\) be sampling the observation at input \(x\), then sampling \(y\) from the posterior with prior \(G_0\). This is reversible in \(G_0\). By Jensen on the posterior mean of \(e^\ell\), then reversibility, the loss is at most
\[
  \tfrac12\int G_0(x)\,dx\, K(x,dy)
            (e^{\ell(x)}-e^{\ell(y)})(\ell(x)-\ell(y)).
\]
For \(h=\operatorname{dist}(x,y)\) on the sphere the transition density is bounded by \(C a^{3/2}e^{-c a h^2}\). Indeed write \(\varphi_x(z)\) for the observation density. The evidence density is at least
\(c a^{-3/2}G_0(x)\varphi_x(z)e^{-|z-\sqrt a x|}\)
by integrating over a ball of radius \(1/\sqrt a\), and likewise at \(y\). Divide \(G_0(y)\varphi_x\varphi_y\) by the geometric mean of these bounds, integrate over \(z\), and use Gaussian completion at the midpoint. This costs at most \(C a^{3/2}\exp(C\beta h+C\sqrt a h-c a h^2)\), giving the asserted bound with smaller \(c\).

Integrate both differences along the shortest geodesic, with normalized parameter \(v\in[0,1]\) and point \(x_v\). By the log gradient bounds and squared Jensen their product times \(G_0(x)\) is at most
\(h^2 e^{C\beta h}\int_0^1 F(x_v)|D\ell(x_v)|^2\,dv\).
At fixed distance, averaging over uniform \(x\) and uniform tangent direction makes each \(x_v\) uniform by rotations. The remaining radial integral costs at most \(C a^{3/2}\int_0^\pi h^4 e^{-c a h^2+C\beta h}\,dh\le C/a\). This proves (59).

By (58)–(59), either omitted high strip summed over pairs costs at most \(C/w_l\) times the full information plus \(O(l^6 l^{-10})\). This proves (57) on the stated interval. In particular the as yet unproved step can be taken to be an upper bound on the **integrated mean squared connected correlation** in (57) below \(2(\log p-K)/b_l^2\) in the ordered sense with strict slack, for arbitrarily large \(K\) and some \(u,p\) depending on \(K\).


### The one-size aspect and local tests need no prior thermal assumption

**PROVED • one measurement in the ordered Wilson family.** Fix M. In particular for \(SU(2)\) put
\[
  B(u,p)=\liminf_{P\to\infty}\liminf_{a_{\rm mesh}\to0}
       \frac{b_l^2}{2}\int_{1/w_l}^{H_l}\int_{1/w_l}^{H_l}
                   \mathbb E\|C_{ab}\|_{\rm HS}^2\,da\,db            \tag{60}
\]
on its supplied tuning periods \(P\) and refinements, with the grid convention of (48). No other limit data are required in this definition. Then
\[
 \begin{split}
  &\text{some ordered ordinary representative has }\mathcal C\\
  &\quad\Longleftrightarrow\quad
    \sup_{0<u<\infty,\ p\in\mathbb N,\ p\ge2}(\log p-B(u,p))=\infty\\
  &\quad\Longleftrightarrow\quad
    \log p-B(u,p)>C\quad\text{at one pair} ,
 \end{split}                                                       \tag{61}
\]
for a sufficiently large absolute \(C\). One such value gives a physical gap of at least \(c(\log p-B(u,p))/u\) on an original matched theory. One may replace \(B\) by the ordered lower limit of the full slice information, the log first ratio, or just the log count \(\log M_a(u;(pu)^3)\) at this shape. The latter assertion works for the general compact groups of M. No prior boundedness even at a single *other* shape is assumed. With this freedom to select, failure of the existence assertion forces \(B(u,p)\ge\log p-C\) for **every** pair.

Indeed the two truncation errors in (57) at each cutoff sum to \(o(1)+o(1)\mathcal I_a\). This is a relative estimate even if boundedness has yet to be established. Thus a finite lower limit in (60) gives the same lower limit of \(\mathcal I_a\), which bounds \(\log M_a\) from above. The other comparisons are immediate. Conversely an ordered success supplies, for every fixed \(p\), all three upper bounds \(\log r+o(1)\) on sufficiently large shapes along its extraction by (5), (49) and (57). A lower limit through the full order can only be smaller. Thus it remains to give the one-count implication in (19) without T.

*Where there is an issue.* Use \(N=L/u\) and just a cofinal ordered bound \(M_a(u;L^3)\le M_0\) with \(N>C M_0\). Here cofinal means at unbounded tuning periods, at arbitrarily fine refinements at each. Use strict slack in choosing the bound. To allow all roundings take the slightly larger \(L'=(1+1/N)L\) as unit length. From the one-count argument the ordinary data exist on an extraction with all spatial lengths \(>L/L'\) and times \(>u/L'\). In particular with \(v=2/N\),
\[
        M(v;1^3)\le M_0^{(1+O(1/N))}\le C_0 M_0,
        \qquad (1-v)\kappa(v)\le\log(C_0 M_0).
\]
Indeed lengthen the three sides by the one-count inequality at the original time, then increase time. For each fixed pair of spectators \(\ge1\) the pair bulk and \(\kappa(z)\) exist at \(z>u/L'\), by opening the other length from above 1 and crossing. At \(z<1\) the lists in the other direction are needed initially only for times above 1. Formula (1) holds throughout this pair range with \(t_0>1\) in its proof.

Now (20) with \(n=1,\ t=1/p_0\), \(p_0\) the fixed prime there, needs only these data. The original sections have spatial lengths \(\ge1\), and all the crossed sections with a shorter spatial length are read at a long time. For projected continuity on \([1,R]\) the long powers used just after (18) cross to times \(\ge1/p_0>v\) with long spatial sides. The only issue is (19a), which used unshifted traces with **two short** lengths. We cannot infer convergence of raw cutoff traces on those rectangles just from convergence of their long powers. Instead we need only the following continuation of a *closing*.

*Proof at the short times.* Use the largest power \(q\le N/4\) of \(p_0\) in (19a), and its notation \(P,Q',u',v',b,j\) for a divisor, quotient, two reduced residues and the parts of the third shift. Here \(P\) no longer denotes the tuning period. Take the last two spatial lengths equal to 1. For \(Q'\le\sqrt q\) bound each Fourier coefficient trivially by \(C_0M_0\). These shells contain at most \(\sum Q'^2\le 2q\) pairs, including the origin. For \(Q'>\sqrt q\) put
\[
           z=1/P,\qquad x=1/Q',\qquad
                    x(z-v)/(1-v)>v,\quad x\le1/\sqrt q .
\]
Use the shear basis of (19a). The unshifted-in-time spatial section in the new reading has periods \((z,0,b/P),(0,1,0),(0,0,1)\) in its three coordinates. Consider more generally a **variable** first length \(z>v\) here, keeping the offset \(b/P\) fixed. Use the same pair subtraction as in (19a).

At times \(t>1\) the positive heat sums on this skew section are bounded by \(F_2(t;z)\) by reading in \(z\) and dropping the closing. They admit common limiting lists after extraction. In detail they are convex sums in \(t\) and, in \(z\), traces on an ordinary section with a unitary insertion. In \(z\) they are holomorphic for \(\Re z>v\) with local bounds by the ordinary trace at \(\Re z\), first using spectral powers at the cutoff. Thus compactness follows by secants in \(t\), derivative bounds in \(z\), then the moment argument. The true integer powers suffice throughout by rounding, since the bounds at slightly earlier powers give the same bounds for interpolation. The top exponent is \(\le\kappa(z)\) by long-time roots. Write the exponents as \(\alpha_i^{\rm sk}(z)\). For
\[
                   D_i^{\rm sk}(z)=\kappa(v)-\alpha_i^{\rm sk}(z)
\]
the **same (1)** holds. Indeed in its Gaussian proof take \(t_0>1\). The bound in complex \(t\) uses the positive list. The bound in complex \(z\) needs only modulus domination by the unshifted trace at the real part after the same linear subtractions. All the zero and branch arguments use only positivity of the list in \(t\). At \(z=1\), Fatou on the ordered terms gives
\(\sum_i e^{-v D_i^{\rm sk}(1)}\le e^{-v\kappa(v)} F_2(v;1)\le C_0 M_0\),
using the cutoff domination at this particular shape. Therefore
\[
          \sum_i e^{x\alpha_i^{\rm sk}(z)}
                \le e^{x\kappa(v)} C_0 M_0\le C_1 M_0.             \tag{62}
\]
Here \(z=1/P\) again. This is a bound on the continued list. It also gives summability at a slightly earlier time by the strict inequality for \(x\). The last constant is absolute since \(x\le1/\sqrt q\).

It remains to prove that the continued, shifted lists compute the **actual** Fourier coefficients at time \(1/q\) on the cube. Vary the original time \(h>v\) and first spatial length \(y\ge1\), keeping the closing fractions \(d_1/q,d_2/q,a/q\) fixed, with \(d_1/P\) a unit. Round that spatial length to multiples of \(q\) steps. Use pair normalization until the end. The closing trace \(G(h,y)\) on the original section is holomorphic in \(h\) for \(\Re h>v\), bounded on compact sets uniformly for \(y\) in real compact intervals here by ordinary traces. For \(2\le h\le3\) it is also holomorphic in \(y\) near every compact interval of \([1,\infty)\) with uniform bounds. Indeed the reciprocal reading has time \(y/Q'\), spatial lengths \(Q'h,1,1\) with the same offset \(b/P\), and a unitary closing independent of \(y\). Its modulus is bounded for complex \(y\) by \(F_2(\Re y/Q';Q'h)\), an available ordinary bound. These assertions pass together to a further extraction. One can first extract the reciprocal holomorphic functions at dense \(h\)'s in \([2,3]\), using actual integer time approximations to \(h\). For **any** rounded sequence tending to a real \(y\ge1\), the bounded analytic functions of \(h\) from the original reading then have unique limit, fixed by these dense values. This also shows continuity in real \(y\), including at 1. Compactness of bounded holomorphic families here follows from the Cauchy bounds and subsequences on a countable dense set.

At **every** fixed real \(h>v\), \(G(h,y)\) is consequently real analytic in \(y>1\). For detail take the Chebyshev coefficients on any compact \(y\)-interval of positive width there. They are holomorphic in \(h\) and locally uniformly bounded in the index. On the dense set just used they are \(O(e^{-c j})\) at index \(j\) by shifting a cosine contour, with \(c>0\) common, hence also on \([2,3]\). The harmonic measure and disk chain argument used for (1) propagates exponential decay with a possibly smaller positive \(c\) to each compact subset of \(\Re h>v\). The series then converges in a complex neighborhood of the interval and equals the original function there on the real interval by uniqueness of continuous Fourier series.

Now fix \(h=1/q\), using exactly \(1/q\) of the chosen grid side in steps. For \(y>Q'\), \(G(h,y)\) equals the reciprocal shifted sum on the skew list at \(z=1/P\) with time \(y/Q'\), by the lattice identity in (19a) and the long-time convergence. Extract all commuting translation characters together there for fixed \(q\), by simultaneous diagonalization before taking limits. They are unit phases, with the last-axis residues modulo \(Q'\) unchanged along a subsequence on each ordered position. By (62) this latter sum is analytic down through \(y=1\). Analytic uniqueness on \(y>1\) and continuity at 1 give the desired identity on the cube. The same argument uses direction 2 when its reduced residue is a unit.

Thus averaging in \(j\) and summing over the units costs at most (62), exactly as in (19a). The trivial small shells have the same allowed total order. This proves (19a) up to absolute constants and closes the sole missing comparison. On any cluster of the target readings all auxiliary extractions can be made after fixing those readings. Using \(r=\lceil\sqrt{N M_0}\rceil\) as before now gives (20) and the rate \(c\log(N/M_0)/u\). The subsequent tests (7) use only arbitrarily large boxes with the same cofinal order. This proves (61), with no need for a field construction on the auxiliary shapes and without assuming that any fixed-shape **unsubtracted** partition integrals stay nonzero in the limit.


**PROVED • exactly one ordinary cube with the same freedom.** In (61) the right sides may both be replaced by the following, using **only (2567)'s two ratios on one cube**. Let \(s>0\), choose the time grid as at (2), and write \(d_a,R_a\) for the cutoff defect and first ratio. For some \(s>0,\ \delta>0\),
\[
    \liminf_{\rm ord}\,(d_a+\delta)R_a(1+\log R_a)^L<c              \tag{63}
\]
with the absolute constants of (22), shrinking \(c\) if needed. Equivalently one can impose an arbitrary finite cap on \(R_a\) together with strict slack in (22), on one common cofinal selection. The added \(\delta\) serves only this purpose. In the finite-run test (21) and its shorter version one can similarly use just the indicated cutoff experiments together on such a selection, capping the first ratio at the start and using the cap for the stopping rule. No uniform thermal estimate prior to those measurements is needed.

*Endpoint details.* Necessity follows from (5) with sufficiently small \(\delta\). For sufficiency use \(s=1\) in length units, \(v=1/8\). Keep the exact tested side in each grid as the unit, with the time step count at the first reading tending in these units to \(v\) after multiplication by mesh size. Along the indicated selection we have a uniform earlier count. Extract the ordered representative above the unit length as after (8). The following observations allow using the first cube itself.

* For fixed spectators \(\ge1\) (round in the closed range), all pair comparisons (1) hold on \(y>v\), using \(t_0>1\) as after (61). The heat lists on spatial sections with all sides \(\ge1\) extend continuously to those closed endpoints. Indeed for **long** time \(t>1\), varying a spatial side down to 1 we can cross to time equal to that side and use the earlier count on the other three, all \(\ge1\). This gives a uniform bound even in a time neighborhood below 1, hence secant control, uniform in the other lengths on compact sets. One can use the symmetric subtraction since its spatial volume coefficient is bounded on compact sets of sections \(\ge1\) by the opening estimate. At long times the ordered exponents are thus identified also on these faces. At all times \(>v\) on these sections use the earlier count and the tail estimate again. For one shorter spatial side \(y>v\) and time \(>1\) the same crossed estimate works, with the pair subtraction and its top obtained from long powers. Bulk monotonicities used in (27) hold by passage from cutoff.
* At exactly the tested time the limit of the first sum \(m_1\) may a priori include missing heat weight. The limiting list has **no more** than this mass by Fatou, and \(m_2,m_3\) converge without loss by domination. Thus \(R\) and \(d\) on the list are at most their cutoff limits, by (2) or directly by monotonicity in \(m_1\) for \(m_1\ge m_2^2/m_3\). We may take a positive upper bound on \(d\) with slack in (22).
* Estimate (12) uses only these data, with the upper bound on the first cutoff count. At (27) one changes **one** side below 1. Tail estimates at \(1/2\) on the resulting lists follow by (1) from the cube as written, without needing a limiting heat sum of the cutoffs at \(1/2\) with that shortened side. In (23) for the symmetric interval about 1 at most one of the two compared lengths is below 1. When the longer one is exactly 1 and the other shorter, the equality with the crossed sum follows by taking time down to 1 from above on the shortened section. The long powers agree and the positive tail converges by the just obtained bound. The opposite reading uses time \(>v\) on a section with lengths \(\ge1\). When repeating (23) the other spectators stay \(\ge1\). Thus (28) and the rest of (22) apply. In the sampling proof only (12) and the count comparison need this initial endpoint, since the later sample \(p\) uses the **preceding** length as the comparison point and the actual times of its measurements are \(>v\).

This proves (63) and the finite-run assertion. These tests do not require the first ratio to be uniformly bounded by an absolute constant independent of the chosen measurement. I have no proof using a small defect at one size independent of both the tolerance and the rank cost in (63).


### A simpler local test without any pins

**PROVED • single links and only external fields.** Here is my preferred version for \(SU(2)\). It removes **all** exact conditioning on Wilson links, including the prefixes in (57). It uses just one law of the gauge field with unchanged Wilson plaquette coefficients. There are no singular limits of noisy observations to justify. Equations (64)–(66) hold at finite cutoff.

Take the ordinary torus of time \(u\) and spatial side \(pu\), integer \(p\ge2\), with \(n\) even time steps, \(l=pn\), at the actual bare coefficient \(\beta\) of M. This is the coefficient of \(1-\operatorname{ReTr}U_\square/d\) for each elementary face counted once, \(d\) the matrix dimension (CITED Y/WilsonLattice.lean 13, 20–33). Mark the steps \(0\to1\) and \(n/2\to n/2+1\). Use temporal gauge **only on the two marked steps**. This can be done by transporting the upper spatial links to the lower frame with the temporal links of that step, and setting those temporal links to identity. It is an exact change of variables, since the two sets of temporal links are a forest. Retain **all** site gauges on each lower face. Let \(X,Y\) denote the two resulting lists of \(m=6l^3\) spatial links each, including both faces of the marked step, in real unit quaternion coordinates.

For each list use the following channel simultaneously on its \(m\) links. The two channels are independent given the field. Use powers \(a,b\) uniform and independent on \([0,2\beta]\), one common power per list. Conditional on them observe
\[
               Z_i=\sqrt a\,X_i+G_i,\qquad Z'_j=\sqrt b\,Y_j+G'_j
\]
with independent standard four-dimensional normals. Given the powers and observations use the **same** gauge-fixed Wilson law multiplied, before normalization, by
\[
        \exp\left\{\sqrt a\sum_i Z_i\cdot X_i+
                     \sqrt b\sum_j Z'_j\cdot Y_j\right\}.           \tag{64}
\]
This is simply the posterior since every signal has norm one. For independent uniform indices \(i,j\), let \(C_{ij}\) be the conditional covariance in (64) of the two scalar half traces \(\operatorname{ReTr}(X_i)/2,\operatorname{ReTr}(Y_j)/2\). It lies in \([-1,1]\). Use the **fundamental** Wilson action for this formula. Define
\[
             B_{\rm mesh}^{\rm link}=32\,\beta^2 m^2\,\mathbb E C_{ij}^2 .  \tag{65}
\]
The expectation includes both powers, both indices, the original Wilson law and the observation noise. For another faithful matrix realization simply use the whole matrix divided by the square root of its dimension as a unit real vector (real and imaginary parts), replace \(32\) by 2 and the squared scalar covariance by the squared Hilbert–Schmidt norm of the vector covariance. The normalized real character of a plaquette is the scalar product of the two transported link vectors.

Write \(M_{\rm mesh}(j)\) at this cutoff for the normalized count at \(j\) time **steps** on this same spatial side. Then
\[
          \log M_{\rm mesh}(n)\ \le B_{\rm mesh}^{\rm link}
             \le 2\log M_{\rm mesh}(n/2-1)-\log M_{\rm mesh}(n)                       \tag{66}
\]
for \(n\ge4\). In particular in (61) one can use
\[
          B_{\rm link}(u,p)=\liminf_{\rm ord} B_{\rm mesh}^{\rm link}.
\]
This version needs neither T nor the power truncation in (57). In the fundamental case the remaining estimate is precisely to beat \(\log p\) by a sufficiently large constant in the ordered lower limit of (65). Equivalently require arbitrarily large savings. The test asks about a **mean square**, so cancellation of a signed covariance averaged over the external fields would be irrelevant.

*Proof.* First (65) equals the information between the two entire lists of observations at the **fixed endpoint powers** \(a=b=2\beta\). Apply the Gaussian differentiation identity at (57) directly to the concatenated vectors without any prefix. Integrating over the square gives a factor \((2\beta)^2/2\) for the average of the squared norm of the whole covariance matrix. Each of its \(m^2\) blocks has sixteen entries. At given \(i,j\) their mean squares are identical. Indeed residual gauges at the initial vertex of each of the two links independently multiply those links on the left by any unit quaternion. They rotate the observations as well and preserve the joint sampling law. Using the quaternion units permutes the real row or column with any other up to signs. This proves the coefficient in (65), without requiring that an individual half trace in a fixed external field be gauge invariant.

For the lower bound average the observations of the two faces of each step by **adding and dividing by \(\sqrt2\)**. At the endpoint this gives standard Gaussian noise on \(\sqrt\beta(U+V)\) for each pair of corresponding transported links. I show that the two averaged observations have the transfer spectrum of the original problem.

Use \(b_0=3l^3\) just in this proof. Let \(W(X_0)\) be the half spatial weight on a **single** face \(X_0\), and \(d\gamma(z)\) the product standard Gaussian measure for \(b_0\) vectors. Set
\[
        K(X_0,z)=W(X_0)e^{-\beta b_0}
             \int \exp\{\sqrt\beta\langle g X_0,z\rangle\}\,dg
\]
where \(g\) acts by site gauges and the bracket sums all real scalar products. With its raw normalization \(T=K K^*\). Indeed Gaussian integration gives the factor
\(e^{-\beta b_0+\beta\langle gX_0,hX_1\rangle}\),
and only the relative gauge needs integrating. Also this is an exact factorization of the **observed step**. In its original integral before temporal gauge fixing, write \(U=X_0,\ V=h X_1\). The temporal plaquette weight times the density of the averaged observation relative to \(\gamma\) equals
\[
  e^{-\beta b_0+\beta\langle U,V\rangle}
   e^{\sqrt\beta\langle U+V,z\rangle-\beta|U+V|^2/2}
             =e^{-2\beta b_0+\sqrt\beta\langle U+V,z\rangle}.
\]
The unmarked steps entering the lower faces are separately gauge invariant at their ends. So inside the integral also average \(X_0\) over its gauges independently, leaving the integrated upper factor unchanged. This gives \(K(X_0,z)K(X_1,z)\,d\gamma(z)\) on the marked step.

Consequently the joint observation density after the addition is the pointwise square of the kernel
\[
           K^* T^{n/2-1} K/\sqrt{\operatorname{Tr}T^n}
              =(K^*K)^{n/2}/\sqrt{\operatorname{Tr}T^n}.
\]
The kernel is nonnegative. The nonzero eigenvalues of \(K^*K\) and \(KK^*\) agree, by mapping the positive eigenspaces into each other with \(K,K^*\). The norm and Jensen bound after (39) gives information at least \(\log M_a(n)\), hence the full channels have at least this information.

For the upper bound keep the two full marked steps including temporal links before gauge fixing. Normalize \(T\) by its top and put \(D=T^{n/2-1}\) in this normalization. Use as single-step reference its normalized weight times \(\sqrt{D(X_0,X_0)D(X_1,X_1)}\) at the two ends, divided by its integral \(c_0\). Then \(c_0\le\operatorname{Tr}D\) by contraction applied to the square root of the diagonal. Against the two independent reference steps the actual joint density is at most \(c_0^2/M_a(n)\), since both connecting kernels are bounded by the geometric means of their diagonal values. Thus information is at most the log of this bound, by comparison with the product and subtraction of the two nonnegative marginal divergences. The observations are separate channels of those steps. This proves (66). Under \(\mathcal C\) the right side tends to \(\log r+O_p(e^{-c_p u})\) after refinement at large \(u\) by (5). The lower bound and the one-count proof of (61) prove the claimed equivalence.


### A criterion involving only bounded energies

**PROVED • arbitrary fixed rank.** For an ordinary representative with T, \(\mathcal C\) is equivalent to the following. Choose units, a fixed \(m>0\), integer \(r\ge1\), and arbitrarily large \(R\). Put \(Y=R^3,\ n=R^{9/4}\). Require
\[
\begin{split}
  E_r(x,2R,2R)\le 1/Y,\qquad E_{r+1}(x,2R,2R)&\ge m
                      &&(R/4\le x\le Y),\\
                   E_{r+1}(n,n,n)&\ge m,\\
        \log\#\{i:E_i(Y,2R,2R)\le B\}&=o(R)
                      &&\text{for every fixed }B>0 .
\end{split}                                                       \tag{67}
\]
In the last line a bound \(mR/2\) at just one sufficiently large fixed \(B\) suffices. Constants may depend on \(m,r\) and the representative. The rank at successful large sizes need not be one. This uses the strip idea of B 26721–26747, 27543–27649. For a band, the single trace need not have the required nonvanishing proof. I use an **exterior trace** and an additive-error version of the maximum principle.

Necessity follows from (5) and its growing-box extension in the proof of (33). The count through any fixed energy is at most polynomial by taking time \(C\log R\) as in (31), with \(C\) sufficiently large for these lengths.

For sufficiency fix the two spectators \(2R,2R\), writing \(\kappa\) for the pair residual. Uniformly for \(R/8\le x\le 3rY\),
\[
 \kappa(x)\le C R^2/x,\qquad \log F_2(x;x)\le C R^2(1+\log Y).
\]
Indeed \(A(x)=O(x^2)\) as after (1), and the same bound holds for the diagonal log by raising the four lengths through a doubling, as in item 2 on the cylinder proof. This bounds the pair quantities at \(R/8\) by density monotonicity. Then \(x\kappa(x)\) decreases, and each further doubling increases the diagonal log by at most \(3x\kappa(x)\). One-sided secants now bound \(|\kappa'|\le C\) from \(R/4\) on. Also \(\log M(Y/6;Y)\le C R^2(1+\log Y)\) by increasing one side by a fixed factor from the pair diagonal. Since \(Y\gg R^2\log Y\), (67) gives \(M(Y/3;Y)\le r+o(1)\).

Write \(g(t)=\log M(t;Y)\). For \(R/4\le t\le Y/2\) the sum on the transverse section of length \(t\), at time \(Y\) or longer, has normalized tail after \(r\) of at most \(e^{-c_m Y}\), by powers from time \(t\), the diagonal bound and (67). Use the holomorphic functions
\[
         A_j(z)={\cal N}_{r}\big(F_2(z;jY),\ldots,F_2(z;rjY)\big),
                     \qquad j=1,\sqrt2 ,
\]
where \({\cal N}_{r}\) gives \(e_r\) from the first \(r\) power sums. On the real interval they are the \(r\)-th elementary sums on the transverse list at time \(jY\). Since the product of the first \(r\) normalized weights is at least \(e^{-r\sqrt2}\),
\[
 \log A_j(t)=jY\left(r\kappa(t)-\sum_{i\le r}E_i(t,2R,2R)\right)
                     +O(e^{-c_m' Y}).
\]
Also \(\log|A_j(t+i y)|\le rjY\kappa(t)+C_r\) by the triangle inequality, homogeneity and the tail bound. All real estimates continue a fixed distance about the subinterval \([R/2,Y/3]\).

Here are details of the nonvanishing argument. At a real center \(s\) in that subinterval take a disk of sufficiently small fixed radius, scaled to radius 8. Subtract from the two logs \(j rY\) times the minimum of \(\kappa\) on the real diameter minus a sufficiently large constant times \(j\), i.e. multiply the functions by positive constants with logs proportional to \(j\). Then the new functions \(f_j\) are real at least 1 on the diameter and bounded by \(e^{\eta Y}\) on the disk for arbitrarily small fixed \(\eta>0\) chosen first, by the slope estimate. Their real logs differ after the irrational scaling by \(O(e^{-c_m'Y})\). It follows that
\[
          f'_{\sqrt2} f_1-\sqrt2 f'_1 f_{\sqrt2}
\]
is \(O(e^{-c'Y})\) on the unit disk for a fixed \(c'>0\) if \(\eta\) is small enough. Indeed the real log difference on \([-3,3]\) has second derivative bounded by \(C e^{2\eta Y}\) by Cauchy estimates and the lower bound. Use a difference step \(e^{-c_m'Y/2}\) on \([-2,2]\), then the two-constants bound in either half disk of radius 2, whose diameter has uniformly positive harmonic measure in the closed unit half disk.

Each \(f_j\) has \(O(\eta Y)\) zeros in radius 4 by Jensen at zero. On some common centered circle of radius in \([1/2,1]\) both moduli are at least \(e^{-C\eta Y}\). For detail divide out the disk Blaschke factors of the zeros up to radius 4, choosing a zero-free boundary of radius between 3 and 4 for this division and using its own enclosed zeros. The remaining log is harmonic, bounded above by \(\eta Y\) and nonnegative at zero, so bounded below by \(-C\eta Y\) on the unit disk by Harnack. Each factor is bounded below there by \(c\) times the absolute radial distance to the zero. The integral in the radius of the negative part of its log lower bound is bounded by a constant. Sum for both functions and average. On the resulting circle divide the displayed derivative estimate by the product and integrate. The zero counts satisfy \(|n_{\sqrt2}-\sqrt2 n_1|\le C e^{-c'Y/2}\) for sufficiently small \(\eta\), impossible for a nonzero pair by multiplying by \(n_{\sqrt2}+\sqrt2 n_1\) and using irrationality and integrality. This proves nonvanishing on a fixed smaller disk uniformly at each center.

Thus on a fixed strip about \([R/2,Y/3]\), slightly extended at the ends (using the same proof), there is a holomorphic
\[
        H(z)=r^{-1}\log A_1(z)-z\kappa(Y)
\]
with the real branch on the axis. Crossing and the preceding bounds give
\[
       |H(t)-g(t)|\le C,\qquad
               \Re H(t+i y)\le H(t)+C .                            \tag{68}
\]
In fact \(g(t)=Y\kappa(t)-t\kappa(Y)+\log M(Y;t)\), and the last log is between zero and \(\log(r+1)\). The second inequality does not assert modulus domination with constant one for an exterior polynomial.

Suppose \(g(R)>L=\log(4r)+1\), and take \(s\in(R,Y/3)\) with \(g(s)=L\). Use a rectangle with left edge \(l=R/2\), right edge \(s+2h\) and half-height \(h=2\pi/\lambda\) sufficiently small and fixed inside the strip. On the left edge \(|H|\le C Y R\), by (68), the real bounds and the disk real-part estimate on a larger disk about \(l\). On the right edge \(|H|\le C_L\), using the disk of radius \(3h/2\) there, on which \(\Re H\le L+C\) by decrease of \(g\) and (68), with center value in \([-C,L+C]\). In either case the disk estimate follows by mapping the right half-plane to the unit disk after subtracting from a strict upper bound for the real part and using Schwarz's lemma.

For \(b=s+2h\) apply the maximum principle to the real part of
\[
         e^{\lambda(z-b)}H(z)+C_1 e^{\lambda(z-b)/2}.
\]
At either horizontal boundary it is at most the value at the real point of the same abscissa, by (68), since the second term changes sign and \(C_1\) can be chosen large enough. Thus the maximum is bounded by the two vertical edges, uniformly in \(R\), because \(b-l\ge R/2\). Evaluating at \(s-1/\lambda\) yields \(g(s-1/\lambda)\le C_2\) with constants **independent of \(B\)**. At the stop, at most \(r+e^{-mR/2}\) of \(M(s;Y)=e^L\) can come from levels through \(B\), by (67) even with the stated weakened last bound. The rest increases by at least \(e^{B/\lambda}\) on going to \(s-1/\lambda\). This contradicts the uniform bound for sufficiently large fixed \(B\).

We have proved \((Y-R)\kappa(R)\le g(R)\le L\). For this single spectator pair,
\[
                 A(2R)\le C R\,\kappa(R)=O(R^{-2}).
\]
Indeed \(p_3(R,2R,2R)-p_2(2R,2R)=\kappa(R)/(4R^3)\) bounds \(p_2(R,2R)-p_2(2R,2R)\) and the three-period increment at \(2R\). By the factor-four drop of the two-period increment from \(R\) to \(2R\) it also controls \(p_2(R,2R)-p_1(2R)\), hence \(p_1(R)-p_1(2R)\) and \(p_1(2R)\) as after (12). Now (11) gives
\[
        \log M(2R;n^3)\le C R^2+C R^{-2}(n/R)^3=o(n).
\]
The one additional cube gap in (67) thus gives \(M(n/2;n^3)\le r+o(1)\) by powers. This proves (9) and finishes the equivalence. The role of the additional cube is to control high-energy entropy after the pressure reduction. If the first line holds for every sufficiently large \(R\), that cube condition is already included by changing \(R\).


### Equivalent spectral law at every fixed energy

**PROVED.** Here is a stronger characterization using no high-energy heat tails in its statement. For T with M, \(\mathcal C\) is equivalent to existence of \(r\ge1\) integral, \(m_0>0\), and real distributions \(\nu_j\) supported in \([j m_0,\infty)\), \(j\ge1\), with the following property. Write \(V=L_1 L_2 L_3\). For each smooth compactly supported \(\phi\) on the real line, every fixed \(D>1\) and every \(N\), uniformly for \(S\le L_i\le S^D\),
\[
       \sum_{i\ge1}\phi(E_i({\bf L}))
          =r\phi(0)+\sum_{j\ge1} V^j\nu_j(\phi)
                                +O_{N,D,\phi}(S^{-N}).              \tag{69}
\]
Only finitely many powers enter any test. There are no surface or aspect terms here. Just the regime \(D=4\) suffices as a hypothesis. The coefficients are unique and one can take \(m_0=m_{\rm th}\). In fact
\[
     \inf\operatorname{supp}\nu_{2j}=2j m_{\rm th}\quad(j\ge1).
                                                                        \tag{70}
\]
If \(r=1\) the support formula holds for all positive indices. All coefficients are determined by the first \(r\). In the algebra of distributions supported on the nonnegative half-line, with multiplication by convolution, put \(P_j=j!\nu_j\). Then as a **formal** series
\[
          \exp\!\left(-\sum_{j\ge1}P_j z^j/j\right)
                            \text{ has degree at most }r.         \tag{71}
\]
The unit is \(\delta_0\). For example at rank one \(\nu_j=\nu_1^{*j}/j!\). These distributions need not be interpreted as counts of stable particles.

*Proof of sufficiency.* Use a smooth cutoff between zero and one, one through \(m_0/3\) on the nonnegative side and zero above \(m_0/2\). Its count is \(r+O(S^{-N})\), so at most \(r\) levels occur through \(m_0/3\). A second such test supported below \(m_0/3\) shows there are at least \(r\) below that value by integrality. Test also the energy times the first cutoff. Positivity gives \(E_r=O(S^{-N})\) for every \(N\). At any fixed bounded energy a smooth majorant gives a polynomial count. These are more than the requirements of (67), using \(S=R/4\). No estimate on escaping energies was smuggled into this direction.

*Proof of necessity at arbitrary energies.* Here are the changes to the proof of (35). For **any fixed** \(A>0\), take \(K\) large enough, \(S/K\le t\le5S/K\). In (36) we now have
\[
            U_r(t;{\bf L})=\sum_{j=1}^{d} a_j V^j + O(e^{-At})      \tag{72}
\]
for some fixed degree \(d\). Indeed all the square and tail errors from the growing-box proof at (33) are bounded by powers of \(S\) times \(e^{-\Delta s_*}\) at minimum side \(s_*\), since the other sides are at most polynomial. For the time-\(t\) band the minimum **spatial** side \(S\) gives error \(S^C e^{-\Delta S/2}\) in replacing the band by \(r\). Reading in any long direction, the tail at the long time is \(O(S^C e^{-\Delta S})\) by the spatial edge and a count at \(C'\log S\). Indeed (11) supplies that count and the growing-box \(V_2\) bound at \(t\), or its power from a shorter minimum, gives \(E_{r+1}\ge\Delta-O((\log S)/t)\) there. Expand the band through degree \(d\) with \((d+1)\Delta/2>A\). The discarded terms cost \(O(S^C e^{-(d+1)\Delta t/2})\). Increase \(K\) so the errors at scale \(S\) have strict slack too.

Interpolate in each long length from \(S,2S,\ldots,dS\) in the span of powers 1 to \(d\). The cost over the entire range of the assertion is polynomial in \(S\). Remove unequal powers between two long directions as for (36), by comparing a half shift and its reciprocal on an open product of fixed aspect intervals. The low band has stationary residues and all long-time tails have the stated errors. In the coordinates divided by \(S\), interpolation on those fixed intervals bounds each offending coefficient by the same type of error, still sufficient on \([S,S^D]^3\) by the exponential slack. This gives (72).

Now choose a **small** fixed \(\tau>0\) so \(z=e^{-\tau E}>15/16\) throughout the nonnegative support of the test. In (72) take \(A\) so large that \(A\tau\) beats the numerical exponential coefficient costs in the inversion of (36). With \(q=\lceil S/(K\tau)\rceil\), test \(B_q(z)\) times the degree-\(q\) cosine approximation of \(\phi(-\log z/\tau)\) from that proof, taken as zero near \(z=0\). The used times \(j\tau\) are in the stated range. The number of terms with \(z\ge1/256\) is polynomial by the count at \(C'\log S\), and \(\sum z_i^{q/2}\) is bounded by that same count. Thus (72) gives the claimed expansion for the tail with coefficients that may at first depend on \(S\). Fit at cubes of sides \(S,2S,\ldots,dS\) as after (36), using the fixed invertible matrix of powers of \(1^3,\ldots,d^3\). Errors in coefficient \(j\) on changing scales by any factor through two are \(O_{N,D,\phi}(S^{-N-3j})\) from the overlapping fits. Sum over doublings to obtain (69). The band itself contributes \(r\phi(0)\) up to the indicated error. Expansions obtained with different cutoffs and degrees agree on common tests by uniqueness of a polynomial from its asymptotic values on the cubes. Errors for tests on any fixed compact set cost a constant times finitely many smooth seminorms for each \(N,D\), by the cosine estimate with sufficiently many integrations by parts. This proves distributional continuity as well.

To locate supports let \(m=m_{\rm th}\), and suppose \(\sup\operatorname{supp}\phi<B<jm\). Take \(V=e^{\lambda t}\) with \(0<\lambda<m\), \(j\lambda>B\) and \(B>0\). The count \(M(t;V)\) on that cube is bounded by (55) and (53), so the test costs at most \(C_\phi e^{Bt}\). The polynomial in (69) can have no nonzero power \(\ge j\). This proves \(\operatorname{supp}\nu_j\subset[jm,\infty)\). For tests supported below zero the same conclusion follows directly.

*The leading powers and the convolution assertion.* Fix \(\lambda=m/2,\ S=e^{\lambda t/3}\) and write
\[
             b_i(t)=\alpha_i(t,S,S)/S^2,\qquad i\le r .
\]
As in (56), \(b_1=f(t)+O(e^{-c S})\) up to a harmless change of \(c\), and \(|b_i|\le C f(t)\). For the latter, at time \(S\) on that section the tail beyond \(r\) is \(O(e^{-cS})\) by (55) and the top bound. The total is at least \(r-O(e^{-cS})\) by reading instead in \(t\), and \(V f(t)=o(1)\) at \(V=S^3\). These bounds give the claimed estimate separately on each band position.

Fix any finite index bound \(J\) and desired exponential accuracy \(A\). With a smooth compact cutoff \(\chi\) equal to one on a sufficiently large interval \([0,B]\) and in a neighborhood of zero,
\[
          P_j(\chi(E)e^{-tE})
                      =\sum_{i\le r} b_i(t)^j+O(e^{-At}),
                                  \qquad 1\le j\le J .              \tag{73}
\]
To verify it take volumes \(V'=k S^3\) for finitely many fixed positive integers \(k\), lengthening the **time in the \(S\) direction** to \(kS\). Crossing gives
\[
      \sum_{i\le r} e^{V' b_i(t)}
           = r+U_r(t;kS,S,S)+O_k(e^{-cS})
\]
by the same estimates. Use (69) on \(\chi(E)e^{-tE}\). One can extend this test below zero over a fixed compact interval, with seminorms at most \(C(1+t)^C e^{C t}\). Hence the error can be made \(O(e^{-(A+1)t})\) by choosing \(N\). The omitted tail above \(B\) costs at most \(C e^{-Bt/4}\) by reserving time \(3t/4\), whose count is bounded by (55), since \(\lambda<3m/4\). Take \(B\) large. On the other side expand through a fixed degree high enough that the remainder is \(O(e^{-(A+1)t})\), possible since \(V'\max|b_i|\le e^{-(m-\lambda+o(1))t}\). Choose at least as many \(k\)'s as the larger degree of the two polynomials after deleting the constant. Interpolation in \(k\) proves (73). All constants can depend on these fixed choices.

For even powers the right side before the error is at least \(b_1^j=e^{-(jm+o(1))t}\), and likewise for all powers if \(r=1\). The support cannot then start strictly higher than \(jm\), since a compactly restricted distribution supported above \(jm+\delta\) has test of size \(O((1+t)^C e^{-(jm+\delta/2)t})\) by a smooth cutoff. This proves (70).

For (71) the usual elementary symmetric identity for \(r\) numbers gives zero in degrees \(>r\). Apply it to the \(b_i(t)\) using (73) to arbitrary exponential accuracy. Each such coefficient built from the compact restrictions \(\chi P_j\) is a compactly supported distribution whose Laplace transform is \(O(e^{-At})\). Indeed the transform of a convolution is the product by its definition on tensor products. For distributions with only lower-bounded support the same convolution is defined on compact tests by cutting the variables off beyond the support of the test, since the other variables are nonnegative. Thus the compact calculation agrees with the unrestricted coefficient below \(B\).

Here is the support inference used in this last step. Push a compact distribution in \(E\ge0\) to \(x=e^{-E}\). Its moments at integers are \(O(e^{-An})\), so the expansion at infinity of its Cauchy transform on \(1/(z-x)\) converges throughout \(|z|>e^{-A}\), with equality from both half-planes by analytic uniqueness. The difference of its boundary values, integrated against a smooth test inside \(x>e^{-A}\), therefore vanishes. Divided by the signed \(2\pi i\) this difference evaluates the distribution on the test convolved with the Poisson kernel of the line, converging with every derivative on compact sets to the test. This follows by differentiating the test and splitting the kernel integral at an arbitrary positive radius. Thus the original distribution vanishes below \(A\). As \(A,B\) were arbitrarily large, this proves (71). Its coefficient at degree \(j>r\) has the linear term \(-P_j/j\) with all others involving earlier indices, proving the determination statement.


### What the local link test measures if it passes

**PROVED • a sharp exponent.** Use a fixed successful representative. Let \(B(u,p)\) in this paragraph be **any** ordered cluster reading of (65) on that representative, and let \(r,\Delta,m_{\rm th}\) be its data above. At any fixed integer \(p\ge3\) the following difference is eventually strictly positive and
\[
          \log\big(B(u,p)-\log r\big)=-\Delta u+O_p(\log u).
                                                                        \tag{74}
\]
Thus at \(p=8,\ s=8u\) the local squared-correlation test after subtracting the rank contribution has the same exponential rate as (2567). In particular if \(r=1\) the test itself decays at this rate. If instead \(\log((pu)^3)/u\to\lambda>0\) with integer \(p=p(u)\), and \(m=m_{\rm th}\), then
\[
     \lim_{u\to\infty}\frac1u\log\big(B(u,p)-\log r\big)=
      \begin{cases}
            \max(\lambda-\Delta,2\lambda-2m)&0<\lambda\le m,\\
            \lambda-m&\lambda\ge m.
      \end{cases}                                                    \tag{75}
\]
Take the ordered limits first for each chosen shape. The unrestricted lower limit of (61) could also sample other representatives.

Here is a useful sharpening of (66) in the limit. At any \(u>2Q\) on one representative,
\[
           \log M(u)\le B(u,p)
                 \le -\sum_i w_i\log w_i
                 =\log M(u)+u\,\frac{\sum_i E_i e^{-uE_i}}{M(u)},
                    \qquad w_i=e^{-u E_i}/M(u).                      \tag{76}
\]
For the upper bound the two complete one-step slabs have information equal up to \(o(1)\) to that of the two lower slices, by the row proof of (52) with step width one. There \(G^{1/2}\) can be taken by positive spectral powers, with the row Gram identity by factorizing one step at both ends and applying the spectral theorem to the middle power, or by rounding the half-period minus one to an even number of steps. The slab information dominates the channel information. To bound the two-slice information use the positive square root kernel of (15) at this period, first at cutoff, with eigenvalues \(\sqrt{w_i}\) and eigenfunctions \(\phi_i\). In measure \(\pi\) of one marginal put \(e_i=\phi_i/\sqrt\pi\), with the density understood. Consider in \(L^2(\pi\otimes\pi)\)
\[
       f_z(x,y)=\sum_i w_i^{(1+z)/2} e_i(x)e_i(y), \qquad
       H(z)=\int f_z\, f_0^{\,1+z}\,d\pi d\pi,\quad 0\le\Re z\le1 .
\]
Use only positive \(w_i\). The kernels have norm \(\le1\), and \(f_0\) is the strictly positive square root of the joint-to-product ratio. At the cutoff this is bounded above and away from zero on the compact space. The function \(H\) is bounded, continuous on the closed strip, holomorphic inside. On \(\Re z=0\) its modulus is at most one by Cauchy–Schwarz. On \(\Re z=1\) use \(\sum_i w_i e_i(x)^2=1\) almost everywhere by the marginal formula, giving \(|f_z|\le1\). Hence \(|H|\le1\) by the strip maximum principle (multiply by \(e^{\epsilon z^2}\), then let \(\epsilon\) decrease to zero). At zero \(H=1\). Its inward real derivative, justified by the earlier heat count, is half of
\(\sum_i w_i\log w_i+I(X;Y)\),
so this sum is nonpositive. This proves the upper bound after passing to the limit by earlier-time domination.

For (74), (33) gives a tail at time \(u\) between \(e^{-\Delta u}\) times two powers of \(u\), and the same upper estimate at \(u-1\). The first \(r\) energies cost at most \(u^C e^{-\Delta pu/2}\) in the count and in its weighted derivative by the square bound, negligible since \(p>2\). Use \(E e^{-uE}\le e^{-(u-1)E}\) on the tail and (76).

For (75) with \(0<\lambda<m\), (56) applies at \(u\) and \(u-1\), giving the two exponents as in (54), unchanged by \(o(u)\) in the volume log. The initial energy costs are now exponentially small in \(pu\). For \(\lambda\ge m\), convexity gives
\[
      \log M(u)+u\,\frac{\sum_i E_i e^{-uE_i}}{M(u)}
                           \le (1+u)\log M(u-1).
\]
The long reading after (55) and (53) give the right upper exponent, and the matching lower exponent from \(\log M(u)\) if \(\lambda>m\). At equality use \(M(u)\ge M((1+\delta)u)\) with the **same** volume. The already proved lower estimate for \(\log M((1+\delta)u)-\log r\) has exponent, measured per \(u\), at least \(-2m\delta\). Send \(\delta\downarrow0\). This proves (75).


**PROVED • improvement of the lower thermal prefactor.** In (34) and in the lower bound on \(f(t)\) following (55) one can replace the third power of the logarithm by its **\(3/2\) power**. Here is an argument that bypasses counting individual residues for this estimate. Put \(H_t({\bf L})=e^{\Delta t}U_r(t;{\bf L})\). For each fixed \(D>1\) and suitable \(K,c>0\), for large \(t\),
\[
          H_t({\bf L})\ge c\,\frac{V}{(t\log t)^{3/2}},
           \qquad K\sqrt{t\log t}\le L_i\le t^D .                  \tag{77}
\]

Indeed on \([S, S^{D'}]^3\) with fixed sufficiently large \(D'\) we have (36) on \(S/J\le t\le5S/J\) for fixed large \(J\), by that proof with the polynomial-range enlargement in (72), still using just two powers and any sufficiently small fixed \(\eta>0\). Subtract the volume polynomial fit at the cubes of side \(S,2S\) from \(H_z({\bf L})\), calling the difference \(D_z\) for complex time \(z\). On that real interval \(|D_z|\le e^{-c_1 S}\). For \(\Re z\ge S/(2J)\),
\[
                  |e^{-\delta_S z}D_z|\le S^{C},\qquad
                          \delta_S=C'(\log S/S)^2 .
\]
This uses the lower edge in (33), also on these longer boxes. To see the latter extension directly, in the proof at (33) with threshold \(\Delta\) fit the same Chebyshev statistic on the polynomially large range here, using (36) on this range. All counts and fitting costs remain polynomial. For deleting the filter above \(z_\Delta\) in that argument, the growing-box \(V_2\) estimate gives the preliminary lower edge \(\Delta-O_{D'}((\log S)/S)\), enough for the \(e^{o(q)}\) bound there. Thus the same logarithmic squared lower-edge error follows. The number of terms through a fixed energy and the control on the rest at \(S/(2J)\) use the count at \(C''\log S\).

At real \(t\ge S\) the two-constants principle therefore gives
\[
         |D_t|\le S^C\exp\{\delta_S t-c_2 S^2/t\}.
\]
For detail on the exponent, divide times by \(S\) and subtract \(1/(2J)\). On the right half-plane slit along the resulting fixed real interval the harmonic weight is at least \(c/(t/S)\). One can use directly a small constant times \(\int_I\log |(w+a)/(w-a)|\,da\), where \(w\) is the new variable and \(I\) a closed subinterval interior to the slit. It vanishes on the imaginary axis and at infinity, is bounded on the slit by log integrability, and has the stated lower bound on the real ray. Apply the maximum principle to the log modulus with this barrier. Hence for \(S\le t\le c_3 S^2/\log S\) the fit error is \(\le S^{-10}\), by small enough \(c_3\).

For each such \(S,t\), \(H_t(S^3)\) is bounded below by an absolute positive constant for large \(S\). In fact the fit divided by volume is affine in volume. Its value at \(2S\) in side length is at most a constant times its value at \(S\), plus \(O(S^{-10})\) **before division**, by nonnegativity at a smaller volume. For this comparison use the fit starting at \(S/2\) and reduce \(c_3\) throughout to allow it. Thus
\[
             H_{2t}((2S)^3)\le H_t((2S)^3)^2
                           \le (C H_t(S^3)+C S^{-10})^2 .
\]
Starting below a sufficiently small constant would keep all simultaneous doublings below \(1/2\). This is impossible since the first tail level contributes a weight tending to 1 by (33) on those doublings.

Finally take \(S=K\sqrt{t\log t}\) with large \(K\). The same affine fit is nonnegative up to its error also at a cube of volume at least \(2V\) (increase \(D'\)). Interpolating between the initial and that larger volume gives (77). Use time \(s/8\) in (2) for the defect and the long reading at \(L=K' t\) as for (34) and (55) for both pressures. This proves the improvement without changing the location of the still unknown Wilson estimate.


## Boundary of the result

**CHECKED by this run.** The shortest outstanding numerical inequality can also be stated using just one ratio. Under M for fundamental \(SU(2)\), with the same tuning on the two ordinary tori, it is
\[
 \sup_{u>0,\ p\in\mathbb N,\ p\ge2}
 \left[\log p-\liminf_{P\to\infty}\liminf_{\text{mesh}\to0}
    \log\frac{Z_a(u;(pu)^3)^2}{Z_a(2u;(pu)^3)}\right]=+\infty .
\]
The mesh and period limits here use the ordered family of M. This equivalence was proved in (61), including a one-value sufficient threshold. For the same question in the original probability law the outstanding upper bound is (65) below \(\log p-K\) with arbitrarily large \(K\), in the ordered sense. These are alternatives, not two estimates needed together. I have no dynamical bound of either kind at the actual couplings. Strong-coupling comparison in (40), gauge invariance of the tree, and the small circle information do not supply one. The massless table shows the limitation of a purely structural argument, without contradicting a Wilson claim.

**CHECKED by this run • record.** The supplied source hashes were checked again (`scratch/source-hashes.log`). All 37,673 entries in the pinned November manifest check log read OK. Those are file checks. I used the November formal results as citations and did not compile that development. The arguments here are written mathematical proofs or the indicated checks and conditional uses, with no numerical, finite-search or machine-evaluated proof premises. I ran no Lean job and there is no `#print axioms` output. PDF text extraction was nonnumerical. The machine rejected the attempted priority and data-limit controls on that extraction. An intermediate edit of this report lost its then tail, which I reconstructed and checked. Frozen inputs were untouched. The new arguments are unrefereed.

RESULT: PROVED conditionally that (2567) yields the full positive finite gap on an original matched theory, with finite sampling and one-size equivalents. CHECKED 1204 and 1207 without finding a false implication. Neither (2567) nor its failure is proved for SU(2). The first missing Wilson estimate is the unbounded saving against log p in the displayed ordered ratio or equivalently (65). The all-group and conventional identification requirements for Jaffe–Witten remain.
