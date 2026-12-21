# PW144. A Wilson force response that cannot be small on the gated calibration

21 December 2026 UTC. Working implications of [CP142](period142.md), [PU142](purity142.md) and [MS143i](signal143i.md), including the stopping and Gaussian comparison premises in [RB143i](blocking143i.md) and [GL143i](gaussian143i.md). The estimate for growing aspect also uses [HV144 (1)](heat144.md). Same-lineage checks only. No empirical running or phase hypothesis.

## 1. A finite estimate on one circle

Use the pure isotropic four-dimensional Wilson SU(2) law, probability Haar, face cost $\beta(1-\operatorname{ReTr} U_p/2)$, $0<\beta<\infty$. Take even period $t\ge4$, spatial side $n\ge4$, $V=n^3$, $N=6V$. Each magnetic transfer $T_b$ uses the full vertex projection, integrated time links and both spatial half weights. Write $\lambda$ for the actual ordinary top on this spatial cube. Keep this divisor in every background.

Use any of the following choices. The signs on each half-period arc are independent uniform **priors** on the indicated subgroup before Wilson weighting. Thus at fixed $b$ the antipodal spatial rows $X,Y$ have joint density $f_b(x,y)=K_b(x,y)^2/Z_b$ against two product Haar measures, with $Z_b=\operatorname{Tr} K_b^2$. Here $K_b=P T_b^{t/2}$, where $P$ is the commuting projection obtained by the sign average. The density formula follows by integrating both arcs. All these kernels have nonnegative entries.

* Ordinary uses $b=0$, $P=I$. Neutral uses $b=0$ and all eight flat signs.
* For the long orientation of CP142 take the four magnetic choices with $b_i=0$ and just the two flips along the specified long direction $i$, including identity. Put $p_b=Z_b/\sum_d Z_d$ and $w_b=p_b^2/\sum_d p_d^2$. In the other choices the only label has weight one.

In a fixed orthonormal invariant frame on the unit quaternions write $W$ for the vector of derivatives of the **log Wilson weight** in all $3V$ links of $Y$, evaluated before hiding any links or signs. In particular each three-component entry has norm at most $6\beta$. Given the actual circle send $Y$ through independent spherical heat kernels of duration $s$ on its links, obtaining $Y_s$. The noise has generator $\Delta$ on the unit three-sphere, with eigenvalues $-\ell(\ell+2)$. This $s$ is an observation parameter, distinct from the physical time. Use
$$
 D_b(s)= E_b\left\| E_b[W\mid X,Y_s]-E_b[W\mid Y_s]\right\|^2,
 \qquad \mathcal D(s)=\sum_b w_b D_b(s).
$$
Both conditional means use the same observation and magnetic label. Define
$$
 H_b(0)=\frac{\operatorname{Tr}K_b^4}{Z_b^2},\qquad
 S_0=\sum_b w_b H_b(0),\qquad
 \alpha=\frac{1}{10^5(1+\beta)\sqrt N},\qquad L=2+\frac{\log N}{24}.
$$
Then the following is a finite Wilson implication.
$$
 \boxed{\quad S_0\le .50175\quad\Longrightarrow\quad
         \int_\alpha^L\mathcal D(s)\,ds>.34 .\quad}                    \tag{1}
$$
For the long orientation $C_{2t}/C_t^2=4(\sum_b p_b^2)S_0\ge S_0$ by CP142 (3), with $C_l$ the raw electric average using axis $i$ as time. The factor four and the squares on the label probabilities matter.

## 2. The same two copies at all noise levels

Fix $b$ and let $f_s$ be the density of $(X,Y_s)$. Put $p_s=f_s(x_1,y_1)f_s(x_2,y_2)$ and $q_s=f_s(x_1,y_2)f_s(x_2,y_1)$, on the same four-row space. Write $A_s$ for the operator with kernel $\sqrt{f_s}$ and $I_b(s)$ for the mutual information of $(X,Y_s)$ using natural logs. Then
$$
 \begin{split}
 H_b(s)&=\int\sqrt{p_s q_s}=\operatorname{Tr}[(A_s A_s^*)^2]
             \ge \|A_s\|^4\ge e^{-2I_b(s)},\\
 H_b'(s)&=\tfrac14\int\sqrt{p_s q_s}\,
         \|\nabla_Y\log p_s-\nabla_Y\log q_s\|^2,\qquad
 -I_b'(s)=D_b(s).                                                     \tag{2}
 \end{split}
