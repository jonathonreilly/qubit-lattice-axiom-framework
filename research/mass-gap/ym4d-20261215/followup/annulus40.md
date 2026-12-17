# OA40. The rooted determinant across an annulus and separation below cubic coupling

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, shaudit40. Same-family working argument, no independent or formal verification. This extends [SH40](shield40.md) on its stated local Wilson inputs and [SR40](surface40.md), with earlier hypotheses from [fe39612f](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/fe39612fbedc79a1e731f2f47b61a5b3d04532e3). No phase, spectral bound, tuning or continuum identification is assumed.

In the ordinary isotropic four-dimensional pure Wilson SU(2) law with product probability Haar and weight proportional to $\exp[-\lambda^2\sum_p(1-\operatorname{Re}U_p)]$, real part the half trace, take any fixed $\delta>0$ and
$$
              m^{4/3+\delta}\le\lambda=\sqrt\beta\le m^9 .
$$
Use even tori with minimum period divided by $m$ tending to infinity, or the stationary Perron law by taking infinite time first at fixed spatial cutoff. For the full internal links $I$ of a side-$m$ cube and the links $O$ avoiding the concentric side-$Dm$ cube,
$$
 \limsup_{m\to\infty}\mathbb E\|\mathcal L(I\mid O)-\mathcal L(I)\|_{\rm TV}
                        \le C/D                                      \tag{1}
$$
for every sufficiently large fixed $D$, with TV the supremum over events. In particular the simple time vacuum conclusion of SH40 §7 holds in this range for those countable local systems. We give the changes to SH40, retaining its numbering with the prefix SH. The argument does not assert uniformity in conditioned values or relative contraction of a decaying signal.

Take the dyadic open cube $Q$ of SH40 with side $M\asymp Dm$, corner root $q$. For fixed $D$, eventually $M^{4/3+\delta/2}\le\lambda\le M^{10}$. Constants in vanishing terms may depend on $D$ when specified. As there, $\lesssim$ permits fixed powers of $\log M$ and $C$ denotes an ordinary bound. We first give the determinant improvement, independent of the moment comparison.

## 1. An inverse tested from the interior

Use SH (4), (6), (8), (10) with chart radius $\mathcal M(A)<M^{6/5}$, and let
$$
 S=(d^*T_A)^{-1}d^*,\qquad T_A=-d+P_A,\qquad K=G_0d^* .
$$
The domain of $d^*T_A$ consists of vertex variations vanishing at $q$, its range has mean zero. For link arrays $v$ supported in $J$ and $w$ supported in $F$, assume both $q$ and every endpoint in $F$ are at distance at least $cM$ from $J$ for some fixed $c>0$. Then for $V_d=-\log|\det d^*T_A|$,
$$
       |V_d''[v,w]|\le C_c M^{-1}\lambda^{-2}\|v\|_2\|w\|_2 .       \tag{2}
$$
The directions in this estimate can be very asymmetric relative to the root.

Indeed put $B=K P_A$ **without** subtracting a value at the root. By SH (4) its norms on $\ell^\infty$ and $\ell^2$ are at most
$\rho=C(1+\log M)^C M^{6/5}/\lambda\le M^{-1/10}$
eventually. The second bound uses the $k_3*(|A|\,|\xi|)$ estimate there, with either endpoint for the vertex argument. For a unit link source $f$ supported on $J$ solve
$$
 z=-(1-B)^{-1}K f,\qquad L=(1-B)^{-1}\mathbf1,
 \qquad S f=z-L L(q)^{-1} z(q).                                    \tag{3}
$$
Here $\mathbf1$ embeds a constant color vector and $L(y)$ is a three by three matrix. Indeed $(1-B)Sf=-K f+$ a constant by applying $G_0$, and $L(y)=I+O(\rho)$ uniformly. This proves the rooted formula. It also gives bounded row second norms of $S$ without a support restriction, since the rows of $K$ have bounded second norm. Moreover $\|z\|_2\le CM$ by the $k_3$ absolute sum.

Write $H(r)=\sup_{\operatorname{dist}(y,J)\ge r}|z(y)|$. For $r$ any fixed positive fraction of $M$,
$$
 H(r)\le C/r+C r^{-3}\|A\|_2\|z\|_2/\lambda +\rho H(r/3).
