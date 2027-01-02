**Expert prompt · Zohar Komargodski** (my reconstruction, no attribution of these words or endorsement)

> Start with the absorptive part of the response to a background Weyl field. Find a positive, bounded scale budget that actually pays for the *one*-source trace spectrum. The four-dimensional \(a\)-theorem controls a *two*-source amplitude, a curvature counterterm can run, and the short-distance trace coefficient gives no long-distance bound. Test each proposed bridge on a continuum with constant weight per logarithmic scale. Keep the vacuum fixed and identify exactly which Ward identity or dynamical estimate rules that continuum out.

**ARGUED · Question audit.** I would keep the Clay goal and ask whether a fixed physical stress can keep absorbing a nonzero average amount per scale. A proof of vanishing average trace absorption would still allow gapless traceless radiation. For a gap one ultimately needs a lower edge in the whole excited spectrum, with the physical vacuum and its sectors specified. I retain the trace test as a necessary obstruction. No owner expenditure or account needed for this investigation.

**Criteria fixed before the derivation.** A pass needs a bound on one and the same normalized physical correlator, including nonuniform endpoint errors, for an unbounded sequence of physical cutoffs. A positive constant density of the appropriate homogeneity down to zero must fail the test. A zero trace must pass. First try to defeat the proposed source comparison with a stress whose trace is a double derivative. A falsification of an intermediate comparison counts against that comparison only.

**OPEN · verdict.** I obtain no proof or counterexample for pure SU(2). **PROVED from one arbitrary matched witness, in writing.** The rest limit exists and \(\int_1^\infty t^2 Z(t)\,dt\) is finite. The actual trace gives a signed short-distance response even with a spectator arbitrarily far away. Equations (7), (20) and (26) fix its first logarithmic correction, a uniform long-distance error, and the two angular limits. Equations (29)–(31) make the missing estimate a comparison of collinear and perpendicular scalar triples at finite physical separations. The comparison has exactly the strength of the original test. I would prioritize (31) if a Yang–Mills sign argument is available. §3 explains why a naive momentum-space replacement could ask for strictly more.

## 1. What is being tested

**CITED · target.** [Jaffe and Witten, *Quantum Yang–Mills Theory*, pp. 5–6, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), local web reading `ym4d-T-2518/sources1/primary.json` (Clay L180–225,248 ff.). The gap condition is precise. Identification of the theory requires work on the local gauge invariant fields, short distances, operator products and stress. **ARGUED.** I would ask for those data with an explicit matching prescription to arbitrary finite order, a positive vacuum reconstruction in the same representation, unique vacuum and
\[
     0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty
\]
for each compact simple group. The order prescription is my choice of precision. Neither just a scalar gap nor a claim about an isolated particle is the Clay test. I focus on the necessary trace estimate because the matching singles out a particular trace and there is a potential gain from its ultraviolet integrability that is unavailable for generic stress components.

**PROVED · cheap falsifier first.** For a free massless real scalar in four spacetime dimensions the canonical stress has trace \(-:(\partial\phi)^2:=-\Box:\phi^2:/2\) by the field equation, in signature \(+---\). With \(G(r)=g_0/r^2,\ g_0>0\), the separated scalar square covariance is \(2G^2\) by Wick contraction. Twice applying \(\Delta r^{-a}=a(a-2)r^{-a-2}\) gives \(C_D(r)=96g_0^2/r^8\). Hence \(t^5 Z(t)\) is a strictly positive constant. On the other hand the linear coupling to a harmonic wave vanishes after integration by parts (or its vertex contains \(q^2\)). Even the *full* compensator coupling can miss this effect at tree level. In the conformally flat metric \(\chi^2\eta\), the substitution \(\psi=\chi\phi\) in \(\chi^2(\partial\phi)^2\) gives \((\partial\psi)^2+\psi^2\Box\chi/\chi\) modulo a divergence. This follows by integrating the cross term against \(\partial\log\chi\). Any superposition of on-shell compensator waves about 1 kills the interaction in these variables. Thus a positive cost for this spectral tail cannot be inferred just from such production vertices. This is an external control. Its trace already fails the specified ultraviolet test.

