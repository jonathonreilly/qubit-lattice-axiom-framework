# DM74. Conditional magnetic predictions at fixed aspect

19 December 2026 UTC. Input 81c5b5029. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [PS71](phase71.md) and [GX71](gibbs71.md), using the magnetic comparison of [MF70](field70.md), [PC71](plane71.md) and [BF74 §2](buffer74.md). All their local estimates remain dependencies. Independent review open.

We address the missing fixed aspect in BF74. At that aspect the exterior can predict part of the signal. We compute the conditional laws in the sense of joint moments of bounded predictors. The conditioning is on the **entire raw exterior**, not just finitely many smooth probes there. No Gaussian approximation of an entire growing link array in total variation is used.

## 1. Statement

Use the ordinary four-dimensional isotropic Wilson SU(2) law in any translation-invariant infinite Gibbs state or on even tori of shortest period divided by $m$ tending to infinity. Use half trace, probability Haar and the upper magnetic range of PS71,
$$
 \lambda=\sqrt\beta\to\infty,\qquad
 \lambda^{79/100}\le m\le\lambda^{17/18}/\log^A(2\lambda)
                                                                    \tag{1}
$$
for dyadic $m$ and sufficiently large fixed $A$. Continuum positions mean division by $m$. Fix a bounded open coordinate rectangle $D\subset\mathbb R^4$. Let $\mathcal E_m$ contain exactly the readings of all raw links except links with both endpoints in $D$. Rounding the boundary by a bounded number of lattice units is allowed.

Use a fixed finite list of tangential magnetic smears $q_i$ supported strictly inside $D$ as in MF70. They have smooth compactly supported profiles $b$ on coordinate planes, lattice weights $m^{-1}b(x_\parallel/m)$ with bounded rounding of the normal position, and use $\lambda\operatorname{Im}U_p$ for each oriented plaquette. Use a common root with paths inside $D$ of the families in [PL70](plane70.md). It suffices to use a fixed trunk per group, followed by coordinatewise monotone paths with logarithmically many straight runs. Write $M_m$ for this list of three-vectors. Observations use bounded continuous functions $F$ invariant under common color rotation. In particular a length can instead be computed with its own root in its plane.

Write $\mathcal H$ for the closed subspace of weakly closed two-forms in $L^2(\mathbb R^4)$, with one entry per increasing orientation. Its projection $P$ has symbol $p\wedge\iota_p/|p|^2$. For plane sources use the same Fourier formula for $Pq$ as in MF70 (2), which is square integrable by tangency. Put
$$
 \mathcal H_D=\overline{\{dh:h\in C^\infty_c(D;\Lambda^1)\}},\quad
 u_i=\operatorname{proj}_{\mathcal H_D}Pq_i,\qquad w_i=Pq_i-u_i .
$$
Let $U,V$ be independent Gaussian lists of three-vectors with independent equal colors and covariances per color respectively $\langle u_i,u_j\rangle,\langle w_i,w_j\rangle$. Then jointly for every finite list of such observations,
$$
 \boxed{\qquad
       E[F(M_m)\mid\mathcal E_m]\ \Longrightarrow\
                       \int F(U+V)\,d\Pr_U .\qquad}                 \tag{2}
$$
The right side is random through $V$. In particular all joint moments converge by boundedness. Taking several copies conditionally independently given the **same** exterior gives independent $U$'s with a common $V$ in these invariant tests. An unconditional magnetic limit alone does not determine any of this conditional sharing.

## 2. Compact curls have no limiting exterior predictor

Use $U_m(f)$ for a scalar linear statistic in an enlarged ordinary dyadic tree, with three color coefficients included in $f$. In addition to the planes we use smooth volume profiles $r$ with weights $m^{-2}r(x/m)$ in a fixed compact set. Let $h$ be a smooth compactly supported one-form in $D$ with three colors. Put $h_m(x)=m^{-1}h(x/m)$ and $r_m=d_{\rm c}h_m$ using forward counting differences. We claim
$$
 \left\|E[\exp(iU_m(r_m))\mid\mathcal E_m]
                      -\exp(-\|dh\|_2^2/2)\right\|_1\longrightarrow0 .\tag{3}
$$
The support of the variation has a **fixed positive continuum margin**. Paths may leave that support.

Here are details of the two extensions of PS71 used in (3).