$$
The free term uses the second norm of the $k_3$ tail. In $Bz$ use the pointwise kernel bound on links with an endpoint within $r/3$ of $J$, and the absolute row estimate elsewhere. Since $\|A\|_2\le C M\mathcal M(A)$, the first two terms are $O_c(M^{-1})$ at $r=cM$. Iterate twelve times, changing the fixed fraction each time. The remaining term is at most $C\rho^{12}$. Thus $H(cM)\le C_c/M$. Equation (3) gives the same bound for $Sf$ there since $q$ is also far. In particular this bounds the second norms of the indicated rows of $S$ restricted to columns of $J$. Omitting $L L(q)^{-1}$ would generally violate the anchor or the equation.

In the differentiated log determinant the $T_A''[v,w]$ term vanishes by disjoint support. For $\operatorname{Tr}(T_A'[v] S T_A'[w] S)$ insert the column projection onto $J$ after the second $S$ by cyclicity. The two Hilbert–Schmidt norms are at most $C\|v\|_2/\lambda$ and $C_c\|w\|_2/(M\lambda)$ respectively, proving (2).

## 2. Chart and colors at the new scale

Set
$$
 U=M^{2/3},\qquad s=M^{1/3},\qquad \theta=U/\lambda,\qquad
 \tau=M/\lambda,\qquad e=M^{4/3}/\lambda .
$$
Round lengths by constant factors, choosing dyadic singleton side $u\asymp U$. Thus $e\le M^{-\delta/2}$ absorbs every fixed logarithm. All needed singleton bounds of [CT34 §6](collar34.md) hold since $u^2=o(\lambda)$. Use the following loop cost in place of SH §1 for $r\le C M$,
$$
           g(r)=\sqrt r+r^2/M^{4/3}.
$$
For $\lambda\le M^2$ this follows from SR40 (1)–(2), since $\sqrt\lambda\le M$ and the embedded margins fit. For $\lambda>M^2$ use CT34 §6 with reduced scale $M$, so no period of order $\sqrt\lambda$ is required. Sorting as in [PC39](paths39.md) with the growing orders gives the same simultaneous bounds outside negligible events.

Replace $M^{.88}$ by $U$ in SH (5), (7) and (9). Indeed $g(M)=O(U)$ and the seam count on a radius-$r$ ball gives
$\|B_{\rm tree}\|_{\ell^p(B_r)}\lesssim r^{4/p}+U r^{3/p}$, $p=1,2$. For the squared bound the largest bulk subdivision term $r^4 M^{1/3}$ is at most $C U^2r^3$. The contraction of SH §2 still costs $O_{\log}(\tau)$, giving $\mathcal M(A)\lesssim M^{7/6}$ outside negligible events. Use the inner cutoff $M^{1.18}$ and chart radius $M^{6/5}$ throughout, also in SH §§5–6. Uniqueness and SH (11)–(12) follow as there with the same $\epsilon=M^{-.08}$, since $M^{6/5}/\lambda\le M^{-2/15}$. In particular the open ends in the cubic Hessian are controlled by the normal endpoint term of $E$ or a first difference of parallel edges. The probabilities used for the cutoff and conditional restoration still decrease faster than every power.

For raw singleton or normal variations sharpen the error in SH (9) to
$$
 |\xi_y-b_y v|\lesssim
 \theta\big(k_1(y-x)+k_1(q-x)\big)+\tau k_2(q-x)+\theta^2 .        \tag{4}
$$
The active patch has radius $O(U)$, so the common-color discrepancy costs $O_{\log}(\theta)$ by SH (7) and the loop bound. Through the first feedback on $b v$ use exactly SH (9). Apply the feedback once more to the direct error and first correction. For the varying $\theta k_1(y-x)$ part, $\|A\|_\infty\lesssim U$ and $k_3*k_1\lesssim1$ on the box by four-dimensional shells. This gives $O_{\log}(\theta^2)$ including subtraction at the root. The remaining constant terms are multiplied by $O_{\log}(\tau)$ by SH (5). Every further term is a supremum norm contraction with that same factor. Thus (4) also holds for the error in the derivative of $A$ after its scalar times $v$ term, allowing neighboring indices. The cruder $\tau^2$ in SH (9) would be too large here.

## 3. Uniform ball estimates