**CITED · scope of the comparison.** [Komargodski–Schwimmer, pp. 15–16](https://arxiv.org/pdf/1107.3987#page=16) use a *two*-dilaton cross section (ks.json, second PDF L797–821). [Procházka–Zwicky, §§2.4.1–2.5](https://arxiv.org/pdf/1703.01239#page=15) discuss the scalar problem explicitly (ks.json, first PDF L1412–1537). Their [conformal-window argument, §§3.2–4](https://arxiv.org/pdf/1807.06915#page=9) uses infrared endpoint information (pzfull.json L856–899,1046 ff.). [Hartman–Mathys, §§4.2–4.4](https://arxiv.org/pdf/2309.14409#page=15) use matching through fourth order at low momenta and isolate a particular projection of a three-point function (hm.json L867–881,1019–1025,1212–1227). **ARGUED.** Importing such endpoint matching would spend the unknown part of the estimate. The canonical example does not disprove any of those theorems.

**CITED · one witness.** Below \(N\) is `_releases/OpenAI-YM-20261104/lean/YangMills`, and PLAN is `.claude/science/physics-loops/ym4d-hard-route-20261030/library/next-plan-2514-astra63.md`. Use **any** simple \(g\) as in N/Geometry.lean:25–45, any run with a MatchedRun, any strictly increasing periods and the refinement returned on that input. Freeze them. N/PerturbativeMatching.lean:17–53 and N/Existence.lean:18–37 supply the continuum premises below. N/WilsonProof/Construction.lean:26–43,55–103 gives the published witness statement. I take the supplied objects as hypotheses, with no verification of the construction. Denote this hierarchy by \({\cal H}\). Use only its selected character, its translations and its stress. The mixture occurs in the volume return, N/Existence.lean:23–26 and N/CorrelationHierarchy.lean:131–134. Replacing it by a selected reading *inside* such a return is unwarranted.

**CITED · field conventions.** N/CorrelationHierarchy.lean:117–158,177–197, N/StressTensor.lean:57–91, N/VacuumReconstruction.lean:17–31,35–64,92–149. The time-last metric is \(\eta=\operatorname{diag}(-1,-1,-1,1)\). The Minkowski stress \(T\) has the Euclidean time-time entry, the negatives of the spatial entries and factor \(i\) on the mixed entries. So its metric trace is the Euclidean trace label. \(D\) denotes exactly centeredTrace with the selected subtraction. The field is self-adjoint in the distribution sense and has zero vacuum expectation. The unit deletes its slot. The tensor is symmetric and conserved. The implementation law on compact words is stronger than what I need for the trace calculation.

**Definition.** T is the assertion \(\liminf_{T\to\infty} M_T(Z)=0\), with \(M_T(Z)=(\log T)^{-1}\int_1^T t^4 Z(t)\,dt\) and the spatial Gaussian normalization of the brief. LANE is the directory containing the library in the PLAN path above.

## 2. Deriving the spectral input, including the low-mass bound

**PROVED from the preceding premises.** This discharges the spectral reading for the two-point calculation. It also gives the two-point form V of PLAN:276–283 without postulating point convergence to boundary values or regular density in invariant mass. It supplies no operator norm or affiliation estimate of PLAN:348–352. I give the steps because assuming finiteness of the wrong spectral measure here can effectively assume T.

1. **Measure.** Take all ten centered real Minkowski stress components \(A_j\). For a Schwartz test let \(v_j(f)=A_j(f)\Omega\). These maps are continuous by N/Wightman.lean:73–99,226–277, and \(v_j(f(\cdot-a))=U(a)v_j(f)\) by its lines 175–220,245–265 and the phase translation law. Write \(\widehat f(p)=\int e^{ipx}f(x)\,dx\), \(px\) the ordinary covector pairing. With this convention the translation character in W0 is \(e^{ipa}\). The stated PVM (ibid. 137–164,228–236) represents \(U(a)\) by polarization of W0. Its origin projection is onto the vacuum by uniqueness and invariance. Hence it kills \(v_j\) there. Convolving \(f\) with \(h\) and integrating translations gives
   \[
      v_j(h*f)=\widehat h(P)v_j(f)=\widehat f(P)v_j(h).
   \]
   For a Gaussian \(h\) with nowhere zero transform take \(dM_{jl}=\langle v_j(h),dP\,v_l(h)\rangle/|\widehat h|^2\) locally, using \(P\) also for the joint resolution. Division on compacts then exhaustion gives
   \(\langle v_j(f),v_l(b)\rangle=\int\overline{\widehat f}\widehat b\,dM_{jl}\).
   The matrix measure is positive, carried by the closed forward cone, with no origin atom. It has polynomial growth. Indeed choose \(\widehat f\) a fixed smooth bump at scale \(R\ge1\), one on the radius-\(R\) ball. Each of the finitely many inverse-transform seminorms controlling \(\|v_j(f)\|\) grows at most polynomially by rescaling. Off-diagonal variations are bounded by the sum of the diagonal measures. These tests and polarization also give uniqueness of the measure.

2. **Imaginary time.** N/VacuumReconstruction.lean:92–149 gives a phase source on this very theory. For the centered two-point function its joint boundary is the translation kernel
   \[
      \int e^{ip(x_2-x_1)}dM_{jl}(p)
   \]
   as a distribution, by adjoints on product tests and density in joint Schwartz space. For density, first cut off smoothly on larger and larger boxes. Expand a compact test on a still larger periodic box, then multiply the Fourier sums by product cutoffs one on its support inside the box. Rapid coefficient decay gives all derivatives on that fixed box. Centering only subtracts a constant kernel, with the corresponding one-point identity proved by the same argument.

   Here is why the positive-time formula follows. On the slice with imaginary heights \((0,y)\), \(y>0\), the proposed kernel has the additional multiplier \(e^{-yp_4}\). It is continuous, tempered and smooth by the cone and polynomial bound. Its boundary is the one just obtained. Subtract it from the phase wave on this slice. The difference \(W_y\) has zero boundary in joint Schwartz distributions. On compact subintervals of positive \(y\), holomorphy and the uniform slice bound (lines 110–133) give the Cauchy–Riemann equation \(\partial_y W_y=i\partial_{x_2^4}W_y\) distributionally, by Cauchy estimates on smaller circles. In frequency variables with waves \(e^{i\xi x}\), \(e^{y\xi_2^4}\widetilde W_y\) is independent of \(y\) on each compactly supported smooth frequency test. It is zero by the boundary limit. In passing to the limit with the varying multiplier, the tests converge in Schwartz space and the boundary-convergent distributions are equicontinuous there by uniform boundedness. Thus the functions agree everywhere by continuity. The same proof for one point gives the constant vacuum mean (the ordering constraint is empty). A common imaginary time translation can also be used since the source is entire and uniformly bounded in a common time shift, by the same growth bound. The Euclidean root, permutation, and tensor rotation laws now give the actual separated correlators, including the centered time pair. This uses the **phase source**, beyond the bare tensor-test limit in N/CorrelationHierarchy.lean:139–143.

3. **Mass orbits.** By covariance and uniqueness, \(dM\) transforms as the outer product of two covariant symmetric tensors under the dual action on \(p\), and in each slot \(p^\mu M_{\mu\nu,\cdot}=0\) by testing conservation against Schwartz functions. More explicitly \(U(\Lambda)v_{ab}(f)=\Lambda^i{}_a\Lambda^j{}_b v_{ij}(f\circ\Lambda^{-1})\) and \(\widehat{f\circ\Lambda^{-1}}(p)=\widehat f(\Lambda^t p)\). Thus transport from \(p\) to \(\Lambda^{-t}p\) uses \(\Lambda^{-t}\) on each index. The centered subtraction is covariant by vacuum invariance. Identify covectors with vectors by the metric if desired.

   For clarity I reproduce the orbit reasoning underlying PLAN:300–310. Write \(s=p^2>0,\ p=\sqrt{s}\,\xi\) with \(\xi\) on the unit future hyperboloid. Integrate over any relatively compact Borel mass-squared set in \((0,\infty)\) and push to \(\xi\). The resulting covariant, locally finite matrix measure has a smooth density against the invariant shell measure \(d^3\xi/(2\xi_4)\). The same holds on the punctured null orbit against \(d^3k/(2|k|)\). These measures are invariant by the mass-shell delta formula. For smoothness average the covariantly transported measure over a smooth compactly supported probability density on the Lorentz group. The measure is unchanged. For fixed input \(\xi\) the map \(g\mapsto g\xi\) is submersive by transitivity, so in local projection charts the average has a smooth kernel in output and input, integrating a smooth compact weight over the remaining group coordinates. On compact output patches the possible inputs stay compact. A finite partition in these charts allows all derivatives under the locally finite input integral. This proves the assertion and yields pointwise covariance and transversality of the density.

   At rest only symmetric spatial components survive. Rotation invariance splits the positive form into the trace square and the traceless Hilbert–Schmidt square. Indeed half turns separate the off-diagonal lines and diagonal block, signed permutations equate all like entries, and rotating a diagonal difference by \(45^\circ\) gives the symmetric off-diagonal test. These tests also show the two coefficients are nonnegative measures in \(s\) (integrate inverse-boosted tests on a fixed orbit patch of unit measure). Since \(d^3k/(2E)=s\,d^3\xi/(2\xi_4)\), writing the coefficients in unit-orbit coordinates as \(s^3d\rho_i\) gives the following rest form before \(d^3k/(2E)\), \(E=\sqrt{s+|k|^2}\),
   \[
     s^2\left\{|\operatorname{tr}Q|^2d\rho_0+
      \left(\|Q\|_{\rm HS}^2-|\operatorname{tr}Q|^2/3\right)d\rho_2\right\}.
   \]
   Rectangles of mass sets and orbit patches determine this formula everywhere by exhaustion. On the nonzero null cone the range of a positive density \(B\) carries a unitarizable little-group representation because \(B=gBg^*\) (use the quotient norm from \(B^{1/2}\)). Null rotations are unipotent there and hence trivial. In a null frame with two transverse vectors \(e_i\), transversality leaves tensors built from \(p,e_i\). Invariance under \(e_i\mapsto e_i+a_i p\) for every \(a\) forces the \(e_i e_j\) terms to vanish by the mixed coefficients, then the \(pe_i\) terms by the \(pp\) coefficient. Thus only \(pp\) remains. Its trace vanishes. There is no separate scalar massless pole.

4. **Crucial two inverse powers.** In the time-time autocorrelation the massive numerator at momentum \(k\) is
   \[
        |k|^4(d\rho_0+\tfrac23d\rho_2).
   \]
   This follows by testing the rest form with \(kk^t/s\), the product of two time rows of the boost on rest spatial legs. On \(1\le|k|\le2,\ 0<s\le1\) the multiplier including \(1/(2E)\) is bounded below by a strictly positive constant. Local finiteness of the original positive measure gives finite \(\rho_i((0,1])\). The same annulus at \(s\le R^2,\ R\ge1\) costs at most a factor \(C(1+R)\) for the polynomial bound. Contraction with the metric kills the spin-two term. In the following convention put
   \[
       d\mu(s)=9\,d\rho_0(s),\qquad d\sigma_D(s)=s^2d\mu(s).
   \]
   Thus \(\int_{(0,1]}s^{-2}d\sigma_D<\infty\). The tempting extra inverse power is **absent** from this argument.

5. **Spatial limit.** In the selected phase, with all Fourier constants in the measure, we have proved
   \[
   C_D(x,t)=\int_{s>0}s^2 d\mu(s)\int_{\mathbb R^3}
              e^{ikx-tE}\frac{d^3k}{2E},\qquad
   Z(t)=\tfrac12\int_{s>0}s^{3/2}e^{-t\sqrt s}\,d\mu(s).                  \tag{1}
   \]
   Indeed the Gaussian in the question averages the inner multiplier against the probability density \(L^3(2\pi)^{-3/2}\exp(-L^2|k|^2/2)\). Fixed positive time permits Fubini by the cone bounds. For the trace this multiplier is decreasing in \(|k|\), bounded by its integrable rest value, so even monotone convergence works on coupling \(k\) to a unit Gaussian divided by \(L\). At each positive time \(Z>0\) by the positive ultraviolet coefficient. No contact subtraction is involved.


## 3. How much is paid, on the actual vacuum

**PROVED · unconditional within the specified witness.** Write \(m=\sqrt s\), \(A=3\dim_{\mathbb R}\mathfrak g/\pi^4\) and \(I=(2\pi)^{-3}\int_{\mathbb R^3}(1+|y|^2)^{-4}d^3y\). Use one physical length as unit. At large time
\[
 Z(t)=o(t^{-3}),\quad C_D(r)=o(r^{-6}),\qquad
 \int_1^\infty t^2 Z(t)\,dt<\infty,\quad
 \int_1^\infty r^5 C_D(r)\,dr<\infty .                                  \tag{2}
\]
Here and below \(C_D(r)\) denotes the time-axis reading, equal by rotations and translations to the radial reading. Indeed
\[
 C_D(r)=2\pi r^{-2}\int s^2 Q(mr)\,d\mu(s),\qquad
 Q(z)=\int_z^\infty (u^2-z^2)^{1/2} e^{-u}\,du
 \le(1+z)e^{-z}.
\]
This follows by radial integration in \(k\). Thus \(C_D(r)\ge0\), decreasing. The first two assertions follow by bounded convergence with exponential domination at high mass, since \(\mu\) is finite near zero and lives on \(s>0\). For the moment estimates, integrate at fixed mass with \(u=mt\) or \(mr\). The remaining multipliers against \(\mu\) are bounded at zero and exponentially small at infinity. All absolute logarithmic derivatives of fixed order in the sense \(|(r\partial_r)^j C_D|\) satisfy \(o(r^{-6})\) by differentiating the original exponential and using half the time. No rate in the little-oh is used.

**PROVED · both ends of the ultraviolet normalization.** N/CorrelationHierarchy.lean:195–196 gives \(r^8\log^2(1/r)C_D(r)\to A\). Hence
\[
    t^5\log^2(1/t) Z(t)\longrightarrow AI,\qquad
    F(1/q)\sim AI/\log q,\quad F(T)=\int_0^T t^4Z(t)\,dt,\quad q\to\infty .
                                                                            \tag{3}
\]
For the first limit rescale \(x=ty\), \(R=(1+|y|^2)^{1/2}\). Through \(R\le t^{-1/2}\) the scaled integrand is at most \(C R^{-8}\) since \(\log(1/(tR))\ge \tfrac12\log(1/t)\). Farther out use \(t^8 C_D(tR)\le C R^{-6}\) by the short-distance bound, (2) and continuity in between. The remaining integral is \(O(t^{3/2}\log^2(1/t))\). This also permits removing the Gaussian at fixed positive time in position space. Integrating the asymptotic with two-sided relative errors gives (3). This recovers the trace part of PLAN:414–431,448–454.

For \(a>0\) define
\[
 E(a)=\int_{m\ge 1/a}\frac{d\mu(s)}s,\qquad
 B(a)=\int_{s>0}\frac{d\mu(s)}{s+a^{-2}} .
\]
There is a normalization with no fourth-order subtraction constant:
\[
 E(1/q)\sim B(1/q)\sim \frac{AI}{12\log q}\qquad(q\longrightarrow\infty).
                                                                            \tag{4}
\]
Here are details. With \(P(z)=\int_0^z u^4e^{-u}du/\int_0^\infty u^4e^{-u}du\),
\[
 F(T)=12\int P(mT)\,\frac{d\mu(s)}s.                                        \tag{5}
\]
Integration by parts gives the denominator \(4!\). In particular \(E(T)\le F(T)/(12P(1))\). On \(b\le m<2b\) the \(d\mu/s\) mass is \(O(1/\log^2 b)\) as \(b\to\infty\), by (1),(3) at \(t=1/b\), since \((m/b)^5e^{-m/b}\) has a positive minimum on this band. In the variable \(z=m/q\) both \(P(z)\) and \(z^2/(1+z^2)\) differ from \({\bf1}_{z\ge1}\) by \(O(\min(z^2,z^{-2}))\), using exponential decay above one. On \(m\ge\sqrt q\) sum the geometric errors on doubling bands from \(q\) in both directions for a total \(O(1/\log^2 q)\). Below \(\sqrt q\) the error is bounded by \(Cq^{-2}\mu(0,q]\), which is \(O(1/q)\) by local finiteness and \(E(1)<\infty\). This proves (4). In particular the high-mass part of the desired inverse moment is fully paid.

**PROVED · the precise unpaid part.** Only the **first two** of the following three tests are shown equivalent. The third suffices and there is a strict difference on positive stress measures.
\[
 \liminf_{T\to\infty}\frac{F(T)}{\log T},\quad
 \liminf_{T\to\infty}\frac{E(T)}{\log T},\quad
 \liminf_{T\to\infty}\frac{B(T)}{\log T}.                                  \tag{6}
\]
The first is the question by (3). Each smooth test bounds \(E(T)\) below up to a positive factor. Conversely, given good endpoints \(R\) for \(E\), keep the same vacuum and use \(T=\sqrt R\). For \(m\ge1/R\), (5) costs at most \(12 E(R)\), and below it at most \(C T^5 R^{-3}\mu(0,1]\). The latter tends to zero. The analogous bound on \(B(T)\) below \(1/R\) is \(T^2\mu(0,R^{-2})\), with no such conclusion.


**PROVED · repair of the low-frequency test.** With \(z=a^{-2}\) let
\[
 L(a)=(1+z\partial_z)B(z^{-1/2})=\int\frac{s}{(s+z)^2}d\mu(s).
\]
The derivative is legitimate by the high-mass estimate and local finiteness. The kernel against \(d\mu/s\) is now \([s/(s+z)]^2\). Thus \(L(a)\ge E(a)/4\). On good \(R\) for \(E\) use \(a=R^{1/3}\), bounding \(L(a)\le E(R)+R^{-2/3}\mu(0,1]\). This restores equivalence in (6). In particular a fixed rescaling of length units does not affect the zero test. Equivalently shift the start of the time integral by any fixed positive amount, translate the upper endpoints by the same change of units and use \(\log(cT)/\log T\to1\). No uniform comparison of \(F(T)\) and \(B(T)\) in the reverse direction at the same endpoints has been assumed.

**PROVED · counterexample to the uncorrected test.** Take masses \(m_j=e^{-v_j}\), \(v_1>1,\ v_{j+1}=\exp(4v_j)\), with \(\mu\)-weights \(2^{-j}\) for \(j\ge1\). At \(\log R=v_{j+1}/2\) the infrared part of \(E(R)\) is bounded by \(\exp(2v_j)\), so the first two tests in (6) pass. But for \(v_j\le\log T<v_{j+1}\), \(B(T)\ge 2^{-j-2}T^2\) from the next atom alone. Its quotient tends to infinity. By contrast \(d\mu=c\,ds,\ c>0,\ 0<s<1\) gives \(t^5Z(t)\to 24c\) and fails T by a fixed amount. With \(d\mu=ds/\log(1/\sqrt s)\) below \(s=e^{-2}\) the inverse moment diverges but \(E(R)=O(1+\log\log R)\) and T holds. Even \(o(t^{-3})\) in (2) cannot generally be replaced by a fixed faster power, as the atoms show by evaluating at \(1/m_j\).

**PROVED · retaining the trace normalization in these falsifiers.** To each example one can add \(d\mu=(AI/24)\,ds/\log^2 m\) at \(m>e\). For unit density on the entire half-line the substitution \(u=tm\) in (1) gives \(24 t^{-5}\). The radial kernel then gives a constant times \(r^{-8}\) by scaling, with constant \(24/I\) by spatial integration. With the stated high tail the same radial substitution \(u=rm\), now multiplying by \(\log^2(1/r)\), gives the desired coefficient \(A\). Indeed for \(u>\sqrt r\) the log ratio squared is at most 4 and tends to one at fixed \(u\), and below \(\sqrt r\) the integral is bounded by \(C\log^2(1/r)\int_0^{\sqrt r}u^5du\). The bounded mass portion contributes \(O(r^{-2})\). This tests positive transverse tensor spectra via \(\rho_0=\mu/9\) and arbitrary positive allowed spin two. These are **two-point constructions only**. They need not admit the physical flux Ward identities with other insertions, the Yang–Mills OPE or the Wilson realization.

## 4. A physical sign with its coefficient fixed by the ultraviolet

**PROVED · statement.** There is a separated three-trace estimate on this same hierarchy that does use the matching and the translation Ward law. Put \(x_\pm=\pm r e/2\) for a unit direction \(e\), \(f(u)=r^8 C_D(r)\), \(r=\exp u\). Write \(J^c=J-\langle J\rangle\) and set
\[
 G_{ab}(z;r)=\langle J^c_{ab}(z)D(x_+)D(x_-)\rangle,\qquad
 G_{aa}\ \text{summed}=\langle D(z)D(x_+)D(x_-)\rangle.
\]
Use real parts throughout. For a sphere of radius \(b\) about \(x_+\) define the local flux
\[
 A_b(r)=b^4\int_{S^3} n_i n_j G_{ij}(x_++bn;r)\,d\omega(n),
\]
where \(d\omega\) denotes sphere area measure. Repeated tensor indices are summed. The minus-center flux equals it by symmetry. Write \(A_R^{\rm out}(r)\) for the same formula centered at the origin with radius \(R\). Then, **uniformly in \(r\ge1\)**,
\[
 A_b(r)=\lambda(b) C_D(r)+O(b^{1/2}),\qquad
 \lambda(b)=4-\frac{1+o(1)}{\log(1/b)}\quad(b\downarrow0).                 \tag{7}
\]
In particular, for \(b=r^{-p},\  p>16\) fixed, let \(S_p(r;R)\) be the integral of \(\langle D(z)D(x_+)D(x_-)\rangle\) over \(|z|<R\) outside both \(b\)-balls. For every \(R>r/2+b\) and all sufficiently large \(r\),
\[
 r^8\{S_p(r;R)-A_R^{\rm out}(r)\}
   =-f'(u)+\left(\frac{2}{p}+o(1)\right)\frac{f(u)}u+O(r^{8-p/2}).            \tag{8}
\]
The coefficient error is a short-distance function tending to zero and independent of \(R\). The last term is integrable in \(du\). The outer subtraction can be kept at \(R=2r\). Its infrared meaning is addressed separately below. It may not be discarded by a clustering assertion.

**PROVED · exact finite Ward identity.** Away from the other points \(\partial_a G_{ab}=0\), by the derivative, divergence and multilinearity laws. The ordinary flux \(\int n_a G_{ab}\,dS\) around either point equals its derivative of \(C_D\). Indeed use a radial window transitioning in an annulus around that point in N/StressTensor.lean:28–49,78–87. Conservation makes the flux independent of radius there. The integral of minus the radial cutoff derivative is one. A constant mean tensor contributes zero ordinary flux. Now integrate \(\partial_a(z_b G_{ab})\) on the punctured ball. Each hole costs both its local flux and its center times the translation flux. The two translation terms add to \(r C_D'(r)\). Thus
\[
      S_p(r;R)-A_R^{\rm out}(r)=-r C_D'(r)-2A_b(r).                          \tag{9}
\]
This proves (8) from (7). It also shows why a sign on the *unsubtracted* integral at one box size would have no automatic implication.

### 4.1. Small-sphere calculation

**CITED · scope of this step.** In addition to the phase and Ward laws the following argument uses N/FreeFields.lean:20–56,58–110, MaxwellReference.lean:15–33,79–87, ScalingLimits.lean:94–121, PerturbativeMatching/{Measurement.lean:21–50, Correlations.lean:17–46,65–71, OperatorProducts.lean:17–26,36–60, Reference.lean:18–45}, N/../FormalConversion.lean:13–48,61–95 and N/../MSOrdinaryOPE.lean:20–81,88–94. The physical OPE remainder is N/CorrelationHierarchy.lean:59–88, and N/OPECoefficientLaws.lean:18–27 gives translation of coefficients. The use of signed axes and measured frames is related to PLAN:228–269. We need the flux of **stress times trace**, including its first running correction. The free coefficient alone would miss the term with a sign in (8).

**PROVED · scalar channel.** Denote the frame through grade four at radius \(a\) by \(M_a\), the measured coupling by \(g_a\) and \(\ell_a=\log(1/a)\). Then \(\ell_a g_a^2\to\kappa\in(0,\infty)\) by the one-loop law (the trace metric is positive on the nonzero brackets). In free coordinates put \(P=\sum_{i<j}|F_{ij}|^2\), the Wick polynomial. The subspace invariant under signed axis permutations is exactly \(\operatorname{span}\{1,P\}\). Indeed the allowed monomials through weight four are constants, single jets and pairs of zeroth jets. The shell constraints on a jet act separately on each color. There is no invariant linear form on the adjoint colors, as its metric dual would be central. Independent flips forbid cross terms of distinct faces. Each face square has an invariant symmetric color form. The real and imaginary symmetric matrices commute with the adjoint group and their eigenspaces are ideals by differentiation, so each is scalar by simplicity. All faces are equivalent and a constant arbitrary two-form is on shell. This also shows there are only constants below grade four. Signed coordinate substitutions preserve the shell equations by the chain rule, so the frame equivariance law applies.

The designated unit is \(M_a1\) for all sufficiently small \(a\). Both delete their slot and separated evaluations detect grade four. For the latter assertion take finitely many free probes with common kernel zero by finite dimension and the detection law. Their evaluation matrix in the measured frame at scaled points tends to the free one, so a nonzero maximal minor persists. In particular the unit is invariant. Hence for small \(a\)
\[
 M_a P=\alpha_a D+\beta_a {\bf1},\qquad
 U_a=P-\beta_a{\bf1},\qquad M_a U_a=\alpha_a D.
\]
The anomaly makes \(D\) independent of the unit. \(\beta_a\) is the measured one-point value, tending to zero. The measured two-point function of \(U_a\) at unit distance tends to a positive number. For instance on a coordinate axis the differentiated kernel on ordered faces is diagonal with entries \(\pm1/\pi^2\) in normalized color coordinates (differentiate the Green function twice). The double pairings add their squares. Thus \(|a^4/\alpha_a|=O(1/\ell_a)\) by the trace test. No real square-root choice is needed.

Use \(V_{a,ij}=M_a^{-1}(a^4 J^c_{ij})\). Both \(V_a\) and \(U_a\) have expansions through order two in \(g_a\) with errors \(o(g_a^2)\) in finite-dimensional coordinates. For \(V_a\) this is the stress expansion with the series whose existence is in Reference, subtracting the mean times \(a^4\). For \(U_a\) use the one-point expansion. Their limits are free stress and \(P\). Therefore correlations and measured OPE outputs of these inputs on any fixed separated shape compact have expansions to the same precision by the uniform bounds, multilinearity and boundedness of coefficient functions there. For correlations the latter also follows order by order by uniform limits of the continuous physical readings after subtraction and division. For the OPE use the exterior reader's continuity and the finite conversion sums. Unit rules and equality across grade presentations for the correlation coefficients follow by uniqueness of asymptotic coefficients from the frame rules, at each fixed shape.

**PROVED · why the normalized trace of the three-point function costs less than \(g_a^2\).** The free three-\(P\) function vanishes at every separated triangle. For direction \(n\) the face covariance, up to its scalar distance factor and the color identity, is \(\wedge^2(1-2nn^t)\), by the double curl (the two rank-one factors cancel in the antisymmetrization). The cross-insertion pairings of three quadratic Wick polynomials all make triangles and give a multiple of the trace of a product of three such maps. Each reflection reverses orientation and its action on two-forms anticommutes with the Hodge star, by the defining volume-form identity of the star. Their product therefore has trace zero by conjugation. This proof includes collinear shapes.

For \(r=a\) put
\[
 \mathcal H_a(z)=a^4G(az;a)/C_D(a).
\]
It has an expansion \(\mathcal H^{(0)}+g_a \mathcal H^{(1)}+g_a^2 \mathcal H^{(2)}+o(g_a^2)\) at fixed separated shapes. Here superscripts \(0,1,2\) on expansion coefficients indicate orders. Its numerator and denominator in frame coordinates are the measured \(V_a U_a U_a\) and \(U_a U_a\) readings. The trace of \(V_a\) equals \((a^4/\alpha_a)U_a\). The vanishing just proved and the nonzero denominator imply \(\operatorname{tr}\mathcal H_a=o(g_a^2)\) uniformly on such compacts.

Let \(B_a(\delta)=A_{\delta a}(a)/C_D(a)\) for \(0<\delta<1/2\), \(O_a(K)=A_{Ka}^{\rm out}(a)/C_D(a)\) for \(K>1\), and \(h(a)=-a C_D'(a)/C_D(a)\). Here the definition of local flux extends to all \(r>0\) and \(b<r/2\). By the divergence theorem applied to annuli and the trace estimate the expansion coefficients through order two of \(B_a\) are **independent of \(\delta\)** and those of \(O_a\) independent of \(K\). This compares *fixed* shape ratios before any further limit. Equation (9) on the fixed punctured shape gives
\[
                 h(a)=2B_a(\delta)-O_a(K)+o(g_a^2).                       \tag{10}
\]
In particular \(h\) has an expansion. In fact
\[
                 h(a)=8-2/\ell_a+o(1/\ell_a).                             \tag{11}
\]
To see this, \(\partial_\ell\log C_D(e^{-\ell})=h(e^{-\ell})\), while the log itself is \(8\ell-2\log\ell+\log A+o(1)\). Integrate the expansion first at order one, then at order \(\ell^{-1/2}\), then at order \(\ell^{-1}\). A nonzero linear coupling coefficient would give a nonzero \(\sqrt{\ell}\) term since \(g_a\sim\sqrt{\kappa/\ell_a}\). The quadratic coefficient times \(\kappa\) must be \(-2\). This avoids differentiating an unspecified asymptotic error.


**PROVED · passing through the ordinary OPE reader.** Here are details of two limit interchanges that would be unsafe on physical remainders. Work first on the finite coefficients through order two. For a small *shape* parameter \(\delta=e^{-v}\) and homogeneous input weights of sum \(d\), the converted correlation coefficients with a shrinking pair are sums through output weight four of
\[
 \delta^{w-d}\,(\text{polynomial in }v\text{ coupled to an exterior correlation}),
 \qquad\text{error }O((1+v)^M\delta^{5-d}).                               \tag{12}
\]
At \(v=0\) the polynomial coefficients (after extracting the power, **not** evaluating a small-\(\delta\) error at one) are precisely the converted OPE coefficients inserted in the converted exterior series. In detail, expand the formal change on each input and substitute the coupling power series in the graph correlations. Apply MSOrdinaryOPE.lean:30–81 to each homogeneous summand, which keeps its weight under conversion. Insert the forward field series times its inverse on each output before evaluating against the exterior fields. The finite convolution identities in FormalConversion.lean:41–64 cancel this insertion through the prescribed order. The inverse preserves homogeneous weights and nesting by triangular inversion starting at the identity. The inner series now has exactly the extra inverse-output leg of FormalConversion.lean:88–95. Multilinearity and grade-independence of graph correlations used here can also be recovered inductively from the converted ones, since the degree-\(k\) graph term occurs with coefficient one and remaining terms involve lower orders with nested linear changes. A translated exterior configuration can be recentered before using this argument by translation invariance of measured readings and hence of the coefficients. Everything here is at fixed finite order with finite field bases. Angular integrations are on compact shape sets with uniform errors in (12). Polynomial coefficients are continuous there by interpolation from finitely many \(v\)'s.

* For the outer flux use the **same physical ratio** at frame radius \(a'=Ka\). The stress is then on the unit sphere, and the pair of \(U_{a'}\)'s has separation \(\delta=1/K\) centered at zero. In the numerator the unit output of this pair cancels to all retained orders by centering \(V_{a'}\). All other outputs have weight at least four. Thus at each order the numerator is \(O(\delta^{-4}(1+v)^M)\) as \(\delta\downarrow0\), by (12) and decomposition into weight four and constants. In the denominator the leading free \(P,P\) reading is a positive constant times \(\delta^{-8}\). Later coefficients are \(O(\delta^{-8}(1+v)^M)\). Series division shows each ratio coefficient tends to zero as \(K\to\infty\). First compare the constant coefficient with the \(K\)-independent one in (10). It is zero. Next compare the linear coefficient using \(g_{Ka}/g_a\to1\) for each fixed \(K\). It too is zero. This permits the quadratic comparison using only that same coupling ratio, and gives zero again. In particular no unproved expansion of \(g_{Ka}-g_a\) was used. From (10)–(11) the inner coefficients give \(B_a(\delta)=4-1/\ell_a+o(1/\ell_a)\) at each fixed \(\delta\).

