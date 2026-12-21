# WG139. A common positive precision for the projected Wilson forecasts

21 December 2026 UTC. Working argument on [PF138i §3](pins138i.md), [CG137 §§1–4](period137.md), [KL67](kernel67.md), [WA67](ward67.md), [SH67](shell67.md) and their stated local inputs. Same-family exploration, independent verification open.

Section 7 proves the stronger coupling range $\beta\ge h^9\log^4(2h)$ by retaining the full inverse precision. Sections 1–5 give the construction used there.

## 1. Integrated bound

Use ordinary isotropic four-dimensional pure SU(2) with probability Haar, Wilson cost $\beta(1-\operatorname{ReTr}U_p/2)$, even spatial side $s$, $V=s^3$ and $8\mid M$. The transfer $R_{\rm tr}$ has both spatial halves, temporal integrations, gauge projection and its own Perron divisor. For ordinary antipodes $X,Y$ write $Q$ for the law with density $R_{\rm tr}^{M/2}(x,y)^2/Z_{\rm ord}$ and $P$ for the law with density
$$
 (P_0 R_{\rm tr}^{M/2})(x,y)^2/Z_0,\qquad Z_0=\operatorname{Tr} P_0 R_{\rm tr}^M .
$$
Both squares are pointwise. The eight-sign average $P_0$ is applied on each arc before multiplication. Use each law's own posteriors for the triangular costs $v_i$ of PF138i, revealing $X$, then $Y$ in any fixed raw link order.

Assume the elementary face tail and rectangle inputs of CG137, including $\log\beta\le C_0 MV$. Let $h$ be a sufficiently large integer, $R$ dyadic, $L=\log(2R)$, with
$$
 h^{3/2}\sqrt{\log(2h)}\le R\le 2h^2,\qquad
 1024R\le\min(s,M),\qquad \beta\ge h^{11}\log^5(2h).
$$
Then
$$
 \boxed{\quad
 \max\left(\log Z_0,E_P\sum_i v_i\right)
 \le I_P(X;Y)\le C[Vh^{-3}\log(2h)+\log(2+\beta)] .\quad}            \tag{1}
$$
The ordinary assertion holds with $Q,Z_{\rm ord}$ in place of $P,Z_0$. Constants may depend on $C_0$. As in [FR138 §1](finite138.md), the proof works on the four [G4](four138.md) rectangles with their own volume, imposing the length bound on the shortest side. All patches lift without winding around the torus. The single-face input, the two-axis static rectangle argument and temporal reflection in the cited estimates use the individual even periods.

Use CG137's spatial boxes with sides in $[h,2h)$, rooted axial trees and one known corner crossing per neighboring pair. Call their raw links $W$ and the remaining ones $S$. The proof replaces CG137's restriction $h^4 L\le cR$ and pays for the actual number of seam faces. With $h$ a sufficiently small constant times
$$
 \min\left\{(\beta/\log^5(2\beta))^{1/11},
         \big(\min(s,M)^2/\log(2+\min(s,M))\big)^{1/3}\right\}
$$
rounded down one may take the first dyadic $R$ above the lower endpoint. The first term alone at logarithmic running gives information per site at most $C\beta^{-3/11}\log^{26/11}(2\beta)+C V^{-1}\log(2+\beta)$.

## 2. Cut off the Green function before forming the common quadratic form

Let $C_s$ denote spatial forward curl, acting separately in each color. For the scalar Green function $G$ of SH67 use a smooth even time cutoff $\chi$ equal to one through radius one and zero from radius two. Sample a fixed nonzero smooth bump supported on $[-1,1]^3$ at scale $R$, and normalize the resulting $a$ in counting $\ell^2$. Put $a_o(x)=a(x-o)$ and
$$
 \omega(x-y)=\sum_o a_o(x)a_o(y),\qquad
 g(t,x)=\chi(t/R)\omega(x)G(t,x),\qquad \psi=\delta_0-\Delta g .
$$
Here $\Delta$ is the positive four-dimensional cubical Laplacian. Thus $\omega$ is supported on $[-2R,2R]^3$, the differentiated shell lies within $3R$ in each coordinate, $\omega(0)=1$ and differences of order $j$ cost $O_j(R^{-j})$. Evenness gives $|D\omega(x)|\le C(1+|x|)/R^2$ for a spatial first difference. The same first-difference bound holds in four dimensions for the product cutoff. With $z=(t,x)$ the product rule and the Green difference bounds in [W10](ward10.md) give
$$
 |\psi(z)|\le C R^{-2}(1+|z|)^{-2},\qquad
 |D\psi(z)|\le C R^{-2}(1+|z|)^{-3}.