We need SH (14) without logarithmic loss. For two prescribed paths with common start to each face, having $O(\log M)$ runs in an $O(M)$ lift, use the proof of PC39 (3) on arbitrary deterministic weights $w$. With $F^P$ its scaled transported face and $u\asymp U$, that proof gives
$$
 \Big\|\sum_x w_x(F^P_x-F^Q_x)\Big\|_{L^2}
 \lesssim d_0\|w\|_{\ell^2}+d_1\|w\|_{\ell^1},\quad
 \begin{cases}
 d_0=\theta+\theta^2 U+\theta U/\sqrt\lambda+\sqrt M U/\lambda,\\
 d_1=\theta(U^{-2}+\lambda^{-1}).
 \end{cases}                                                     \tag{5}
$$
Indeed align the singleton insertion with its own endpoint before differentiating each coefficient, costing $\theta$. For the singleton residual pair the logarithmic-order coefficient with the interpolation of the second and fourth residual norms as in PC39. These give $d_1$. In the divergence keep the frozen curl and $\|k_3 1_{\le C U}*|w|\|_{\ell^2}\le C U\|w\|_{\ell^2}$. The four terms of $d_0$ are respectively the ordinary curl, frame error, final-face Hessian error after square root, and scaled gradient. The paths may be oriented backwards as in PC39. Here $d_0=o(1)$ and $M^2 d_1=e+e^2$ up to fixed factors, all with power slack.

For a radius-$r$ ball and $|w|\le r^{-2}$, change by (5) to the lower and upper paths in the time-odd calculation [AN34 §§2–3](scalar34.md). Their difference on each row is bounded up to logs by $C(d_0 r^{-1/2}+d_1 r)$ using (5) on that row. The square sum over rows, after square root, is $O_{\log}(d_0+d_1 r^{3/2})=o(1)$. AN34 (5), (7) hence give an ordinary constant for the $T$ sum, using $\|w\|_2\le C$ and the same open temporal trunk for all rows of each orientation. Only the segment and embedded path margins enter these two angular identities.

For SH §4a telescope the rotations $\operatorname{Ad}_{g_c}$ down dyadic cells from side $M$ to side $U$, using one vertex per cell. Between a parent and a child of side $l\ge cU$, the difference is $O_{\log}(l/\lambda)$ by SH (7). The $T$ bound on each piece, rescaled by $(\min(r,l)/r)^2$ and summed over at most $C(1+r/l)^4$ cells, costs at most
$$
      C_{\log}(l/\lambda)(1+r/l)^2\le C_{\log}(\tau+e)
$$
per level. The first common rotation preserves the vector norm. This avoids charging $\tau$ on every smallest cell. On the remaining difference to $G$ take $b=\theta$ in SH §4a. By (4) its same-color derivative costs $O_{\log}(\theta+\tau k_2(q-x))$. The field gradient and curl proof there gives $O_{\log}(d_0)$ on the divergence. The residual and differentiated rotation cost $O_{\log}(M^2 d_1+\tau/\lambda)$, since $\sum |w_x| k_2(q-x)\le C$. This proves SH (14).

## 4. The quadratic error

In SH §4b use singleton side $U$ and short kernel radius $s$. In the fourth-moment proof at $r\le Cs$ the costs multiplying the cubic and quadratic norms respectively are
$$
 O_{\log}\big(r^2(U^{-3/2}+1/\lambda)\big),\qquad
 O_{\log}(1+r\theta+r^4/\lambda).
$$
Both are at most polylogarithmic. Freeze one rotation on the ball before changing from $T$ to $G$, costing $O_{\log}(r^2 U/\lambda)=O_{\log}(e)$. Thus the short field $Z$ has polylogarithmic fourth norms. Its crude bound $\mathcal M(Z)\lesssim Ms$ now exceeds the chart radius but $Ms/\lambda=e$. Only this latter smallness is needed in the absorption for $B_1=A-Z$. The term $M^3/\lambda$ is at most $e M^2/s$. SH (15) follows.

In SH §4c the cubic remainder and $B_1$ pair in the normalized reading cost at most
$O_{\log}(M^2 U/\lambda^2+M^2/(s^2\lambda))=O_{\log}(e^2+e)$.
After division by $\lambda$, the two divergences and the residual and coefficient terms cost
$$
 O_{\log}\big((sU+s)/\lambda
        + M^2 s(U^{-2}+1/\lambda)/\lambda\big)=o(1).