$$
The trace expands as the four-kernel integral. At zero $A_0=K_b/\sqrt{Z_b}$. Testing $A_s$ on the square roots of the two marginals gives the affinity with the product of the marginals, at least $e^{-I_b(s)/2}$ by Jensen under $f_s$. The derivatives follow by integration by parts. In the affinity both $Y$ rows diffuse. In the information, subtract the Fisher information of the $Y_s$ marginal from the joint one in the $Y_s$ variables. This equals the squared difference of the two scores in mean because the first projects onto the second. Each invariant derivative commutes with the heat kernel on this group, so differentiating the joint density gives the conditional mean of the raw derivative $W$ after dividing by that density. The same argument with $X$ integrated out gives the other mean. All densities are smooth and strictly positive at each fixed cutoff. No conditioning on a guessed assignment or on a high-overlap event enters $D_b$.

Here are explicit endpoint bounds.
$$
 0\le H_b(\alpha)-H_b(0)<.002,\qquad
 I_b(L)<10^{-9},\qquad 1-H_b(L)<2\cdot10^{-9}.                       \tag{3}
$$
For the first one use the full two-circle law $\rho$, including the discrete signs. For a link $j$ of either $Y$ row put $a_j=\Delta_j\rho/\rho$. Conditional on all other variables its weight is proportional to $e^{r u}$ with $u$ a coordinate on the sphere and $0\le r\le6\beta$. Thus
$$
 a_j=r^2(1-u^2)-3ru,\qquad E[a_j\mid{\rm others}]=0,\qquad
 E[a_j^2\mid{\rm others}]\le48r^2 .
$$
Indeed integration of the divergence of $e^{ru}\nabla u$, then of $e^{ru}(1-u^2)\nabla u$, gives $r E(1-u^2)=3Eu$ and $r E(1-u^2)^2=5E[u(1-u^2)]$. Use the bound $(x+y)^2\le2x^2+2y^2$ on the two terms of $a_j$. Also $E a_j a_l=0$ for distinct links sharing no face by conditioning on all variables except $j$. At most eighteen other links meet the six incident faces. Cauchy gives
$$
 E\left(\sum_j a_j\right)^2\le 19\cdot48\cdot36\,\beta^2 N .
$$
Conditional Jensen after smoothing and marginalization gives this same upper on $\int(\partial_s p_s)^2/p_s$, because the differentiated law is the image of $\rho\sum_j a_j$ by the same kernels. The derivative of $\sqrt{p_s}$ therefore has second norm at most $91\beta\sqrt N$. The crossed order has the same bound. Integrating and using the unit norms in the affinity proves the first assertion.

For the large endpoint, given both $X$ rows, the two original $Y$ rows retain independent vertex gauge invariance, also at the seams. Let $h_u$ be the one-link heat density. The squared second norm of the conditional density after smoothing is the expectation, for two independent latent draws at this conditioning, of
$$
                  \prod_{j=1}^{N} h_{2s}(Y_j,\widetilde Y_j).
$$
This is the heat composition law. At $u\ge1$,
$$
 \sup|h_u-1|\le\sum_{\ell\ge1}(\ell+1)^2 e^{-u\ell(\ell+2)}
                          \le5e^{-3u}.
$$
Indeed the degree-$\ell$ harmonics are restrictions of harmonic homogeneous polynomials in four variables, with dimension $\binom{\ell+3}3-\binom{\ell+1}3=(\ell+1)^2$ and the stated eigenvalue by the polar Laplacian. The corresponding projection kernel has constant diagonal equal to its dimension and is bounded by it by Cauchy. Sum by the ratio of successive terms.