$$
Indeed the delta contribution cancels exactly. The remaining terms have a second cutoff difference multiplying $G$ or a first difference multiplying $DG$, with bounded shifts, supported within $O(R)$. Differencing once uses the third cutoff and second Green differences too. In particular
$$
 \sum_t\|\psi_t\|_2^2\le C L/R^4,\qquad
 \sup_t\|\psi_t\|_1\le C/R,\qquad
 \|D_s\psi_0\|_1\le C L/R^2 .
$$
These are counting norms. The shell need no longer avoid the origin.

Set $H(t,x)=g(t,x)+g(t+1,x)$ as in SH67 (3). The equality $H(-1,x)=H(0,x)$ and the $O(R)$ bound on the summed absolute first differences persist. Apply SH67 (1) to the paired positive times with the displayed squared-norm sum, and (2) at zero. The resulting second norm is at most $C(\sqrt L/R^2+R/\sqrt\beta)$. The spatial half-score correction at zero in KL67 §1 costs $C(L/R^2+1/\sqrt\beta)$ by the differentiated $\psi_0$ bound and the same last-step path sorting. The incident interior variation and cube errors of WA67 (5)–(6) sum against $O(R)$ as before, and changes of shell paths use $\sum_t\|\psi_t\|_1=O(1)$. The boundary stencil has absolute row sum $O(L)$. Thus KL67 §1 on each arm, adding both outward contributions as in CG137 (4), yields under $Q$
$$
 \left\|\mathcal S_e+(T^Y F)_e\right\|_2
 \le C(L/R^2+RL^{3/2}/\sqrt\beta),\qquad
 T=C_s^*(I+2\omega K_\infty),\qquad
 K_\infty(x)=G(0,x)+G(1,x).                                         \tag{2}
$$
Here $\omega K_\infty$ denotes convolution with the pointwise product kernel. $\mathcal S_e$ is the left score of $Y_e$ given $X,W$ divided by $\sqrt\beta$, $F_p=\sqrt\beta\,\operatorname{Im}Y_p$ in face-base coordinates, and $T^Y$ uses coordinate paths from each output to each input after the scalar stencil has been formed. The pins in $W$ change only the normalizer for this derivative on a free link. Both arms have the sign in KL67 §1, since the cubes on each outward side have the starting spatial face as bottom. There is no prescribed incoming time link here.

## 3. A single positive quadratic form on the free links

Use CG137's centers $Y^0$ and variables $q_e=\sqrt\beta\log(Y_e(Y_e^0)^{-1})$, zero on known links. $Y^0$ agrees with $Y$ on $W$ and uses the tree route through a known crossing when necessary. Set $F^0_p=\sqrt\beta\,\operatorname{Im}Y^0_p$. We construct a quadratic polynomial of $q$ with gradient $b+Bq$ depending only on $W$. Every rotation below brings color by adjoint action back to a root.

For its local part take
$$
 \frac12\sum_p
   \left|O_p F^0_p+\sum_e(C_s)_{pe}O_{p,e}q_e\right|^2 .
$$
Use paths from the root of the box of the face base to that base and to each edge tail. Within a box follow its tree. For one seam use the known straight coarse product to the next root and that box's tree. At two seams use coarse coordinate order. Choose the same root on a single seam for all its faces, or equivalently rotate the entire expression on that face by a common orthogonal map.

This part gives
$$
                      B\ \ge\ c(h^3\log(2h))^{-1} I                 \tag{3}
