# M · Escape of the curl stress reading

**My proposed prompt for David Brydges** (my choice of expert and my wording)

> Build a compactness test around the worst scale of the selected Wilson stress spectrum. Keep the normalized measure and the constraints that survive rescaling. Testing one guessed wait misses delayed recovery, a single crossing needs an independently proved stopping level, perturbation theory loses control at crossover, and positivity admits radiative tails. Determine which limiting spectra obstruct escape, then use a Wilson identity or estimate to exclude them. Give a quantitative interval of escape wherever the estimates close.

**ARGUED · Question.** Keep the Clay existence and gap goal. Ask first whether a finite positive excess can be maximal over its whole dyadic future in a limit of rescaled readings. A one-time dip does not decide this. Every window matters here because there is no paid stopping threshold. Keep the phase, the stress and the theory fixed throughout. No purchase, account or external post is needed for the work here.

**OPEN · M on Wilson.** For \(d(t)=\log(C(t)/C(2t))\) and every \(10\log2<l<L<\infty\), the target is some integer \(n\ge1\) and \(\delta>0\) such that
\[
  l\le d(t)\le L\quad\Longrightarrow\quad
  \max_{1\le j\le n}\big[d(2^j t)-d(t)\big]\ge\delta
  \qquad(t>0).
\]
**PROVED · new written results, conditional on the specified inputs, awaiting review.** Equation (8) is sharp for two spatial measurements. Equation (9) gives wait one on a nonempty region of those two readings. It does not establish an occupied Wilson window in d alone. Equations (11)–(12) describe an obstructing limit. Equations (13)–(17) give an equivalent all-window test in positive SU(2) link contributions with an ordinary polynomial degree bound. Equation (19) quantifies how concentrated they could be in a trap. The missing direction is the physical lower bound in §6.

## Predeclared falsifier

**ARGUED · Design, before numerical tests.** Write \(e=d-10\log 2\). Try a radiative component plus a massive component, attenuate the radiative weight to \(10^{-8}\), then lift the soft edge slightly. Also test the same readings viewed as averages of phases. Use the scalar guide \(t^{10}C(t)=a\exp(-bt)+\exp(-t)\), with \((a,b)=(1,0),(10^{-8},0),(10^{-8},10^{-6}),(0,0)\). Scan \(t=2^{k/32}\) from \(2^{-16}\) to \(2^6\), and at the largest sampled excess test future doublings through 32. Direction of success is **up**, strictly above the starting excess. A positive hump followed by no sampled improvement flags a candidate against an inference from positivity. Require a rigorous bound on the *entire* future for a counterexample, and a verified selected Wilson realization for disproof of M. A delayed recovery in the lifted example counts against any proposed universal short wait. A mixture cannot establish a pure-phase result. Numerical values have no proof role.

**CHECKED · by this author, numerical guide only.** [Script](ym4d-M-2543/falsify.py), [full log](ym4d-M-2543/falsify.log). From the grid maximum, the best subsequent gain through doubling 32 and first strict gain were as follows.

| \(a,b\) | grid time | excess | best gain | first |
|---|---:|---:|---:|---:|
| \(1,0\) | 0.87813 | 0.18822 | −0.05831 | none |
| \(10^{-8},0\) | 9.3098 | 8.51237 | −7.91374 | none |
| \(10^{-8},10^{-6}\) | 9.3098 | 8.51238 | 39976.77 | 20 |
| \(0,0\) | 64 | 64 | 274877906880 | 1 |

**PROVED · guide family.** These C's are positive Laplace readings, since \(t^{-10}\) comes from the density proportional to \(E^9\) and multiplication by an exponential translates the measure. For \(a>0,b=0\), Y strictly decreases to a positive limit, so e is positive, continuous and tends to zero at both ends. It has an attained positive maximum. Every window containing it fails for every wait. For \(0<b<1\) the lower edge is b and \(d(t)\ge bt\), so a fixed finite window above \(d_*\) is visited only in a compact time interval. One sufficiently large doubling index works for all visits. For any prescribed finite wait and the same starting time at the maximum for \(b=0\), continuity in b makes the best gain at most any prescribed positive tolerance for all sufficiently small b. This last assertion has the order of quantifiers of a test against *family-uniform constants*. For \(a=0\), \(e(t)=t\). Selection of either summand separately is different from using the sum. No Wilson realization is claimed for the guide.

## Physical inputs and scope

**ARGUED · target.** The short Clay paraphrase needs identification of the theory. For each compact connected group with nonabelian simple Lie algebra, require one nontrivial pure four-dimensional theory, the Wightman properties or reconstruction to them, unique vacuum and cyclic joint local gauge-invariant fields identified with the curvature and covariant-derivative polynomials up to justified mixing. Require Yang–Mills short-distance matching including stress and operator products, and a strictly positive finite lower edge on the orthogonal complement of the vacuum in that theory. An isolated first particle and a common gap over groups are unnecessary. The lane asks for the matching at each finite order. **CITED** LANE/GOAL.md:22–24 and library/cmtev-contract-r8.md:61–104. The window question is meaningful. In fact a gap implies every requested window, so there is no extra necessary condition in demanding all of them. The risk in using it as a *method* is the extra work over one crossing if an independently paid stopping level becomes available.

**CITED · notation and hypotheses.** LANE is `.claude/science/physics-loops/ym4d-hard-route-20261030` (staged fc70cb538 with the additions in BRIEF.txt:34–39). Bare note names below are in LANE/library. P is next-plan-2533-astra63.md, P0 its -check.md, HN is plan-2533-H-astra63.md. N is `_releases/OpenAI-YM-20261104/lean/YangMills`, extension .lean. Assume the November declarations. No base replay. Fix one simple matrix group, one Wilson.Construction and MatchedRun, one increasing sequence of periods, its returned refinement and the selected character of its own hierarchy. All estimates that use these inputs hold for any such choice. There is no varying phase or selection of a new theory at an extremal scale. See N/Geometry:16–45, PerturbativeMatching:17–53, Existence:20–37, CorrelationHierarchy:24–49,117–152,177–197, StressTensor:57–91, VacuumReconstruction:35–104. In defining SU(2) the law is product Haar weighted by \(\exp[-\beta\sum_p(1-\mathrm{Re\,tr}\,U_p/2)]\), one orientation per geometric plaquette, on the matched trajectory (N/WilsonLattice:20–57, LatticeFields:49–83, CutoffTrajectory:28–39).