Expand the product in $h_{2s}-1$. A selected edge set with a vertex of degree one integrates to zero by averaging the gauge at that vertex in the first latent draw. Each remaining nonempty connected component therefore has at least four edges. On a row the edge adjacency degree is at most ten. There are at most $100^k$ connected sets of $k$ edges containing a specified edge, by the depth-first walk on a spanning tree. Bound absolute values component by component, then sum unordered collections by the exponential series, allowing overlaps in this upper. This gives at $s\ge2$ the bound
$$
 \log(1+\chi^2)\le N\sum_{k\ge4}(500e^{-6s})^k
                   \le 2N\,500^4 e^{-24s},                           \tag{4}
$$
where $\chi^2$ is relative to Haar on the smoothed rows. The bound holds for one row too. At $L$ the right side is below $2\cdot10^{-10}$. Relative entropy against Haar is at most $\log(1+\chi^2)$ by Jensen and pays the information after averaging over $X$. Both assignments have the same $X$ marginal. Each density root is within $\sqrt{\chi^2}$ in second norm of the root for that marginal times independent Haar, using the uniform conditional bound. This proves (3).

By (2)–(3), $\sum_b w_b I_b(\alpha)\ge-\tfrac12\log(S_0+.002)$, proving (1). The exact exchange itself satisfies the stronger numerical statement $\sum_b w_b\int_\alpha^L H_b'(s)\,ds>.49$ under the same hypothesis. Its integrand requires the affinity weight in (2).

## 3. Consequences for the true calibration

Use dyadic $m$, spacing $1/m$, $m^{12}$ as the original finite side, and precisely the gated first crossing in [CQ111 (5)](calibrate111.md) and [AP138](application138.md). On MS143i (6), $\liminf \beta_m/\log m\ge 2/3>\kappa=11/(3\pi^2)$. Take even $t$ with $t/m$ tending to **any fixed positive finite value**. On the MS143i §2 stationary-cylinder comparison the following all hold eventually.

* At $n=64t$, the long-orientation test of PU142 (1) must fail at $k=32$. Otherwise one of the two sums of [CR141 §2](critic141.md) at $M=32t$ has excess at most $1/44$, giving neutral edge at least $.012/M$ on every larger cube. But MS143i (3) on arbitrarily large stationary cylinders at that same coupling gives a positive neutral energy at most $C_\eta e^{-\beta_m/(\kappa+\eta)}=o(1/m)$ for fixed sufficiently small $\eta>0$. In particular (1) applies, since PU142's threshold there is less than $.50175$. The ordinary excess at $M$ also exceeds $1/44$.
* For **neutral alone** take $u=16t$, $n=2^{30}u$. The same comparison contradicts [CR137 (1)–(2)](critic137.md) if $\theta(u;n^3)\le1/4$. Here no charged state can account for the lower. For neutral and ordinary respectively, a failed excess test with excess $>d$ at $kt$ gives excess $>z=d^{1/k}$ at $t$ by powering. The largest normalized thermal weight at $t$ is then below $1/(1+z)$. The purity is bounded by $(1+z^2)/(1+z)^2$, by concentrating the remaining weights when the largest is at least half and by the largest otherwise. Use $(d,k)=(1/4,16)$ or $(1/44,32)$. These give (1) separately.
* Even without the stopping comparison the neutral conclusion holds at some short fixed time on AP138's other premises. Choose fixed $r$ with $2^{r-18}$ above the right side of AP138 (2). Set $u=m/2^r$, $t=u/16$, $n=2^{30}u$. A passing neutral subsequence gives $D=2^{18}u$ in AP138 and contradicts (2) there. This variant uses the moving witness in the matched completion.

With AP138's coupling upper, $\log(L/\alpha)=O(\log m)$. Some dyadic subinterval of $[\alpha,L]$, allowing a clipped last interval, therefore contributes at least $c/\log m$ in (1). The interval can move with the cutoff. In the ordinary and neutral cases the link contributions agree by translation and cubic symmetry. The row law is symmetric because the transfer commutes with spatial symmetries and the flat projection on physical vectors does too. Thus on that interval the single-link integral is at least $c/(3V\log m)$. This does not assert a fixed positive limit for an individual link.

## 4. Volume dependence with the same smoothing interval on every cube

Let $a=1/[(1+\beta)t^3\log t]$ and $B=2+(\log t)/6$. For the ordinary, neutral and long cases respectively put
$$
 G=\log\operatorname{Tr}(T_0/\lambda)^t,\qquad
 G^0=\log\operatorname{Tr}P_0(T_0/\lambda)^t,\qquad
 G^i=\log(C_t/\lambda^t).