* For the inner flux use frame radius \(a\) and shrink \(V_a,U_a\) about the \(U_a\) insertion at \(x_+/a\) with shape separation \(\delta\), the remaining \(U_a\) one unit away. Again the unit output drops, now by centering the spectator. In (12) multiply by \(\delta^4\) from the flux. The weight-four term of two weight-four inputs gives a polynomial in \(v\). Remaining errors vanish. Terms with a constant input carry a positive power of \(\delta\) after unit deletion. The denominator is independent of \(\delta\). Since the integrated ratio coefficients are independent of \(\delta\), these polynomials must be constant and their values are the \(v=0\) values in (12).

  More explicitly, at \(v=0\) the converted OPE of a constant and a weight-four input through weight four is just the other input at the center, by exterior testing (Taylor expansion at fixed separated spectators, then uniqueness by free detection at successive orders). The constant component of \(V_a\) is \(o(g_a^2)\) by the trace argument below. When \(U_a\) has a constant component the remaining \(V_a\) averages to a multiple of its trace at the center. This is \(O(g_a^2)U_a\) and the constant component of \(U_a\) tends to zero. Hence these pieces do not change the answer through order two.

**PROVED · no constant ambiguity.** For completeness one can entirely avoid any hypothesis about individual graph tadpoles in this last argument. The constant coefficient of \(V_a\) after angular averaging with \(n_i n_j\) is a fixed multiple of the constant coefficient of \(\operatorname{tr} V_a=(a^4/\alpha_a)U_a\), which is \(o(g_a^2)\). In fact independent flips and axis permutations make the constant projection of the tensor itself proportional to the Kronecker delta, since the free constant-coordinate row is invariant and \(J^c\) transforms as a tensor. This proves the assertion. For the mixed unit OPE just used, the Taylor error with one input of weight four and cutoff four is \(O(\delta)\) for each coefficient at separated spectators. Coefficient smoothness here follows also from the shape-derivative expansions in Correlations.lean:47–55 (or just take the leading free limit where needed if the unit coefficient has order two). A mismatch in the first differing order would leave a polynomial at a retained weight detected by some free spectators, impossible against the smaller error. The changes of scheme fix the unit. These observations justify using the **whole** measured inputs for the constant-polynomial reading.

