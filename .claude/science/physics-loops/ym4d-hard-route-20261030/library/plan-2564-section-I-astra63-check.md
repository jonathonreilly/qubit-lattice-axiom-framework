# Row 2566 · Independent check of I.1–I.10

## 0. Before reading I

**CHECKED (this reviewer, reading order).** No previous check.md. I read PLAN §1.3 and §5, then the rest of PLAN. This first entry precedes opening any of the text of 2565. The single running record is this file. L is the staged lane `.claude/science/physics-loops/ym4d-hard-route-20261030`, P and I denote L/library/next-plan-2564-astra63.md and L/library/next-plan-2564-astra63-check.md, with line numbers in the staged files. SHA-256 of P is `54bdcadee8ac6441595c18ced159294bdd41dbd522d8a79b7af497300d2f0268` and of I is `32fc5affc9549135ef9ed861306edc50239f70f8f9f3674d049cc4034f7d00b9`.

**CITED (P:47–86,175–200,249–272,294–318,373–378,409–438,444–460).** Freeze the entire temporal field, use one conditional law, and localize the *components* of the form only. The target entails a lower frame bound in Q on the full circle. For the exact field representing a function F it would force some fixed fraction of its conditional variance to be recovered by the sum of the local squared dual norms against divergence. Even a field far from the physical detector matters. A cut of a field costs at most order \((a/r)^2\) times its squared ordinary norm in excess of its Q. Thus for failure by a large factor one should look at very soft neutral fields, and ask if their small energy depends on cancellation across a cut.

**GUESSED (independent prior, low confidence).** I lean against S in this scope even allowing r large. My candidate concern is topology or another collective bottleneck in the configuration variables. Weak plaquette fluctuations in one chart do not test this. In a massive harmonic description with stiffness of order \(a^2\) or larger on the relevant polarizations I would expect cutting at a sufficiently large fixed r to be harmless by the partition estimate. But in the real law a function distinguishing sectors after physical smoothing might fluctuate at fixed physical volume with derivative confined to an increasingly rare set. If the inverse divergence needs transport extending over the time circle, its response could escape every fixed window. Gauge fixing h locally does not condition on smooth temporal data at the physical scale. I would not infer either a frozen sector or an order-one conditional variance from a temporal-gauge drawing of a classical field. Nor would slow tunneling alone persuade me. A transition localized in spacetime could make an individual window response large by the same mechanism. I see no derivation of failure from the size of the bare action or from the mass spectrum. I would test both conditional variance and the ability of *all* supported fields to carry the divergence, including singularly concentrated fields. This is a prior only.

**CHECKED (process).** This ends the entry made before reading I. The review below was added afterwards.

### Return to the lead

**CHECKED by this reviewer.** Section I does not refute (S). **ARGUED under §3(5). Release the literal S run now**, with check 0's clearance and no direction imposed by I. The decisive distinction is between a small gradient of a parity function and a small fraction of its response recoverable by *any* window field. The former would not guarantee the latter.

| Question | Verdict and location |
|---|---|
| I.1 and the implication in I.5 | **CHECKED.** Correct with the rate conventions and scope in §1. |
| I.2 and the guides | **CHECKED.** Product bound holds. The guides test a different geometry (§§2, 8). |
| T1 | **CHECKED as open.** Item 3 is false for general insertions. Conditional fluctuation for this parity is plausible under extra hypotheses (§§3–4). |
| T2 | **CHECKED as open.** The constant is a projected-model result. No all-field error estimate on the Wilson product (§5). |
| I.5–I.10 and decision | **CHECKED at the scopes below.** See §§7–11 and the relative criterion and branches in §13. |

**CHECKED (closing checkpoint).** The two source revisions above are unchanged. The check and arithmetic are complete. Failed routes and logs are in §§3, 5, 8 and 12. The Wilson variance and response obligations remain open. The dispatch decision belongs to the lead. Sections explicitly marked UNCHECKED contain additional arguments by this reviewer only. No adverse use of those arguments is needed for this disposition.


## 1. The exact implication (I:425–447,508–512)

**CHECKED by this reviewer. Lemma N holds.** Throughout let \(R_i(b)\) denote work with linear part \(\langle b,w\rangle_h\) on \(U_i=\mathcal V_{I_i}\), *before* multiplication by 2. Thus \(R_i(dv)\) is vector work. It is not P's \(\mathcal R_i(f)\) unless the functional agrees with one of those loads. I use the already checked P implications in I:373–391, not any optional improvement. All constants below using P's lifting require the sufficiently fine tail (a strict fixed margin absorbs its error). The lemma with given \(\lambda\) itself is exact at each stage.

**PROVED (independent verification).** Put \(D w=(\delta_h w,dw)\) in the product of scalar and two-form \(L^2\)'s. Then \(D/\sqrt\beta\) is an isometry from Q-space, with closed image, also on each closed \(U_i\). This uses P:53–57,175–200 including the pair convention. With \(v_0=v-\mu_h v\), \(b=(v_0,0)\) is in the image of D, by taking \(d L_h^{-1}v_0\) as preimage (P:298–307). The Q projections are carried to ordinary projections \(\Pi_i\) onto \(D U_i\). In particular
\[
 R_i(dv)/\beta=\|\Pi_i b\|^2
   =\sup_{u\in U_i,\,u\ne0}\frac{|\langle dv,u\rangle|^2}{\|\delta_hu\|^2+\|du\|^2}.
\]
This follows by maximizing along each line. The Riesz field on the circle is \(\beta d L_h^{-1}v_0\), of Q norm squared \(\beta\operatorname{Var}_h v\). Equality of the indicated **components** implies that \((F_i,\sigma_i)-b\) is orthogonal to \(D U_i\), by full product adjunction. In particular there is no requirement that either primitive be supported on the window, and no derivative of a restriction in configuration space. Hence
\[
 \lambda\operatorname{Var}_h v
 \le \sum_i\|\Pi_i b\|^2
 \le \sum_i(\|F_i\|^2+\|\sigma_i\|^2).
\]
This also explains exactly what norm an approximate identity must control.

**CHECKED by this reviewer, (a).** The stated subtraction is smooth by integration of a smooth density with strictly positive denominator on compact fibers. It does not alter the inside derivative. The conclusion extends to \(L^2\) by continuity of conditional projections and density at fixed stage. It is a uniform gap for the sum of the refresh generators with each window ringing at rate one, at good h. For one uniformly random refresh per step the guarantee is \(\lambda/n\). The distinction matters as \(P\to\infty\). This necessary condition makes no identification of refresh work with the Q projection.

**CHECKED by this reviewer, (b).** For the first **positive** scalar eigenvalue, \(R_i(dv)\le\|(dv)|_{I_i}\|^2/\mu\) by ordinary Cauchy–Schwarz. The minimum over nonzero supported fields exists and is positive at the finite stage by P:198–200. Each pin is counted once, each open-cell row twice. Thus \(\lambda_*\beta\operatorname{Var}_h v\le 2\|dv\|^2/\mu=2\lambda_1\operatorname{Var}_h v/\mu\). The displayed inequality is correct. The last sentence of I:447 goes too far if meant unconditionally. A global normalized scalar rate \(o((a/r)^2)\) is excluded by this argument **only with** an appropriate window floor (or other bound on the local responses). The local minimum could go down with it. P's partition bound is not that floor.

**PROVED (check of I:508–512).** For each fixed candidate passing the first line, take \(g\) in the open interval I:440–441. P:263–272,287–294 give the displayed strictly positive \(\lambda_*\) there for all good h sufficiently far out. At each large fixed P, T1 and T2 on a common set would force bad probability at least \(p_0\) once \(\epsilon<\lambda_*c_1(P)\). The nested upper limit cannot then vanish. A subsequence at each of unboundedly many refined periods with this common probability lower bound also suffices. A P-dependent variance lower bound is fine, a probability bound tending to zero with P is not enough. The result is exclusion of S with either cleared margin, not failure of its work line for every arbitrarily large K at fixed m. It applies to the family tested. Excluding an existential choice of witness requires the obstruction on every eligible choice.


## 2. I.2–I.3 (I:449–476)