$$
For the corresponding $G_*\in\{G,G^0,G^i\}$ one has
$$
 \int_a^B\mathcal D(s)\,ds
 \ \ge\ G_*-\left(\frac{54}{\log t}
             +\frac{12\cdot500^4 e^{-48}}{t}\right)(n/t)^3 .          \tag{5}
$$
Indeed $I_b(0)\ge -2\log\|A_0\|\ge\log(Z_b/\lambda^t)$ by the marginal-root test and the common magnetic norm bound of CP142 §2. For the four labels,
$$
 \sum_b w_b\log p_b\ge\sum_b p_b\log p_b\ge-\log4
$$
by nonnegative covariance of $p_b$ and $\log p_b$ under $p$ and the entropy bound. This pays the entire label cost since $\sum Z_b=4C_t$. The derivative loss up to $a$ is at most $54\beta Va$ by projection and the one-link identity $E[r^2(1-u^2)]\le 3r$. The large-time loss follows from (4) **in log form**, even if the squared second norm is huge.

Each raw average contains the untwisted integral with coefficient $1/8$, and all original integrands are positive. Hence on HV144 (1), for fixed $\eta>0$, $\beta\ge(\kappa+\eta)\log t$, $t$ sufficiently large and $n>t$, the lower is at least
$$
        c_\eta(n/t-1)^3-\log8-O((n/t)^3/\log t),
$$
with no $\log8$ loss for ordinary. This forces a volume-order response for all sufficiently large aspects, even growing ones. The constant in HV144 alone was not evaluated. The proof has not interchanged the physical limits or assigned a Wilson realization to an auxiliary spectrum.

### Deleting a longer initial interval

In fact for **any fixed** integer $j\ge2$, as $t\to\infty$ uniformly in $n,\beta$, one can replace $a$ in (5) by $\tilde a=1/[(1+\beta)t^{3/2}\log t]$, obtaining
$$
 \int_{\tilde a}^B\mathcal D(s)\,ds
 \ \ge\ (1-1/j)G_*-O_j\!\left((n/t)^3/\log^2 t\right).              \tag{6}
$$
For densities $p,q$ write $M_j(p,q)=\int(p/q)^j q$. For every product probability density $Q$ on the two rows, Hölder gives
$$
 \int\sqrt{f_s Q}
 \le \left(\int\sqrt{f_0 Q}\right)^{1-1/j} M_j(f_s,f_0)^{1/(2j)} .
$$
Indeed the factors are $(\sqrt{f_0 Q})^{1-1/j}$, $(f_s^j/f_0^{j-1})^{1/(2j)}$ and $Q^{1/(2j)}$. Take the supremum, equal to $\|A_s\|$ by positivity of the kernel. Thus it suffices to prove $\log M_j(f_s,f_0)\le C_j V(\beta s)^2$ for $\beta s$ sufficiently small depending on $j$.

For the link density proportional to $e^{ru}$ in §2, the ratio $R$ after one spherical smoothing to before obeys
$$
                 e^{-3rs}\le R\le\exp\big(4rs+2sr^2(1-u^2)\big)
                 \qquad (rs\le1/16).
$$
The lower follows by Jensen and the decay of the degree-one coordinate. For the upper, put $\phi=ru+4rs+2sr^2(1-u^2)$. Then $\Delta\phi\le3r+12sr^2\le4r$ and $|\nabla\phi|^2\le(1+4sr)^2r^2(1-u^2)$. Thus $e^\phi$ is a heat supersolution with the right initial value. Under the original density let $Z=r(1-u^2)$. The same divergence calculation as in §2 gives $E Z^k=(2k+1)E[uZ^{k-1}]\le(2k+1)E Z^{k-1}$. Hence $E e^{Z/4}$ is uniformly bounded by summing the series. Since $|R-1|\le rs(4+2Z)e^{rs(4+2Z)}$, for each fixed $j$ and sufficiently small $rs$ the moments of $|R-1|$ of orders $2$ through $j$ are $O_j((rs)^k)$ at order $k$. Expanding $R^j$ and using $E(R-1)=0$ proves the required one-link bound.