$$
once the other part is positive semidefinite. Indeed in two neighboring boxes the internal and common seam terms are scalar curl squares in common frames. An internal face's own root frame differs by one common rotation on all its terms. Discard the double-seam terms for the lower bound. For internal links the axial solution of CG137 §2 uses $O(h)$ faces, confined for direction $j$ to its particular $j$ coordinate. Each such slice has $O(h^2)$ links in that direction. This costs $O(h^3)$ times internal curl energy. For a crossing close through both trees and the known crossing. All other velocities on the loop are zero. In the open pair rectangle write $D$ for vertex difference, $C$ for curl and $\mathcal L=C^*C+DD^*$. For the oriented closed loop $z$, $D^*z=0$ and $D^*\mathcal L^{-1} z=0$ by applying $D^*$ and using zero sum, as in CG137 (7). Thus $|\langle z,v\rangle|^2\le\langle z,\mathcal L^{-1}z\rangle\|Cv\|^2$. In direction $j$ the mixed differences in $\mathcal L$ cancel, leaving the path sine block $D_jD_j^*$ and the two transverse cosine blocks $D_i^*D_i$. Their eigenvalues are $4\sin^2(\pi k/(2n_i))$, starting at one in index for the sine block and zero for cosine. This proves invertibility. For one straight segment the transverse coefficient squares are at most $C h^{-2}$. Bound the inverse eigenvalues by $C h^2/(1+|k_\perp|^2)$ and sum longitudinally by Parseval at cost at most $C h$. The remaining two-dimensional sum is $O(\log(2h))$. The loop has boundedly many segments, there are $O(h^2)$ crossings per seam and the rectangles have bounded overlap. This proves (3).

For the nonlocal part use, on each lift of a bump and its one-step collar,
$$
 \sum_o E_{\rm grid}
 \left\langle a_o(O F^0+C_s O q),\,
 K_\infty\,a_o(O F^0+C_s O q)\right\rangle .                        \tag{4}
$$
Sum once over torus translates. In $C_s O q$ the rotation acts at each edge tail before applying curl. In the gradient the output rotation $O^*$ therefore factors out before differencing. All occurrences of $O$ in each squared form use the **same** path system on all bases. Use $K_\infty$ on the lifted finite lists. It is positive by the multiplier integral of $(1+\cos p_0)/\sum_{j=0}^3 |e^{ip_j}-1|^2$ over time momentum, as in KL67 §3. The singularity is integrable. Before rotations the gradient stencils satisfy $2\sum_o C_s^* a_o K_\infty a_o=2 C_s^*(\omega K_\infty)$ exactly. For each entry at displacement $x$ the sum over $o$ of absolute values of those differentiated stencils is bounded by
$$
 C[(1+|x|)^{-3}+R^{-1}(1+|x|)^{-2}]
$$
on their support, by the product rule, Cauchy on translates and $\|Da\|_2\le C/R$. Both row and column sums are $O(L)$. This differentiates the weights before taking absolute values. It avoids a negative error of order $1/R$ in the precision.

## 4. Charge the path change on the actual face first

In each patch choose a dyadic cube in **coarse box indices**, of side $d$ in $[16R/h,32R/h)$, centered on the box of $o$ and shifted by independent uniform integers from $0$ to $d/4-1$ in each coordinate. The patch with collar stays inside this cube. In the common lift descend to each required box in the dyadic hierarchy by moving between lower corners in coordinate order. Each straight coarse move is the concatenation of the known root products, hence a straight path of fine links in $W$. End on the box tree. This defines $O$ on face bases and link tails. Taking an average in (4) defines one deterministic precision from $W$.

For two bases of a face in different boxes let $k$ be the side of their least common dyadic cube. At each dyadic scale $l\le d/4$ the chance of different cells is at most $3/l$ since the coarse indices differ by at most one in each coordinate. Hence $E_{\rm grid} k\le C L$. Cancel the common path prefix in relative rotations. The sum of square roots of remaining segment lengths is at most $C\sqrt{hk}$ by dyadic summation. In one box it is at most $C\sqrt h$. For any pair in the patch use $C\sqrt R$. Sorting segments in the lifted grid and canceling collinear pieces therefore costs, against the direct short face path or the direct coordinate path respectively,
$$
           C hk/\sqrt\beta,\qquad C h/\sqrt\beta,\qquad C R/\sqrt\beta
$$
in second norm under $Q$, by [W10.6](ward10.md) and [WA67 (3)](ward67.md). Explicitly each exchange of lengths $u,v$ costs $C\sqrt{uv/\beta}$ and each original pair is exchanged at most once. The sides used are below half the corresponding periods. For local face frames the same local bounds hold with $k=O(1)$ even at seams. The adjoint action changes by at most twice the chord. These are norm estimates at fixed grid followed by grid averaging.