1. A smooth volume array is a sum of tangential plane arrays, with total absolute coefficients bounded independently of $m$. For each orientation choose a normal different from both indices. The $O(m)$ planes have coefficients $1/m$ and uniformly smooth profiles on fixed compact sets. This applies also to $r_m$, since $m^2r_m$ is a difference of averages of first derivatives on intervals of length $1/m$. For a single tangential slice the derivative estimate of PS71 §1, in the ordinary monotone tree as in GX71 §3, is uniform in the slice coordinate. The direct links number $O(m^3)$, with aligned size $O(m^{-2})$. At side $s$ the tangential seam affects $O(m^3/s)$ sites. A normal coordinate on a seam does not change between two tangential neighbors. At step size $j$ only $O_K((m/j)^3)$ spatial parents can occur, with the normal bit fixed. Thus the direct errors and path terms have the same summed second norms as there. Sum these estimates with coefficients $1/m$ **before** pairing with the differentiated field. In PS71 (4) the bound by $m^{-2}\sum_y\|b_y\|_2$ for the aligned term still holds, and also the bound $O(m)\sup_y\|b_y\|_2$ by the per-slice count. The factor of modulus one can be the exponential of the whole list. This works also for a fixed mixture of planes and volume arrays. First-norm path changes follow by the same sum of [PC71 (2)](plane71.md), with GX71 for stationary states.
2. Vary the links with the field $a_{h_m}$ given by transporting $h_m$ back down the tree, with scaled derivative $\partial=X_{\rm left}/\lambda$ and weighted adjoint $\mathcal D$. The ordinary monotone root paths at link tails do not use their own positive outgoing link. Use the action part alone of [IM69 §2](image69.md), with no cube coefficient. Its linear term is exactly $U_m(d_{\rm c}h_m)$ by the oriented incidences. All other terms are the local action errors of PS71 §§2–4 with deterministic weights $O(1/m)$ and zero cube weights. To specify why those estimates apply without a Green representation, the neighbor rotations are the identical two paths in each incident insertion, with the same common colors. The two-path expansion, contraction after the color sum, real terms and third integration there use the absolute weight bound after the incidence subtraction. The normalized site maximum is $O(m^{-4})$ before the common $m^3/\lambda^2$ factor in that proof. The seam counts and short suffix bounds are unchanged. The annular source is absent. There is no differentiation of the deterministic weight. The leftover divergence is paired with the whole phase by step 1. As in BF74 §2 one may multiply that phase by any $W$ of modulus at most one measurable in $\mathcal E_m$. Here the outer sites are within bounded lattice distance of the support of $h_m$. All additional varied links in those integrations are within $O(\lambda^{3/4})=o(m)$ of such a site, including the retained sweeps through $\lambda^{2/3}$ and their singletons. A long tree prefix is a coefficient, not a set of variation directions. The estimates of unpaired norms stay in the unmodified measure.

Consequently, uniformly for $0\le t\le1$ and these $W$,
$$
  E W e^{itU_m(r_m)}(U_m(r_m)-\mathcal D a_{h_m})=o(1),\qquad
  \|\langle a_{h_m},\partial U_m(r_m)\rangle-\|r_m\|_{\ell^2}^2\|_1=o(1).
$$
For the second identity, step 1 with the $O(1/m)$ field bounds the unaligned terms by the PS71 logarithmic losses times $m/\lambda=o(1)$ with power slack. The aligned term is the counting adjunction with $d_{\rm c}h_m$. The divergence paired with $W$ differentiates only the exponential. Integrate the resulting scalar characteristic equation from $E W$, as in BF74, and use $\|r_m\|_{\ell^2}^2\to\|dh\|_2^2$. This proves (3).

We also use **unconditional** joint convergence for any fixed list of these volume arrays, the difference arrays $r_m$ and the planes, to the MF70 Gaussian with covariance the Gram of their $P$ projections. For this, take the mixture itself as source and phase in GX71 §3. The plane sums in step 1 preserve the first Green difference bound $O_K(\log(2m)/m)$, total absolute weight $O(m^2)$ and annular bound $C/K^2+o_K(1)$ of PC71 §4. Thus the adjunction proof is unchanged. In MF70 §3 the additional rescaled transforms are bounded by $C_j(1+|p|)^{-j}$ by finite differences, with limits the transforms of $r$ or $dh$. This proves the same joint characteristic limit. On even tori use the same lifts for each fixed enlargement before sending it to infinity. Changing the root by a common trunk preserves the **unconditional** vector law by the rotation averaging in MF70 §1. For (3) keep the root fixed when changing paths, using PC71 as above. One can choose it at the lower corner of one fixed enclosing grid. All products below can be computed with that exterior root.