Color the row links using at most nineteen colors so links of the same color share no face. Smooth one color at a time on the full law, whose intermediate densities are $\rho_i$. Conditional on all remaining variables the next color has a mixture of product laws of the above form, by retaining the unsmoothed originals of earlier colors in the conditioning and then integrating them out. Jensen on the mixture and multiplication within a product therefore give $\log M_k(\rho_i,\rho_{i-1})\le C_k V(\beta s)^2$. To combine the estimates use Cauchy under $\rho_{i-1}$,
$$
 M_k(\rho_i,\rho_0)
 \le M_{2k}(\rho_i,\rho_{i-1})^{1/2} M_{2k-1}(\rho_{i-1},\rho_0)^{1/2}.
$$
Only a fixed finite set of orders is needed. Marginalizing to the rows decreases the moment by Jensen. This proves (6) after applying (4) at $B$. The order $j$ is fixed before the limit. Compare the distinct rotation kernel and coloring in [PE62 §3](period62.md).

**An explicit charge at aspect 64.** Now add [WP144 (1)](wp144.md) and the ordinary crossed enlargement used there. At $n=64t$, $t$ even and $\liminf\beta/\log t>\kappa$, we have $\liminf G\ge .0000558\cdot63^3=13.9526226$. In (6) first take this limit at fixed $j$, then let $j$ increase. For either the neutral or long orientation,
$$
             \liminf\int_{\tilde a}^{B}\mathcal D(s)\,ds
                 \ge13.9526226-\log 8>11.87.
$$
For the ordinary choice the subtraction vanishes. This uses the interval of (6), which differs from that of (1). It does not assert uniform moment bounds as $j$ grows.

## 5. Replication and conditioning

For the long choice draw two independent Wilson circles, including independently proposed labels and arc bits **before** weighting. Restart both until the accepted labels agree. The success probability is $\sum p_b^2\ge1/4$, giving the required $w_b$. Conditional on this common label the fields are independent. Fixing one label in advance, or sampling a single label and generating two replicas under it, would generally change the weights.

For an interval $[a_0,a_1]$ in (1), (5) or (6) draw a uniform noise time independently. Use one accepted circle and its noisy record. For the first conditional mean hold $X$ fixed, for the second regenerate it. For each, propose every latent $Y$ link by the symmetric heat kernel from its observed link, other free links by Haar and all arc bits by their priors. Accept with the full Wilson weight, redrawing everything free on rejection. This gives exactly the stipulated posterior by symmetry and the unit integral of the observation kernels. Use **two independent batches** of these two completions given the common data, with differences of raw forces $U_1,U_2$. Then
$$
       (a_1-a_0) U_1\cdot U_2
$$
has mean the desired integral and magnitude at most $R=432(a_1-a_0)\beta^2 V$. The conditional dot product estimates a squared mean. Squaring a single difference adds its conditional variance. At error $d>0$ and risk $\zeta$, $\lceil 2R^2\log(2/\zeta)/d^2\rceil$ independent trials suffice by Hoeffding. Under whole-circle rejection the expected number of circle proposals per trial is at most $12 e^{12\beta tV}$. These costs are for the one-circle force integral. The affinity derivative in (2) would need an additional likelihood weight.

A smaller exponential cost is possible when $n\ge t$. As in [PE62 §4](period62.md), assign links to their initial sites and bisect every nonsingleton side at once. Generate independent children with all faces internal to each child, retaining the prescribed product base measures. Accept the joined sample with the remaining internal faces or restart all children. Only at the root draw the seam bits, and the magnetic label if free, on every attempt. Put electric seams at the ends of the two arcs and magnetic seams at periodic wraps. All affected faces cross this first split. Thus no sign-dependent normalizer of a child is discarded. In a cell of maximal side $b$, at most $24b^3$ faces cross, allowing two cuts per direction and three companion directions. The sum of the cubes of successive maximal sides along a path is at most $27 n^3/19$ by rounding the halves. Multiplying the geometric costs along each path gives $O(tV)e^{69\beta n^3}$ expected site proposals per draw, including pinned or noisy rows. In a model with exact heat density evaluation, each unary heat draw itself needs at most $O(1+a_0^{-3/2})$ expected Haar proposals by the spectral supremum bound. This is no efficient or uniform physical certificate.