First put the actual $O F$ in place of the affine face array in the gradient stencils of (4) and likewise in the local gradient. Compared with $T^Y F$ in (2), the error at each output is $O(RL^{3/2}/\sqrt\beta+R^{-10})$ in second norm. Indeed truncate each scaled face at $C_1\sqrt L$ using its Gaussian tail, use the last path change above and pay the absolute row sum. Applying the long path change separately to $q$ could cost an additional factor from the size of $q$.

Now replace $O F$ by $O F^0+C_s Oq$ and likewise in the local part. The following bounds use the full ordinary law. By CG137 §2 and the elementary scaled face tail,
$$
 \|q_e\|_p\le C\sqrt p\,h \quad\text{inside one box},\qquad
 \|q_e\|_p\le C\sqrt p\,h^2 \quad\text{on a seam},\qquad p\ge2 .
$$
Indeed internal closings use only $O(h)$ faces. Moreover $\|q_e\|_2\le C h$ even for seam links by the bounded-segment loop through the corner crossing and W10.6. Truncating at $C_2 h^2\sqrt L$ and using this last second moment gives $\|q_e\|_4^2\le C h^3\sqrt L$ on seams. All polynomial truncation errors here can be made $O(R^{-12})$ by increasing the constants, since $h\le R$.

Expand the face as in CG137 §3, integrating from $Y$ back to $Y^0$. After extracting its signed incidence with each $q_e$ transported by the actual short face path, the error in norm pointwise is at most
$$
 C\sum_{e\in p}\left(|q_e|\,|1-Y_p|+|q_e|^2/\sqrt\beta\right).
$$
This follows by replacing the final face holonomy by identity in the derivative and bounding the scaled second derivative along the exponential arcs. The error has second norm $O(h^2/\sqrt\beta)$ on internal faces and $O(h^3\sqrt L/\sqrt\beta)$ on other faces. For the remaining incidence replace each short route by the relative rotations of the common frame. At an internal face, a loop in the tree and one face path costs $O(h/\sqrt\beta)$ also in fourth norm since it is a concatenation of a bounded number of internal closings with $O(h)$ faces per filling. Multiply by the internal fourth norm of $q$. On a seam truncate $q$ as above, pay the local path cost $C hk/\sqrt\beta$ and average over the common grid **before squaring**. Thus for every patch containing a given face the averaged second norm of its error is bounded by
$$
 C h^2/\sqrt\beta\quad\text{internally},\qquad
 C h^3L^{3/2}/\sqrt\beta+C R^{-12}\quad\text{otherwise}.
$$
Only $O(V/h)$ faces touch seams. By the triangle inequality at each output, then the $O(L)$ row and column bounds of §3 acting on the list of these errors, (2) yields
$$
 E_Q\left|\mathcal S+b+Bq\right|^2
 \le C V\left[\frac{L^2}{R^4}+\frac{R^2 L^3+h^5 L^5}{\beta}+R^{-18}\right].   \tag{5}
$$
The squared norm sums over the free links. The same estimate holds with the Lebesgue chart score in place of $\mathcal S$. Indeed the scaled differential error costs $O(h^2/\sqrt\beta)$ in second norm per link by the microscopic fourth moment of the score. For the log Haar Jacobian, the probability of angle $>\pi/2$ is $O(e^{-c\beta/h^4})$. Use CG137 §3's one-link upper on angular density $C(1+\beta)^3\sin^2\theta$ and split at $\pi-\theta=e^{-c'\beta/h^4}$ with $c'$ sufficiently small. This controls the cotangent singularity because $\beta/h^4\gg\log(2+\beta)$. These arguments do not require $h^4 L\le cR$.

## 5. Project before squaring

Let $\Phi=R_{\rm tr}^{M/2}(X,Y)\sqrt{\mathcal J}$ where $\mathcal J$ is the chart Haar Jacobian on $S$. The conditional normalization at each $X,W$ is constant under these derivatives. Thus the chart version of the left side of (5) equals
$$
          Z_{\rm ord}^{-1}\|(2\nabla_q+b+Bq)\Phi\|_2^2
$$
in Haar on $X,W$ and Lebesgue on the chart. The same expression for $P$ uses $P_0^X\Phi$ and $Z_0$. The operator commutes with this projection since the coefficients and charts use only $W$. Orthogonal contraction and $Z_{\rm ord}/Z_0\le8$ by [NP137](project137.md) give (5) under $P$ with an extra factor of at most eight, as in PF138i (6).