Now fuse \(V_b(n,n)\) at shape \(n\) with \(U_b\) at zero through grade four in the measured frame at radius \(b\), and average with sphere area measure. One may do this at the level of the expansion coefficients, avoiding any measurability choice of physical OPE coefficients. Project the result by the finite signed-axis group. In testing with a spectator this projection amounts to averaging over the correspondingly rotated configurations. The actual flux is unchanged after the angular integral by covariance. The projected output lies in \(\operatorname{span}\{1,P\}\). Its \(P\) coefficient through order two is exactly the inner ratio computed above because against the centered \(U_b\) the unit drops and \(P\) gives the denominator. This is \(\lambda(b)\) in (7), taking the finite series evaluated at \(g_b\), up to a uniform \(o(g_b^2)\) error in the coefficient. If desired define the exact \(\lambda(b)\) as \(A_b(1)/C_D(1)\). To check the error assertion for this definition, for each direction use the physical OPE first and the signed-axis average on that direction and its images. The projected output has only a unit and a \(P\) coefficient. Its latter coefficient differs uniformly from the corresponding finite series by \(o(g_b^2)\) by the compact bound. In physical units \(M_bP=\alpha_b D+\beta_b1\), and the \(\alpha_b\) cancels the input factor. Inserting \(D\) at any distance \(r\ge1\) leaves that coefficient times \(C_D(r)\). For this reasoning the coefficient projection for a fixed direction uses the average of **the output transformed back into the common axes and then projected**, or equivalently the invariant part of the output while rotating the spectator relative to the pair. In detail, keep the pair direction fixed, average the distant spectator over signed permutations of its position and pull that action onto the fused field. After integration over pair direction the original reading is unchanged. This requires no covariance assumption for individual channels.

The physical remainder for the fixed fields \(J^c_{ij},D\) with one \(D\) spectator costs \(O(b^{-3-1/2})\) by the grade-four remainder at clearance one, hence \(O(b^{1/2})\) after the local flux factor. Before integrating, subtract the same projected reading at distance one times \(C_D(r)/C_D(1)\). That cancels the exact projected coefficient without having to integrate it. Since \(0<C_D(r)\le C_D(1)\), both errors have a common bound. The readings themselves are smooth and the finite comparison series is integrable. Thus the ratio definition of \(\lambda\) gives exactly (7), including its uniform error. \(\square\)


### 4.2. What happens at the outer sphere

**PROVED · exterior estimate.** For each fixed \(r>0\), \(A_R^{\rm out}(r)\) has a finite limit \(N(r)\) as \(R\to\infty\). Only the **nonzero null cone** in the time-time stress can contribute to it. The radial integral defining \(S_p\) at infinity converges absolutely **after sphere averaging**. If the null stress coefficient vanishes then \(N(r)=0\). No absence of a null orbit is assumed. The following proof also gives a large-\(r\) bound on the error.

Average the pair \(D(x_+)D(x_-)-C_D(r)\) over \(e\) with probability area measure and denote the resulting insertion by \(Y_r\). Use it only with other insertions outside its ball. Since \(D\) is scalar, the full outer flux is the area of \(S^3\) times \(R^4\langle J^c_{44}(R e_4)Y_r\rangle\), by joint rotation. Likewise the angular mean of the exterior integrand is \(\langle D(R e_4)Y_r\rangle\).

The spectral argument for a ball insertion requires some care because the pair has positive extent. For \(d>r/2\), pairs centered at height \(d\) give Hilbert vectors. For two such centers the inner product is the reflected Euclidean four-point reading. Spatial and real-time translations between the vectors are represented by the original \(U\). To see this directly from the phase laws, first choose strictly ordered positive heights within each right-hand word and the reflected reversed heights on the left. Approximate a point with real spacetime coordinate \(x_j\) and desired imaginary height \(y_j>0\) on the right by the Schwartz test of transform
\[
             e^{i\xi x_j-y_j\xi_4}\chi(\xi/L),
\]
with \(\chi\) real even smooth of compact support, one near zero. Use the corresponding word on the vacuum. The adjoint gives the reversed reflected factors (all fields used here are self-adjoint, \(J_{44}\) included). In joint frequency variables the boundary distribution multiplied by \(e^{-\sum_j y_j\xi_{j4}}\), now with the signed ordered heights of the **whole** inner product, equals the Fourier distribution of the phase slice **on compact frequency tests**. This is exactly the Cauchy–Riemann argument of §2 along the ray of heights, with \(\partial_\tau=i\sum y_j\partial_{x_j^4}\). Thus the cutoff inner product is the phase slice convolved in each variable with a Schwartz approximate identity. It converges to its point value by boundedness and continuity of this slice. The left and right cutoffs can tend to infinity independently, proving norm convergence. The same argument handles different word lengths and translations using field covariance. If the pair has equal time heights, take the norm limit from strictly ordered ones, since all the Gram entries at zero real times are continuous by separated Euclidean smoothness and permutation. This also makes the vectors continuous in the orientation and permits integration. Subtracting the mean removes the vacuum component.

Call the vector \(v_{r,d}\). Increasing \(d\) by \(h>0\) multiplies the vector by \(e^{-hH}\). Indeed the Gram kernel with \(U(x)\) between the two words is holomorphic along increasing relative imaginary height and obeys the same equation in the relative time. Fourier transformation on compact tests gives the multiplier \(e^{-hE}\) on its spectral measure. This holds also for the diagonal with both heights shifted by using the sum of the shifts. Expanding the squared norm of the difference proves the vector assertion, first for ordered pairs and then by limits. Consequently removing \(e^{-2dE}\) locally from the diagonal gives a positive joint measure \(\nu_r\) independent of \(d\), no origin atom, with \(\int e^{-tE}d\nu_r<\infty\) for \(t>r\). The point stress and pair similarly give mixed measures by removing the respective exponential factors. They obey the matrix Cauchy–Schwarz inequality on compact sets and hence on exhaustion. In particular the mixed trace measure has no null part by (1).

The exterior pair autocorrelation at center separation \((x,t)\), \(t>r\), is radial by rotation of the entire configuration, and is the transform of \(e^{-tE}d\nu_r\) in \(x\). Thus
\[
 d\nu_r=d\eta_r(s)\frac{d^3k}{2E},\qquad s\ge0
\]
including a possible atom of \(\eta_r\) at zero. For the implication from radiality apply \(t\partial_{x_i}-x_i\partial_t\) to the transform. Fourier uniqueness in \(x\) gives \(\int(E\partial_{k_i}-t k_i)\varphi(k)e^{-tE}d\nu_r=0\). Continue in \(t\) to \(\Re t>r\), and use Fourier inversion on a fixed vertical line. This gives \(\int(E\partial_{k_i}+k_i\partial_E)\psi\,d\nu_r=0\) on compact spacetime-frequency tests (first products, then density, absorbing the fixed exponential). These are the infinitesimal boosts. Integrating along the flows on compact tests gives invariance. The scalar orbit argument of §2 applies, including local finiteness of \(\eta_r\) down to zero by the same annulus. No high-energy polynomial bound for this ball insertion is required.