For the hidden-state control take a strictly positive two-state kernel with orthogonal projections onto a positive unit vector and its complement, having eigenvalues $1,\sqrt{x}$ at the half-period. Its purity is $(1+x^2)/(1+x)^2\to1/2$ as $x\uparrow1$, even if the second stationary mass goes to zero. Four identical such blocks with only charge zero have uniform label weights and give the same reading. A growing tensor power can drive the purity to zero with a fixed positive one-particle gap. In the zero-deleted even massless Bose comparison at $n=64t$, the six unit momenta give 21 two-boson weights at least $e^{-2\pi/32}$ at $t$. Their combined mass alone bounds the purity above by $1/(1+21e^{-2\pi/32})$. A solitary mode of fixed positive physical energy instead has purity tending to one at long physical time. These controls apply to the spectral step. The spherical endpoint and force formulas require the stated Wilson data.

**Decision.** At the gated first crossing and on the stated inputs, retire small conditional force and high-purity hypotheses in the ranges proved above. On another sequence, the long-orientation upper $\int_\alpha^L\mathcal D\le .34$ at aspect 64 would establish the PU142 threshold by contraposition. The estimates do not identify that other sequence, prove a gap there or settle interacting identification.

## 6. Source continuation

The [earlier record](reading-alpoge.md) and [CP142 §8](period142.md) distinguish two releases. In Levent Alpöge's [November outline with Claude](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10, 12 and 14–16, iterating theta lifts on the square-root scale seeks multiplicity. Comparing a common Bessel period still leaves norms, divisibility and the cost of averaging across characters. See the qualification on p. 3 n. 4. In the [November preservation copy][nov] the following locations were checked.

* In Formalism/ThetaLiftIndependence, Statement.lean 227–276 gives the chain and the subspace and dimension hypotheses. ThetaOrbitSums/ChainScalar.lean 10–30 propagates adjoint membership by induction.
* In Development/AbelianVarietyTheory/Proofs, TwistedOperators/BesselPeriodAscentOfTowerRungs.lean 15–41 alternates rung laws to an even terminal index. DecoratedLatticeProofs/SeeSawPeriodsLinearRelationsDoubleStep.lean 86–150 takes a common subgroup intersection and finite support union, using separate decay, invariance and weighted vanishing inputs. Here the two orders in (2) act on the **same** row spaces. The exact norm calculation and multiplicity count precede any smoothing estimates.

For the distinct December Alpöge–Anonymous–Claude work see Andrew Sutherland's [source listing](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). In the [December mirror][dec], M40988.lean 12–28 defines the profile and finite sums. M29208.lean 18–39, 50–58 gives the nonnegative shares, the displaced comparison and the normalization above an unramified prime. M71675.lean 18–48 retains both metric and weighted costs. M56340.lean 284–328 applies the singleton estimate before weighting by nonnegative shares. M62381.lean 21–87, 101–126 and 132–178 rounds up the square root, brackets the displaced scale and absorbs logarithmic losses for exponent below one half. M98999.lean 46–73 and 74–129 pays for the removed tail and the displaced argument separately. In (3)–(5) the small-time error and the remaining large-time information are likewise charged separately, with an additive bound in (3) and a logarithmic one in (4). No arithmetic estimate supplies Wilson decay or a lift. These are selected mirror readings, without archive byte comparison or Lean replay.

Compare Andre Wibisono and Varun Jog, [§II D, Lemma 3, p. 3](https://arxiv.org/pdf/1801.06968#page=3), for mutual Fisher dissipation on the Euclidean Gaussian channel with half-Laplacian generator. The compact-group normalization and identity here follow by the calculation in §2. [PE62](period62.md) and [OP127](outside127.md) treat related noisy or coded rows. [Finite checks](period144.py) exercise spherical dissipation, the two orderings, replication, constants and adverse spectra.

[nov]: https://github.com/homeowmorphism/riemann-hypothesis-original/tree/dfb571ff830b527224f1af09b00c7cccfc3b7ab3/src
[dec]: https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P