Use the common Gaussian of precision $B$ and mean $-B^{-1}b$. At fixed finite size the conditional density square root vanishes at the chart boundary from the Haar factors, allowing the zero extension in [KL67 §4](kernel67.md). Gaussian log-Sobolev, (3), (5) and subtraction of the divergence of the mixture given $W$ from the same Gaussian yield
$$
 I_P(Y_S;X\mid W)
 \le C V h^3\log(2h)
 \left[\frac{L^2}{R^4}+\frac{R^2 L^3+h^5 L^5}{\beta}+R^{-18}\right]
 \le C V h^{-3}\log(2h).
$$
The coarse part costs $I_P(W;X)\le C[Vh^{-3}\log(2h)+\log(2+\beta)]$ by PF138i §3. In brief the trees are independent Haar by nonroot gauge rotations at $Y$. The disjoint coarse paths give conditional product densities at most $C(1+\beta)^{3/2}$ per path by leaving one constituent link free. After a tree of coarse products at most three wraps lack a three-side prediction. Every other closing has mean squared deviation $O(h^4/\beta)$ by square filling and the marginal face bound. Compare with a normalized spherical tilt about that prediction of strength $\beta/h^4$ to pay $O(\log(2h))$ in relative entropy per closing. This calculation reorders the full information only. In the original order $v_i$ is bounded by the corresponding conditional relative entropy, whose means sum to that same information. For the log heat use affinity against the product of the actual marginals. Its upper is $1/\sqrt{Z_0}$ by the norm-one positive amplitude and its lower is $e^{-I_P/2}$ by Jensen. This proves (1). The ordinary proof omits the projection.

**Scope.** This is a bound on a sum in expectation. It does not compare the laws uniformly at deliberately assigned pins. There is one field and a common deterministic average of frames, with no independent draws of Wilson histories. The volume factor remains. At fixed physical aspect $s,M\asymp m$, even the largest allowed $h$ leaves $V h^{-3}$ growing at least linearly in $m$. An independent neutral two-state sector of physical energy $\epsilon_m\to0$ adds $\log(1+e^{-M\epsilon_m/m})$ to log heat regardless of its stationary rarity. Its centered unit vector contracts by only $e^{-\epsilon_m t/m}$ over another $t$ steps after any previous wait. The zero-mode-deleted massless boson gas has order $(L_{\rm phys}/\log L_{\rm phys})^3$ log heat at physical period $C\log L_{\rm phys}$ as in [GA30](activation30.md). At logarithmic running on the [AP138](application138.md) cubic sizes the available upper still allows that growth. Neither control is an identified Wilson factor. The projected excess at the finite crossing, GA30's sublinear total, the interacting match and the vacuum on the intended theory remain open.

## 6. Source contacts and controls

Continued the distinct [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) reading records. These are selected proof steps and statements. No number-theoretic assertion enters (1).

* The [Euclidean geometry introduction, lines 55–102][e] distinguishes one common label on a triangle from three labels on separate edges, and treats collinear reuse. In [Arithmetic tensor geometry, lines 2013–2064][a] the error accounting separates Euclidean displacement from divisibility and counts the placements of errors. [Lines 2085–2117][w] repeat the pairwise binary wires to test several value bounds with the same placement. In (4) one frame is chosen for **every** vertex of a patch. Merely estimating pairwise changes would not prove positivity of the simultaneous form.
* The [adelic comparison outline, lines 470–505][d] combines approximations made separately at different places by a number-field trace and a weighted height argument. The [simultaneous comparison, lines 957–995][s] handles opposing mixed placements by successively halving their coefficient, taking the copy limit first. Here there is no height comparison. The exact sum of the differentiated windows recovers the scalar operator and the remaining transport errors are integrated in the actual law.
* In the [Dedekind zeta application, lines 5813–5876][z] rare occurrences pay a binomial count. [Lines 6069–6138][f] choose the minimizing clause after lowering, the maximizing facet before lowering, and preserve the characteristic-zero sector across the auxiliary comparisons. In (5) the sparse list of seam faces is deterministic, its size is charged before spatial summation, and the projection is on the same original amplitude throughout.
* Levent Alpöge's [outline](https://alpo.ge/remark.pdf) p. 1 and p. 4 items 8–10, 12 and 14–16 describes iteration to gain multiplicity at roughly square-root depth. The cost and divisibility of the lifts, a common Bessel period and further averaging over characters are separate steps. In the unofficial November mirror [weighted compositions, lines 10–45][n0] retain the product of denominators, [the tower argument, lines 15–41][n1] uses all three rung inputs up to its last even level and [the seesaw argument, lines 82–149][n2] retains both normalization factors and decay conditions. No lift multiplicity is credited to the Wilson estimate. The spatial grid average within one law creates no independent samples.
* Separately, Andrew Sutherland's [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) identify the December Alpöge–Anonymous–Claude work. The unofficial mirror's [M40988][m0] gives the profile, [M29208][m1] the shares and two displaced comparisons, and [M62381, lines 20–112][m2] takes a ceiling of a square root with a strict loss margin. [M24888, lines 88–112][m3] uses a common enlarged scale for the family of indices and [M77734, lines 93–112][m4] majorizes both witness constants. No comparison of these mirrors with official archive bytes or Lean replay was made. The square root in the lower choice of $R$ here pays the actual differentiated shell error.