**CHECKED by this reviewer.** (I.2) is right in the product model with the free scalar boundary condition and its adjoint on forms, and support of both coefficients in the z interval. Take unnormalized \(D\,dz\,ds\) as written, or absorb its normalization into D and hence J. Assume \(0<\int\chi/D<\infty\). These are coordinate components of covectors. Free scalar ends require zero normal form component in the adjoint domain. On an uncollapsed cylinder the global \(dz\) can be harmonic, so that a global Q Hilbert argument needs a quotient or a change of model. The window inequality does not need that argument.

**PROVED (direct verification).** Write \(u=p\,dz+q\,ds\). The two squares in \(\beta Q\) integrate
\[
 S_zS_s(q_z-p_s)^2+
 [S_z p_z+S_s D^{-1}(D q)_s]^2.
\]
The mixed integrals cancel by integrating \(\int p_z(Dq)_s\) once each in s and z. The boundary term \(\int p_zDq\,dz\) vanishes at either a normal-zero end or an end with zero tangential trace. The support condition gives zero traces at the z cuts. Thus even dropping the other three squares leaves \(S_zS_s\int D q_z^2\). On the stated domain one may also use the log-concavity argument, but it isn't needed. Integration by parts in z gives
\[
 \langle dv,u\rangle=-S_s J\int (z-z_i)\chi q_z\,dz\,ds,\qquad
 |\langle dv,u\rangle|^2 \le
 \frac{S_s}{S_z}J\,\frac{2r^3}{3}\ \beta Q(u).
\]
Here \(\int\chi^2/D\le 1/J\). Maximizing proves (I.2). The calculation is on smooth data and extends by closure. It still works with zero tangential trace at the small end and a nonnegative additional divergence square at an attached pole if the product formula holds up to that end. This is one precise interpretation of I:459–460. Identification to a point alone specifies neither the metric near the point nor the domain. A curl-only integration by parts generates \([\chi p]\) and \(\int\chi' p\) terms. An \(O(J^2)\) remainder from those terms is not a general boundary theorem given here. No such remainder is needed for the product calculation just made.

**CHECKED by this reviewer.** Leaving *both* coefficients arbitrary with just the formal interior divergence would lose the stated adjunction (see §6.3 for a diagnostic). Another scope issue is variance. In a free product with just \(D=C s^{7/3}\) on \([a,b]\), fixed b, the harmonic rise starting at a converges to 1 at every fixed positive s. Its variance goes to zero by bounded convergence. G-D gives the collapsed vacuum its own positive mass. It needs it or some replacement for the T1 analogy.

**CITED and CHECKED by this reviewer (guide scope).** Write G for L/ym4d-plan-2564/check-2565/guides. G/CRITERIA.txt:14–45, gc.py:4–67 and gd.py:4–56 use a suspension with two massive poles and a one-pole complex respectively. Their d matrices are incidence matrices, the inverse principal submatrices in whitened coordinates are the right ones for component work, and Cholesky congruence computes the Q projection spectrum. In G-D the bottom edge has resistance \(a/D(a)\), the other edges integrated resistance, and the angular grid is held fixed. The cutoff profile uses whole grid edges. It need not start or stop at precisely the quoted physical sizes. The analytic comparison uses a midpoint z sum. G/gc.log:2–7, gd.log:1–6 support the quoted trends and ratios at the sampled points, including the small error in the whole-circle identity (largest displayed deviation \(1.7\,10^{-7}\)). This is evidence in the complexes only. Neither a limiting exponent nor equality of limiting patch bottoms follows from the tables. In particular a field ansatz gives at most a one-sided test. The G-C logarithm of the weight has a valley. It is not an example requiring log-concavity.


## 3. T1, the conditioning and the proposed parity (I:480–486,490–491,521–526,570)

**CHECKED by this reviewer. The inference in item 3 is false as stated.** In temporal gauge one may leave a seam with site twists \(H_x=\prod_t h_{x,t}\). Integrating the spatial variables uses successive transfer kernels with that twisted closure. This follows directly by assigning the spatial potential to rows and the temporal plaquettes to consecutive pairs. It describes the partition function. For a general insertion one must also transform and insert the observable. Small nontrivial Fourier coefficients of the partition function do not bound those of a numerator with such an insertion. E.g. \(F=\frac12\operatorname{ReTr} H_x\) is gauge invariant, is *known* at fixed h, and has unconditional mean zero by multiplying all temporal links in one time layer by the central minus identity (each affected plaquette gets two signs). At identity twist its conditional mean is 1. Even restricting to typical h does not fix this for general F. The near-Haar estimate in §4 below makes the counterexample typical. P:320–322 only compare conditional means of **shifts**. An arbitrary mark can wrap the seam. No sector suppression estimate for arbitrary insertions follows. Likewise a smooth continuum transition map can carry degree in a smooth cylinder trivialization, but an array of unflowed lattice holonomies does not by itself specify such a map. At fixed finite stage the full spatial product is connected, also at smooth h. Flow of the four-dimensional field changes the temporal links.

**CHECKED by this reviewer. T1 is open for the stated family.** There isn't even a specific sequence of smooth functions here. One needs a definition of charge at the cutoff, core sets and transition regions, a rule on overlapping or unrecognized lumps, and control of the error there. A nonconstant exactly integer label cannot be smooth on this connected product. Interpolating in a putative neck is not yet a global definition. I take the intended parity values as 0 and 1, with a unit transition. With values \(\pm1\), all quadratic costs and variances get a factor four. Either convention works for the obstruction. A finite-stage positive density or nonzero susceptibility alone gives no uniform lower bound on both parities.

**ARGUED.** The physical expectation that *typical bare h* does not pin a suitably smoothed charge is reasonable. It requires a different argument. A one-instanton weight is evidence for small lumps, not a parity law. The next section gives sufficient hypotheses for this particular test and separates the conditioning issue from the missing topological input. It is not needed to reject the inference of item 3.


## 4. UNCHECKED new argument of this reviewer only · a way to test T1

**PROVED in writing here, unchecked.** For bounded gauge-invariant \(F\), \(|F|\le1\), on the actual full finite Wilson law, let \(E_0(F)=\mathbb E\sum_{\text{temporal }e}|D_eF|^2\) for smooth F. The derivatives in this paragraph are *only a diagnostic in the joint law*, never added to Q. At fixed P, if \(E_0(F)=o(1)\), then
\[
 \mathbb E\left|\mathbb E[F\mid h]-\mathbb EF\right|=o(1).
 \tag{U}
\]
The same holds for \(F^2\), hence \(\operatorname{Var}_h F=\operatorname{Var} F+o_{\mathbb P}(1)\). Bounded \(L^2\)-approximability with vanishing error by such F suffices for the moment conclusion. A variant below only needs insensitivity on a short slab. None of these smallness hypotheses is given for I's parity.

**PROVED in writing here, unchecked (product mixing).** Color the spatial sites in a bounded number of independent sets by greedy coloring of the nearest-neighbor graph. Conditional on the spatial links and all temporal links off one color, the temporal links on that color, at all times, are independent. Each has Haar density proportional to \(\exp(b\cdot u)\) on \(S^3\) with \(|b|\le6\beta\). Indeed a temporal plaquette uses one temporal link at each of two neighboring sites at the same time, and its trace is linear in each quaternion. These assertions persist if only a contiguous block of times in that color is freed. This conditioning is an integration device for the joint moments.

For one site and a block of M independent links, let q be the Haar density of their ordered product. For a unit imaginary X, act on link j by left multiplication with generator \(\operatorname{Ad}(P_j^{-1})X/M\), \(P_j\) its prefix. Sum over j to get Z. It differentiates the product by left X, has zero Haar divergence and its flow is a product geodesic (each prefix gains the corresponding fraction of the same left turn, so generators stay fixed). For the negative log of the conditional density W, integration by parts gives
\[
 \mathbb E(ZW)^2=\mathbb E Z^2W\le 6\beta/M,\qquad
 \|X q\|_{L^1(\mathrm{Haar})}\le \sqrt{6\beta/M}.
\]
The second bound follows by testing with functions of the product of sup norm one. Integrate the derivative along a group turn of length at most \(\pi\), then average over turns, to get \(\|q-1\|_1\le\pi\sqrt{6\beta/M}\). Choose blocks of length \(\lceil C\beta\rceil\) with this at most \(1/2\). Convolution of consecutive blocks multiplies the bounds, since convolution with probability Haar gives 1 and the centered factors have submultiplicative \(L^1\) norm. Any remaining links preserve the bound. If desired, reserving one last link upgrades it to a sup bound with factor \(O((1+\beta)^{3/2})\) by integrating its density on a cap of radius \((1+|b|)^{-1/2}\) about its maximum (cap volume comparable to radius cubed, exponent loss bounded). Thus the total variation error for one product in L consecutive free times is at most \(C'e^{-cL/\beta}\). Fixed links before or after give just translations. The whole color costs at most \(\eta=C'T^3 e^{-cL/\beta}\) by product telescoping, uniformly in the conditioning. In particular, testing a bounded observable of all \(H_x\) by successively subtracting its Haar averages over colors shows joint near-product Haar in total variation for \(L=T\). No assumption about independence of the spatial field went into this bound.

**PROVED in writing here, unchecked (scope of the static-charge argument).** In particular a product of M functions of distinct site holonomies, each Haar centered and bounded by one, has expectation at most \(\exp(-c'MT/\beta)\) in absolute value on the tail. Free the full time lines in a color containing at least a fixed fraction of the M sites. The other factors are fixed, and the freed expectations multiply and are each \(O(e^{-cT/\beta})\). This applies to dimension-normalized nontrivial irreducible characters (the Haar average projects onto invariant vectors). For the partition function it explains a sense in which a per-charged-site bound is possible. It makes no claim about matrix elements with an arbitrary insertion, or an exponent proportional to the magnitude of a representation label.

**PROVED in writing here, unchecked (cost to the mark).** Each tilted sphere has a Poincaré constant bounded uniformly in b. In polar angle \(\theta\) about the tilt its density is proportional to \(p(\theta)=\sin^2\theta\,e^{|b|\cos\theta}\) and conditional direction is uniform on \(S^2\). Use the ordinary sphere Poincaré inequality for the directional variance, since the angular gradient in the full metric has the extra \(1/\sin\theta\) factor. For the angular mean f, p increases and then decreases about a mode m by the sign of \(2\cos\theta-|b|\sin^2\theta\). On the right of m, bound \(|f(x)-f(m)|^2\) by \(\pi\int_m^x |f'|^2\), multiply by \(p(x)\le p(y)\) for \(m\le y\le x\) inside the integral, and integrate in x. The result is bounded by \(\pi^2\int_m^\pi |f'|^2p\). The left side works by reversing order. Jensen bounds the derivative of the angular mean. Tensorization follows by successively conditioning independent variables and applying Jensen to the remaining derivatives. Consequently the \(L^2\) distance from F to its expectation given the complement of one freed color block is at most C times the square root of its expected summed derivative square there.

By site gauge invariance of F and of the law, \(\mathbb E[F\mid h]\) depends only on the conjugacy classes of the \(H_x\) (P:320). Test \(F-\mathbb EF\) against any function of these products bounded by 1. Telescope the test function over color Haar averages. Each difference has norm at most 2 and Haar mean zero in one color. Replace F for this term by its conditional expectation given the complement of that color block, paying the preceding \(L^2\) error times 2. Integration of the difference now costs at most \(O(\eta)\). The final constant pairs to zero. Taking the sign test proves (U) with bound \(C(\sqrt{E_0(F)}+\eta)\) for \(L=T\). For \(L<T\) choose the slab of smallest expected derivative square by averaging translates. This replaces \(E_0(F)\) by \(L E_0(F)/T\). One can take \(L\) of order \(\beta\log T\) with a sufficiently large constant. For \(F^2\) the energy is at most \(4 E_0(F)\). Moment errors for bounded approximants pass by contraction under conditioning. This proves the assertions. In particular a bounded gauge-invariant mark omitting a long temporal band has the mixing conclusion even without derivative bounds, by zero replacement error. A winding holonomy need not have this property.

**ARGUED (explicit sufficient semiclassical assumptions for T1, unchecked).** Suppose a bounded, direction-symmetric smooth charge proxy has vanishing total derivative square in expectation or admits the approximation above, and agrees in mean square with the proposed unit parity including its transition except for a vanishing error. Direction symmetry would let a vanishing *integrated* spatial cost supply the temporal one by interchange of axes. Assume further that at fixed large P a small but fixed physical size band \([s_0,2s_0]\), \(a\ll s_0\ll\Lambda^{-1},P\), contributes an independent Poisson number of unit lumps of either sign with mean \(\nu(P)>0\), independent of remaining parity, up to errors small compared to the variance below. This is a dilute-gas assumption, stronger than a first moment. Its parity sign has mean \(e^{-2\nu(P)}\) by the exponential series. The variance of the 0/1 total parity is at least \((1-e^{-4\nu(P)})/4\) before errors. By (U) a strictly smaller positive bound (allowing for errors) holds on a set of h of probability tending to one at each such P. This meets the probability requirement, even if the lower bound depends on P. Neither the dilute independence nor a suitable global smooth proxy with the required costs is proved by the density formula. In particular one cannot differentiate an h-dependent collection of unrelated conditional interpolations as though it were such a proxy. This conditional argument explains my expectation on T1. It does not establish T1 for I.


## 5. T2 in the continuum part of the proposed calculation (I:480–500,521–524)

### 5.1 What the numbers mean

**CHECKED by this reviewer.** In textual order the first unsupported physical assertion is already the “only” in I:481. A possible classical route between configurations does not classify the transition regions of the full Wilson measure. The first failed deduction specific to fixed h is I:484–486. The first missing input to the stated variance contradiction is T1. Even resolving it in the expected direction would leave the all-field question in T2.

**CITED.** Y denotes `_releases/OpenAI-YM-20261104/lean/YangMills`. Y/WilsonLattice.lean:20–33,50–57 gives the energy, probability law and mesh. Y/PerturbativeMatching.lean:44–53, LatticeFields.lean:11–18,50–54 give the running on the stated matched input. CutoffTrajectory.lean:23–39 alone only gives a band. In the orthonormal unit-quaternion basis there are six ordered nonzero brackets of norm 2, giving Casimir 8 after dimension averaging, so the specified matched slope is \(\kappa=11/(3\pi^2)\). Thus \(\beta=(\kappa+o(1))\log(1/a)\), not an exact formula for a. The slope does not give subleading logarithms.

**CHECKED by this reviewer at one loop.** With ordinary continuum convention \(\beta=4/g_0^2\), the smooth unit action \(8\pi^2/g_0^2\) is \(2\pi^2\beta\). The one-instanton integrand gives \(D(s)=C\Lambda^b s^{b-5}\) to power accuracy, \(b=22/3\) for SU(2), at \(a\ll s\ll P,\Lambda^{-1}\) (sources in §9). Assume D includes all participating channels per physical four-volume in the normalized law, including signs and backgrounds, or sum their separate contributions. There is no universal multiplicity constant specified by the exponent. A **count** is not a conditional Dirichlet conductance. To use it as here needs a coordinate measure with the indicated mobility and control of competing transitions. Even/odd sectors being connected *only* through such a neck is an assumption, not a consequence of one saddle.

**PROVED (check of the classical metric factors under the projected-coordinate convention).** In flat space let \(R=|x|\), using the imaginary quaternion basis. In a consistent choice of orientation the regular gauge potential has components \(\eta^a_{\mu\nu}x_\nu/(R^2+s^2)\), with the three antisymmetric orthogonal complex structures \(\eta^a\) of quaternion multiplication. The curvature has components of magnitude \(2s^2|\eta^a_{\mu\nu}|/(R^2+s^2)^2\) in this basis. For example with spatial cross-product bracket \(2\,\times\), take \(\eta_{i0}=e_i,\ \eta_{ij}=e_i\times e_j\). The numerator \(B_\mu=\eta_{\mu\nu}x_\nu\) satisfies \(B_\mu\times B_\nu=R^2\eta_{\mu\nu}+x_\mu B_\nu-x_\nu B_\mu\) by the vector triple product, giving the formula by differentiation. The lattice tangent norm squared replaces \(\int\sum|\dot A_\mu|^2\) by \(a^{-2}\) times that integral at leading order. The infinitesimal time translation modulo the gauge term \(D_\mu A_0\) has zero temporal component and spatial components \(\pm F_{0i}\). It has squared continuum norm
\[
 \int \frac{12s^4}{(R^2+s^2)^4}\,d^4x=2\pi^2.
\]
For size the full squared norm is
\[
 \int \frac{12s^2 R^2}{(R^2+s^2)^4}\,d^4x=4\pi^2.
\]
Indeed use \(2\pi^2 R^3dR\), then \(t=R^2/(R^2+s^2)\), giving integrals of \(t(1-t)\) and \(t^2\) with multiplier \(12\pi^2\). Row symmetry gives three quarters of the size norm squared on spatial links. The modes are orthogonal after integration by oddness and the time mode is entirely spatial. **If** z and s are read by projection on these full orthogonal zero modes, their differentials are the metric duals divided by the respective squared norms. Restricting those covectors to spatial variables therefore gives
\[
 S_z=a^2/(2\pi^2),\qquad S_s=(3/4)a^2/(4\pi^2),\qquad S_s/S_z=3/8.
\]
The three quarters multiply the *full inverse* metric entry. Inverting the spatial subblock of an immersion instead would give another answer. The two operations are different.

**CHECKED by this reviewer.** This is a valid tree-level calculation of a projected gradient, not the determination of the induced diffusion on a fixed-h moduli space. The scale mode has a temporal component. Changing size changes temporal holonomy in general. In the displayed regular gauge, for example, \(A_0\) along an infinite time line is a fixed color vector proportional to \(-\mathbf x\) times \((t^2+|\mathbf x|^2+s^2)^{-1}\). Its integrated angle has magnitude \(\pi|\mathbf x|/\sqrt{|\mathbf x|^2+s^2}\), size dependent. A periodic gauge rotation cannot remove a change in conjugacy class. Restricting the size gradient need not preserve tangency to the saddle family, orthogonality to other modes or the effective scalar metric after they relax. Time translation on the classical solution is much less problematic. This asymmetry matters in item 6.

**CHECKED by this reviewer.** For a serial product channel with unit drop, \(v'=J\chi/D\), its squared spatial gradient integral is \(S_sP^4J^2\int\chi^2/D\le S_sP^4J\), with equality for full harmonic drop on the active range (indicator cutoff). With pure power and harmonic interval \([s_c,s_+]\) one gets
\[
 J_c=\frac{(4/3)C\Lambda^{22/3}s_c^{4/3}}{1-(s_c/s_+)^{4/3}}.
\]
For a channel **containing** the interval and the assumed metric, full J is no larger. A two-limit upper bound with each fixed \(s_c\) and then \(s_c\downarrow0\) is enough for \(J\to0\) in that model. It gives no rate in a. One needs a uniform lower bound on the resistance actually traversed, including all parallel channels for a conductance upper bound. Neither \(J\asymp a^{4/3}\) nor the identification with the full gradient energy is proved for the lattice by this calculation.


### 5.2 The two-form and the supremum

**PROVED (algebra check).** Write \(Y=\nabla v,\ f=z-z_i\) in a chart, \(\sigma=-f Z^\flat\wedge dv\). For the full conditional codifferential on spatial variables,
\[
 \delta_h\sigma =
 (Zf)\,dv -(Yf)\,Z^\flat
 - f\{(\delta_h Z^\flat)dv-(L_h v)Z^\flat-[Z,Y]^\flat\}.
 \tag{A}
\]
Indeed apply \(-\nabla^j+(\nabla^j V)\) to the first covariant index of the antisymmetric tensor. This verifies the sign with the additional contraction \(Yf\) exposed. In an orthogonal product, Z the coordinate translation, harmonic v in the interior and all data translation independent give the intended interior equality. Hence \(\|\sigma\|^2\) there uses \(|Z|^2 S_s=S_s/S_z\), with no extra 2.

**CHECKED by this reviewer.** In the product model the rigorous bound is §2. In units of \(R/\beta\), the center integral over a window with lengths \(d_-,d_+\) to the two adjacent pins is \((d_-^3+d_+^3)/3\), times \(P^3(S_s/S_z)J\). Write \(d_j=a(s_{j+1}-s_j)\) using P's pins, and \(d=P/n\). Summing gives
\[
 \frac{2}{3}\frac{S_s}{S_z} P^3 J\sum_j d_j^3
   =\frac14\, d^2 P^4 J\,(1+o_{a\to0;P}(1)).
 \tag{B}
\]
For a continuous ideal grid take \(d_j=d\). At fixed P the half width is **\(P/\lfloor P/r\rfloor\)** in the limit, not generally r. Replacing d by r costs \(1+O(r/P)\) for large P, or take commensurate periods if available. Pin rows are singly covered and have displacement zero from their own centers. An ordinary Riemann sum does not see the missing endpoints, but singular pin mass would require separate treatment. There is one factor \(\beta\) in work restored from (1), none in (B). The two powers of a in \(S_s\) cancel the inverse powers in \(|Z|^2\). These are the corrected constant and powers *given the model*, normalized D and unit drop. The upper bound does not predict the exact work.

**CHECKED by this reviewer. Item 6 fails as a reduction.** In detail,

* An \(I_i\) field has zero *link components* off the rows, not zero values on configurations whose center is off the window. In particular its pairing with a size tangent need not have zero trace as a function of z at the two pins. Conversely \(f(z)d\psi\) does not have compact row support just because f vanishes outside a z interval. Even a classical scale derivative has tails and the size of an arbitrary optimizer is uncontrolled. A periodic primitive f cannot have derivative one around the circle. One must extend it past the ends and control what that extension does to all inside components. Neither (A) nor the product integration by parts resolves this.
* Discrete cyclic shifts with gauge compensation in P:320–322 give no infinitesimal, measure-preserving \(Z\) on the conditional product. Moving one lump relative to its background is not translating the whole configuration. Translating that background too, even if realized continuously, is not the finite-norm localized zero mode of item 4. No bound on \(\delta_hZ^\flat\) with the proposed norm follows.
* The radial equation after integration over all other variables is at best a conditional average of a divergence. The pointwise \(L_h v\), the commutator and \(Yf\) in (A) need estimates in the full metric. For instance the score of a normalized transverse density proportional to \(\exp[-(y-cs)^2/(2\tau^2)]\) has s-component \(c(y-cs)/\tau^2\), of rms size \(|c|/\tau\), though integrating out y removes it exactly. Small fluctuation width does not make a differentiated error small. At the ends even a product harmonic function has flux terms. A globally harmonic smooth v on the compact conditional product would be constant. At interfaces, charts, extra channels and the ends one needs a correction, including any \(dF_i\) price.
* For a remainder \(e_i=(dv-\delta_h\sigma_i-dF_i)|_{I_i}\), the required error is measured by
\[
 b_i^2=\sup_{u\in U_i\setminus0}
   \frac{|\langle e_i,u\rangle|^2}{\|du\|^2+\|\delta_hu\|^2}.
\]
The triangle inequality in the direct sum gives
\[
 \left(\sum_i R_i(dv)/\beta\right)^{1/2}
 \le \left(\sum_i(\|\sigma_i\|^2+\|F_i\|^2)\right)^{1/2}
       +\left(\sum_i b_i^2\right)^{1/2}.
\]
One needs vanishing total error for T2 and a correspondingly smaller error for the leading constant. The naive bound \(b_i^2\le\|e_i\|^2/(\beta\mu_i)\) involves the minimum window Rayleigh quotient \(\mu_i\) of Q. No such denominator is paid by “relative order \(g^2(s)\)” or a power of \(s/r\). Even a leading result for typical smooth choices of u would not give this estimate. Smooth data at each cutoff do not limit the concentration of a sequence of tests.

**CHECKED by this reviewer.** A floor \(\mu\gtrsim (a/r)^2/\beta\) on **all** window fields together with the asserted \(\|dv\|^2=O(a^2 P^4J)\) would directly suffice for T2 by §1(b)'s Cauchy–Schwarz step (no eigenfunction needed). A floor of order \((a/r)^2\) is stronger. A floor on other modes alone needs a controlled splitting, including its mixed terms. None is given. A smaller minimum with negligible coupling to dv is also possible. Thus neither floor is necessary. I:523–524 correctly flags a major missing estimate. It is part of the leading question for the actual supremum. A trial for the work supplies a lower bound, in the opposite direction to T2.


### 5.3 Lattice end (I:501–504,527–529)

**ARGUED (independent power count and its assumptions).** A possible derivation of the extra term is as follows. Bin four center coordinates in cells of side a and use one radial step of order a. Suppose each such cell has a conducting region, including the join to a neighboring time, of effective probability \(p_{\rm join}=\exp(-x\beta+o(\beta))\) per center on the background in question. Assume nondegenerate dimensionless lengths and incidence geometry there (or losses \(\exp(o(\beta))\)), and that the incoming current can actually be continued across those regions. A continuum size flux \(S_s J\) per four-volume gives order \(a^6J\) per center. Its primitive in the time index over order \(d/a\) steps has size \(O(d a^5J)\). Its squared dual cost sums over order \(P^4/a^4\) cells with factor \(1/p_{\rm join}\), giving order
\[
 d^2 P^4 J^2 a^6\exp(x\beta+o(\beta)).
\]
Equivalently, in this ansatz a layer of width a has effective density \(a^{-5}p_{\rm join}\), and resistance \(a^6/p_{\rm join}\). The primitive is squared, accounting for \(J^2\). These are power estimates, not an additive equality for the actual work, and x has to represent the cost of a conducting set. In units of R there is again the outside \(\beta\). The classical action of a single path is not the negative log of such a capacity.

**CHECKED by this reviewer.** If \(J=a^{4/3+o(1)}\), the extra term has exponent \(26/3-\kappa x+o(1)\) in a. Its vanishing requires the strict power test \(x<26\pi^2/11\simeq23.328\) for this argument. Its being \(o(J)\), needed to keep (B) with the same leading coefficient by this route, requires \(x<2\pi^2\simeq19.739\) at the power level. Equality decides neither without more information. For general \(J=a^{p+o(1)}\) use \(6+2p-\kappa x\) and \(6+p-\kappa x\), respectively. A proof just of \(J\to0\) doesn't justify the quoted test. Nor does a high-cost join disprove T2. The radial resistance, hence J itself, might change, or there might be other paths. Bare logarithmic running only resolves strict powers. No coefficient for the lattice error with controlled logarithms has been established.

**CITED and CHECKED by this reviewer (G-E).** G/ge.py:12–30 uses both temporal and spatial links and drops out-of-box plaquettes. G/ge.py:31–37 and ge.log:1–19 sample 16 sizes and six offsets, not the entire two-parameter surface. G/ge_tail.py:3–11 and ge_tail.log:1–4 use an approximate continuum box correction. It is a useful consistency check, not the cost of gluing a periodic configuration. I:504's ceiling \(19.12\) is a rounded grid observation. In my separate computation using half the squared chord between the two open two-link transports for each plaquette and spatial permutation symmetry, I get \(19.11560061\) at \((z/a,s/a)=(0.5,3)\) but \(19.12120176\) at \((0.5,3.15)\) in the same box (check-2566/guides.log:13–21). So even as a numerical statement replace “never exceeds” by “about 19.12 on this sample.” This is immaterial to the proposed power margin. In the zero-size limit the regular gauge is pure gauge away from the center, which misses the links and vertices at this spatial offset. Vanishing plaquette action there is consistent. The test does not supply a uniform interpolation, a bound on the typical conditional background, or a bound for all offsets, sizes, collective coordinates, Jacobians or connections to the continuum range.

**CHECKED by this reviewer (fixed h).** The symmetric second variation cost of spreading a bounded site twist over T rows is indeed \(O(\beta/T)\) per site. For a specified turn a first variation can survive. For instance a string of commuting nontrivial plaquette angles can have a nonzero derivative of the trace at every row. Summing first variations of angle \(O(1/T)\) can cost \(O(\beta)\) per site. One cannot deduce a deterministic two-sided \(O(\beta/T)\) from the ramp argument. There is a useful one-sided repair for individual endpoints in §6. It does not furnish a smooth family or estimates of the flux. One must also sum over affected sites. Even the per-site estimate times \((s/a)^3\) need not be small with s fixed physically. A few lattice spacings, a mesoscopic size and a fixed physical size are different regimes.

**CHECKED by this reviewer.** The model power for \(SU(N)\) is \(11N/3-6\) and positive for \(N\ge2\). That sign follows from the small-size resistance integral. A corresponding semiclassical statement for other simple Lie algebras would need the appropriately normalized basic instanton, beta coefficient and charges. No such conditional-law result for other groups is proved in I. In particular a statement about the scalar test in P cannot be inferred for them from this sign.


**CHECKED by this reviewer (guide correction).** G/ge_bug.py:22 and ge.py:22 differ in the sign of the link phase. The failed control is visible at G/ge_bug.log:15–19. The sign in ge.py is consistent with its negative-cross-product convention. My positive-cross-product computation gives the independent check recorded above.

## 6. UNCHECKED new diagnostics of this reviewer only

### 6.1 Endpoint twist cost

**PROVED in writing here, unchecked.** For *one* configuration at fixed cutoff and one desired temporal background, there is a change giving the desired h whose action is at most the original plus \(C\beta\sum_x 1_{\{H'_x\ne H_x\}}/T\). Here H and \(H'\) are the initial and desired ordered products in a common base frame. Hold the spatial variables fixed temporarily. Choose logarithms \(A_x\) of \(H'_x H_x^{-1}\) of norm at most \(2\pi\), zero for no change. Alter each temporal link by left multiplication by
\(\exp(t\,\operatorname{Ad}(P_{x,j}^{-1})A_x/T)\)
using its original prefix. The new product is \(\exp(t A_x)H_x\) by multiplying in order. The action derivative at zero is linear in all \(A_x\). For a nontrivial endpoint there are two oppositely directed logarithms on one axis in that norm range. Choose the one with nonpositive contribution at each x. The second derivative in absolute value is bounded by \(C\beta\sum_x|A_x|^2/T\) along the product geodesic by bounded-degree plaquette counting. Taylor's inequality gives the bound. A site gauge transformation now matches every temporal link exactly, with no action change, by the recursion of P:320.

**CHECKED by this reviewer as to scope, derivation unchecked.** The choices can jump with the field and the two-parameter family, and the link changes after gauge transformation can be extended in time. This one-sided bound says nothing about a Jacobian, derivatives of a family, or preserving the relevant tube. It would be incorrect to promote it to the needed joining estimate.

### 6.2 Why the projected data do not justify (I.3)

**PROVED in writing here, unchecked.** Here is a differential-form example isolating the missing uniformity. It is **not Wilson**. Even grant support in z itself. Keep a constant product cometric (fixed positive entries, e.g. ratio \(3/8\) in s versus z). Suppress a common \(a^2\) factor, which multiplies squared linear pairings and \(\beta Q\) on covectors by the same \(a^4\). Take z and a hidden y on circles of length one, \(a=1/T\), and \(-1\le s\le1\) with free scalar ends. Let
\[
 D_a(s)=C_a(s^2+a^2)^{7/6},\qquad
 v(-1)=0,\quad v'=J_a/D_a,\quad J_a=(\int_{-1}^1 D_a^{-1})^{-1}.
\]
Normalize D to probability. \(C_a\) stays between positive constants, \(J_a\asymp a^{4/3}\) by \(s=at\), and v converges away from zero to a unit step, with variance tending to \(1/4\). Fix a window \(|z|<r\) well inside a half circle. Give \((z,y)\) joint density
\[
 \rho_a=\varepsilon+(1-\varepsilon)c_a(y)g_a(z-y),\qquad
 \varepsilon=e^{-1/a}.
\]
Here \(c_a\) repeats a smooth nonnegative mean-one bump of period a supported in the central half of each cell. \(g_a\) is a fixed smooth nonnegative probability bump near zero averaged over translations in one interval of length a. Take its resulting support in \(|z-y|<r/8\) for small a. Integration over y gives exactly 1, since averaging the convolution over one period replaces \(c_a\) by its mean. The law \(D_a\rho_a\) has exactly the same size and center marginal and projected cometric as for an independent uniform y, and simultaneous shifts of z and y by a preserve it.

Take \(k(z)\) supported inside the window, one on \(|z|<r/2\), and \(b_a(y)\) one for \(|y|<r/8\), zero outside \(|y|<r/4\), changing only in gaps of \(c_a\) with derivative \(O(1/a)\). Use smooth cutoffs between zero and one. Then \(\int\rho_a k b_a\) stays bounded below by a positive constant (whole cells in the inner arc). Both derivative terms in \(\int\rho_a|\nabla(k b_a)|^2\) see only the \(\varepsilon\) part, hence this integral is \(O(\varepsilon/a^2)\). Take
\[
 u=k(z)b_a(y)\,\chi(s)\,ds/D_a(s)
\]
with fixed smooth \(\chi\) one near zero and zero near the ends. The pairing with dv stays bounded below since \(\int\chi v'\to1\). The squared divergence is bounded by a constant times \(\int(\chi')^2/D_a=O(1)\), and the squared curl is \(O(\varepsilon/(a^2 J_a))=o(1)\). Thus a **single** window has \(R_i(dv)/\beta\) bounded below. With independent y the product estimate holds by the same integration as in §2 (or by averaging u over y and Jensen). The slow hidden coordinate here lets a supported field cut off at very little cost. Marginal instanton powers, a gradient metric, discrete translation symmetry and even an order-one variance cannot by themselves decide between these behaviors. This example tests the inference, not the existence of any such mode in Yang–Mills.


### 6.3 Reading the free boundary condition

**PROVED in writing here, unchecked.** If “free” leaves *both* components unconstrained with just the formal interior divergence, (I.2) need not hold. In a strip \(0<s<L\), \(S_s=S_z=D=\chi=1\), take \(u=d[(s-L/2)k(z)]\) with k smooth compactly supported inside the window and of nonzero integral. The pairing is \(\int k\), curl zero and \(\beta Q=(L^3/12)\int(k'')^2\). Optimization along this line therefore gives work of order \(\beta/L^3\) as \(L\downarrow0\), whereas the proposed bound grows only as \(\beta/L\) at fixed r. This does not apply to the adjoint reading used in §2.

## 7. I.5–I.7 and I.9 (I:506–538,554–558)

**CHECKED by this reviewer.** The first bullet of I.5 as an implication is correct (§1). At the level of a product approximation with a fluctuating parity, fixed-h sector weights, projected orthogonal metric, true z support or a uniform correction, controlled end matching, and negligible competing contributions in the dual norm, the predicted obstruction has the right sign and the power margin described above. One loop supplies the size power, with the stated range. It does not supply those other hypotheses. In particular the model is **not a demonstrated faithful reduction even at leading order for the Wilson supremum**. A conclusion that the literal comparison should fail on the strength of this computation alone is unsupported. I.9's four requests are appropriate tests of this proposal, but the first two do not validate the last two.

**CHECKED by this reviewer.** The patch claim I:513–517 is too strong. A massless family of trial fields alone does not prove the bottom tends to *exactly* the chain threshold. One has to analyze projections or optimal splits and rule out lower modes. If T1–T2 held, the Rayleigh quotient of the whole-circle sum on the variance representative would tend to zero. P:274–294 would then force at least one patch bottom to be at most \(1-\cos(\pi/(m+1))+o(1)\), since any fixed excess on every patch forces a fixed full-circle bound. This uses no claim about an individual f or patch equality. For a uniform work-line constant the corrected lift in §10 would imply the weaker necessary \(K\ge(T_m-1)/3-o(1)\) in I:515, where \(T_m=1/(1-\cos(\pi/(m+1)))\). This already conflicts with \(K<(T_m-2)/5\). It is not a claim of divergence at fixed m. Without T1–T2 even that adverse use is unearned.

**CHECKED by this reviewer.** A smooth gauge-invariant parity construction would give an equivariant gradient and neutral Riesz field. P:241–245,409–438 require low Rayleigh quotient or actual offending work and appropriate support as specified there. Neither the support nor the offending scalar maximizer nor all these estimates are shown for the displayed \(f(z)d\psi\). In particular (22) is a necessary estimate on an optimizer, not a test which turns an arbitrary field into such an optimizer.

**CHECKED by this reviewer.** The no-repair list has different scopes.

* Varying fixed r and m would not help *if* the aggregate obstruction held at every such width. Restriction to circle-invariant scalar coefficients with strict slack is already covered by P:393–405 and I:390–391.
* \(dv\) is exact, and can arise from an invariant, reflection-even scalar when charge changes sign under reflection. But P's scalar arrays enter through \(B^* f\) in the work pairing. A general exact vector load is not such an array. Moreover the argument uses the full lower projection bound, which was derived with all scalar arrays, and a fixed h need not be fixed by reflection. No implication to tests restricted in these other ways was supplied. If a different test directly required the full-circle bound on this very Riesz field, T1–T2 would of course obstruct it.
* Open time changes both the topology and the finite-size argument. Charge can be transported through a boundary. A failed periodic comparison does not transfer by placing an unproved ansatz in the bulk. The other-group extension is likewise unestablished. I find no demonstrated single correction to S in I, and no proof that all the suggested changes must fail.

**CHECKED by this reviewer.** The limited spectral observation in I:535–538 is sound with an added error bound. For \(E=1_{[0,\lambda)}(A)\), \(0<\lambda\le1\), pairing P:309–318 and splitting spectrally bounds the separated covariance by
\[
 (1-\lambda/3)^k\|u_F\|_Q\|u_G\|_Q+
       \|E u_F\|_Q\|E u_G\|_Q.
\]
The localization argument uses the polynomial before spectral splitting. Vanishing of the second term in the required averages and ordered limits for the bounded marks would suffice with P's other premises at each fixed separation. Compare the distinct heat-bath observation in L/library/gap-solve29-astra62.md:333–368. There is **no** demonstration that this low weight is \(O(J)\). A small work quotient for \(u_v\) would put almost all of *its* normalized spectral weight below any fixed positive threshold, since the fraction above is at most the quotient divided by the threshold. For a different mark F with nonvanishing conditional covariance with v, (15) and Cauchy–Schwarz would then require overlap as well. For a shift-invariant v, a time difference has zero conditional covariance with v by applying P:320 to the product, but this does not remove an entire low subspace. No nonstationary physical signal has been shown to see the proposed obstruction.


## 8. Independent numerical checks of the guides

**CHECKED by this reviewer, floating point only.** Files below are in check-2566/. I used a separate reduction in guides.py. In coordinates whitened by the edge weights, let B here be the one-angle signed radial incidence at the nonpole vertices times square roots of edge weights divided by square roots of vertex weights. The mixed radial/angle terms from divergence at these vertices cancel those from the faces. The diagonal blocks are the angular second difference (times \(S_z/h_z^2\)) plus \(B^\top B\) for radial edges or \(BB^\top\) for angular edges. For each pole add the square of the sum of incident radial fluxes divided by its mass. This is a rank-one term **coupling arbitrarily distant time rows**. The model is not an instance of the nearest-neighbor premise of P:192–196,276. Omitting this term would change the test. I diagonalized full-circle translations by one cell using Fourier blocks and factored the sum of the embedded inverses. I used a separate radial solve for the works and checked selected G-E points using the open transports.

**CHECKED by this reviewer.** guides.log:2–12 (spectra only) and work.log:2–6 reproduce G-C and G-D's reported spectral trends and G-D ratios to the stated numerical accuracy up to last-digit rounding. For example the finest G-D case gives about \(0.000360\), \(1.00087\) and \(0.99952\). The first calculation of the ratios in guides.log:8–12 is **discarded**. I multiplied the inverse squared length of the unnormalized drop by \(S_s h_z\) instead of dividing by it. Since that squared length is \(\sum rr/(S_s h_z)\), the correction is fixed by the definitions. I re-ran just those ratios (work.log). I used the author's logs for the whole-circle residuals. No numerical result here is a proof step.

## 9. I.8 source audit (I:540–552)

**CITED and CHECKED by this reviewer** against the staged texts. Paths in the table are under `_section-I-refs/`. The scope of each attribution matters.

| Source | What the cited evidence supports |
|---|---|
| Lüscher, flow/text.txt:306–310,498–526,534–548,557–598 | SU(3) Wilson ensembles, a smoothness criterion after flow. The \(a^6\) weight is a **suggestion**. The author explicitly says the asymptotics cannot be safely determined from the data. It is not a measured law of bare critical configurations. |
| Lüscher–Schaefer, open/text.txt:401–451 | Suppressed sector transitions on periodic lattices and the breakdown of perturbative simulation-time scaling discussed for a specified stochastic molecular dynamics algorithm. Open boundaries allow continuous transport of charge. No estimate for a supported one-form. |
| McGlynn–Mawhinney, diff/text.txt:96–109,475–497,595–645,650–671 | Empirical diffusion and decay of charge correlations for pure SU(3), DBW2, HMC, specified trajectory scaling. The paper emphasizes the dependence on the algorithm. These are **not** the two spectral numbers in N(b). A diffusion fit for one scalar does not measure the least energy of arbitrary window forms. |
| Schaefer–Sommer–Virotta, csd/text.txt:16–24,875–893,1172–1193 | Effective exponent near 5 for a squared charge and much weaker coupling of the simulated loops to slow modes. Even the functional form is unresolved there. No estimate for P's low spectral weights. |
| Münster–Kamp, size/text.txt:48–80,270–275,368–390,479–491 | Equations (2)–(5) give the one-loop small-size input. Equation (29) is the **one-dimensional** example. Use (46) for their higher-dimensional model and the SU(2) choice on lines 490–491. The paper itself flags loss of the semiclassical expansion at large sizes. |
| Bietenholz et al., fixedq/text.txt:827–849,864–892,2021–2029 | The introductory slowdown sentence summarizes earlier four-dimensional studies. Their own SU(2) section uses cooling and heat bath at one beta. It does not show a two-algorithm SU(2) scaling law. Their reference [34] is the Schaefer et al. paper above. |

**CHECKED by this reviewer, numerical only.** Reading the periodic columns of diff/text.txt:607–639, \(1/[a^2(D/a^2)\tau_{\rm tunn}]\) at 1 fm gives approximately 13.89, 6.85, 2.83, 1.26, 0.368. guides.log:27 reproduces the weighted log fit slope about 5.01 and residual statistic 15.70 for three degrees of freedom using the error prescription in L/ym4d-plan-2564/check-2565/scripts/numbers.py:15–22 (diagonal errors, no covariance). This checks the arithmetic and direction, not a Wilson power or an identification of times. All six citations together motivate testing the mechanism. None establishes T1 or T2 with P's h and Q.


## 10. I.10, optional remarks (I:560–570)

**CHECKED by this reviewer, N1. Repair the matrix, keep the formula.** Its off-diagonal must read \(\sqrt{2}\,K\), **outside** the radical for K. With the printed \(\sqrt{2K}\) its determinant is \(2K^2-K\) instead of K. Here is an independent verification of the claimed sufficient cost, using only P's cleared estimates. Work on a patch, in Q norm throughout. Split \(\phi=n+x\) orthogonally into the kernel N of B and its orthogonal complement. Let \(W_i=U_i\cap N\), \(X^2=\sum\|P_{W_i}\phi\|^2\), \(Y^2=\sum\|(P_i-P_{W_i})\phi\|^2\). Thus \(X^2+Y^2=\sum\|P_i\phi\|^2\). By splitting n into assigned rows by (8), pairing the pieces with n and applying Cauchy–Schwarz,
\(\|n\|^2\le(1+\epsilon_a)X^2\).
The work line on this patch gives \(\|x\|^2\le K\sum\|P_i x\|^2\) by density of the range of the Q-adjoint in \(N^\perp\). Since \(P_{W_i}x=0\) and \(\sum\|P_i n\|^2\le2\|n\|^2\) by the two parities,
\[
 \|\phi\|^2\le(1+\epsilon_a)X^2+
       K\big(Y+\sqrt{2(1+\epsilon_a)}X\big)^2 .
\]
The limiting matrix has trace \(1+3K\), determinant K. Its larger eigenvalue is exactly the D(K) of I:562–563. The trace bound follows too. The smaller eigenvalue is below 1 for \(K>0\) by evaluating the polynomial at 1. Hence \(D(K)<T_m\) iff \(T_m(T_m-1)>(3T_m-1)K\). The decimal values in I are consistent with rounding (guides.log:22–26). Use the exact inequality for slack. At \(m=4,\ T_m=3+\sqrt5>4>2+\sqrt3=D(1)\), so this **optional sufficient test** is nonempty. It changes neither the literal first line nor the scope of H(ii)'s verdict for the two older costs. It does not exhibit any working K.

**CHECKED by this reviewer, N2.** I:30–53,376–382 supply the argument and the stated constant \(2l/\beta-20+2/\beta\) for defining SU(2), at disjoint loop size. The normalization in the new remark is consistent. Specifically the two loop variations normal to their imaginary-part plane give the sum of squared projections on the in-plane perpendiculars divided by \(\sin^2\theta\) or larger, since the two imaginary lengths are at most one. The least factor is \(1/(1+|\cos\theta|)\). Each loop has \(4l\) independent isometric slots, giving \(2l\) before division by \(\beta\). These are cross-link ordinary derivatives. Differentiation of the constraint is local off the parallel/null set, null by Haar absolute continuity. With the sphere Ricci term and the plaquette Hessian bound in I:35–38 this gives the stated constant. No new check of the rest of A–H or use of their other new remarks is intended.

**CHECKED by this reviewer, N3.** For deterministic coefficients on the open rotor chain, changing variables to the first angle and the successive increments gives independent tilted increments. The constant one-form is closed, its weighted divergence is \(\beta\sum_k(f_{k+1}-f_k)\sin(t_{k+1}-t_k)\), up to a common orientation sign. The sines are centered. Thus the displayed energy is exact and the compression to deterministic fields gives the massless chain on an interior Dirichlet patch. There is a scalar gap at each fixed finite stage by compactness and connectedness. The all-constant rotation gives a global harmonic form. The claim of *exact* threshold for **all** vector loads does not follow and is false in general (see §11). The restricted calculation is useful as a control. This is outside P's SU(2) setting, and the Abelian B is zero.

**CHECKED by this reviewer, N4.** A fixed unit left or right invariant covector on a unit quaternion sphere contributes \(4/\beta\) to Q through d alone, by \(d\theta(X,Y)=-\theta([X,Y])\) in the invariant frame and one copy of each pair. On the product the same lower bound per squared norm survives every deterministic linear smearing of these frames by orthogonality of the link two-forms. The divergence term is extra. This verifies the order for the structure contribution. The smaller smeared cost stated in I is not the normalized cost of such a linear combination. A nonlinear collective frame needs a definition and a computation including all derivatives and normalization. The longitudinal conclusion is not established by this remark.

**CHECKED by this reviewer, N5.** Sets of h of vanishing probability in the specified ordered limits cannot alone obstruct S. Item 3 of I.4 does not make a claim about arbitrary conditional responses valid on typical or exceptional sets. Rarity has to be proved for the event in question.


## 11. UNCHECKED new diagnostic for N3

**PROVED in writing here, unchecked.** Take an interior patch in a longer open chain with one step between pins, so each open window has just its own pin. This tests the all-vector wording, not a continuum limit. On fields supported on the patch the form is positive definite. In fact a zero must be closed and coclosed, hence smooth by full ellipticity, and its coefficients are independent of exterior variables by the mixed closedness equations. Varying the exterior neighbor angle in the divergence forces the endpoint coefficient to vanish. Repeat from that end. As in P:198–200 compactness gives coercivity. This works for individual windows as well.

For the direct sum of these singletons write \(Q_{\rm diag}(w)=\sum_j Q(w_j)\). The patch projection bottom equals \(\inf Q(w)/Q_{\rm diag}(w)\) by the invertible addition map (squared bottom singular value in either order). The deterministic sine vector b of P:164–169 gives quotient \(1-c\), \(c=\cos(\pi/(m+1))\). If this were the infimum, \(Q(b,u)-(1-c)Q_{\rm diag}(b,u)\) would be zero for every variation. By the flat Bochner formula the bilinear pairing against b uses just the edge Hessians, each \(\cos(t_{j+1}-t_j)\) times the product of increments. At the first pin, with \(b_0=0,\ b_2=2cb_1\), the residual coefficient is
\[
 cb_1\big(\cos(t_1-t_0)-\cos(t_2-t_1)\big).
\]
It is nonzero in \(L^2\) by full support. Vary that pin by the negative residual. The first variation is strictly negative for \(m\ge 2\), so the bottom is strictly **below** the deterministic threshold. All square-integrable vector loads test this bottom by density of their Riesz fields (annihilator zero). Allowing the adapted coefficients changes the comparison even here. There is no inference against S.


## 12. Execution and kernel scope

**CHECKED by this reviewer.** I worked alone in the staged folder. The source hashes at the start and after the substantive checks agreed. The only outputs are check.md and check-2566/ (Arithmetic.lean, preflight.js, preflight.tsv, arithmetic-1.log, guides.py, guides.log, work.log, nice.log, probe.log). No fetch, outside thread, earlier unchecked checker argument as an input, base replay, second check of A–H, git change to the staged sources, commit, push, post, dispatch or registry edit. I used 0's verdict at its stated scope. I read the A.2/A.3 material identified by I.10 for those new remarks only. I did not run the 2565 scripts as programs or repeat checks of their unrelated receipts. One overbroad record read included a truncated historical yardstick line, unused here. The rules and rows used were available in full.

**CHECKED by this reviewer.** Priority adjustment via nice was denied on probes (nice.log, probe.log). The environment already ran at nice 10. The numerical script verifies that it is niced and checks OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and VECLIB_MAXIMUM_THREADS all set to one. Both logs show nice 10, maximum resident use below 180 MB. A separate wrapped process-list probe exited 126. No failed probe was used to clear the Lean job. One successful standalone process inventory and memory_pressure preflight (preflight.js, preflight.tsv:1) gave 680 rows, zero Lean matches and 70 percent free. In check-2566/ I used `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Arithmetic.lean`, exit 0. The two I-specific theorem statements and proofs from L/ym4d-plan-2564/check-2565/Check2565.lean:15–17,23–24 are included with individual axiom prints. The others check cleared integer constants and polynomial identities for the slope, projected lengths, work coefficient, powers, corrected and printed matrices, margin, \(m=4\) comparison and rotor residual. No numerical experiment, analytic inequality, gauge geometry, concentration, instanton approximation or limit passage is delegated to this arithmetic. Verbatim arithmetic-1.log follows.

```text
'Check2565.lift_discriminant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2565.power_count' does not depend on any axioms
'Row2566.slope' does not depend on any axioms
'Row2566.length_and_work' does not depend on any axioms
'Row2566.ultraviolet' does not depend on any axioms
'Row2566.quadratic' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2566.printed_matrix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2566.margins' depends on axioms: [propext, Classical.choice, Quot.sound]
'Row2566.four' does not depend on any axioms
'Row2566.rotor' depends on axioms: [propext, Classical.choice, Quot.sound]
```


## 13. Disposition under PLAN §3

**CHECKED by this reviewer. Decision on I.** I:418–570 does **not** pass as an adverse test against the literal S. The smallest useful statement to decide for this mechanism is relative. For a proposed smooth parity interpolation \(v=v_{a,P,h}\) with positive conditional variance put
\[
 \eta_r(h)=\frac{\sum_i R_i(dv)}
                   {\beta\,\operatorname{Var}_h v}.
 \tag{C}
\]
The entire numerator must be bounded **above**. The denominator is exactly the whole-circle work. One can equivalently use the bounded functional \(\langle v,\delta_h u\rangle\) for \(L^2\) data by P:298–307. This observation does not supply a small estimate. The central question is whether individual windows can carry an appreciable fraction of the global divergence response. It is not answered by the unconditioned tunneling rate, a dominant action, the charge autocorrelation time or the sign of \(b-6\).

**PROVED (scope of the one missing statement).** It would suffice to prove the following single Wilson statement on the family under test. For every fixed r there is \(p_r>0\) such that for every \(\epsilon>0\)
\[
 \limsup_{P\to\infty}\limsup_{a\to0}
 \Pr_h\{\operatorname{Var}_h v>0,\ \eta_r(h)<\epsilon\}\ \ge p_r
\]
along P's ordered refinements, with measurable witnesses (the displayed v, or another specified family). Indeed take \(\epsilon<\lambda_*(m,K)\) for any candidate and apply §1. This is a scalar-function obstruction to the projection bound. No need to realize dv as P's scalar conjugation load. T1 and T2 as written together are a stronger sufficient route. Neither alone is the single remaining theorem on the data given. Even a small variance can be divided out if it is nonzero. A **single finding removing this obstruction** would be a fixed width at which the proposed family always recovers a positive fraction in (C) on sets of h of probability tending to one, uniformly when the variance is positive. A matching window test function with such a lower bound would do. Freezing the conditional parity would already remove I's particular order-one T1 argument. Mere decay of the variance without a relative comparison need not remove the normalized version. Losing this witness does not prove S.

**ARGUED (evidence levels).**

1. **PROVED or CHECKED here.** Lemma N, its two inequalities with the stated normalizations, the fixed-model bound, and the conditional exclusion of both cleared strict passes. A product neck with positive masses on both sides, the indicated metric and diverging resistance can have the requisite separation. None of this is a counterexample on the specified Wilson law.
2. **ARGUED semiclassically.** The SU(2) size power, the projected-coordinate calculation, and a possible power margin for joining are mutually consistent under §§5.1–5.3's assumptions. Fluctuation of parity is plausible with the additional sector-population and regularity assumptions in §4. In an isolated, effectively product neck with a uniform correction in the work norm the obstruction would be real. The conclusion for the actual law is a conjecture, including at the level of a prediction based just on one loop. The needed control of other fields is not a computed subleading correction.
3. **CHECKED as unsupported.** The blanket conditional expectation claim is false. The actual T1 lower bound, T2 upper bound, identification of the end conductance, exact limiting patch value, \(O(J)\) visibility to physical marks and robustness list are not established. No evidence here turns a loss of this auxiliary comparison into a loss of the physical mass gap. A positive gap in the vacuum sector need not control every adapted, possibly unphysical form at the cutoff.

**CITED and ARGUED (action for the lead).** P:114–124,144–152, I:373–416, L/FINISH.md:69–71,2672–2674. The lead's temporary hold was for this one check. **Release the literal S run now under §3(5)**, with check 0's clearance, then C as specified, even for an open answer. The run can prove **or break** S. For the literal first line and the previously cleared (12) use \(K\ge1,\ m\ge5\), with all loads or the cleared treatment of the complement. No direction or compulsory challenge from the instanton proposal. In particular the suggestion at I:405–406 must not become a requirement. The independently checked N1 algebra does not require changing this brief. Section I neither resolves the target nor supplies a checked adverse conflict, duplicate, debit, changed operative test or rival physical estimate. This is not K1, a defect in P, a repair allocation, or a new §3(6) trigger. The new arguments labeled unchecked in this report are not inputs for stopping or steering. No second check of a confirmation is requested.

**CITED and ARGUED (other branches).** If an exact-scope obstruction such as (C) is proved and cleared for use, hold the proof attempt, decide anew under §3(6), record test, revision, evidence and exact reach under rule 14, and classify K1 only for the refuted comparison in its proved class. No R to repair a false assertion. A genuinely changed operative adverse test or other §3(6) trigger also goes to decision. If such a test falls, redo its actual rejections in registry order as specified, without inferring completeness from L/library/test-registry.md:67–77. I itself had rejected nothing (FINISH:2673–2674). If the witness fails or remains open, use the current S branch. A successful S would still need C and decision on the conditional path. Only the precise K2/K3 or eligible K4 branch of P:150 can earn the single repair. P's finite input, lift, threshold, interval lemma, charged complement and conditional implication including the optional pin comparison survive either outcome. A refutation would remove the sufficient premise on that family, not disprove the implication or the physics. The matched family, limits, reflected approximation, selected phase, stress identification, detector, vacuum and nontriviality requirements in I:295–329 and P:324–367 retain their stated status. No base or other-group question, band endpoint or Clay conclusion has been settled by this check.

RESULT: PROVED/CHECKED by this reviewer — Lemma N and its two inequalities, (I.2) with the adjoint boundary conditions, and exclusion of (S) conditional on the common-set variance/work separation. FAILED — I.4's universal fixed-h inference and the reduction of the all-field Wilson work to the neck. First unproved physical assertion is that only this neck matters. First missing input to the contradiction is a specified parity interpolation with surviving conditional variance (T1). Even granting it, the window upper bound (T2) remains open. Release the literal S run under §3(5), with no steering by I, no repair and no gap claim.
