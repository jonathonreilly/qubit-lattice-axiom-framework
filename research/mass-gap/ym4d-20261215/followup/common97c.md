# CM97c. Opposite seam covariances and the full Wilson heat

20 December 2026 UTC. Working proof on the supplied model from 18996ad55. Same-family self-check only. Independent verification open. No empirical or framework input.

Use ordinary isotropic pure SU(2) Wilson theory, probability Haar, even spatial side $s\ge8$, $V=s^3$, $N=3V$, $h(U)=1-\operatorname{ReTr}(U)/2$ and $Y$ the spatial sum of $h$. Keep the full transfer of [PE97a](period97a.md), with spatial halves $b=\exp(-\beta Y/2)$ and time links integrated. Write $T_\theta$ for one step with **only** the temporal coupling changed to $\theta$, $T=T_\beta$, $\lambda=\|T\|$, $R=T/\lambda$, $Z_j=\operatorname{Tr}R^j$, $G_j=\log Z_j$. We use $\beta>0$, $B=2d$, $d\ge3$. Set $L_0=\log(1/\lambda)\le CV\log(2+\beta)$. Indeed the kernel is at most one and testing on the normalized indicator of all spatial links in radius $c/\sqrt{1+\beta}$ caps about identity, also restricting the temporal links to these caps, costs at most this much in log Haar volume and $CV$ in action.

## 1. A nonnegative test with no pins

Choose positive integers $p,q$ with $p+q=d-1$, $|p-q|\le1$. On a single $B$ circle change two temporal layers separated by $2p+1,2q+1$ to the same $\theta$. Let $H_1,H_2$ be their respective sums of $h$, with no coupling factor. With the true normalization of this law put
$$
 J(\theta)=\operatorname{Cov}_{\theta,\theta}(H_1,H_2),\qquad
 A(u)=\int_0^u\sqrt{J(\theta)}\,d\theta.
$$
Then
$$
 J(\theta)\ge0,\qquad \arccos(e^{-G_B/2})\le A(\beta),\qquad
 r_1^B\le Z_B-1\le\tan^2 A(\beta)\quad\text{if }A(\beta)<\pi/2. \tag{1}
$$

Indeed $D_\theta=T^p T_\theta T^q$ satisfies $\langle D_t,D_u\rangle_{HS}=\operatorname{Tr}(T_tT^{2p}T_uT^{2q})$. Differentiating its log once in each variable on the diagonal gives both $J$ and the squared speed of $D_\theta/\|D_\theta\|_{HS}$. Equivalently, cut the circle at the two ends of the half containing layer one. The two halves are conditionally independent reflected copies, so $J$ is the variance of the conditional mean of $H_1$ given the cut rows. Independent conditional interiors are essential here. The unit-sphere angle is bounded by path length, by differentiating the angle to a fixed vector and applying Cauchy in the tangent plane. $T_0=|b\rangle\langle b|$, so the initial direction has rank one. Its pairing with the final unit direction $R^d/\sqrt{Z_B}$ is at most $1/\sqrt{Z_B}$. This proves (1).

In particular the arithmetic two-circle swap affinity of [L29](lift29.md) satisfies $Z_{2B}/Z_B^2\ge\cos^4 A(\beta)$ in that range. For the one-sided defect of [TG97b](thermal97b.md) with vacuum capture $\rho>0$, its converse gives an upper $(1+1/\rho)\tan^2 A(\beta)$. For $j\ge0$ and any centered surviving $v=R^j f/\|R^j f\|$, $\langle v,R^u v\rangle\le r_1^u$ for integer $u\ge1$. Thus $A(\beta)^2=O(e^{-g aB})$ with $aB\to\infty$ suffices for physical rate at least $g-o(1)$ after every wait.

For scale, the log partition with both layers at $\theta$ has second derivative $2(\operatorname{Var}H_1+J)\ge4J$. The log drop from $0$ to $\beta$ is at most $2L_0$, using the two unit-bounded open kernels and the ordinary transfer norm in the two corridors. Integration by parts and Cauchy give $4A(\beta)^2\le(4N+2L_0)\log(1+\beta)$. This by itself gives no late rate.