The targeted default-branch and open PR searches used Wilson conditional Fisher, Wilson heat Gaussian and Green operator curl. The returned material supplied no further estimate. For the Cartesian product calculation compare Fan Chung and Shing-Tung Yau, [§5, Theorems 4–5](https://www.math.ucdavis.edu/~saito/data/discr-harm-anal/chung-yau-disc-green.pdf#page=12) on a scalar Dirichlet problem. The one-form version with mixed boundary conditions here follows from CG137 §4 by the displayed two-dimensional transverse sum. The literature search on Wilson conditional information and weak-coupling Green functions supplied no additional dynamical premise.

[Exact finite controls](gram139.py) check the open three-dimensional seam including a free null mode if the anchor is removed, the one-form inverse and mixed boundary conditions, the differentiated taper and a failure of incompatible pairwise signs, projection before squaring, and the exponent budget. These checks cannot certify the imported Wilson estimates or the analytic asymptotics.

[e]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L55-L102
[a]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2013-L2064
[w]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2085-L2117
[d]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L470-L505
[s]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L957-L995
[z]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L5813-L5876
[f]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6069-L6138
[n0]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Formalism/ThetaLiftIndependence/Statement.lean#L10-L45
[n1]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/TwistedOperators/BesselPeriodAscentOfTowerRungs.lean#L15-L41
[n2]: https://github.com/homeowmorphism/riemann-hypothesis-original/blob/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src/Development/AbelianVarietyTheory/Proofs/DecoratedLatticeProofs/SeeSawDoubleStepLinearRelationsPeriods.lean#L82-L149
[m0]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12-L30
[m1]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L16-L60
[m2]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62381.lean#L20-L112
[m3]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24888.lean#L88-L112
[m4]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M77734.lean#L93-L112


## 7. Keeping the inverse precision improves the power to one third

There is a stronger version of (1) on the same local inputs. Keep all size and tail hypotheses of §1, replacing its conditions on $R,\beta$ by
$$
 R\ \text{the first dyadic integer at least } h^{3/2}\sqrt{\log(2h)},
       \qquad \beta\ge h^9\log^4(2h) .                              \tag{6}
$$
In particular one may now use a sufficiently small constant times
$$
 \min\left\{(\beta/\log^4(2\beta))^{1/9},
         \big(\min(s,M)^2/\log(2+\min(s,M))\big)^{1/3}\right\}
$$
rounded down. For the coupling-limited choice the bound on $I_P/V$ and $\log Z_0/V$ is
$$
 C\beta^{-1/3}\log^{7/3}(2\beta)+C V^{-1}\log(2+\beta) .
$$
This improves the estimate on the original projected forecasts. The upper on the total remains too large for the physical test.

**Proof.** In §§2–4 through the face error bounds, $\beta$ enters through the original face and path assumptions, $R\le\beta$, and for the chart $\beta/h^4\gg\log(2+\beta)$. All hold under (6) and the retained inputs. Instead of taking (5) to the least eigenvalue throughout, measure the chart error vector $u$ in the squared norm $|B^{-1/2}u|^2$.

Collect all linear parts of the face arrays in §§3–4 into one map $\mathcal D$. The local entries are the rotated incidences. For each bump and grid the entries are
$$
             \sqrt{2}\,K_\infty^{1/2} a_o C_s O q
$$
as linear functions of $q$, using the positive square root on the finite patch and the grid probabilities as weights of the direct sum. Thus $B=\mathcal D^*\mathcal D$. Replacing the actual faces with affine arrays in the gradient gives a difference $\mathcal D^*e$, where $e$ is the list of the errors in these arrays, with exactly the same output factors $\sqrt2 K_\infty^{1/2}a_o$ in the nonlocal part. Since $\mathcal D B^{-1/2}$ is an isometry,
$$
                       |B^{-1/2}\mathcal D^*e|^2\le\|e\|^2 .         \tag{7}
$$
This requires the identical frame in both factors of (4). The use of $e$ here is pointwise at the original sample.

On a patch the kernel $K_\infty$ has absolute row sums $O(R)$ by its inverse-square decay. Restricted on both sides to the seam faces the bound improves to $C(L+R/h)$. Indeed their bases lie on a bounded number of translates of coordinate plane arrays with successive planes at least $h$ apart. In a ball of radius $r\ge1$ there are at most $C r^2(1+r/h)$ such bases, counting all orientations. Sum on dyadic annuli using the kernel bound. Symmetry gives the column bounds. To separate the two sets use the squared triangle inequality **after** applying the square root, so these restricted bounds suffice.

For the seam term the grid average is now after squaring. At fixed grid the seam error estimate in §4 was $C h^3\sqrt L(1+k)/\sqrt\beta+O(R^{-12})$ in second norm, before using the first moment of $k$. For the several tails in a face use the largest common side for the face, with the identical boundary probability estimate. Summing $l^2\Pr(k>l)$ over dyadic $l<d$ gives $E_{\rm grid} k^2\le C d\le C R/h$, using the bound at $d/4$ also for $d/2$. Within a single box use $k=1$. Thus, summing with $\sum_o a_o(x)^2=1$ at each face, using the seam fraction $O(1/h)$, and including the local part at the same upper costs,
$$
 E_Q\|e\|^2
 \le C V\left[\frac{Rh^4+(L+R/h) h^5 L (R/h)}{\beta}+R^{-20}\right]
 \le C V\left[h^6 L^2/\beta +R^{-20}\right].                         \tag{8}
$$
No normalized probability of an individual coarse reading has been divided out.

For the chart differential before applying $B^{-1/2}$ the squared error at a link is bounded in expectation by $C\|q_e\|_4^2/\beta$ by the score fourth moment. The §4 bounds cost $C h^2/\beta$ on internal links and $C h^3\sqrt L/\beta$ on $O(V/h)$ seam links. The cotangent estimate is unchanged. The long transport comparison on the actual face and the shell still cost the first two corresponding terms of (5). Pay (3) on just these terms and the chart correction. With $\mathcal S_{\rm ch}$ denoting the chart score, this gives
$$
 E_Q|B^{-1/2}(\mathcal S_{\rm ch}+b+Bq)|^2
 \le C V\left[
 h^3 L\left(\frac{L^2}{R^4}
     +\frac{R^2 L^3+h^2\sqrt L}{\beta}+R^{-18}\right)
     +\frac{h^6 L^2}{\beta}\right]
 \le C V h^{-3}\log(2h).                                            \tag{9}
$$
In the last step $R^2\asymp h^3 L$ and $\beta\gtrsim h^9 L^4$. The coefficient $B^{-1/2}$ also depends only on $W$, so the projection in §5 still costs at most eight. Rescaling the Gaussian log-Sobolev inequality by the full linear map $B^{1/2}$ bounds the conditional divergence by half the weighted squared score, with no further inverse eigenvalue. Subtract the mixture divergence and use the same coarse information bound. This proves (1) under (6).

A direct use of the full kernel norm $O(R)$ also on the seam in (8) would cost $V h^4 R^2 L/\beta$, a power of $h$ too large at the specified width. Neither replication of the observed frame nor the assumption that a rare seam has zero cost would justify (9). [Exact controls](gram139-extra.py) check the weighted projection, the seam restriction and grid second moment on finite examples, and the exponent calculation.