$$
The direct derivative on $A$ again loses its scalar term by the color cross product. Equation (4) changes SH (17), after division, to
$$
 O_{\log}\big((M^2\theta+Ms\theta+s\tau+M^2s\theta^2)/\lambda\big)=o(1).
$$
Here $M^2\theta/\lambda=e^2$ and $M^2 s\theta^2/\lambda=M^{-1/3}e^3$. On $Z$ the direct and frame errors cost $O_{\log}(M^2\theta/\lambda+M^2s^2/\lambda^2)=O_{\log}(e^2)$. These estimates include the projected normals and the same cutoff convention as SH40. This gives SH (16) and hence both parts of SH (13), with an ordinary constant on each.

## 5. Coupling costs and conclusion

In the simultaneous chart part of SH (18) take $v$ supported in $J$ with $E(v)=1$. For the determinant split $W_t$ into links within a sufficiently small fixed fraction of $M$ of $J$ and all others. On the near part SH (11) costs
$$
        C M^2\lambda^{-2}\big(B(W,J^+)+E(W_t-h)\big),
$$
using $W_t=h+(W_t-h)$, the bound for $B(h,J^+)$ and $\|v\|_2\le CM$. This is absorbed in the local $C\epsilon$ coefficient. On the far part (2) costs $C\lambda^{-2}\|W_t\|_{2,Q}$, since $q$ is a corner. By stationarity of both conditional diffusions, restoration and SH (13) its expected cost is $C M^2/\lambda^2+o(1)$. For chart failures use the same global extension and polynomial moments as in SH §5. Thus replace $M^3/\lambda^2$ in SH (18) by $M^2/\lambda^2$. The 30 nested triples, harmonic averaging on the restored marginals and SH (20) are unchanged.

For the final translated law of SH §6, take the near part on $P$ and the far part outside. The near determinant costs at most $C m^2\lambda^{-2}(\|\nabla W'\|_{2,P}+m^{-1}\|W'\|_{2,P})$, by SH (4) on $v$ supported in $J_0$. The far separation is now only a fixed multiple of $m$, so (2) gives at most $C_D\lambda^{-2}\|W'\|_{2,Q}$. After taking the conditional square root and averaging this is $o(1)$ at each fixed $D$. All possible $D$ dependence here multiplies vanishing terms. The bound $C m/M$ in SH (20) keeps its absolute coefficient. Conditional preservation, projection to the central orbit, Haar restoration and the finite-window Perron passage of SH §6 prove (1).

Two bounded local words therefore decorrelate after every diverging physical wait in the stationary law, or diverging physical periodic separation on finite tori, by testing each fixed $D$ first. In the compatible countable reflected limits of SH §7 the zero-energy space is the constants by its buffered argument. Static nonlocal windings are excluded from that local statement. Keeping the calibrated PA39 reading on its own trajectory still gives late fixed-increment ratios tending to one on its premises. Thus (1) is compatible with positive spectrum down to zero. The separate [SF40](suffix40.md) crossing window is below this estimate. At $\lambda=M^{4/3}$ the comparison of arbitrary paths, the last dyadic rotation and the short-field error all lose slack. A next test is cancellation in the path-change residual against the short-field error for the same volume reading, instead of estimating each absolutely.

**Sources and controls.** Searches of main for Faddeev Popov, anchored gauge and determinant boundary, and open PRs for Faddeev and gauge, gave no direct match. T. Bakeev, E.-M. Ilgenfritz, M. Müller-Preussker and V. K. Mitrjushkin, [§II, (5)–(11)](https://arxiv.org/pdf/hep-lat/0311041), use zero-divergence Landau gauge and an inverse on the complement of constants. Oliver Odusanya, [Definition 6.3 and (12)](https://yangmills.dev/papers/paper_iic_gauge_fixing.pdf), describes a covariant fluctuation operator after axial gauge fixing. Neither operator is the anchored derivative at a prescribed random divergence in (3). No claim about those results is used. The [finite diagnostic](annulus40.py) and [log](ANNULUS40.txt) test the root correction, the two orientations in the trace and the powers including adverse substitutions. They give no verification of the Wilson estimates or the limit.