## 2. A Wilson bound through a weak interval

For universal constants and $0\le t\le\min(c,\beta)$, shrinking $c$ so $Ct<1$,
$$
 \boxed{ A(t)+A(t)^2\le C\,B_*(t),\qquad B_*(t)=t^4\frac{V+\log(2+\beta)}{\beta}+V(Ct)^s. } \tag{2}
$$
The second term allows arbitrary flat holonomy. The first charges all supports of degree below the side length without an exponential in volume.

**One temporal layer.** At fixed neighboring spatial rows $x,y$ its gauge integral, apart from scalar factors, is
$$
 P(z)=\int\prod_{e=vw}\frac{\exp(z_e u_e)}{a(z_e)}\,dg,\quad
 u_e=\tfrac12\operatorname{ReTr}(x_e g_w y_e^{-1}g_v^{-1}),\quad
 a(z)=\int\exp(z\operatorname{ReTr}(g)/2)\,dg .
$$
The omitted factors for equal couplings are $(e^{-\theta}a(\theta))^N$. On a small complex polydisc the individual factors are $1+f_e$ with $|f_e|\le C|z_e|$ and $f_e$ integrating to zero at either end. For any subgraph $H$, its analogous $P_H$ has no zero there. To see this, at a vertex $v$ expand into selected edges and group by the connected component $C'$ containing $v$. This gives
$$
 P_H=P_{H-v}+\sum_{C'\ni v}\left(\int\prod_{e\in C'}f_e\,dg\right)P_{H-V(C')}.
$$
Only nonempty connected edge sets with no leaf enter. There are at most $6^{2m}$ of size $m$ through $v$ by a walk traversing every edge twice. Inductively the last partition divided by $P_{H-v}$ has modulus at most $2^{|V(C')|-1}$ by deleting vertices one by one. Hence $|P_H/P_{H-v}-1|\le1/2$ on a fixed sufficiently small disc, closing the induction. Summing the logs of these ratios gives $|\log P_H|\le C|V(H)|$ for the branch from zero.

A coefficient of total degree $m$ of $\log P$ depends only on its edge support, by setting other variables to zero. The support is connected by factorization and has no leaf by the one-vertex integral. Thus $m\ge4$. Cauchy's formula on that support bounds the coefficient by $C^m$ uniformly in the rows. Counting supports and positive compositions still costs only $C^m$ per possible root. For $m\ge s$ this already controls the integrated tail by $CV(Ct)^s$.

For $m<s$ each coefficient is separately gauge invariant on the two rows. Set the links of a spanning tree of its support to identity on each row. Every remaining link is then a loop of length at most $m$ up to conjugation. Such a loop lifts closed on the cubic lattice. Sorting its steps and canceling inverse pairs uses at most $m^2$ elementary plaquettes within distance $3m$ of the root. By the chord triangle inequality the squared angle of every remaining link is at most $Cm^4$ times the sum of $h$ over these plaquettes on both rows, allowing repeated uses in the prefactor.

The coefficient differs from its value at identity by at most $C^m$ times this local sum. Indeed it is stationary at identity by simultaneous conjugation in either row, since the adjoint representation has no invariant linear form. Along separate link great circles it is a trigonometric polynomial of degree at most the edge multiplicity in each angle, by expanding the exponential and the log. Its Fourier coefficients are bounded by $C^m$ by integration, and their count is at most $\prod_e(2m_e+1)^2\le9^m$, with $m_e$ the edge multiplicities. Taylor along the straight angle path now costs at most another exponential times the largest squared angle. The number of roots charging a given plaquette is $O(m^3)$. Absorbing polynomial factors, the one-layer conditional mean of $H_1$ differs from its value at $x=y=1$ by at most
$$
 C\theta^3(Y(x)+Y(y))+CV(C\theta)^{s-1},
$$
by differentiating the convergent log series. The scalar factors cancel in this difference.

**True normalization.** For $\beta\ge2$ put $z_*=(2\pi^2)^{-1}\beta^{-3/2}$. Use the refinement of the row estimate in [CP97c §1](capture97c.md). The needed inequalities hold without a relation between side and coupling. They read
$$
 \langle b,\psi\rangle^2\ge e^{-CV}z_*^{2V+1},\qquad
 \|\widetilde b\|^2\le e^{CV}z_*^{2V-2},\qquad
 \widetilde b=e^{\beta Y/4}b .
$$
Indeed the temporal integral over a spatial spanning tree gives $T(x,y)\le(Cz_*)^{V-1}b(x)$ and integrating all $y$ gives a row bound $(Cz_*)^N b(x)$. The unprojected temporal-gauge cap test gives $\lambda\ge(c z_*)^N e^{-CV}$, since its positive top is invariant under the commuting gauges as in [TW97b §8.4](improved97b.md). Thus $\psi^2\le R^2(x,x)\le e^{CV}z_*^{-(2V+1)} b^2$. Integrate the square-root inequality against $\psi$. For the second estimate retain the $2V-2$ spatial triangular faces of [H17](heat17.md), independent under reference Haar. Each costs at most $Cz_*$ by the three-dimensional cap integral.

Let $Y_*$ sum $Y$ on the four rows touching the altered layers. Both modified kernels lie between $e^{-2N\theta}|b\rangle\langle b|$ and $|b\rangle\langle b|$ pointwise. Comparing the true denominator to the first bound and inserting $e^{\beta Y_*/4}$ with the second gives
$$
 E_{\theta,\theta}e^{\beta Y_*/4}\le e^{4N\theta}
 \prod_{j\in(2p,2q)}\frac{\langle\widetilde b,T^j\widetilde b\rangle}
                              {\langle b,T^j b\rangle}
 \le e^{CV} z_*^{-6}
$$
for $\theta\le c$, taking both factors also when $p=q$. Use $\lambda^j\langle b,\psi\rangle^2$ below and $\lambda^j\|\widetilde b\|^2$ above. Thus $\|Y_*\|_2\le C(V+\log(2+\beta))/\beta$ by integrating the exponential tail. For smaller $\beta$ use bounded action. The conditional mean in §1 is a further conditional average of the one-layer mean, since only the two neighboring rows enter the time-link law. Subtract the identity value, use contraction in second norm and integrate. This bounds $A(t)$ by the right side of (2).

For the square, let $U_i$ be the derivative of the log of the marginalized temporal kernel at the two adjacent rows, minus that derivative at identity. These are the negatives of the conditional mean differences just bounded. Given all spatial rows the temporal links in different layers are independent, so $\operatorname{Cov}(U_1,U_2)=J$. Subtract twice the log kernel at identity from the log of the two-layer partition to obtain $F$. Then
$$
 F'=E(U_1+U_2),\qquad
 F''=\operatorname{Var}(U_1+U_2)+E(U_1'+U_2')\ge4J+E(U_1'+U_2').
$$
The same series differentiated once more bounds $|U_i'|$ by $C\theta^2Y_*+CV(C\theta)^{s-2}$ after enlarging $C$. Thus $F'(0)=0$ and $t(|F'(t)|+\int_0^t E|U_1'+U_2'|\,d\theta)\le C B_*(t)$. Use $A(t)^2\le t\int_0^t J$ to finish (2).

### A direct signed comparison for the arithmetic swap

Write $z_1(t)$ for the partition with one layer at $t$ on a $B$ circle, $z_2(t)$ for two opposite such layers on a $2B$ circle. Then $z_2(0)=z_1(0)^2$ because $T_0$ is rank one. The normalized comparison is
$$
 G_B\le 2G_B-G_{2B}=\log\frac{z_1(\beta)^2}{z_2(\beta)}
 =2\int_0^\beta (E_{2,t}H_1-E_{1,t}H_1)\,dt\le2G_B .           \tag{2a}
$$
On $[0,t]$ with $t\le\min(c,\beta)$ the integral including its factor two is bounded in absolute value by $CB_*(t)$. Indeed each identity-row mean cancels and the preceding moment proof works with one or two open corridors of length $B-1$. No sign of the integrand is required. The two log drops $\log(z_i(0)/z_i(\beta))$ are at most $iL_0$ by the operator norm as in §1, so (6) below applies directly with no pins. This gives a single comparison within a factor two at arbitrarily large heat.

For any integer $h_0\ge2$ one can approach factor one **without pins**. Write $z_{h_0}(t)=\operatorname{Tr}[(T_t T^{B-1})^{h_0}]$ for the one circle with $h_0$ evenly spaced changes. The same calculation gives
$$
 G_B\le\frac{h_0G_B-G_{h_0 B}}{h_0-1}
 =\frac{h_0}{h_0-1}\int_0^\beta (E_{h_0,t}H_1-E_{1,t}H_1)\,dt
 \le\frac{h_0}{h_0-1}G_B.                                        \tag{2b}
$$
The weak interval costs $CB_*(t)$ uniformly. Apply the preceding exponential moment estimate to all $2h_0$ adjacent rows with $h_0$ corridor factors. Its log is at most $Ch_0(V+\log(2+\beta))$. Jensen and cyclic symmetry give the same first-moment bound per pair as before. These seams share one trajectory. The $h_0$-circle drop costs at most $h_0 L_0$, with action range $2h_0N$ in (6) and a history of length $h_0 B$. Thus even keeping $n$ unchanged from the two-circle case gives the same order of variance after division by $h_0-1$, excluding the extra cost per history. The pinned version below instead gives a pointwise upper on a common history test.

## 3. Growing heat without an angle restriction

A second choice keeps only one common pinned row $x$. It avoids a loss when the two unit directions in (1) are nearly orthogonal. For an integer $k\ge1$, $m=kd$, define
$$
 C_x=G_B+2\log\frac{R^{2m}(x,x)}{R^{2m+d}(x,x)} .
$$
Let $\mu_j=R^j(x,x)/Z_j$ as a density. Then
$$
 G_B\le C_x\quad\text{for every }x,\qquad
 E_{\mu_{2m+d}}\exp((C_x-G_B)/2)=Z_{2m}/Z_{2m+d},\qquad
 E_{\mu_{2m+d}} C_x\le
 \begin{cases}3G_B&k=1,\\(1+1/(k-1))G_B&k\ge2.\end{cases}             \tag{3}
$$
Indeed the diagonal decreases by spectral positivity, the ratio cancels under this exact law, and convexity bounds $G_{2m}-G_{2m+d}$ by $d G_B/(2m-B)$ for $2m>B$. The pointwise lower needs no pin selection. The upper uses the indicated distribution. In particular at $k=1$ the probability of $C_x>3G_B+v$ is at most $e^{-v/2}$ for $v>0$. This use of a log does not average the log of a swap ratio under independent endpoints.

To realize (3) entirely in Wilson integrals put
$$
 w_i(t)=T^i T_t T^{m-i-1}(\cdot,x),\quad
 E_t=|w_p(t)\rangle\langle w_q(t)|,\quad
 W(A,F)=\langle A,F\rangle_{HS}.
$$
Here the kernel column on the right uses $m-i-1\ge1$. The two half histories in $E_t$ run to the **same fixed value** $x$ with separate interiors. Each has one layer at $t$. Then $E_0$ is a positive scalar times $D_0$, $D_\beta=T^d$, and $E_\beta=|T^m(\cdot,x)\rangle\langle T^m(\cdot,x)|$. Consequently
$$
 C_x=\log\frac{W(D_\beta,D_\beta)W(E_\beta,E_\beta)}
                     {W(D_\beta,E_\beta)^2}.                       \tag{4}
$$
The three inner products are $\operatorname{Tr}T^B$, $T^{2m}(x,x)^2$, $T^{2m+d}(x,x)$. All top powers cancel. Equivalently (4) integrates the connected covariance of the two varying layer sums over the square of the oriented path $D_\beta\to D_0\sim E_0\to E_\beta$. Indeed on each rectangle differentiate $\log W$ once on either side. Junction scalars cancel. The $E$ sum uses both arms. We require no off-diagonal covariance sign.

## 4. Replication cost

For $A,F\in\{D,E\}$ write $f(t)=\log W(A_t,F_\beta)$ and $Q_{AF}=f(0)-f(\beta)$. Then $C_x=Q_{DE}+Q_{ED}-Q_{DD}-Q_{EE}$. Each drop uses a positive law tilted by $e^{-tH}$, $0\le H\le4N$. Put $r=R^{2m+d}(x,x)$ and $l=\log_+(1/r)$. Uniformly,
$$
 Q_{DD}\le L_0,\quad Q_{DE}\le3L_0+l,\quad
 Q_{ED}\le4L_0+l,\quad Q_{EE}\le6L_0+2l.                       \tag{5}
$$
Indeed $D_0=|T^p b\rangle\langle T^q b|$ and $E_0/D_0=(T^{m-p-1}b)(x)(T^{m-q-1}b)(x)$ as a scalar. Use $(T^j b)(x)\le\lambda^{j-1}$ for $j\ge1$ by the one-step kernel bound. Thus the numerators of the four ratios are at most $\lambda^{B-1},\lambda^{2m+d-3},\lambda^{2m+d-4},\lambda^{4m-6}$ respectively. Use (4) and monotonicity of the normalized diagonal for the denominators. Under the law of (3), $\Pr(l>v)\le e^{-v}$ for $v\ge0$.

Here is one unbiased estimator of each log drop. Divide $[0,\beta]$ into $n$ intervals equally spaced in $\log(1+t)$. On each interval $I$ choose a uniform $t$ in ordinary length, draw one independent history at that exact parameter, and sum $|I|H$. Since $-f'=E_t H$ and $f''=\operatorname{Var}_t H$,
$$
 \int_0^\beta(1+t) f''(t)\,dt\le4N+Q_{AF},\qquad
 \operatorname{Var}(\widehat Q_{AF}\mid x)\le \xi+\xi^2/4,\quad
 \xi=((1+\beta)^{1/n}-1)(4N+Q_{AF}).                           \tag{6}
$$
The first bound is integration by parts. For the second, within-history variance contributes $\sum |I|\int_I f''\le\xi$. The random-parameter means contribute at most $\frac14\sum(|I|\int_I f'')^2$ by monotonicity. Use four fresh groups at the same $x$. For $0<\epsilon\le1$, $n=O(V\log^2(2+\beta)/\epsilon^2)$ with a sufficiently large constant gives mean squared error at most $\epsilon^2$ **for that random $C_x$**, averaged over the stated pin distribution, by (5) and its tail. This does not estimate $E C_x$ to that accuracy with a single pin. For a single upper certificate use $G_B\le C_x$ and Chebyshev for the estimation error. The outside draw costs one ordinary circle of length $2m+d$. Each exact deformed history still requires its own normalization. Drawing every free link by Haar and accepting the shifted action costs at most $\exp(C\beta kBV)$ proposals in mean with $O(kBV)$ work per proposal in real arithmetic. No polynomial generation claim follows.

Alternatively, with independent endpoint draws on each interval $[u,v]$, take the products of $\exp(-(v-u)H_u/2)$ and $\exp((v-u)H_v/2)$ separately. The ratio of their means is $e^{-Q_{AF}}$. Each product's relative variance is
$$
 \exp\left(\sum_I[f(u)+f(v)-2f((u+v)/2)]\right)-1\le e^{\xi/2}-1 .
$$
This follows by direct integration and the midpoint tent bound $(v-u)\int_I f''/2$. It is the paired product method below, with the Wilson cost (5). A ratio of samples need not be unbiased. The experiments here use new, law-specific deformations, outside [PM97b](permutation97b.md)'s common postprocessing.

## 5. Controls and the next test

* For $n$ independent equal two-state systems with transition matrix proportional to $\bigl(\begin{smallmatrix}1&e^{-\theta}\\e^{-\theta}&1\end{smallmatrix}\bigr)$, let $r=\tanh(\beta/2)=e^{-aM}$. The two eigenvectors are fixed and the relative coordinate of the one-bit direction is $r^{d-1}\tanh(\theta/2)$. Each differentiated factor is orthogonal to its unit direction, hence $A(\beta)=\sqrt n\arctan(r^d)$ exactly. With $L=as\to\infty$, $aB\sim C_*\log L$, $n\asymp L^3$ and $MC_*>3$, (1) passes with exponential accuracy in $aB$. With just one hidden bit at energy $L^{-2}$, $A\to\pi/4$ and each normalized eigenvector wait survives. This bit adds only $\log 2+o(1)$ to log heat.
* In the massless Bose control of [GA30](activation30.md), the nonzero cube $\|j\|_\infty\le L/(12aB)$ alone contributes $\gtrsim (L/(aB))^3$ to $G_B$. Thus (3) cannot pass the GA30 allowance there. At the specified aspect an upper $C_x\le L^{\delta+o(1)}$ for even one $x$, $0\le\delta<1$, suffices for GA30.5 under its separate matching assumptions. A growing-heat allowance may coexist with a slow hidden bit.
* [Exact diagnostic](common97c.py) with [output](COMMON97C.txt) enumerates the two-seam finite two-state law with nonconstant spatial weight, compares to a differentiated matrix, tests pin normalization for three lengths and rejects copied histories and merged orientations. The four-cycle check uses the eight signed quaternion axes, exact for the required Haar first and second moments. No Wilson simulation or independent check.
* Next estimate the signed seam difference in (2a) and the variance of the seam conditional mean in §1 through the interval $c<\theta\le\beta$, retaining both corridors. For growing heat test the signed difference of the four normalized drops in §4 before bounding each in absolute value. At a fixed weak endpoint even (2) needs improvement when $V/\beta$ is large. The physical-period upper, vacuum uniqueness and nontrivial total continuum matching remain open.

## 6. Source trail

Levent Alpöge's [November outline with Claude](https://alpo.ge/remark.pdf), pp. 1, 3 and p. 4 items 8–10, 12, 14–16, describes multiplicity from iterated theta lifts at square-root scale, norm and divisibility costs, then the common Bessel period, extra averaging and approximate orthogonality. Here we seek one common rank-one comparison while charging all directions. The Bessel period is an automorphic integral. No divisibility argument transfers.

The December Alpöge–Anonymous–Claude source is separate. Read Andrew Sutherland's [archive index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html), opening, ERH entry and whole build. Following [the branch record](reading-alpoge.md) and [PM97b §4](permutation97b.md), I read selected Lean in the [unofficial mirror][mir], revision e4d4ff2f. The following steps explain precisely which repetitions suggested our test.

* M71675.lean 18–48 places the whole array under one hypothesis. M96684.lean 76–82 obtains a common admissible set via M62551's w525773 before applying w279415. In [M44888.lean][fold] 33–54, 56–68, 70–88 the finite fold is split over disjoint sets, transported by an injection and regrouped by the second index via insertion of one disjoint product fiber. M96684 lines 203–231 transport the joint hypothesis and regroup both readings. Lines 251–256 and 262–294 use a single output and sum the local weighted errors. In §4 above all four groups retain one pin, with fresh conditional draws for the separate orientations.
* M56340 lines 317–352 use the lower and upper share bounds in different sums. M62381 lines 25–60 choose the ceiling of the square root and reserve $1/2-\delta$ for losses. M98999 lines 48–124 separately charge the tail beyond $Z$ and the displacement of the second scale. M13249 lines 22–38 assemble these comparisons. No archive equivalence test, Lean replay or import of an arithmetic result.

For the outside proof technique see David G. Harris and Vladimir Kolmogorov, [§3 Algorithm 1 and proof of Theorem 8](https://arxiv.org/html/2505.18324v1#S3). Separate samples at both ends telescope through midpoint partitions. We prove the variance formula needed here directly for continuous Wilson costs. Compare also Andreas Rabenstein, Norbert Bodendorfer, Pavel Buividovich and Andreas Schäfer, [equations (16)–(19)](https://epub.uni-regensburg.de/45496/1/PhysRevD.100.034504.pdf#page=6), on varying a replica cut. Searched main for affinity and ym4d, open PRs for ym4d and bridge or heat terms, branch sources for seam interpolation, swap covariance and pin comparisons, and literature on replica exchange and Gibbs ratio sampling. Prior [LS24](lift24-seam.md) analyzes raw cyclic rewiring and [LT24](lift24-thermo.md) moves endpoints. Neither cost model is assumed in (6). No priority claim.

[mir]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
[fold]: https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M44888.lean#L33-L88