For \(R_0>r\), use total variation and the matrix inequality on the massive cone. Integrating the mixed trace kernel with \(R^3\,dR\) from \(R_0\) to infinity costs at most a constant times
\[
 \int_{s>0}\!\!\sqrt{d\mu\,d\eta_r}
 \int_{\mathbb R^3}\frac{s}{E^4}e^{-R_0 E/2}\frac{d^3k}{2E}<\infty .         \tag{13}
\]
Here the square-root notation uses densities against the sum, and one can instead use \(e^{-\theta R_0 E}\) for any fixed \(\theta<1\) with a changed constant, chosen with \(2\theta R_0>r\). Indeed \(R^3\) integration costs \(C_\theta E^{-4}e^{-\theta R_0 E}\). The trace contributes \(s\) after the square root. Scaling \(k=m w\) bounds the inner integral by \(C e^{-\theta R_0 m}\) since \(\int (1+|w|^2)^{-5/2}d^3w<\infty\). At large \(m\), \(\int e^{-tE}d\nu_r<\infty\) gives \(\int e^{-t' m}d\eta_r<\infty\) for \(t'>t>r\) by restricting \(k\) to a fixed annulus and absorbing the polynomial. Use Cauchy–Schwarz with \(t'<2\theta R_0\). Thus (13) holds, and by the divergence theorem the outer flux has a limit.

For a bound uniform at large \(r\), put \(d=r+1,\ r\ge1\). Then
\[
 \int e^{-2dE}\,d\nu_r\le C,\qquad
 \int e^{-4dm}\,d\eta_r\le C d^2 .
\]
For the first assertion all four sites in the Gram entry have mutual distance at least one. Rotate the time direction so that every time difference is bounded away from zero by a universal constant. Indeed each bad equatorial strip of width \(\epsilon\) on the unit sphere has area fraction \(O(\epsilon)\) and there are a fixed finite number of pairs. Use permutation and the uniform phase slice bound, and then average. For the second assertion restrict \(|k|\) to \([1/d,2/d]\), obtaining a lower multiplier \(c d^{-2}e^{-2dm}/(1+dm)\ge c' d^{-2}e^{-4dm}\).

Define the actual spectral tail
\[
     w(R)=\left(\int_{s>0}e^{-Rm/2}(d\rho_0+d\rho_2)\right)^{1/2}.
\]
It decreases to zero. For \(R\ge 8d\), the massive part of the flux is bounded by \(C d\, w(R)\). Indeed the first diagonal multiplier \(|k|^4\) from §2 gives \(\int |k|^4 e^{-RE}d^3k/(2E)\le C R^{-6} e^{-Rm/2}\) by splitting the exponential. The ball diagonal is at most \(C R^{-2}\int e^{-Rm/2}\,d\eta_r\le C R^{-2}d^2\). Apply Cauchy–Schwarz and multiply by \(R^4\). This proves the null assertion. Moreover integration of (13) with \(R_0=R\), the last bound on \(\eta_r\) and \(\mu=9\rho_0\) give
\[
 |A_R^{\rm out}(r)-N(r)|\le C d\, w(R).
\]
Thus we can either take the exterior limit first at each \(r\), use (9) at finite \(R\), or choose \(R\ge8d\) so large that \(w(R)\le d^{-11}\), for an \(O(r^{-2})\) error after the \(r^8\) normalization. This choice uses only a proved vanishing tail. I have no polynomial rate for it. With a null component the same diagonal estimate gives \(|N(r)|\le C d\), which alone would be inadequate for dropping it. In particular the limit in (9) reads \(S_p(r;\infty)-N(r)\), where the measured outer flux fixes the subtraction.


## 5. The sign test and what fails

**PROVED · an actual negative sign at arbitrarily large external separations.** Fix \(r>0\), and take a spherical annulus \(b^2<|z-x_+|<b\) with \(b\downarrow0\). With the other point at distance \(r\),
\[
 \int_{b^2<|z-x_+|<b}\langle D(z)D(x_+)D(x_-)\rangle\,d^4z
       =-\frac{1+o(1)}{2\log(1/b)}\, C_D(r).                               \tag{14}
\]
Indeed this is \(A_b(r)-A_{b^2}(r)\) by divergence with the vector \(z-x_+\). For \(r<1\) use (7) with clearance \(\min(1,r)\), which is enough at fixed \(r\). Equation (1) makes the coefficient strictly negative. Thus even for an arbitrarily distant second point a pointwise nonnegativity proof of the connected three-trace integrand on **all** the separated triangles is false for the very hierarchy in the question. The near-collision quantifier matters. This is no refutation of late positivity when *all three sides* are large.

**PROVED · signed budget.** For \(r=e^u,\ u\ge1\), let \(H_p(u)=r^8(S_p(r;R)-A_R^{\rm out}(r))\) at \(R=2r\), equivalently with \((\infty,N(r))\). Use the two physical cutoffs \(r^{-20},r^{-40}\) in the chosen units and put \(W=H_{20}-H_{40}\). This is minus the sum of the two collar integrals multiplied by \(r^8\). No extrapolation of the relative error in (14) to moving \(r\) is needed:
\[
 \begin{split}
 W(u)&=\left(\tfrac1{20}+o(1)\right)f(u)/u+O(e^{-2u}),\\
 H_{40}(u)&=-f'(u)+\left(\tfrac1{20}+o(1)\right)f(u)/u+O(e^{-12u}).
 \end{split}                                                               \tag{15}
\]
These follow from (8). In particular \(\int_1^\infty u[W(u)]_-du<\infty\), where \([a]_-=\max(-a,0)\). The *other* sign is important in T.

There is also a cutoff-independent check on the orientation of these signs. At fixed \(r\), let both holes shrink all the way to zero in spherical order. Each limit exists by (7),(9), as does the outer limit. With \(S_*(r)\) the resulting exterior integral,
\[
 \int_{-\infty}^U e^{8u}\big(S_*(e^u)-N(e^u)\big)\,du=-f(U)\le0.             \tag{16}
\]
The identity is pointwise differentiation by (9), followed by the fundamental theorem and \(f(-\infty)=0\) from (3) or the anomaly. It specifies the order of integration. The ultraviolet end has a strictly negative integrand for sufficiently negative \(u\) by (11), since \(f'=(8-h)f\). There is no exchange of unrestricted integrals of absolute third moments.

**PROVED · quantitative comparison with T.** In radial variables T is equivalent to
\[
                     \liminf_{U\to\infty}U^{-1}\int_1^U f(u)\,du=0.         \tag{17}
\]
Indeed integrate \(t^4 C_D\) on \(0<t<T\). It includes a hemisphere through radius \(T\), with strictly positive factor \((2\pi)^{-3}\int_{n_4>0}n_4^4\,d\omega\). Bound above by the same hemisphere integral through radius \(T^2\) plus \(O(T^5(T^2)^{-3})\) by (2) on the spatial tail, since \(|x|\ge T^2/2\) there for large \(T\). Use \(T=\exp(U/2)\) in the reverse direction and discard the finite initial piece by the anomaly. This proves the assertion with allowance for sparse endpoints, as in PLAN:448–454.

A first residual is \(\liminf U^{-1}\int_1^U u[W(u)]_+du=0\). By (15) the residual is **equivalent** to T, including its hard sign. Only the negative part is already controlled. To ask for a compensating contribution from away from the small collars, set
\[
       Q=H_{40}-41W,\qquad
       B_U=-\int_1^U u Q(u)\,du.
\]
The positive number 41 is disposable. It leaves a full unit of positive weight after integration by parts. Equations (15) give
\[
 B_U=U f(U)-f(1)+\int_1^U (1+o(1)) f(u)\,du +O(1).                         \tag{18}
\]
In particular \(B_U\) is bounded below without assuming T. The missing upper estimate \(\liminf B_U/U\le0\) is exactly equivalent to T. In the less immediate direction, for good \(V\) in (17) choose \(U\in[V/2,V]\) with \(f(U)\le(2/V)\int_{V/2}^V f\). Then (18) divided by \(U\) goes to zero along those endpoints. The sign of the endpoint term is essential. A single favorable point with small \(f\) does not suffice.

**PROVED · a version allowing losses separately on each interval.** Fix any nonzero smooth function \(0\le\psi\le1\) supported in \((1,2)\) and set
\[
 J(v)=\int_v^{2v}\psi(u/v)\{H_{40}(u)-41W(u)\}\,du.
\]
Even the following *one-sided* estimate has precisely T strength under the witness:
\[
              \liminf_{V\to\infty}\frac1V\int_1^V[J(v)]_-\,dv=0.            \tag{19}
\]
For necessity integrate the derivative in (15) by parts, obtaining \(|J(v)|\le C_\psi v^{-1}\int_v^{2v}f(u)\,du+O_\psi(v e^{-2v})\) at late \(v\). Integrate and use \(V=U/2\) on good (17) endpoints. For sufficiency let \(g(v)=\int\psi(u/v) f(u)\,du/u\) on its support. Then
\[
 J(v)=-v g'(v)-\int\psi(u/v)(2+o(1)) f(u)\,du/u+O_\psi(v e^{-2v}).
\]
Eventually \(v g'+\tfrac32 g\le[J]_-+C_\psi v e^{-2v}\). Integration and \(Vg(V)\ge0\) bound \(\tfrac12\int_1^V g\) by a constant plus the negative-part integral. By positivity \(\int_1^V g(v)\,dv\) dominates \(\int_2^V f(u)du\) times \(\int_1^2\psi(x)x^{-2}dx>0\), by exchanging the two integrations. This proves (19). Smoothing before taking the negative part makes this converse possible. With a null-free stress (19) uses just the three-trace function. Otherwise retain \(N\), or use the finite mixed sphere exactly.

**PROVED · sign guide.** If instead \(H_{40}\ge(1+\epsilon)W\) eventually for some fixed \(\epsilon>0\), then (15) yields \(f'+c f/u\le C e^{-2u}\) eventually for any \(0<c<\epsilon/20\). Multiplication by \(u^c\) gives \(f=O(u^{-c})\) and T for all endpoints. This stronger differential test would be enough. On a tail with \(f\to f_*>0,\ u f'\to0\), (15) would give \(H_{40}/W\to1\), with both terms positive. Thus the unstrengthened sign \(H_{40}\ge0\) could not be enough, and a strict margin in the ratio is substantive. These statements test consequences of (15), without asserting that a spectral example supplies a Yang–Mills three-point function.


## 6. Improving the physical cutoffs and removing the large multiplier

**PROVED · stronger estimate.** In (7), uniformly for \(r\ge1\) and all sufficiently small \(b>0\), for each \(0<\epsilon<1\) one has
\[
 \boxed{\displaystyle
 |A_b(r)-\lambda(b)C_D(r)|\le C_\epsilon
     \left(b^{2-\epsilon}\,r^{-1}\sqrt{C_D(r)}
                    +b^{7-\epsilon}\right).}                              \tag{20}
\]
The last power can be increased at will by raising the finite OPE cutoff. The choice of \(\lambda\) is still \(A_b(1)/C_D(1)\). This estimate controls the long-distance amplification of the discarded channels. It will allow the two measured regions to enter the sign comparison with **equal weight**.

**PROVED · soft bound used for the higher channels.** For each fixed field label \(X\),
\[
        |\langle X(0)D(r e_4)\rangle|\le C_X\,r^{-1}\sqrt{C_D(r)}
                       \quad(r\ge1).                                        \tag{21}
\]
Here is a proof avoiding any energy bound on field operators between excited states. Choose a finite grade containing the adjoint label of \(X\) by coverage and filtration. Its label image is invariant under the Lorentz action. Indeed N/VacuumReconstruction.lean:65–72 gives that action within grade along every smooth one-parameter rotation or boost, differentiably at zero on each vector. The group law gives smooth one-parameter matrix representations (differentiate at any parameter by translation). Products of these subgroups generate the connected group and give smooth local coordinates at the identity by the inverse function theorem. Thus we have a smooth finite-dimensional representation. The same applies to the induced representation transporting the covariance matrices as \(B\mapsto L B L^*\), using duals or conjugates according to indices.

For this finite multiplet repeat §2 after vacuum subtraction, projecting to strictly timelike momentum. Only this projection enters the mixed correlation by (1). On a massive orbit the rest density is a positive matrix measure in \(s\), times \(d^3k/(2E)\) and transported on both legs by the boost. To see this without a density hypothesis in \(s\), use the push to the unit orbit and smoothing of §2 on every compact mass interval. Extract the rest matrix measure by integrating the inverse transport on a fixed orbit patch of unit invariant volume, then divide by \(s\) for the change to \(d^3k/(2E)\). Exhaust and, if needed, take matrix densities against the trace of this rest measure.

An elementary representation bound controls this transport even if the rest measure has many entries. A boost generator is diagonalizable over \(\mathbb C\) with real eigenvalues. In fact in a spatial two-plane with one time axis let \(J\) generate the spatial rotation and \(K_1,K_2\) the boosts. The commutator with \(K_1\) exchanges \(J,K_2\) up to a common sign, so conjugation by \(\exp(i\pi K_1/2)\) in the complex matrix representation takes \(J\) to \(\pm i K_2\), by the exponential commutator series. Periodicity \(\exp(2\pi J)=1\) gives diagonalizability with imaginary eigenvalues. Other directions are obtained by a compact set of rotations. In a diagonalizing norm each real exponential squared at rapidity \(|\theta|\le h\) is bounded by the sum at \(h,-h\). Returning to a fixed norm costs a uniform constant.

For \(s\le1,\ |k|\le1\), take rapidity \(\operatorname{arsinh}(|k|/\sqrt s)\) and compare with either sign at any spatial radius between one and two in the same direction. Apply the bound to the columns of the positive square root of the rest density. After angular integration the trace of the transported density is bounded by a constant times its angular average over this annulus, whose \(d^3k/(2E)\) radial weight is bounded below. The annular measure is integrable down to zero mass by local finiteness in the original frame. Integrating \(e^{-rE}|k|^2/(2E)\) in radial momentum now costs at most \(C r^{-2}\). Outside this low region exponential damping and polynomial growth suffice. Thus the timelike diagonal norm squared at damping \(e^{-rE}\) is \(O_X(r^{-2})\). Cauchy–Schwarz with the trace diagonal at the **same time** proves (21), by the phase-source continuation of §2. The same bound in a rotated direction follows by the compact Euclidean action on a fixed finite grade and a finite basis.

**PROVED · using the extra grade.** Apply the OPE to the physical pair \(J^c_{ij},D\) through cutoff ten, with the sole distant spectator \(D\). Project the outputs through five using signed axes as in §4.1. Through five there is still just the invariant unit and \(D\). Indeed even the single central inversion acts by \((-1)^w\) on a weight-\(w\) monomial in the free jets, so no weight-five invariant occurs. Inclusion of grade four intertwines these actions because both ways of rotating an included field agree in all separated evaluations by covariance and the inclusion law, and detection in grade five follows by the same finite-probe argument as in grade four. Hence all projected terms through five cancel on subtracting the reading at distance one times \(C_D(r)/C_D(1)\).

For weight \(j=6,\ldots,10\) the physical coefficient bound with the flux factor is \(O(b^{j-4-\epsilon})\), uniformly on the unit sphere. Apply (21) to those finitely many fields. The subtracted term obeys the same bound since \(C_D(r)\le C r^{-2}\) by (2) and continuity. The physical remainder is \(O(b^{10+1-8+4-\epsilon})\). Angular averaging proves (20) with constants depending on the witness, finite cutoff and \(\epsilon\), independent of all late distances. This use of extra grades requires no estimate on an OPE against a second shrinking pair.

**PROVED · consequences.** For **every fixed \(p>3/2\)**, with \(b=r^{-p}\), one has for some \(\gamma_p>0\)
\[
 H_p(u)=-f'(u)+\frac{2/p+o(1)}{u} f(u)+O(e^{-\gamma_p u}).                 \tag{22}
\]
Choose \(\epsilon\) so \(p(2-\epsilon)>3,\ p(7-\epsilon)>8\). The first normalized error is \(O(r^{3-p(2-\epsilon)}\sqrt f)\). Use \(\sqrt f\le1+f\), absorbing its \(f\) part into \(o(1)f/u\). The second error decays by the other strict inequality. In particular \(p=2,4\) work and give (18)–(19) with \(W=H_2-H_4,\ Q=H_4-5W\). A more useful choice is
\[
 p=8/5,\qquad q=32,\qquad
 W_*=H_p-H_q,\qquad Q_*=H_q-W_*=2H_q-H_p.                                 \tag{23}
\]
Here \(\epsilon=1/16\) permits \(\gamma=1/10\) in both readings. Then
\[
 W_*=(19/16+o(1))f/u+O(e^{-u/10}),\qquad
 Q_*=-f'-(9/8+o(1))f/u+O(e^{-u/10}).                                       \tag{24}
\]
Consequently (19) is equivalent to T with \(Q_*\) in the integral defining \(J\). In its sufficiency proof use \(17/16\) instead of \(3/2\). Alternatively the **single signed residual** is
\[
 \boxed{\displaystyle
  \liminf_{U\to\infty}-\frac1U\int_1^U u\, Q_*(u)\,du\ \le 0 .}              \tag{25}
\]
The unnormalized expression is \(Uf(U)-f(1)+\int_1^U(1/8+o(1))f(u)\,du+O(1)\), proving equivalence in both directions exactly as in (18). On a constant positive tail the expression in (25) instead tends to \(9f_*/8\). In a theory with a gap it tends to zero. The one-sided condition \(Q_*\ge0\) on all sufficiently late \(u\) would even make \(\int_1^\infty f(u)\,du\) finite, by the same inequality before division by \(U\).

**ARGUED · which sign to pursue.** With the outer correction retained, the signed integral outside the *smaller* holes must pay for one copy of the negative of the two collars. In (25) this is a comparison of ordinary separated measurements with scale ranges specified, and cancellation is allowed across scales. A fixed-width interval of good \(u\)'s cannot suffice. The lower bound on \(-\int u Q_*\) and the sign of the large part of the collars are proved. An **upper** bound on \(-\int u Q_*\) along arbitrarily long prefixes is missing. Keeping just the known signs reverses the needed inference. I do not count (25) as a strict reduction.


## 7. A local three-point version without the outer sphere

**PROVED · principal physical estimate.** There is also an entirely scalar, separated way to measure this obstruction. It gives a fixed sign even with a possible null stress orbit. Put
\[
     C(r)=C_D(r),\qquad
     h_0(r)=r^{-4}\int_r^\infty w^3 C(w)\,dw,\qquad
     B_0(u)=e^{8u}h_0(e^u).
\]
Here \(h_0>0,\ h_0=o(r^{-6})\) by (1)–(2). For \(n=e_4\) or \(e_1\), set
\[
 P_n(r)=-\pi^2\lim_{b\downarrow0} b^4\log^2(1/b)\,
                   \langle D(bn)D(0)D(r e_4)\rangle .
\]
The points are distinct prior to the limit. With \(\parallel=e_4,\ \perp=e_1\),
\[
 \boxed{\displaystyle
       P_\parallel=C+2h_0>0,\qquad 3P_\perp=C-2h_0 .}                        \tag{26}
\]
Thus the collinear three-point function is negative at small enough arm at **every** fixed external distance. The direction dependence, including the scalar part, is fixed. In particular \(P_\parallel+3P_\perp=2C\). This last equality alone would not reveal the long-distance information in the difference.

**Proof of the spherical coefficient.** First take the reference spectator at distance one and \(\lambda(b)=A_b(1)/C(1)\). By divergence at this fixed spectator,
\[
 \frac{d\lambda}{d\log b}=
      \frac{b^4}{C(1)}\int_{S^3}\langle D(bn)D(0)D(e_4)\rangle\,d\omega .
                                                                            \tag{27}
\]
One must justify the leading derivative separately. Write \(\theta_b=b^4/\alpha_b\), so \(M_b^{-1}(b^4D)=\theta_b U_b\). The coefficient \(\theta_b\) has an asymptotic expansion to every fixed order in \(g_b\) by the stress expansion and projection onto the \(P\) coordinate. The same is true of \(\beta_b\) by the one-point expansion. As in §4.1 project the through-four output of the two \(U_b\)'s to the invariant scalar part and let \(c_b(n)\) denote its \(P\) coefficient. Then (27) has, up to \(O(b^{1/2})\), the expansion of the angular integral of \(\theta_b c_b(n)\). Indeed the two inputs give \(\alpha_b^{-2}\), the output gives \(\alpha_b\), and the unit vanishes against the spectator. Projection can be effected by averaging the spectator as before. Finite expansion coefficients alone can be integrated with the uniform compact error. Thus (27) has an expansion through \(g_b^4\) with remainder \(o(g_b^4)\), independently of differentiating any asymptotic.

For a first nonzero term of order \(j\le4\) the right side would be a nonzero constant times \(\ell_b^{-j/2}(1+o(1))\). Orders through two contradict a finite limit of \(\lambda\), order three would give a leading \(\ell_b^{-1/2}\) correction, and a vanishing series through four would give \(o(1/\ell_b)\). Integrating from infinite \(\ell\) and using (7) fixes (27) as \((-1+o(1))/\ell_b^2\). The minus sign comes from \(d\log b=-d\ell_b\). For any fixed \(r>0\) the same projected coefficient occurs with \(C(r)\) in place of \(C(1)\) by the physical OPE.

The average over the four positive coordinate axes has the same leading coefficient as the probability sphere average. Here is a justification that does not assume full rotation covariance for the OPE array. In the grade-four output space choose an invariant inner product for the compact Ward rotation group by averaging. Its fixed subspace agrees with that of the signed permutation group, since the latter is spanned by the unit and \(D\), both fully invariant. Thus the two averaging projections coincide. At **one fixed pair direction** \(e_4\), average the spectator over signed axes, or over the full group. Move the rotations onto the fixed OPE output by covariance. The two averages agree through grade four with the usual \(O(b^{1/2})\) error after multiplication by \(b^4\). Rotating the full configuration back, these are the signed-axis and sphere averages of the pair direction. Reversing the pair direction leaves the same limit for each axis, also seen directly from the free output below. Consequently the average of the four \(P_n\)'s is \(C/2\) since the area of \(S^3\) is \(2\pi^2\) (integrate a Gaussian in polar coordinates).

**Proof of the angular difference.** With \(f_B=|F_{ij}|^2\) for a coordinate face \(B=\{i,j\}\) put \(\tau_k=P/2-\sum_{B\ni k}f_B\). These are the free \(J_{kk}\) by N/FreeFields.lean:90–107. At \(\pm e_k\) the free propagator on ordered faces is \((1-2{\bf1}_{k\in B})/\pi^2\) times the identity in color on each diagonal face, with other entries zero. Indeed \(4\pi^2\partial_i\partial_j G=-2\delta_{ij}+8\delta_{ki}\delta_{kj}\) there. Substituting into the double curl gives the stated matrix. The free \(P,P\) value is \(12\dim\mathfrak g/\pi^4\), so
\[
                      \ell_b^2\theta_b^2\ \longrightarrow\ 1/4 .
\]
A single contraction of \(P,P\) at this shape leaves \(4\sum_B(1-2{\bf1}_{k\in B})f_B/\pi^2=8\tau_k/\pi^2\). To see it is the order-zero output of the reader, the zeroth converted correlations coincide with the free ones by the two compact limits. At separation \(\delta\) the double contraction gives the unit, the single one the displayed polynomial times \(\delta^{-4}\), and Taylor replacement of the remaining leg at the center costs \(O(\delta^{-3})\) in any fixed separated exterior reading. Terms with no internal contraction stay bounded. Equation (12) and detection rule out any differing coefficient through four, since at the first difference a nonzero polynomial in \(\log(1/\delta)\) could not decay like a power. This works with one point **at** the center, as used here.

For precision project the output for the axis \(k\) onto its signed stabilizer, averaging the two directions, and obtain the other axes by covariance, rotating the spectator. The invariant polynomials of that stabilizer are spanned by the unit, \(P\) and \(\tau_k\) because flips remove distinct faces, and permutations have just two orbits on the faces. Hence the difference of the resulting measured outputs is \((8/\pi^2+o(1))(\tau_i-\tau_j)\), with no lower channel. To justify either direction individually, the same stabilizer **without** flipping the marked axis already gives the identical span because flips of the other three still distinguish every pair of faces. The missing flip acts trivially on this span. Thus the two orientations have the same projected output in rotated readings up to the physical remainder. These projections can equivalently be made by averaging the pulled-back OPE outputs over signed permutations for each original configuration. The leading limits agree by the free calculation. By the same stabilizer argument \(M_b(\tau_i-\tau_j)=k_b(J_{ii}-J_{jj})\), \(k_b/b^4\to1\), using the all-radii stress limit. Inserting the spectator now gives
\[
     P_i(r)-P_j(r)=-2\langle(J_{ii}-J_{jj})(0)D(r e_4)\rangle .
\]
The difference argument is the one-arm version of PLAN:228–271. Combining with the spherical result proves existence of the individual limits and gives \(P_i=C-2\langle J_{ii}D\rangle\).

Finally write the radial and tangential components of \(\langle J_{ij}(x)D(0)\rangle\) as \(a(r),d(r)\). Rotation covariance and conservation imply
\[
 a+3d=C,\qquad a'+3(a-d)/r=0,\qquad (r^4a)'=r^3 C.
\]
The last equation integrates **from infinity** since the time-time stress norm squared at separation \(r\) is \(O(r^{-6})\) by §4.2, including the null contribution, and \(C=o(r^{-6})\). Thus \(a=-h_0,\ 3d=C+h_0\), proving (26). As a check independent of integrating the radial equation, (1) and rest transversality give the mixed Minkowski \(T_{44},D\) numerator \(-s|k|^2 d\mu/3\) since the trace is minus the spatial identity at rest and the time row contributes \(kk^t/s\). It is negative. Integrating by parts in \(|k|\) using \(\partial_{|k|} e^{-rE}=-r|k|e^{-rE}/E\) gives the same relation. Explicitly if \(I_j=\int_0^\infty k^j e^{-rE}dk/E\), then \((r^4 I_4)'=4r^3 I_4-r^4\int k^4 e^{-rE}dk=-3r^3s I_2\) by integrating \(\partial_k(k^3 E e^{-rE})\). This reproduces \((r^4a)'=r^3 C\). \(\square\)

**PROVED · a test using two shapes only.** Let \(L(u)=e^{8u}P_\parallel(e^u)\), \(T_\perp(u)=e^{8u}P_\perp(e^u)\). We have \(B_0'=4 B_0-f\), and therefore the exact relations
\[
 \begin{split}
    L-9T_\perp &= 2 B_0',\\
    \int_1^U \{(u+1)L(u)-9u T_\perp(u)\}\,du
        &= \int_1^U f(u)\,du+2U B_0(U)-2B_0(1).                           \tag{28}
 \end{split}
\]
Thus **a second equivalent missing upper bound** is that the left side divided by \(U\) have lower limit at most zero. For the converse from (17), \(B_0(u)=\int_u^\infty e^{-4(v-u)} f(v)\,dv\). Integrate in \(u\) through \(V/3\) on good endpoints \(V\). The portion through \(v=V\) costs at most \(\tfrac14\int_1^V f\), and the remaining portion costs \(O(e^{4V/3-2V})\) by (2). There is a point \(U\in[V/6,V/3]\) with \(B_0(U)=o(1)\) and \(\int_1^U f=o(U)\). This proves equivalence including the endpoint term. All good scales have stayed on the original hierarchy. Taking the short-arm limit first is part of this version.

**PROVED · guide and a failed stronger inference.** On a tail with \(f\to f_*>0\) the forced values from (26) are \(B_0\to f_*/4,\ L\to3f_*/2,\ T_\perp\to f_*/6\). The uncorrected factor nine is exactly critical. A bound \(L\le9T_\perp\) alone would only make \(B_0\) nonincreasing. A positive constant is allowed. The pointwise late inequality \((u+1)L\le9uT_\perp\) would imply even a finite moment by (28). It is stronger than T on spectral data, for instance the \(ds/\log(1/m)\) example in §3 has divergent moment. Conversely the sign \(L\le9T_\perp\) applied at **every** distance would already be wrong on the specified vacuum because \(B_0(u)>0\) and \(B_0(-\infty)=0\), since its defining integral at small \(r\) is \(O(r^{-4}/\log^2(1/r))\) before the prefactor \(r^4\) (split at \(\sqrt r\)). It cannot be nonincreasing from zero. This says nothing against the late averaged bound. The favorable sign \(T_\perp>0\) itself occurs at arbitrarily large distances. Otherwise \(C\le 2h_0\) eventually and \((r^6h_0)'=r^5(2h_0-C)\ge0\), impossible for a positive function tending to zero after multiplication by \(r^6\). This is weaker than the needed ratio.


### 7.1. No collision limit in the measurement

**PROVED · finite version of (28).** In fact no stress insertion, unknown subtraction, fitted coupling or extrapolation to a coincident point is necessary in the residual. For \(u\) sufficiently large take
\[
 b_j=r^{-p_j},\qquad (p_1,p_2,p_3)=(2,4,8),\quad r=e^u,\qquad
 z_j=(b_j^8 C(b_j))^{1/4},\qquad
 l_j=\prod_{k\ne j}\frac{-z_k}{z_j-z_k}.
\]
Use the positive fourth root. All weights stay bounded since \(\sqrt u\,z_j\to A^{1/4}/\sqrt{p_j}\), three distinct limits. For \(n=e_4,e_1\) put
\[
 \begin{split}
 M_n(b,r)&=-\frac{\pi^2 A}{b^4 C(b)}
       \frac{\langle(D(bn)+D(-bn))D(0)D(r e_4)\rangle}{2},\\
 {\cal P}_n(u)&=r^8\sum_{j=1}^3 l_j M_n(b_j,r).
 \end{split}
\]
These are finite sums on the **continuum selected vacuum**, including the short two-point calibration. For each of the two directions,
\[
 \boxed{\displaystyle
 |{\cal P}_n(u)-r^8P_n(r)|
   \le C_*\left[u^{-3/2}\big(f(u)+B_0(u)\big)
                          +(1+u^2)e^{-u/2}\right].}                        \tag{29}
\]
In particular the extra factor of \(u\) in (28) is affordable. Merely replacing \(b\downarrow0\) by one polynomially small arm on the basis of a leading asymptotic would not justify that factor.

**Proof.** Use the even axis projection from (26), retaining terms through the first two corrections. In measured coordinates write the projected through-four output of \(U_b,U_b\) as
\[
             a_b{\bf1}+c_b P+d_b\tau_n.
\]
For example, use the average of the outputs over the two signs, then the projection onto the full signed stabilizer of the unoriented axis. The corresponding rotated readings are exact after the sign average. The compact OPE law gives series in \(g_b\) for all three coefficients through each fixed order. The trace-free tensor identity \(M_b\tau_n=k_b(J_{nn}-\operatorname{tr}J/4)\) follows by summing the axis differences and \(\sum_n\tau_n=0\) over the four axes. Here \(\operatorname{tr}J\) means the uncentered trace. Put \(m_b=\alpha_b^2 C(b)\), which has a series by the two-point measurement and has positive limit. The through-four reading of \(M_n\) is exactly
\[
    -\frac{\pi^2 A}{m_b}
     \left[
        \frac{c_b}{\theta_b} C(r)
        +d_b\frac{k_b}{b^4}
          \big(\langle J_{nn}(0)D(r e_4)\rangle-C(r)/4\big)
     \right].                                                              \tag{30}
\]
Both coefficients in brackets have expansions through quadratic order with \(O(g_b^3)\) errors. Indeed \(b^4/k_b\) has the stress expansion with leading one. \(\theta_b\) begins at order two with nonzero coefficient, since \(\ell_b^2\theta_b^2\to1/4\). Also \(c_b=O(g_b^2)\) by (27) and equality of the signed and full scalar projections, with the latter comparison at a fixed spectator costing \(O(b^{1/2})\) after multiplication by \(b^4\). One can read this directly from the signed-axis average since the four-axis average of \(\tau_n\) vanishes and the resulting \(b^4\) reading divided by \(C(1)\) is \(\theta_b c_b+O(b^{1/2})\). Division of the series therefore costs just two orders. Finally
\[
               b^8 C(b)=m_b\theta_b^2.
\]
It starts at fourth coupling order with positive real leading coefficient. Consequently \(z=(b^8 C(b))^{1/4}=c g_b+c' g_b^2+O(g_b^3)\), \(c>0\), and \(g_b=z/c-c'z^2/c^3+O(z^3)\). This last inversion follows by substitution and \(z\asymp g_b\). Therefore the two scalar coefficients of \(C(r),h_0(r)\) in (30) have common quadratic expansions in \(z\) with constants independent of the spectator distance. Their constant terms give (26).

For uniform control of all remaining terms use the physical OPE through ten as in (20). The even stabilizer projection of the grade-five output lies already in the included grade four because inversion kills odd weights, and the remaining invariant space has the three coordinates just used. The grade-five channels need not be pure under that projection. Their physical coefficient bound in \(M_n\) costs at most \(C\ell_b^2 b^{1-\epsilon}(C(r)+h_0(r))\), since the projected fields come from a fixed finite-dimensional space with this bound on its basis readings. For grades six through ten use (21). With the remainder, their total cost after the \(r^8\) normalization is at most
\[
 C\ell_b^2\left(b^{2-\epsilon}r^3\sqrt f+r^8 b^{7-\epsilon}\right).
\]
Use \(\epsilon=1/16\), \(b=r^{-p_j}\), and \(\sqrt f\le 1+f\). The term independent of \(f\) is bounded by \(C(1+u^2)e^{-u/2}\). The coefficients of \(f+B_0\) from these errors are \(O(u^{-3/2})\) or smaller. The weights \(l_j\) evaluate any quadratic at zero by Lagrange interpolation, since the difference from the interpolating polynomial vanishes at three distinct points. This kills both corrections in (30), leaving \(O(u^{-3/2})\) times \(f+B_0\) by the series bound. This proves (29).

**PROVED · exact quantifiers for the remaining estimate.** Fix any \(u_0\ge1\) beyond which these weights exist and are bounded. On this particular choice of all the witnesses it is necessary and sufficient that
\[
 \boxed{\displaystyle
 \forall\epsilon>0\ \forall V>u_0\ \exists U\ge V:\quad
 \int_{u_0}^U\!\big[(u+1){\cal P}_{e_4}(u)-9u{\cal P}_{e_1}(u)\big]\,du
                          \ \le\ \epsilon U .}                              \tag{31}
\]
Indeed \(4\int_{u_0}^U B_0=\int_{u_0}^U f+B_0(U)-B_0(u_0)\) exactly. The integrated error in (28) from (29) is bounded for each \(\delta>0\) by
\[
       C_\delta+\delta\left(\int_{u_0}^U f+B_0(U)\right)
\]
by cutting off the initial interval in the \(O(u^{-1/2})\) relative bound. Absorb this into the two nonnegative terms on the right of (28) for sufficiency. For necessity use the same \(U\) as in the proof of (28). This proves both implications. The physical scales in (31) are one macroscopic separation \(r\) and the three short arms \(r^{-2}, r^{-4}, r^{-8}\) in a fixed unit. There is no finite regulator or change of period sequence at the large endpoints.


## 8. Attempt at the sign, controls and scope

**PROVED · last inequality and first failed inference.** I tried to get (31) directly from positivity of the rest overlaps by extending the sign of \(P_\parallel\). The useful information is \(L=f+2B_0>0\) and \(|3T_\perp|\le L\), since \(f,B_0\ge0\). In particular the integrand in (28) lies between \((1-2u)L\) and \((1+4u)L\) for \(u>0\). These inequalities go through for arbitrary positive allowed spectral data in the formulas for \(f,B_0\). The first unjustified step would be to infer that \(T_\perp\) pays at least \((1+1/u)L/9\) up to errors of vanishing average in (28). Even \(L\le 9T_\perp\) only controls the sign of a derivative. A scale-invariant tail makes \(B_0\) approach a positive constant. More precisely, for the constant low density plus ultraviolet completion of §3, \(f=f_*+O(e^{-c r})\) at late \(r\) for some \(f_*,c>0\), by subtracting the full constant-density model and noting the positive mass threshold of the difference in absolute variation. The future integral gives \(B_0=f_*/4+O(e^{-c r})\). Thus (28) divided by \(U\) tends to \(f_*>0\). These data refute a derivation from spectral positivity alone. The stronger assertion about three-trace positivity was refuted directly on the witness by (14). Neither counterexample decides (31) for Yang–Mills.

**PROVED · a fixed length danger.** For example in the low part \(d\mu=ds\) on \(0<s<1\) one can append a scalar \(X\) with joint scalar shell matrix \((s,1)^t(s,1)\,ds\) in the \(D,X\) slots. This is positive. Add the ultraviolet \(D\) tail independently. The mixed covariance decays like a positive constant times \(r^{-6}\) by the radial substitution in (2), whereas \(C\) decays like \(r^{-8}\). Thus even a term \(b^2 X\) in a test of \(D\) can eventually dominate at fixed \(b\). This guide explains the power of the spectator distance that must be controlled before exchanging limits. It tests only mixed spectral estimates. It makes no claim about a new physical field in the matched hierarchy.

| Control | Verdict and the input at issue |
|---|---|
| Positive scalar continuum | **PROVED** in §3. \(d\sigma_D=c s^2ds\) at the low end gives \(M_T(Z)\to24c\), including with the ultraviolet completion. Any additional positive low-mass measure can only increase this lower bound. It lacks the extra inverse-mass estimate. It has no supplied Wilson realization of the higher Ward and OPE laws. |
| Free four-dimensional Maxwell | **PROVED.** Contraction in N/FreeFields.lean:90–95 gives zero trace identically. Thus T holds, while arbitrary small momentum photons are possible (also two photons of opposite small momenta in an even sector). It lacks the positive anomaly coefficient. Dividing by \(C(b)\) would be undefined. |
| Weak four-dimensional \(U(1)\) | **ARGUED control, PROVED implication.** If the late trace approaches the Maxwell answer in the sense \(t^5 Z(t)\to0\), T follows by logarithmic averaging even with a massless photon. Commuting colors give zero one-loop bracket coefficient in N/../FormalConversion.lean:13–20, so the positive running normalization in §4.1 is unavailable. No identification of the compact lattice trace at large distances was assumed or proved. |
| Weak five-dimensional \(SU(2)\) | **ARGUED control, PROVED scaling check.** Four-dimensional rotations, weights, trace cancellation of the free tensor and the shell integral differ. For a five-dimensional Maxwell infrared comparison the metric stress trace is proportional to \((5-4)F^2\). The free potential behaves as \(r^{-3}\) by the radial Green equation, and two derivatives give a curvature covariance of degree \(-5\). Squaring gives degree \(-10\) with positive coefficient, a sum of squares in the scalar contraction. Integrating over four spatial coordinates gives \(t^{-6}\). The literal \(t^4\) moment at infinity converges, while \(t^5\) is the critical weight there. Restricting to three spatial coordinates instead gives \(t^{-7}\). This is not a proof of the weak nonabelian infrared asymptotic. |
| Coexistence twins | **CITED for definitions only.** LANE/library/gap-select-astra62.md:253–269 changes the log weight by a projected higher mode. LANE/library/gap-wpar-astra62.md:19–25,41–43 uses two stiffnesses. These actions lack the specified single Wilson density of N/WilsonLattice.lean:20–33,54–57 in the fundamental reading. **PROVED** for any phase mixture, the connected covariance after subtracting the mixture mean equals the mean of the within-phase connected covariances plus the phase variance of the one-point value, by expanding the two subtractions. If that variance is positive for the trace, its spatial projection grows like \(L^3\) even at fixed time. If the means agree there is no such obstruction in this observable. Coexistence of some other order parameter does not prove different Ward trace means. A selected phase still requires its own infrared analysis. |
| Hidden spectator | **PROVED.** In a product the partial stress of the first factor commutes with every spectator field. It therefore fails the full translation Ward identity for a spectator with a nonconstant two-point function. The total stress adds the connected trace spectra by factorization. A Maxwell factor leaves this trace test unchanged even with the full stress, and can add spectrum down to zero. Adding a canonical massless scalar instead gives the obstruction in §1. Neither use of a spectator identifies a pure Yang–Mills witness. |
| Thin slab | **PROVED scope check.** A fixed short extent cannot contain arbitrary four-dimensional spheres and their rotations, and fixed boundary pins can spoil translations and the shell Ward law. A time slab of fixed extent does not support \(t\to\infty\) in its interior. A fixed periodic spatial side gives a discrete momentum in that direction. Neither has the full four-dimensional orbit and limit order of §2 and N/WilsonLattice.lean:70–77. No assertion of uniform decay on pinned exteriors or as slab width varies is needed. |

**PROVED · relation to the gap.** A strictly positive spectral threshold on the selected excited space would imply T immediately by (1), pulling the threshold exponential out above time one. There is no converse from this measurement on the control class. A refutation of T on an actual witness would rule out a gap on that witness. It would not rule out another admissible vacuum or by itself refute the Clay existence claim. No bound on spin two, thermal pressure, energy-band operators, box sizes or a lattice seed has entered the estimates.

**OPEN · decision.** The first unproved physical step I would attack is (31), specifically an upper bound on the collinear excess at the stated \(1/u\) margin, allowing cancellations in the integrated sign. This is a question about the actual Yang–Mills scalar three-point function and requires more than its leading short-distance Ward coefficients. Equations (6), (17), (25), (28) and (31) distinguish equivalent tests from stronger ones. No strict weakening on matched witnesses or comparison between different vacuum choices is claimed.

## 9. Execution and finite checks

**CHECKED by this author, with Lean 4.36.0 for the finite arithmetic.** The written arguments above use the definitions and hypotheses in the staged November sources, with no replay of the base. The choice of arbitrary matched witnesses retains the full group scope of those hypotheses. I used the angular approach of PLAN and checked the new flux normalization by the short-distance scale derivative, and the radial mixed formula independently by the boosted mass-shell integration in §7. These are my checks, with no second-reader review. My initial broad PLAN display was truncated. I used the relevant numbered ranges directly, and skipped unrelated parts of the planning and historical record. I used no floating-point guide or numerical simulation. The source readings returned by web search are in the initially empty `ym4d-T-2518/sources1/`. No downloaded code was run. No edits to the lead record or releases, no bare-coupling step, no commit, push, post, account or payment.

**CHECKED · kernel scope.** In `ym4d-T-2518/` the files `lean-toolchain`, `Trace.lean` and `check.zsh` specify the local selection, the arithmetic and the serial launch. Each theorem is followed by `#print axioms`. The final file has 23 theorems. The checks cover the rest weights, free-scalar factor, factorial product, power margins, face matrix, Hodge signs in an adapted frame, contraction counts, boost commutators, collar and shape coefficients, integrated endpoint identities and dimension counts. The integer linear identities check coefficients after clearing denominators. The continuum estimates, asymptotics and physical signs are written proofs, outside the Lean check.

**CHECKED · runs.** Preflight logs `first.pre`, `pass.pre`, `geometry.pre`, `final.pre` check for running Lean or Lake and require at least 40 percent free memory via `memory_pressure`. The command in the scratch directory was `~/.elan/bin/lean -j1 -M 4000 Trace.lean`. The first run failed on a missing standard-library factorial name. Its elaborator recovery diagnostic is invalid as evidence. I replaced it by the explicit product and the next three runs, including the expanded final file, exited zero. No admitted goal or native decision evaluation is used in the file. The earlier outputs are included to distinguish every invocation.

**CHECKED · bookkeeping.** `audit.pl` compares the names of the theorems, print commands and final log entries, checks the preflights and exact quotes, and checks the equation numbering and ending. The initial scan in `audit.log` mistook the theorem name `errorMargins` for a diagnostic. The corrected scan uses word boundaries for diagnostics and passes in `audit-final.log`.


**Verbatim · final.log**

~~~text
'Trace2518.massiveWeights' does not depend on any axioms
'Trace2518.canonicalScalar' does not depend on any axioms
'Trace2518.laplaceAndPowers' does not depend on any axioms
'Trace2518.tailExponents' does not depend on any axioms
'Trace2518.axisKernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.axisNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.complementary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.wardCoefficients' depends on axioms: [propext, Quot.sound]
'Trace2518.innerOrders' does not depend on any axioms
'Trace2518.errorMargins' does not depend on any axioms
'Trace2518.collar' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.critical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.primitive' depends on axioms: [propext, Quot.sound]
'Trace2518.lorentzBrackets' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.higherMargins' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.singleEdge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.twoDirections' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.positiveGuide' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.angularIntegral' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.endpointSigns' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.finiteScaleExponents' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.controls' does not depend on any axioms
~~~

**Verbatim · geometry.log**

~~~text
'Trace2518.massiveWeights' does not depend on any axioms
'Trace2518.canonicalScalar' does not depend on any axioms
'Trace2518.laplaceAndPowers' does not depend on any axioms
'Trace2518.tailExponents' does not depend on any axioms
'Trace2518.axisKernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.axisNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.complementary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.wardCoefficients' depends on axioms: [propext, Quot.sound]
'Trace2518.innerOrders' does not depend on any axioms
'Trace2518.errorMargins' does not depend on any axioms
'Trace2518.collar' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.critical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.primitive' depends on axioms: [propext, Quot.sound]
'Trace2518.lorentzBrackets' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.higherMargins' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.singleEdge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.twoDirections' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.positiveGuide' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**Verbatim · pass.log**

~~~text
'Trace2518.massiveWeights' does not depend on any axioms
'Trace2518.canonicalScalar' does not depend on any axioms
'Trace2518.laplaceAndPowers' does not depend on any axioms
'Trace2518.tailExponents' does not depend on any axioms
'Trace2518.axisKernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.axisNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.complementary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.wardCoefficients' depends on axioms: [propext, Quot.sound]
'Trace2518.innerOrders' does not depend on any axioms
'Trace2518.errorMargins' does not depend on any axioms
'Trace2518.collar' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.critical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.primitive' depends on axioms: [propext, Quot.sound]
~~~

**Verbatim · first.log**

~~~text
'Trace2518.massiveWeights' does not depend on any axioms
'Trace2518.canonicalScalar' does not depend on any axioms
Trace.lean:18:4: error(lean.unknownIdentifier): Unknown constant `Nat.factorial`
'Trace2518.laplaceAndPowers' depends on axioms: [sorryAx]
'Trace2518.tailExponents' does not depend on any axioms
'Trace2518.axisKernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.axisNorm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.complementary' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.wardCoefficients' depends on axioms: [propext, Quot.sound]
'Trace2518.innerOrders' does not depend on any axioms
'Trace2518.errorMargins' does not depend on any axioms
'Trace2518.collar' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.critical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Trace2518.primitive' depends on axioms: [propext, Quot.sound]
~~~
RESULT: PROVED from the fixed matched-witness premises the positive rest formula and finite second time moment, the running flux and uniform errors (7), (20), the two scalar three-point limits (26), and the finite-separation equivalence (29)–(31). Positivity of every separated trace triple fails, and spectral positivity plus the ultraviolet trace normalization fails to give T. The first unproved step is the late signed upper bound (31) on the same selected Yang–Mills vacuum. T for pure SU(2), its generalization, and the mass gap remain OPEN.