**CHECKED · Opus 5.6 in row 2536, P0:25–35,54–75,99–101,319–338, on P:29–50,72–131.** Time 0 is the last axis in N. The continued mixed component is \(iT^E_{0j}\). Thus for \(W_{ij}=\partial_iT_{0j}-\partial_jT_{0i}\) the positive reading is the negative Euclidean sum. With \(s=m^2>0,\ E=\sqrt{s+|p|^2}\),
\[
 C(t)=\int e^{-tE}\,d\nu,\qquad
 d\nu=s\,d\rho_2(s)\,|p|^4\,d^3p/(2E),\qquad
 t^{10}C(t)\longrightarrow Y_0>0\quad(t\downarrow0).                 \tag{1}
\]
Here \(\rho_2\ge0\). The curl sees transverse rest shear. The scalar and null longitudinal terms drop out. The short-distance assertion uses the marked stress jets (N/ScalingLimits:94–114). Thus \(d(0+)=d_*=10h,\ h=\log2\), and \(d>6h\) by scaling \(p\mapsto z/t\) in (1). We use \(d(t)/t\downarrow m_W=\inf\operatorname{supp}\nu_E\), where the subscript denotes the energy pushforward. This also follows since \(-(\log C)'\) is the decreasing tilted mean with limit the lower edge (bound C from below by any positive mass just above the edge, from above using the value at time 1, and take averages). All derivatives at positive times are justified by exponential domination at half the time.

**CHECKED · scope of consumer.** By HN:327–363, (23), checked by Opus 5.5 in row 2542 per BRIEF.txt:36, \(m_W/2\le m_{\rm phys}\le m_W\). This uses locality, positive energy, rotations implemented by the same stress on all letters, boosts and cyclicity. It does not assume the curl vectors span the Hilbert space. P:55–106 and P0:54–68 give H (summability of the level suprema of \(\log[C(t)C(3t)/C(2t)^2]/d(t)\)) iff d is bounded or there is a gap. In particular entry and M force unbounded d by iterating strict gains of fixed size in one window at a time, so with H they imply a full gap. Conversely a gap gives all three. HN:112–162 gives a conditional stopping level, with no supplied number. Neither J nor H is used as paid here (BRIEF.txt:35–37).


## 1 · Two spatial averages on one Wilson cut

**PROVED · under (1) and the checked cut realization.** The following experiment gives a useful pair of local data. Make the three-component prediction \(p\) of the curl at height \(t/2\), and \(p_x\) of its spatial translate by x, on the *same* two opposite time rows. Translate the central mark only. Normalize the real part of the inner product by the squared norm at zero and call the physical answer \(P_t(x)\). Define \(R=\sqrt3\,t\). Take two averages over \(|x|\le R\), normalized to have mass one, with densities respectively proportional to \(1-|x|^2/R^2\) and 1. Call the results \(D_t\) and \(U_t\). Then
\[
  \boxed{\quad D_t=\frac{C(2t)}{C(t)},\qquad
    U_t=D_t\left(1-\frac{3}{20}g(2t)\right),\qquad
    g(v)=-v C'(v)/C(v).\quad}                                      \tag{2}
\]
In particular a small *upper* bound on \(U_t\) is useful. One must allow negative spatial inner products.

**CITED and PROVED · Wilson meaning.** Use the cut construction of P:108–120, P0:70–73 and plan-2524-D-astra63.md:226–249. The spatial extension is HN:185–196,239–249, checked for (14)–(22) as specified in BRIEF.txt:36. Here are details to specify the limits. At finite stage take the conditional expectation of the mark times the same remote selecting train given the spatial links on the two rows. Use real central spatial differences at fixed physical displacement of the tokens for \(iT^E_{0j}\). The conditional pairing is the ordinary reflected word. Indeed the two open halves are independent given the tangential links, since no plaquette contains off-cut links in both halves. Reflection conjugates the marked word on the other half by Haar invariance, the action and token reflection. Use exact mirrors and round consistently. The common train has a polynomial signature in the separated words. Its squared modulus weights the phase integral. Choose these normalized squares converging weakly to the point mass at the selected character by approximating square roots of continuous bumps in the self-adjoint separating algebra, using full support. The translated marks change only the central word. See N/FiniteVolume:33–42, Existence:20–35, LatticeFields:55–83, Phases:13–48 and CorrelationHierarchy:117–134.

Thus mesh at fixed period, period on the refinement, train spacing, localization, then the physical difference limit give
\[
 P_t(x)=\int \cos(p\cdot x)e^{-tE}\,d\nu/C(t).
\]
Use finite spatial lists first, then quadrature, at fixed physical t. No derivative of a finite-volume convergence estimate, continuum conditional law, or simultaneous change of mesh and physical time is needed. The Cauchy–Schwarz bound is \(|P_t(x)|\le1\) in the limit. The selection is also inside the normalizing squared norm.

**PROVED · derivation of (2).** In fact write \(D(r),U(r)\) for the same two averages of \(P_t\) at any radius r. The first spatial averaging law is the projection onto three coordinates of uniform direction at radius r in seven dimensions. Indeed the first three and last four squared lengths of independent standard Gaussian coordinates have densities proportional to \(y^{3/2-1}e^{-y/2}\) and \(y^{4/2-1}e^{-y/2}\), by polar integration. Changing to their sum and fraction gives fraction density proportional to \(z^{1/2}(1-z)\). The first direction is uniform, giving the claimed ball density. In (1) the radial power of \(|p|\) is six. Consequently this first average is exactly the spatial Fourier integral in seven dimensions with multiplier \(e^{-tE}/(2E)\), divided by the same integral at zero, with the common mass weights. In this comparison the sphere area factor is independent of mass.

For clarity, the Gaussian representation is
\[
  \frac{e^{-tE}}{2E}=\frac1{2\sqrt\pi}
    \int_0^\infty z^{-1/2} e^{-z E^2-t^2/(4z)}\,dz .
\]
The integral solves \(I''=E^2 I\) for \(t>0\) by integration by parts in z, decays at infinity and at zero is \(\sqrt\pi/E\). The spatial Gaussian transform supplies \(e^{-r^2/(4z)}\). Absolute integration is bounded by the zero-displacement integral. Hence
\[
  D(r)=C(\sqrt{t^2+r^2})/C(t),\qquad U(r)=D(r)+rD'(r)/5.             \tag{3}
\]
For the second identity differentiate \(r^5D(r)\), proportional to \(\int_0^r y^2(r^2-y^2)P_t(y)\,dy\), in radial notation, and fix the constant at \(P=1\). Substitution gives (2). The second comparison alone is an ordinary unweighted ball average. In particular an estimate of either sign on *each* spatial pair is unnecessary.

## 2 · Optimal one-step bound from those data

**PROVED · reduction to a one-variable curve.** Put \(a=1/D_t=e^{d(t)}\), \(G=g(2t)\). Define
\[
 K(u,x)=\frac12\int_0^\infty v^2 e^{-uv-x/(4v)}\,dv,\qquad x=t^2s,\quad u>0.
\]
Up to a constant, \(C(t\sqrt u)=t^{-6}\int s K(u,t^2s)\,d\rho_2(s)\), by the same seven-dimensional Gaussian integration with \(v=t^2/(4z)\). In particular \(K(u,0)=u^{-3}\). Use probability proportional to \(s K(4,t^2s)\,d\rho_2(s)\). For one mass put
\[
 y(x)=-8K_u(4,x)/K(4,x),\quad A(y(x))=K(1,x)/K(4,x),\quad
 B(y(x))=K(16,x)/K(4,x).
\]
Then, with expectation over that probability,
\[
                 \mathbb E y=G,\qquad \mathbb E A=a,\qquad
                 \mathbb E B=C(4t)/C(2t)=:b.                       \tag{4}
\]
These A and b are local to this report and differ from the angle and slope in HN. The endpoint \(y=6\) is the limiting orbit \(x=0\). It has \(A_0=64,\ B_0=1/64\). It is **not** Maxwell, which mixes a continuum of masses.

**PROVED · signs needed for the extremum.** As x increases, y increases strictly from 6 to infinity. A increases strictly, B decreases strictly, both are strictly convex as functions of y, and \(A(y)/y\to\infty,\ B(y)\to0\). For increasing y rows the determinant of the four columns
\[
                               1,\quad y,\quad A,\quad B             \tag{5}
\]
is strictly negative. The sign persists when two adjoining positive-mass rows coalesce with the second replaced by its derivative in y.

Here are proofs of all the signs. For increasing x rows and increasing u columns of size k, the determinant of K has sign \((-1)^{k(k-1)/2}\). Expand the determinant of the integrals and permute the integration variables to restrict to \(v_1<\dots<v_k\). The integrand is the product of the determinants of \(e^{-x_i/(4v_j)}\) and \(e^{-v_i u_j}\), times \(\prod_i (v_i^2/2)\). The first is positive and the second has the stated sign. For \(e^{pq}\) with both arguments increasing the determinant is positive. A combination of k exponentials with distinct exponents has at most \(k-1\) zeros counting multiplicities unless identically zero, by dividing by the first exponential, differentiating and using Rolle inductively. Their independence follows by the same induction. Thus the determinant never vanishes, including derivative rows from repeated arguments, and coalescing the evaluation points gives the positive Vandermonde sign via Taylor expansion. Transpose for derivative columns. Reversing the u order gives the second sign, or take ordered difference quotients before reversal. In the integral formula one can coalesce a pair of x rows at a positive x and independently a pair of u columns, since these derivatives act on separate determinants. Exponential decay controls infinity and derivatives in positive x at the lower endpoint. For an undifferentiated \(x=0\) row the factor \(v^2\) suffices at zero.

Divide each row by \(K(4,x)>0\). Use the u columns \(4,\partial_4,1,16\), with the second multiplied by \(-8\). For derivative rows division only adds a multiple of the preceding row besides positive scaling. The first two columns give \(y'>0\), and the pairs \(4,1\) and \(4,16\) give the A and B monotonicities. The triples \(4,\partial_4,1\) and \(4,\partial_4,16\) with the stated multiplier give positive determinants, proving strict convexity. The four give (5). The limits follow also from the orbit energy density at physical time w, proportional to \((E^2-m^2)^{5/2}e^{-wE}\,dE,\ E>m\). With \(z=w(E-m)\) integrate the derivative of \(z^{7/2}(z+2wm)^{5/2}e^{-z}\). The orbit slope \(g_m(w)\) satisfies
\[
         wm+\tfrac72\le g_m(w)=wm+\tfrac72+
            \tfrac52\,\mathbb E[z/(z+2wm)]\le wm+6.               \tag{6}
\]
Integrate in \(dw/w\) for the growth of A and decay of B. This proves the claims without numerical Bessel evaluation.


**PROVED · optimal bound.** Let \(y_a=A^{-1}(a)\). Jensen gives \(6<G\le y_a\). Set
\[
   D_A(k)=\frac{A(k)-64}{k-6},\qquad
   D_A(k)=\frac{a-64}{G-6},\qquad q=\frac{G-6}{k-6}.              \tag{7}
\]
Here the second equation defines \(k\in[y_a,\infty)\), uniquely since the chord slope strictly increases to infinity. In particular \(0<q\le1\) and \(q=(a-64)/(A(k)-64)\). Then
\[
 \boxed{\quad B(G)\ \le\ b\ \le\ \Psi(a,G)
             :=(1-q)/64+qB(k).\quad}                               \tag{8}
\]
For the lower bound use Jensen. For the upper, interpolate B by \(p(y)=c_0+c_1 y+c_2 A(y)\) at 6 and k, with \(p'(k)=B'(k)\). The positive three-column determinant gives unique coefficients. In (5) take rows \(6,k,\partial_k,y\) (the derivative row follows the value row). For \(6<y<k\) moving that last row to second position requires two transpositions. The determinant therefore remains negative on both sides of k. Subtract the interpolant in the last column and expand. The positive minor gives \(B(y)<p(y)\) off the two contacts. The probability \((1-q)\delta_6+q\delta_k\) has the prescribed two moments and integrates p to \(\Psi\). Every feasible law integrates p to the same value. This proves the upper inequality including arbitrarily small soft admixtures.

**PROVED · sharpness and both directions.** At \(G=y_a\) strict convexity forces the single orbit. At \(6<G<y_a\) replace 6 by \(y_0\) slightly above 6 and below G. There is a unique \(k'>G\) with chord from \(y_0\) to \(k'\) taking height a at G, since its value increases continuously from \(A(G)<a\) to infinity. The solution tends to k by strict bracketing on both sides. This proves approachability of the upper bound with positive masses. Conversely, for large right endpoint \(Y\) use a chord with left endpoint below G approaching G. Indeed for any fixed left endpoint below G its height at G tends to infinity, whereas it equals \(A(G)\) for left endpoint G. All such solutions approach G, since a chord starting farther left has larger height at G by convexity. The weight at Y goes to zero. This gives the infimum \(B(G)\). Any probability on a finite list of positive masses is realizable in (1) at the specified t by dividing by the corresponding \(sK(4,x)>0\). For interior moments one can add a small positive ultraviolet continuum above a fixed mass, first subtracting its two weighted moments and renormalizing the remainder. The residual data stay interior by strictness and continuity. This preserves the sharp limits, and an overall multiplier fixes the ultraviolet coefficient. These are statements on positive spin-two data only.

For fixed a the envelope \(\Psi\) decreases strictly with G. In fact, with \(D_B=(B(k)-B_0)/(k-6)\),
\[
         \Psi=B_0+(a-64)D_B/D_A.
\]
The numerator of that ratio is negative and strictly increasing, and the denominator positive and strictly increasing. As G increases k decreases. This proves the claim and continuity, with limit \(B_0\) as \(G\downarrow6\). The exact one-step gain is \(-\log(ab)\). Thus \(\Psi<1/a\) is sufficient and gives the **best uniform lower bound from these two data** by (8). It is not necessary for a particular spectrum. For example choose \(G<y_a\) just on the side where \(\Psi>1/a\) next to a solution of \(\Psi=1/a\). At that solution \(B(G)<\Psi\) by strict convexity since both extremizing weights are nonzero. By continuity the lower construction still gives \(b<1/a\) on that side. Existence of the solution for every \(a\ge2^{10}\) follows next.

## 3 · A uniform rise and the precise extent of the subrange

**PROVED · part of M in two measured coordinates.** For a single orbit with \(d_m(t)=\log A(y)\), (6) gives
\[
 d_m(t)\le tm+6h,\qquad d_m(2t)\ge 2tm+\tfrac72h,\qquad
 d_m(2t)-d_m(t)\ge d_m(t)-\tfrac{17}2h.
\]
Hence \(aB(y_a)\le 2^{-3/2}<1/2\) for \(a\ge 2^{10}\). Since \(a/64>1\), there is exactly one \(G_c(a)\in(6,y_a)\) with \(\Psi=1/a\). In particular the following subrange needs no unknown constants.
\[
 \boxed{\quad 10h<d(t)\le11h,\qquad q(t)\ge127/128
  \quad\Longrightarrow\quad d(2t)-d(t)>\log(4/3).\quad}             \tag{9}
\]
Indeed \(B(k)\le B(y_a)\) and \(a(1-q)/64\le1/4\). More generally for **every** \(d(t)>10h\) the sufficient condition \(1-q\le16/a\) gives the same gain. One may equivalently test, without solving for the actual k, for \(0<c<1\),
\[
       q\ge c\quad\Longleftrightarrow\quad
       G\ge 6+c\,[A^{-1}(64+(a-64)/c)-6].                         \tag{10}
\]
Both q and G strictly decrease with k at fixed a, giving both directions. By (2) this is one upper bound on the *unweighted* ball average once the weighted one is read. It asks for a spatial anticorrelation of the predictions with a specified margin. A positive upper estimate on the modulus cannot give it.

**PROVED · use and nonemptiness at the stated scope.** The wait in (9) is one, independent of the window, the group and any physical unit. If a visit above \(10h\) is given and the test holds at successive visits up to \(11h\), at most three doublings suffice to cross \(11h\), since \((4/3)^3>2\). From there the variable bound \(1-q\le16/a\) would continue to any specified larger level if paid at the required visits. For M itself (9) must cover **every** visit, including returns, or be supplemented there. For every \(a\) in the displayed range there is an interval of eligible G of positive length immediately below \(y_a\), by (10) and strict convexity. The two-mass construction with ultraviolet continuum above realizes interior points strictly inside this interval. By continuity in physical time these are open tests even on non-atomic spectra (one may broaden the atoms slightly when the inequalities are strict). This proves a nonempty region of **joint readings** and a bound applicable to the actual phase whenever there. I have no proof that the Wilson witness visits this region, or that a d-only interval above \(10h\) is populated and covered. In particular (9) is not that stronger partial result.

**PROVED · why even unlimited waiting does not repair the opposite comparison based just on this pair.** For a fixed interior pair with \(a>2^{10}\) and \(\Psi>1/a\), there is a *single* positive spin-two example with those readings, ultraviolet scaling, eventual radiation and **no** later dyadic improvement from the given t. To see this use units \(t=1\). In the upper extremizer the fraction of the right orbit at time 4 is \(qB(k)/\Psi\le aB(y_a)<1/2\). It can only decrease later because that orbit has larger instantaneous slope than the endpoint 6 at every scale. So from time 4 each doubling retains at least \(1/128>1/a\), and the first retention b already exceeds \(1/a\).

Replace the ideal endpoint by the normalized time-2 law from \(d\rho_2={\bf1}_{0<s<\epsilon}\,ds\). Its y and A means approach 6 and 64 by continuity. Add an arbitrarily small time-2 probability of a fixed flat ultraviolet tail above a sufficiently large positive mass. After subtracting that tail use the chord construction with left **moment pair** equal to the means of the soft law. The original intersection in k was strict with points on both sides, so solutions converging to k and positive weights converging to the two original weights exist by continuity. For example use shrinking brackets and perturb the two data by less than the smaller endpoint margin before applying the intermediate value theorem. For any finite list of doublings all the strict inequalities persist. To make this simultaneous for the infinite list, the soft part alone has \(C_s(2w)/C_s(w)\ge 2^{-10}\) by rescaling (its rescaled upper mass cutoff increases). Hence \(C_s(w)/C_s(2)\ge (w/2)^{-10}\) for \(w\ge2\) by the same rescaling. Its time-2 weight stays bounded below. The other parts have relative decay at most \(e^{-m_0(w-2)}\) with a common positive \(m_0\), since their masses stay bounded away from zero. Uniformly for sufficiently large w their sum divided by the soft part is less than \(a/2^{10}-1\), which suffices. Choose this cutoff first. The same limiting construction at \(\Psi=1/a\) precludes positive family-uniform improvement for any fixed wait. This is sharpness for a fixed pair of data over spectra. None of it proves failure on a matched phase.


## 4 · The whole future, including late returns

**PROVED · compactness and the lost moment.** Fix a window \([l,L]\) above \(10h\). At its visits take the pair \((a,\mu_t)\), where \(\mu_t\) is the time-\(2t\) probability of §2 in the variable \(x=t^2s\). Take the closure **of those pairs on the one witness** in the usual and weak topologies. It is compact. Indeed \(\int A\,d\mu_t\le e^L\) controls the tails uniformly as \(A\to\infty\) (here and below read \(A=A(y(x))\)). Equivalently extract on the compactified half-line and use the bound to remove mass at infinity. Since \(y/A\to0\), G passes continuously, whereas in the limit only \(\int A\,d\mu\le a\) is automatic. Keep a as a separate coordinate.

For \(j\ge1\) put
\[
  H_j(\mu)=\int K(4^j,x)/K(4,x)\,d\mu(x).
\]
These are positive continuous functionals with \(H_1=1\), by boundedness and continuity of their integrands. In particular \(H_j(\mu_t)=C(2^jt)/C(2t)\). Then M fails on this window **iff** some pair in that compact set satisfies
\[
                     H_{j+1}\ge H_j/a\qquad(j\ge1).               \tag{11}
\]
Indeed take visits failing the proposed gains \(1/n\) through wait n and extract a limit. Conversely every positive finite gain assertion is a closed inequality for the maximum of finitely many continuous differences on the pairs, and cannot hold at (11). This includes failure at an actual visit. Equivalently, in absence of (11), the open sets of strict improvement cover the compact set, so there is a finite wait and a positive minimum gain on every nonempty such set of pairs. No assumption about isolated local maxima or monotone scale evolution enters.

Every obstructing pair has \(\Psi(a,G)\ge1/a\), with the envelope extended to \(G=6\) by continuity. This follows by passing (8) to the limit. Moreover for **every** \(j\ge2\),
\[
 \mu\{\sqrt x\le 2\log(2a)\,2^{-j}\}\ \ge\
                       \tfrac12(64/a)^{j-1}.                     \tag{12}
\]
Indeed \(H_j\ge a^{1-j}\). On the complementary region the j-th integrand is at most \(e^{-2^{j-1}\sqrt x}\) times the preceding one by the orbit energy support. Its integral there costs at most \(H_{j-1}/(2a)\le H_j/2\). On the indicated region the integrand is at most \(64^{1-j}\) by (1), also at \(x=0\) by continuity. Thus collapse of the *normalized* law to an edge with less weight than every such power is excluded for a trap. There may be an atom at zero in this rescaled limit. This is neither a hypothesis about absolute late readings nor a claim of a new physical vacuum.

## 5 · A finite spatial test for M

**PROVED · a comparison with no signed covariance assumption.** Use one spatial axis and one displacement. At any positive w let
\[
      J_r(w)=1-P_w(rw\,e_1),\qquad 0<r^2\le6 .
\]
This is half the normalized squared norm of a prediction difference. Uniformly in all scales,
\[
 \boxed{\quad 1-\exp[-r^2d(w)/6]\ \le\ J_r(w)\
  \le\ \tfrac76 r^2g(w)\ \le\ \tfrac73 r^2 d(w/2).\quad}           \tag{13}
\]
To prove the lower bound write \(D(w\sqrt u)\) in (3) with base w as \(F(u)=\mathbb E e^{-uv}\). Here v has the probability obtained by normalizing \(v^2e^{-v-w^2s/(4v)}\,dv\,s\,d\rho_2(s)\), by §2. In particular \(F(3)=e^{-d(w)}\). Restoring the surface value from the uniform ball average gives \(P_w=U+r_{\rm phys} U'/3\) at its radius \(r_{\rm phys}\), by differentiating the integral. Thus
\[
 P_w(w\sqrt u\,e_1)=F(u)+\tfrac43uF'(u)+\tfrac4{15}u^2 F''(u)
       =\mathbb E\big[(1-\tfrac43 z+\tfrac4{15}z^2)e^{-z}\big],
             \qquad z=uv .
\]
For \(z\ge0\) the polynomial is at most \(e^{z/2}\), since subtracting it from the cubic Taylor lower bound leaves \(z(11/6-17z/120+z^2/48)\ge0\) by the negative discriminant. Hence \(P_w\le F(u/2)\le F(3)^{u/6}\) for \(0<u\le6\), by concavity of the power. For the upper bound, \(1-\cos v\le v^2/2\) and the same surface formula differentiated at zero give \(w^2\mathbb E_w p_1^2=7g(w)/3\), since \(F'(0)=-g(w)/2\). Equivalently use HN:43–59 and isotropy. Finally the decreasing tilted energy mean gives \(g(w)\le 2d(w/2)\). The shift by one doubling is essential.

**PROVED · exact all-window comparison.** For each window take
\[
           r_L^2=3/(28L).
\]
A sufficient Wilson estimate is that for some finite \(N=N(l,L)\ge2\),
\[
 \forall t:\ l\le d(t)\le L\quad\Longrightarrow\quad
                \max_{2\le i\le N} J_{r_L}(2^it)\ge\tfrac12.       \tag{14}
\]
Indeed a successful i gives \(d(2^{i-1}t)\ge2L\), so \(n=N-1,\ \delta=L\) work. Conversely M for **all** windows implies (14) for all windows. Apply it to \([l,56L]\), iterating from any such t until \(d(w)>56L\). This takes at most \(1+\lfloor(56L-l)/\delta'\rfloor\) uses of its wait \(n'\). Since \(d(2t)\le2L\), the total index is at least two. Now (13) gives \(J_{r_L}(w)\ge1-e^{-1}>1/2\). The product of that count and \(n'\) is a common N. There is no claim of a converse using only M on the original narrower window. All comparisons leave physical lengths free.

This has a useful asymmetric margin. A trapped future has \(J_{r_L}(2^it)\le1/4\) for \(i\ge2\), in the limiting sense of (11). For a sequence approaching that pair this is a limsup at each fixed i, by (13). It would therefore suffice to beat \(1/4\) by any fixed positive amount uniformly within a bounded wait. Conversely at every physical w the displacement already costs at least \(1-\exp[-r_L^2h]\) by (13) and \(d>6h\). This last positive bound on the actual phase falls short. The next calculation concerns which part of the Wilson integral must supply the rest.


## 6 · A Wilson estimate for the spatial test

**PROVED · defining SU(2).** In (14) only the following **positive sum** on the original two rows is needed. It uses ordinary polynomials in the newly revealed link, with a degree cutoff \(O((1+\log M)\log(2+\log M))\) where M here denotes the inverse mesh. The order and all constants in the degree cutoff can be fixed independently of the number of tokens in each fixed selector. No sign hypothesis on a Wilson covariance and no uniform conditioning assumption on the other links is needed.

At fixed w and r use the vector mark Q of §1 including its train. Denote spatial translation by \(T_z\), with \(z=rw\,e_1\). Put
\[
       F=Q-T_zQ,\qquad S=\|\mathbb E[Q\mid X]\|_2^2 ,
\]
where X comprises the two diametric rows. One may translate the entire train along with Q. For the cross term a station on the translated positive side and its partner on the negative side belong to *different* stations with opposite time offsets after reflection, and their individual signatures are translation invariant. Thus the limiting product weights remain \(|P|^2\) for a selector of signature P. Equivalently, moving only the train changes the prediction by a vector of norm tending to zero, by expanding that squared norm. Translating everything has the advantage that \(\mathbb E F=0\) even before any limit. At the lattice use one rounded translation, and use it on the mark and all its translated stencil points.

Reveal the links of X, in any fixed order. At the current link U let \(\mathcal A\) be the **exact** preceding history. Use the conditional law of U and orthonormalize the real polynomials in its four unit-quaternion coordinates through total degree n, beginning with 1 and discarding dependent columns. Denote the nonconstant orthonormal columns by \(\phi_j\), including the centering against 1. Set
\[
 \mathcal I_n(F)=\sum_{U\in X}\sum_j
     \mathbb E\big\|\mathbb E[F\phi_j(U)\mid\mathcal A]\big\|^2 .   \tag{15}
\]
The columns depend on the history. A fixed monomial order with zero-norm skips is measurable. Each term is a squared conditional covariance. The test concerns only this mark difference. For any prefix spanning a forest the gains vanish there. Independent constant vertex gauges on the previously disconnected components preserve the history and the gauge-invariant mark, and Haar-randomizing one of them makes the joining link independent uniform conditionally on the history and the mark. The same argument works on any step joining two components.

Here is the estimate. Write \(b_M=1+\log M,\ J=\lceil\log_2 b_M\rceil,\ K=2^J\), on the fine tail \(J\ge1\). For an explicit degree below, with \(n=O(KJ)\), every fixed experiment satisfies
\[
 0\le\|\mathbb E[F\mid X]\|_2^2-\mathcal I_n(F)
 \le \epsilon_M\|\mathbb E[F\mid X]\|_2^2+o(1),\qquad
                         \epsilon_M\longrightarrow0.             \tag{16}
\]
The additive term goes to zero already at fixed period in the mesh limit. The bound holds uniformly over the revealed histories in the per-link proof and over the fixed orders. In particular
\[
             \lim_* \mathcal I_n(F)/(2S)=J_r(w) .                  \tag{17}
\]
The star orders the limits as in §1. The norm in (16) has a finite mesh limit for all sufficiently large fixed periods by reflection and separated returns. The final normalizer tends to \(C(w)>0\). Use ratios on nested tails with positive denominators, which exist by this strict limit. The truncation error goes to zero in the innermost limit. There is no assertion of uniformity in varying physical scales at finite cutoff.

**CITED · size of a mark.** In the sibling directory Y = N/../YM, use the statement Y/Work/D01:90–94 as a hypothesis. By N/PerturbativeMatching/NativeLattice:12–36, Y/Extraction/LatticeFamily:20–26 and Y/Source/Construction:24–61 this is the native family satisfying Makes. Its fixed inverse terminal vectors cost \(M^\eta\) for any fixed \(\eta>0\) eventually, by Y/Lattice/Scale:92–108. The cylinder in Y/Source/Insertion:73–87 contributes \(M^d\) at fixed grade d and finitely many powers of inverse threshold. The latter is bounded by the square root of an affine function of \(\log M\), since the monitor is at least one (Y/RG/History:65–76,88–99,122–145 and Y/Labels/Reference:58–64). The section is linear in the resulting coordinates with a fixed polynomial stencil on bounded entries (Y/Source/Local:85–108). Thus the entire fixed F has \(\|F\|_\infty\le M^{P_0}\) on the fine tail for some finite \(P_0\). This is the size argument in plan-2514-R-astra63.md:297–302. No estimate uniform in an increasing train length was used.

**PROVED · proof of (16).** The exact gain at this link is the conditional mean square V of
\[
 f(u)=\mathbb E[F\mid\mathcal A,U=u]-\mathbb E[F\mid\mathcal A].
\]
The numbers V in expectation sum to the squared prediction norm by orthogonality of successive conditional increments and \(\mathbb E F=0\). The gap in (16) is the sum of the conditional least-squares errors for polynomial approximation. Constants are in the approximating space, with zero coefficient for f.

On a fine enough torus F uses no link on X. Remove the plaquettes through U before conditional integration over all remaining unrevealed links. Write \(\pi\) for the resulting probability on them. The conditional Haar density D and numerator N of f have the form
\[
 D(u)=Z^{-1}\int e^{A(y)\cdot u}d\pi(y),\quad
 N(u)=D(u)f(u)=Z^{-1}\int e^{A(y)\cdot u}
                 (F(y)-\mathbb E[F\mid\mathcal A])\,d\pi(y).
\]
Here \(|A(y)|\le6|\beta|=:B\), as each incident plaquette gives a real linear functional of norm one by unit-quaternion multiplication and inversion. \(e^{-B}\le Z\le e^B\). This uses the same tilt as plan-2524-D-astra63.md:304–310. In particular \(D\ge e^{-2B}\), and the absolute change in \(\log D\) between points of spherical distance \(\theta\) is at most \(B\theta\). By N/LatticeFields:50–54, \(B=O(K)\). Truncating the exponential of the numerator at degree \(KJ\) gives a polynomial \(N_0\) with uniform error smaller than any inverse power of M. Indeed the Taylor bound is \(2M^{P_0}e^{2B} B^{KJ+1}/(KJ+1)!\), and \(\log(n!)\ge n\log n-n\) by integral comparison. This error remains smaller than any inverse power after division by D.

The point is to recover **ordinary** polynomial tests without paying the possibly large ratio of maximum to minimum of D in a relative error. The following positive polynomial averaging kernel on the unit three-sphere works. Take a fixed \(c>0\) such that
\[
 \cos^2(u/2)\le e^{-c\min(u^2,1)}\quad(0\le u\le\pi).
\]
Such c exists by the quadratic expansion at zero and continuity away from zero. Put \(A_*=1+(B/K+1)\max(2,\pi)/c\),
\[
  m_j=J+\lceil A_*K/2^j\rceil,\qquad
  W(\theta)=\prod_{j=0}^J
     \left(\frac{1+\cos(2^j\theta)}2\right)^{m_j},
 \qquad n=KJ+\sum_{j=0}^J 2^j m_j .                               \tag{18}
\]
This gives the stated order by the geometric sum, and W is polynomial in \(\cos\theta\) by the cosine recurrence. With normalized Haar \(dv\) on the sphere and \(\theta=\operatorname{dist}(u,v)\), set
\[
  R(u)=\frac{\int W(\theta)/D(v)\,dv}{\int W(\theta)\,dv}.
\]
The denominator is constant in u. We claim \(\sup_u |D(u)R(u)-1|=o(1)\) uniformly in history.

In fact this error is at most the W-average of \(e^{B\theta}-1\). When \(\theta\le1/K\), the last factor gives \(W\le e^{-cJK^2\theta^2}\). The denominator is bounded below by a fixed multiple of \((K\sqrt J)^{-3}\), since \(\log\cos^2(u/2)\ge-Cu^2\) for \(0\le u\le1\), \(\sum 4^jm_j=O(JK^2)\), and the radial measure is proportional to \(\sin^2\theta\,d\theta\). Use the ball \(\theta\le1/(K\sqrt J)\). For the numerator through \(1/K\), change variables to \(z=K\sqrt J\,\theta\). After division the bound is a constant times \(\int_0^\infty z^2e^{-cz^2}(e^{Cz/\sqrt J}-1)\,dz=o(1)\) by domination. Beyond \(1/K\) choose the first j with \(2^j\theta\ge1\). Then \(2^j\theta\le\max(2,\pi)\) and this factor gives \(W e^{B\theta}\le e^{-cJ-K\theta}\). This part after division costs \(O(J^{3/2}e^{-cJ})\). Thus the claim follows.

Use \(N_0R\) as the competitor. Its error in conditional \(L^2(D\,du)\) norm is at most \(o(1)\sqrt V\) plus an error smaller than every inverse power. Indeed \(f-N_0R=f(1-DR)+(N-N_0)R\) and \(\sup|R|=O(e^{2B})\). Square using \((a+b)^2\le2a^2+2b^2\) and sum over \(O(M^3)\) links at fixed period. This proves (16). The same proof applies to a single Q with its mean subtracted. It also applies to any subset of the gains using the corresponding sum of exact gains in the relative term. No polynomial approximation in the **previous** links is asserted. In contrast to a test with a prescribed number of weak noisy signs on the current link, (18) bounds ordinary degree, with exact history. No conversion between those two resources is assumed.


### Attempt to supply the lower bound in (15)

**PROVED · actual spatial gains.** There is a way to win using even a small subset of terms of (15) for the single Q, without subtracting nearly equal covariances. Choose the reveal order with a translation-invariant law independently of X, for instance translate any list by a uniform spatial shift. Include this order in all expectations over histories. For each link put its contribution to \(\mathcal I_n(Q)/S\) at its starting coordinate along axis 1. Include both time rows. Let \(\Pi(w,\alpha)\) be the nested upper limit of the largest mass in a cyclic interval of width \(\alpha w\), fixed \(\alpha>0\). Positions are physical. A maximizer is for the **averaged** gains, before taking the nested upper limit. These masses are nonnegative and sum to at most one. In the ordered limits the sum tends to one, since the prediction of Q has limiting squared norm \(C(w)\), its mean vanishes in the limit by train factorization and translation invariance of the central spatial difference, and (16) applies to the centered Q.

For \(0<\alpha<\sqrt6\) the following bounds hold:
\[
 \boxed{\qquad \Pi(w,\alpha)^2\le 2J_\alpha(w)
          \le \tfrac73\alpha^2g(w)
          \le \tfrac{14}3\alpha^2d(w/2).\qquad}                   \tag{19}
\]
In particular a trapped sequence at the i-th future reading in §5 has \(\limsup\Pi(2^it,\alpha)\le\alpha\sqrt{14 L/3}\) for every fixed \(i\ge2\). Even a small fraction above this density by a uniform factor forces improvement. For instance \(\Pi\ge c>0\) with \(3c^2/(14\alpha^2)\ge2L\) forces \(d(w/2)\ge2L\). Similarly with \(w=2t\), the lower bound \(G\ge3\Pi^2/(7\alpha^2)\) can be inserted in (10). These are sufficient tests only.

**PROVED · proof.** At finite cutoff stack the conditional coefficients of Q in (15) divided by \(\sqrt S\) in one Hilbert space, with direct sum over links and columns and \(L^2\) over the order and configuration. Call this vector v. Its norm is at most one. A spatial translation of the whole mark translates this vector unitarily, shifting the position index, the order and the underlying configuration. Indeed the conditional integral and the fixed orthonormalization rule are covariant under this relabeling. The norm squared of the difference from the translated vector tends to \(2J_r(w)\) at a fixed relative displacement r by linearity and (17).

Take \(\alpha<r<\sqrt6\). Write T for this rounded translation and E for the coordinate projection to a maximizing interval. For every fixed integer m, on sufficiently large periods and fine meshes the projections \(T^{-j}ET^j\), \(|j|\le m\), are disjoint. Thus for \(a_j=\|ET^j v\|\),
\[
  \sum_{j=-m}^m a_j^2\le1,\qquad
  \sum_{j=-m}^m(a_{j+1}-a_j)^2\le\|Tv-v\|^2 .
\]
The second bound uses the reverse triangle inequality on each projection. Pass along a diagonal attaining the nested upper limit for \(a_0^2\) and the ordinary ordered limit of the difference norm, taking a subsequence for convergence of every fixed \(a_j\). To form it, approach the outer limsup first, then each successive inner limsup with arbitrarily small total loss, also enforcing convergence of the finite Gram entries and (16) on those inner tails. The disjointness conditions use only finitely many shifts at each stage. Equivalently one can pass each finite pair of inequalities through these selections and use compactness of the countable product of unit intervals. In the limit the sequence on all integers is square summable, hence tends to zero at both ends. Its total variation in the squares is at least \(2a_0^2\). It is at most
\[
 \left(\sum_j(a_{j+1}-a_j)^2\right)^{1/2}
 \left(\sum_j(a_{j+1}+a_j)^2\right)^{1/2}
       \le 2\sqrt{2J_r(w)} .
\]
Let \(r\downarrow\alpha\) by continuity and apply (13). This proves (19) directly, even for a translated strip chosen separately at each cutoff.

**CITED · comparison of scope.** The outside proposal in `_astra-thread/research/mass-gap/ym4d-20261215/followup/out145.md:5–30,32–45,69–105,118–123` also tests spatial concentration. Its array uses Gaussian observations, ordinary lists and a late \(\sqrt T\) width. No claim from it is used as proved. Here the estimate is at every physical w for a selected curl, uses exact-history polynomial gains and bounds a *finite displacement* directly. There is no interchange of a large-w limit with an order of link observations.

**ARGUED · where the Wilson attempt stops.** Knowing all gains sum to one and that forest and high-degree terms can be removed gives no spatial lower bound on them. A covering argument by intervals of width \(\alpha w\) on a period of length P gives only the reciprocal of \(\lceil P/(\alpha w)\rceil\) times the total. That guarantee goes to zero at the required period limit. Nor does positivity of a spatial Gram force concentration in a specified coefficient representation. To see the direction issue abstractly, on a finite cyclic spatial group replace each coefficient array by a direct sum of all its translates divided by the square root of the group size, one copy per shift. The new representation preserves all displacement inner products exactly while spreading its position mass uniformly. This example does not change or model the actual Wilson filtration. It prevents reading a converse to (19) from its Hilbert-space proof. The exact comparison with M is via (15)–(17) and (14), not a claimed converse for strips.

**OPEN · first missing dynamical estimate.** For every fixed \(10h<l<L\), on the actual law, find a bounded list of the waits in (14) on which at least one of the retained sums (15) for the displaced difference has limiting ratio to \(2S\) greater than \(1/4\) by a window-uniform margin. Equivalently for the all-window problem one can demand \(1/2\), by (13)–(14). A sufficient way is the strip lower bound just tested. I get an upper bound on that concentration and only the smaller unconditional lower bound in §5 on the difference. The two approaches stop here. Neither control on the occupied spatial averages in (9) nor the required lower bound on the retained physical responses follows from the truncation.


## 7 · Controls and conclusion for the full phase

**PROVED · a real limitation near the UV end.** The radiative density \(d\rho_2=ds\) gives \(a=2^{10},\,G=10,\,b=2^{-10}\) exactly by rescaling. Its continuum of masses makes the upper bound in (8) strict, so \(G_c(2^{10})>10\). On the matched theory \(G\to10\) at zero. Indeed the convex functions \(C(\lambda t)/C(t)\) converge pointwise to \(\lambda^{-10}\) for positive \(\lambda\), and their derivatives at 1 are squeezed by the left and right secants, then by shrinking the secant intervals. Apply this at \(2t\). Hence even if J gives positive excess arbitrarily near zero, the sufficient test (9) cannot cover those visits. The threshold is continuous there by the strict monotonicity and bracketing in §2. A later rise, or more information than the two ball averages, is needed.

**PROVED · pressure tests as spectra.** The following implications use (1), without any claim that such data arise on a matched Wilson run.

* For \(d\rho_2=(\epsilon+{\bf1}_{s\ge m_0^2})ds\) with \(m_0,\epsilon>0\), rescaling gives Y proportional to the sum of a positive constant and a strictly decreasing tail of an integrable positive density with lower integration endpoint \(t^2m_0^2\). Thus both endpoints of Y are positive, \(d-d_*>0\) in between and it has a finite positive maximum. All d-windows containing that maximum fail. More generally every visited closed window strictly above a later radiative limit fails if d ultimately lies below its lower endpoint. At the last visit a gain would require a still later visit by continuity. The maximal pair must fail the strict envelope test and its future fails (14). Adding a tiny radiative tail never licenses a proof by a finite table of early increases.
* Lift the soft edge to a small positive mass instead. Every such spectrum has M by compactness of the visit times and \(d(t)\ge m_W t\). The opposite strict region \(\Psi>1/a\) is compatible with M as well. For example in the final construction of §3 truncate the soft density from below by a positive cutoff tending to zero. At the fixed test time the moment pair converges by domination, so the strict region persists. There is no necessity of (9) for M.
* For the thin soft tail \(d\rho_2=e^{-1/s}ds\), the support reaches zero. Substitution \(s=t^{-2/3}v,\ p=t^{-1/3}z\) gives the exponential cost \(t^{2/3}(\sqrt{v+|z|^2}+1/v)\) times an algebraic prefactor outside the exponential. Its parenthesis has positive minimum c. Keep one copy of its integrable exponential for an upper bound and a positive-measure region within any tolerance of c with \(z\ne0\) for a lower bound. Thus \(-\log C(t)\sim ct^{2/3}\) and \(d(t)\to\infty\). Every finite window has a common wait by compactness, so (14) holds while H fails. This also checks the sign of the comparison with H. The sharp one-step sufficient test eventually fails here **despite** actual one-step growth. With \(\gamma=2/3\), secants as above for \(-\log C(t\lambda)/t^\gamma\), now concave, give \(G/d(t)\to\gamma 2^\gamma/(2^\gamma-1)<2\). The strict inequality follows from \(2^\gamma>3/2\) by cubing. But \(y_a=2\log a+O(1)\) by (6), and at the critical point \(1-q\le64/a\) by the envelope equation. Thus \(6+(1-64/a)(y_a-6)\le G_c(a)\le y_a\), so \(G_c(a)/\log a\to2\). The two-data criterion can be conservative even on increasing trajectories.

**ARGUED · domain of the controls, with deductions PROVED under the indicated hypotheses.**

| Control | What follows |
|---|---|
| Maxwell | A homogeneous nonzero free curl reading \(C\propto t^{-10}\) has no entry. All above-baseline windows are empty, H holds, and there is no gap. The spin-two arguments apply. |
| Weak four-dimensional U(1) | If \(t^{10}C(t)\) tends to a positive finite IR coefficient then \(d\to d_*\). With bounded UV d this gives H, and any positive excess defeats M by the last-visit argument. The four-dimensional detector calculations require the stated stress axioms. No assertion of a phase diagram or simple-algebra matching. |
| Weak five-dimensional SU(2) | A dimension-five radiative stress has a dimension-six curl, giving \(d=12h\) for exact scaling. A constant such reading fails the four-dimensional window containing it. Positive Laplace arguments survive wherever that input holds. The orbit factors, marked short-distance hypothesis and four-dimensional full-space comparison are not transferred. |
| Thin slab | Conditional orthogonality and plaquette tilting work with enough space for the cut and the marks. A finite time circle need not have a one-sided energy Laplace law. A fixed thin spatial direction need not have the full Lorentz orbits. Neither (1) nor the large-period strip argument in a bounded direction is automatic. |
| Coexistence twin | A convex sum of Laplace readings still satisfies positivity. The massive-plus-radiative control can also be read as such a sum after normalization. Its ratio does not select the desired character. The mixture need not have a unique vacuum. The actual test localizes the train first. |
| Hidden translating spectator | A visible-sector curl can retain all its gains while an independent gapless factor translates. Its stress commutes with spectator letters, breaking implementation on the full cyclic space. With the implementing total stress of a product, zero curl means and factorization add the two positive readings. A radiative factor then changes the test itself. |

**PROVED · consumer and stopping point.** If (14) is proved through (15)–(17) for all windows on a witness with a single entry, d is unbounded there. With H on that witness, P:77–102 and P0:61–68 give \(m_W>0\), and HN:327–363 gives a full-space gap at least \(m_W/2\). The upper bound \(m_{\rm phys}\le m_W<\infty\) uses the nonzero curl reading. Conversely a full gap gives entry, H and all the window tests (14), hence their exact positive-sum version for defining SU(2). With an independently established bound \(P_B\le P\) as in HN:114–144, crossing \(B e^P+\log(B e^P)\) once instead suffices. There is no such paid pair of numbers in this run. The thin soft example separates escape from a spectral hole, and the finite maximum separates positive entry plus H from escape. No Wilson counterexample, Wilson entry, or d-only nonempty all-visit window has been obtained.


## 8 · Verification record

**CHECKED · by this author, floating point only.** [Second guide](ym4d-M-2543/guide.py) and [final log](ym4d-M-2543/guide2.log). I tested the spatial identities by radial momentum integration in three dimensions with the two ball Fourier multipliers and direct energy moments. On masses 0.1, 1, 4, 8 and 12 at \(t=1\) the absolute ball and G discrepancies and the relative A and B discrepancies against the separate Bessel calculation were all below \(10^{-8}\). Here are approximate thresholds. Success of the sharp sufficient comparison is **above** \(G_c\). The last column is the G required by \(q=127/128\). This is a narrow part of the allowed range.

| \(d/h\) | \(G_c\) | single-orbit ceiling \(y_a\) | G for (9) |
|---:|---:|---:|---:|
| 10.25 | 12.22717 | 12.46270 | 12.42750 |
| 10.50 | 12.60831 | 12.82160 | 12.78370 |
| 10.75 | 12.98747 | 13.17973 | 13.13911 |
| 11.00 | 13.36458 | 13.53716 | 13.49382 |

**CHECKED · machine and failed routes.** The first scalar guide's extra nice increment was denied by the sandbox ([initial log](ym4d-M-2543/falsify.log)). The processes already inherited nice 10. I verified that priority, repeated the entire guide under a positive-priority-value assertion and set the single-thread environment. The first independent integration gave a roundoff warning ([log](ym4d-M-2543/guide.log)). Splitting the integrals and scaling out the mass exponential completed with warnings promoted to errors. Peak resident size reported for the final guide was 75,677,696 bytes. No numerical result enters a proof. No Wilson simulation, base replay, external submission or repository operation. The only outputs are this file and files in `ym4d-M-2543/`.

**CHECKED · Lean kernel by this author.** [Final source](ym4d-M-2543/Escape.lean), [runner](ym4d-M-2543/kernel.zsh), [preflight](ym4d-M-2543/job2.pre), [log](ym4d-M-2543/job2.log). The process interfaces pgrep and ps were unavailable in the sandbox. I used lsof command-name enumeration before both jobs, requiring a populated list and no Lean or Lake. Both jobs showed 67 percent free by memory_pressure. Local Lean 4.36.0, `-j1 -M 4000`, import Std, kernel decision or proof terms. Final source SHA-256 `e6d8c762984e5551d4357e52442b595e6624c8af75c3ea5b12a166668dae9c9e` agrees with the executed copy. The [first job](ym4d-M-2543/job1.log) had exactly the same output excluding stripAndControls, added in the second job. These checks cover the finite constants, parity signs, polynomial and interpolation identities and sum-of-squares bookkeeping in the source. They do not certify the analysis, the November inputs, or any dynamics. Verbatim final output of the axiom commands follows.

```text
'Escape2543.spatialConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.shellConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.signs' does not depend on any axioms
'Escape2543.bandConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.taylorConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.waitConstants' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.stripAndControls' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.interpolation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.taylorPolynomial' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.gainSplit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Escape2543.squares' depends on axioms: [propext, Classical.choice, Quot.sound]
```

RESULT: PROVED under the stated inputs, a sharp bound from two spatial averages, a one-doubling gain above log(4/3) on the joint region (9), the compact trap criterion and an equivalent all-window test using positive polynomial SU(2) link gains with controlled truncation. M, actual entry and even an occupied d-only Wilson subwindow remain OPEN. No matched counterexample. The first unproved step is a uniform physical lower bound above 1/4 by a fixed margin within bounded waits for the normalized displaced link gains in (15)–(17) on the selected phase.
