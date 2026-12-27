# BN215. A finite alphabet on two histories preserves the physical return

27 December 2026 UTC. Working argument on the stationary isotropic four-dimensional Wilson SU(2) cylinder. Two conditional histories with a fixed alphabet per link recover the norm at each fixed physical time up to a vanishing error uniform in spatial volume. The labels extend over all times. The comparison does not bound their surviving correlation away from one.

## 1. Observations and estimates

Use probability Haar, action $\beta\sum_p(1-\operatorname{Tr} U_p/2)$, $\beta>0$, spatial side $s\ge4$, periodic in space. Write $X_j$ for the full spatial rows, $\mu$ for the stationary row law, $P$ for the positive self-adjoint transfer after integration of the temporal links with both spatial half weights, Perron division and ground-state conjugation. Partition the quaternion sphere into measurable positive-mass bins of chord diameter at most $d$ such that
$$
                 \alpha=18(e^{\beta d^2}-1)\le1/3 .                \tag{1}
$$
For instance take $d=c/\sqrt{1+\beta}$ with a sufficiently small absolute $c$, then Voronoi regions of a maximal $d/2$-separated set with deterministic tie breaking. Disjoint radius-$d/4$ caps give $O((1+\beta)^{3/2})$ bins. Label every spatial and temporal link on the entire stationary path by its bin. Let $Y$ be this record and $\nu$ its law.

Use conditional expectation $A:L^2(\nu)\to L^2(\mu)$ given by $AF=E[F(Y)\mid X_0]$. Then
$$
 0\le I-AA^*\le\frac{I-P}{1-\alpha},
 \qquad I-AA^*\le\frac{I-P^2}{1-\alpha^2}.                         \tag{2}
$$
Neither bound depends on the number of links. In particular the one-step loss of a unit state controls the squared error in predicting it from the bins. The record need not be gauge invariant. Row directions orthogonal to the gauge-invariant subspace are killed by $P$ in one step.

For integers $t\ge1$ consider the genuine pair operator
$$
                         T_t=A^* P^t A .                            \tag{3}
$$
Draw two true rows with the stationary $t$-step law. Given them, draw two independent stationary histories with those respective rows at their origins, then keep only their bins. This realizes (3) against the two marginals $\nu$. It uses independent conditional copies, even where time windows would overlap on one path.

## 2. Two blocks after conditioning on bins

Under the conditional law given almost every $Y$, the maximal correlation of $X_0$ with **all other links together** is at most $\alpha$. Here maximal correlation is the norm of conditional expectation between the two centered $L^2$ spaces under that law.