## 3. Which directions the exterior supplies

In $\mathcal H$ the orthogonal complement of the closed span of $Pr$ for smooth two-forms supported compactly outside $\overline D$ consists exactly of the closed forms supported in $\overline D$. Indeed pairing with a closed form drops $P$, and smooth tests detect vanishing off $\overline D$. This subspace is $\mathcal H_D$. To see the inclusion that matters, shrink a supported closed form slightly about the center of the rectangle, then mollify within the margin. These operations preserve closedness and approximate in second norm. A smooth closed two-form with compact support inside the rectangle has a compactly supported primitive there. In coordinates $(s,y)$ write it as $ds\wedge B+C$. Integrate $B$ from the lower end to $s$ to obtain a tangential one-form $H$. Then $dH=ds\wedge B+C$ since $\partial_s C=d_yB$. Above the support $H$ is a compactly supported closed one-form of the three tangential coordinates. It is $d_y f$ there with $f$ compactly supported inside the tangential box, by path integration and subtraction of the constant on the connected outer collar. Subtract $d(\chi(s)f(y))$ from $H$, switching $\chi$ from zero to one above the support and below the top face. This gives the required primitive.

Thus for every fixed $\delta>0$ choose $h_i$ supported compactly in $D$ and $r_i$ supported compactly outside $\overline D$, smooth, with
$$
              \|u_i-dh_i\|_2+\|w_i-Pr_i\|_2<\delta .               \tag{4}
$$
Use a common exterior root in the lattice. Compute the volume readings $R_m$ of the $r_i$ on paths lying entirely in the exterior. This is possible by covering their supports by finitely many exterior boxes with positive margins, partitioning smoothly, and using fixed polygonal coordinate trunks in the connected exterior followed by monotone paths in each box. Round with the margins retained. Use a common trunk from this root to the original interior root for the plane list. All are permitted path families after a fixed enlargement, and the common rotation on the original list does not change $F$. Use the tree of §2 for the compact curls, denoting these readings by $H_m$. In comparing trees one may keep the same exterior root by prepending a common trunk to the enlarged tree. In (3) one can instead choose the original enclosing grid for the compact curls, changing their paths only in the unconditional comparison.

## 4. Passing to random conditional laws

Use first a bounded Lipschitz $F$. By unconditional joint convergence, (4) and Cauchy–Schwarz,
$$
 \limsup_m E\,|F(M_m)-F(H_m+R_m)|\le C_F\delta ,
$$
where $M_m$ in this display uses the common exterior trunk. This uses a **bounded continuous difference**, with the small second moment needed only for the limiting Gaussian error. It does not claim second-moment convergence of the Wilson sums. Conditioning is contractive for this error.

Equation (3) for all linear combinations gives conditional convergence in mean on bounded continuous tests of $H_m$ to the fixed Gaussian list $H$ with Gram $\langle dh_i,dh_j\rangle$. Use smooth compact tests by Fourier inversion and unconditional tightness for the tails. Since $R_m$ is exterior measurable and tight, a finite net of its values on a large compact set and the Lipschitz bound give
$$
 E\left|E[F(H_m+R_m)\mid\mathcal E_m]-\int F(H+R_m)\,d\Pr_H\right|\to0 .
$$
The list $R_m$ converges to the Gaussian with Gram $\langle Pr_i,Pr_j\rangle$. Apply this argument simultaneously for the finite list of functions. Couple the Gaussian approximants with $U,V$ using the same independent Gaussian coordinates on the two orthogonal subspaces in §1. By (4) the first-norm difference in the predictions is $O_F(\delta)$. Send $\delta$ to zero, for instance testing the prediction vector against bounded Lipschitz functions. General bounded continuous invariant $F$ follow by tightness of the original magnetic list, uniform approximation on compact balls and averaging the approximants over color rotations. This proves (2).

The order in (2) is for a fixed continuum box on the scales (1). It is not uniform for a box length tending to infinity with the bare coupling. It also does not assert that conditioning on a smaller selection of exterior links yields the same prediction.