First work on any finite set of free links containing the row, with fixed bins and exterior pins. The conditional Wilson density uses the product of bin-restricted Haar measures and every face meeting the set. For one free link $i$, changing another link $j$ within its bin changes the log of its unnormalized conditional density by a function whose oscillation over the bin of $i$ is at most $\beta d^2$ per shared face. Indeed the mixed difference is a real part of a product with two link differences and other factors of norm one. Inversion preserves chords. A log oscillation $b$ gives normalized likelihood ratios between $e^{-b}$ and $e^b$, hence total variation at most $e^b-1$. Changing shared face factors successively gives the Dobrushin bound
$$
 c_{ij}=(\#\text{ faces shared by }i,j)(e^{\beta d^2}-1)
 \quad (i\ne j),\qquad c_{ii}=0,\qquad \sum_j c_{ij}\le\alpha .
$$
There are six incident plaquettes, each with three other links. The bound also allows changed exterior pins in their prescribed bins.

Let $U$ be the row and $V$ the remaining free links. Here is a coupling for either block given the other. Suppose two input blocks are coupled with each coordinate's disagreement probability at most $p$. Start the output blocks independently given their inputs, each from its correct conditional law. Make $N$ systematic sweeps of single-link conditional updates through the output blocks, using a maximal coupling at each update. Both marginal conditional laws stay exact. Such couplings use the common minimum density and the two residuals, hence are measurable. Telescoping the changes at other coordinates bounds the new probability at $i$ by $\sum_j c_{ij}p_j$, where $p_j$ are the current disagreement probabilities. For $u$ an upper bound on output disagreements before a sweep, the new bound after it is $\alpha\max(u,p)$, since throughout the sweep all probabilities are at most $\max(u,p)$. Thus the final bound is $\max(\alpha^N,\alpha p)$.

The alternating chain on $U$ first draws $V$ given $U$, then $U$ given $V$. Its transition $K$ is the product of a conditional expectation and its adjoint. Hence it is positive self-adjoint and its centered norm is the square of the required maximal correlation. Couple two copies for $j$ transitions, using $N=2j$ inside each of the $2j$ block draws, starting with disagreement bound one. Each final row-coordinate disagreement is at most $\alpha^{2j}$. Taking one initial row stationary gives
$$
       \|K^j f\|_\infty\le 2 |U|\alpha^{2j}\|f\|_\infty
$$
for bounded centered $f$, with $|U|$ the number of row links. At fixed size the spectral theorem excludes all spectral mass above $\alpha^2$ on such functions. Density gives $\|K_c\|\le\alpha^2$. This is where the factor $|U|$ disappears, before any limit in volume. The sweeps only build couplings of exact block draws.

To pass to infinite stationary time, condition the true law on all bins. Its finite-set specifications given the remaining true links are the preceding restricted Wilson laws, by disintegration of the ordinary Gibbs rule. Compare two choices of pins respecting the same exterior bins on a finite time interval. Start each inside configuration at its prescribed conditional law and couple single-link sweeps as above. After $l$ sweeps every link at graph distance at least $l$ from the exterior has disagreement probability at most $\alpha^l$, with links adjacent on a shared face. Indeed after $l-1$ sweeps all its neighbors at distance at least $l-1$ meet the preceding bound, which persists during further sweeps by induction. Thus on any fixed inner finite set the conditional distributions for two such pins differ in total variation by at most its cardinality times $\alpha^l$. The same comparison applies against the mixture over actual exterior pins. Let the end times recede at fixed spatial side. Bounded local tests therefore pass the finite two-block inequality to the law given all bins, without any estimate for a mixture of two unrelated exterior laws at a fixed margin. Density extends the inequality to $L^2$, including the entire complement of the row. The same holds at every time translate.

## 3. Average the conditional correlation

For a row function $f$ put $F_j=f(X_j)$ and $G_j=E[F_j\mid Y]$. By stationarity $\|G_j\|=\|A^* f\|$. Conditional maximal correlation gives
$$
 \langle f,Pf\rangle
 \le \|A^*f\|^2+\alpha\big(\|f\|^2-\|A^*f\|^2\big).
$$
Indeed split off the two conditional means. Bound the residual by $\alpha$ times the conditional standard deviations and use Cauchy after averaging. This proves the first bound in (2). Alternatively, with $V$ now the entire complement, the conditional variance decomposition gives
$$
 (1-\alpha^2)E\operatorname{Var}(F_0\mid Y)
 \le E\operatorname{Var}(F_0\mid V,Y)
 \le E\operatorname{Var}(F_0\mid X_1)=\langle f,(I-P^2)f\rangle.
$$
The last equality uses reversibility. This proves the other bound.

## 4. All eigenvalues, absolute heat and the physical test

Use the centered subspaces after removing one constant. Write $r_i$ for the decreasing centered eigenvalues of $P$, with multiplicities and zeros appended as needed, and $r=r_1$. The positive compact $T_{t,c}$ has the same nonzero eigenvalues as $P_c^{t/2} AA^* P_c^{t/2}$ on the centered row space. By (2)
$$
 0\le P_c^t-P_c^{t/2}AA^*P_c^{t/2}
   \le (P_c^t-P_c^{t+1})/(1-\alpha).
$$
The right side is at most $I/((t+1)(1-\alpha))$ by scalar maximization. On the first $i$ row modes with $r_i>\alpha$ the lower comparison function $x^t(x-\alpha)/(1-\alpha)$ is increasing. Min-max and positivity give
$$
 \frac{r_i^t(r_i-\alpha)_+}{1-\alpha}
          \le\lambda_i(T_{t,c})\le r_i^t,\qquad
 0\le r_i^t-\lambda_i(T_{t,c})\le\frac{1}{(t+1)(1-\alpha)}.          \tag{4}
$$
For $t\ge2$ take traces in both versions of (2), using trace class from the bounded row kernel at fixed parameters. Then
$$
 0\le\operatorname{Tr}_c P^t-\operatorname{Tr}_c T_t
 \le \min_{j=1,2}
       \frac{\operatorname{Tr} P^t-\operatorname{Tr} P^{t+j}}
            {1-\alpha^j}.                                         \tag{5}
$$
In the row eigenbasis the contribution of each positive level to $\operatorname{Tr}_c T_t$ is $r_i^t\|A^*v_i\|^2$ for a unit eigenvector $v_i$, at least the lower in (4). No multiplicative comparison for the entire high-energy tail follows from (5).

Take $m$ steps per physical unit, spatial volume first at fixed $m$, then refinement. For any fixed $T>0$ use $t=\lceil mT\rceil$. Equation (4) shows that $\|T_{t,c}\|$ and the full $\|P_c^t\|$ have identical iterated upper limits. In particular a strict upper $\rho<1$ on the former gives $\rho^{u/T}$ at every fixed positive physical increment $u$ on the latter by positivity, including all unit survivors after arbitrary prior waits. One can equivalently seek a strictly positive iterated lower limit of
$$
   \inf_{0<\nu(C)\le1/2}
       \frac{\Pr(Y^{(1)}\in C,\ Y^{(2)}\notin C)}{\nu(C)}
$$
for the two histories in (3), by the cut proof of [FL215 §3](flags215.md) applied directly to this positive symmetric pair. Cylinder tests of arbitrary finite extent suffice for the norm by $L^2$ density. For cuts, approximate events in probability by cylinders and take complements if their mass crosses one half. No fixed width uniform in spatial volume has been proved. A same-path correlation between arbitrary functions of two overlapping infinite records would allow a common reading regardless of the gap.

**Controls and decision.** A two-state coordinate of single-step ratio $e^{-1/(mL^2)}$, $L=s/m$, with any positive stationary mass on each sign, forces the norm test to fail if the conditional correlation bound holds. Erasing that coordinate entirely violates the bound when its ratio exceeds $\alpha$. Products of massive refresh chains with ratios $e^{-a/m}$, $a>0$, and exact sign readings give the physical norm $e^{-aT}$ in the limit independently of the number of coordinates, even though their fixed-time heat can grow without bound. For the soft Bose cube of [GA30](activation30.md), given (4), take zero-or-one occupations on the modes $0<|j|\le cL^{1/4}$. All these states together have individual physical energies at most a fixed constant by summing $2\pi|j|/L$. For sufficiently large fixed $m$ their single-step ratios exceed $2/3$. The $\exp(\Omega(L^{3/4}))$ choices then give log record heat at least of order $L^{3/4}$ at physical period $C_*\log L$. This excludes exponents below $3/4$ in the log test there. We do not infer the same for larger exponents from the low levels alone. These are logical controls. Next bound the two-history cut uniformly, retaining rare events, or obtain an absolute estimate on the full signed difference in (5). Conditional contraction inside the bins gives neither that upper nor a matched theory, simple vacuum or physical edge.

**Source comparison.** Youngwoo Kwon, Galin Jones and Qian Qin, [Solidarity of Spectral Gaps for Component-Wise Markov Chains](https://arxiv.org/pdf/2604.23229), proof of Lemma 2.3 pp. 25–26, use a self-adjoint component update preserving the target, its Gibbs projection, and powers of their difference. Here the projection is onto constants for an exact two-block chain. We prove the required spectral estimate from the coupling on every power. Main-branch searches for “Wilson bin posterior”, “Dobrushin quantization” and “Dobrushin row” returned no matches. Open PR [#10133](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10133) disclosed a conditional crossover reduction in its description. No such upper was located there. [Finite checks](bins215.py) exercise the mixed difference, two-block comparison and record spectrum. Independent verification remains open.
