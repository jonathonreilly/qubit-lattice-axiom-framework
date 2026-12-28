# AP233. Spatially averaged Wilson pins separate the static operator at one lag

28 December 2026 UTC. Same-lineage working argument on the supplied four-dimensional isotropic pure SU(2) law. The operator error below is uniform on raw units, including arbitrarily rare directions. On a larger grid the sum of nonstatic errors also vanishes. The ordered eigenvalues detect any finite number of independent vacuum states. The unresolved estimate is a cut lower bound for one actual pin law.

## 1. A common list from one Wilson field

Use probability Haar and face cost $\beta(1-\operatorname{Tr}U_p/2)$. Assume the **unselected** local spatial limit at each fixed cutoff of [MT200 §§1–4](match200.md), with its same-law axial and coordinate-swap reflection symmetries and positivities, cones, and [SH229 §§2–3](shell229.md) buffered reconstruction. On each finite periodic spatial side first take stationary time, with both spatial half weights, time links integrated, and the transfer divided by its own Perron root. In particular a stationary transition of length $h$ uses the positive Perron vector ratio $\psi(y)/\psi(x)$ and the factor $\lambda_0^{-h}$. The estimates use infinite-volume marginals at each cutoff, with no convergence rate in the spatial side assumed.

Let $X$ be the entire radius-$r$ closed cube record with actual law $\pi$. For tangential pins $u$ on its radius-$2r$ surface, $p_u$ is the law of $X$ from the finite Wilson filling, with its **own** pinned partition function. Equivalently all internal links off that surface are integrated with all faces in the larger cube. Pure pin faces cancel. Use $l^3$ translates with centers $8r z$ in one spatial hyperplane, $z\in\{0,\ldots,l-1\}^3$, $l\ge2$ integer. From a **single** field retain these pins $U=(u_z)_z$ and set
$$
                    q_U=l^{-3}\sum_z p_{u_z}.
$$
The center index is hidden and independently chosen for each of two readings of the list. The list is shared. Another option is to retain only the tangential pins on a concentric enclosing cube of radius $R=10rl$ about the origin and replace $q_U$ by its conditional mean given those pins. This is the average of the translated radius-$r$ laws from one finite radius-$R$ filling. Both options have mean $\pi$.

Write $\Pi$ for raw projection on joint translation invariants of the actual field. On real $L^2(\pi)$ define self-adjoint forms by
$$
 \langle f,Q f\rangle=\|\Pi f(X)\|^2,\qquad
 \langle f,C_l f\rangle=E(q_U f)^2 .
$$
The static compression $Q$ need not be a projection on this local space. For either option
$$
                    0\le C_l-Q\le C l^{-2}I .                       \tag{1}
$$
Indeed the mark $h=p_u f$ has raw norm at most $\|f\|_\pi$. Every invariant is exterior measurable modulo null sets for any finite window, by translating its local approximations outside that window. Thus $\Pi h=\Pi f(X)$ by the DLR specification, also for every translate. The same holds for the remote-pin option by conditioning on the entire exterior, since the conditional mean depends only on those pins. This gives the lower bound and permits conditional Jensen for that option.

For $h$ in its radius-$2r$ box, the covariance of its translates after removing their common projection is bounded in absolute value by
$C\|h\|^2(1+|z-z'|_\infty)^{-2}$. For distinct sites reflect across a plane halfway in a maximizing spatial direction. Apply reflected Cauchy on the complement of the zero-energy sector, using [MT200 (6a)](match200.md) in that direction with length unit $r$ and gap at least $4r|z-z'|_\infty$. The zero part is the pairing of invariant projections by MT200 §3, as in the grid argument following SH229 (6). Local gauge averaging can be applied first since $p_u f$ is unchanged by a gauge change at the surface, extended to be identity on the inner cube. The diagonal uses raw contraction. There are $O(j^2)$ offsets at grid distance $j$, giving (1) on summation. No independence of translates, uniform bound on $f$, heat input or regularity of individual pins is needed.

**Trace error and individual components.** For almost every jointly ergodic component $\gamma$ of this law write $\pi_\gamma$ for its radius-$r$ marginal. With the additional heat and annulus inputs of [VP232 (6)](vacuum232.md), for large $r$ and $\beta\ge2$,
$$
 \max\left\{\operatorname{Tr}(C_l-Q),\ E_\gamma\chi^2(q_U\Vert\pi_\gamma)\right\}
  \le C l^{-2}\big(\exp(C\beta r^{48/17})-1\big).                  \tag{2}
$$
For the first estimate use a countable orthonormal basis of centered $L^2(\pi)$, summing the proof of (1) with $\|p_u f_i\|_2^2$ in place of the unit bound. Their sum is at most $\exp(C\beta r^{48/17})-1$ by VP232 (6) for the actual one-surface prior, with the constant removed. Positivity gives the trace bound, equivalently
$$
 \operatorname{Tr}(C_l-Q)
 = E\int \left|\frac{dq_U}{d\pi}-\frac{d\pi_\gamma}{d\pi}\right|^2\,d\pi .
$$
Here $\gamma$ is the component of the same field as the pins. This identity uses Parseval and $E[q_U f\mid\gamma]=\pi_\gamma f$, the exterior identity of §1. At fixed parameters all finite filling densities relative to one another are bounded by counting the affected faces.

For the second estimate the denominator is the component's own marginal. The components remain DLR by the exterior argument. Use the component inheritance in MT200 §1 and [OB52 §4](oblique52.md) for its reflections. In detail, each reflection fixes invariant functions by the vanishing invariant projection on odd marks. Approximate a bounded invariant multiplier by bounded marks translated into the positive half. Apply reflection positivity with this multiplier on the test and pass in second norm. Disintegration against its squared modulus on a countable determining class passes positivity to almost every component. The same cone argument then applies there. For a countable orthonormal basis $(f_i)$ of centered $L^2(\pi_\gamma)$ apply the grid proof, **keeping** $\|p_u f_i\|_{L^2(\gamma)}^2$ on the right. The sum of these squared norms is the squared Hilbert–Schmidt norm of the centered local prediction, at most $\exp(C\beta r^{48/17})-1$ by VP232 (6) for the actual component pin prior. Parseval and monotone convergence prove (2). In particular even after selecting any invariant event of positive probability the same bound holds with the random component denominator retained. With $r\asymp_K m,\ \beta\asymp\log m$, taking $l=\lceil\exp(\beta^2 r^{48/17})\rceil$ makes (2) vanish with $\log l=o_K(m^3)$. The much smaller $l=m$ suffices for (1). There is no assertion that the full trace relative to $\pi$ vanishes, since between-component contributions remain.

## 2. One temporal lag and a vacuum test using only the grid

Take integer $K\ge 4$, $r=\lceil Km\rceil$, $n=2\lceil K^2m/2\rceil$, $\beta=\beta_m\asymp\log m$. Use a reflected pair of these radius-$r$ records with near-face gap $n$. On the same field take pins on the two corresponding radius-$2r$ surfaces, identifying the second by reflection, and call their finite filling laws $a,b$. The pair of larger boxes has a separating layer for large $m$. Then
$$
 \langle f,A f\rangle=E[(af)(bf)]=\langle [f],T^n[f]\rangle,
 \qquad A\ge Q,\qquad A\mathbf1=Q\mathbf1=C_l\mathbf1=\mathbf1 ,
$$
where $T$ is the normalized reflected time transfer. Conditional independence of the two interiors given these two pins gives the first equality. No factorization conditional also on overlapping grid pins is used. The zero-energy identity of MT200 gives the order. Centered and gauge-averaged tests have the same suprema as in SH229.

Set $s_{m,K}=\|C_l|_{\mathbf1^\perp}\|$ and $b_{m,K}=\max(0,\sup_{\|f\|=1}\langle f,(A-C_l)f\rangle)$. Then
$$
 0\le s_{m,K}-\|Q|_{\mathbf1^\perp}\|\le C/l^2,\qquad
 0\le \|A-Q\|-b_{m,K}\le C/l^2 .                                  \tag{3}
$$
These follow from (1). The finite difference can have negative spectrum. Set $l=m$ for integer inverse spacings, or $\lceil m\rceil$ otherwise. Take the **same** free ultralimit as SH229 at each fixed $K$, giving $s_K,b_K$. On its all-family buffered completion
$$
 \begin{array}{ll}
 s_K=0\ \text{for every }K & \text{if the vacuum is simple},\\
 s_K\ge1-O(K^{-2}) & \text{if an additional invariant exists},
 \end{array}
 \qquad g_+=\lim_{K\to\infty}-K^{-2}\log b_K .                     \tag{4}
$$
Here $g_+$ is the lower edge off the entire Hamiltonian kernel, with $+\infty$ for an empty complement and $-\log 0=+\infty$. A nonstatic vector exists exactly when $b_K>0$ for some $K$.

For the first line, near maximizers with nonvanishing invariant part give a centered nonzero kernel projection after translation into the future and a fixed positive physical buffer, by MT200 (6a). For the second, a centered raw unit generator of fixed physical size with invariant squared weight $\alpha>0$ in the limit exists by totality. Average its translates inside the radius-$r$ box as in SH229 §3. The projection is unchanged and the raw residual costs $O(K^{-2})$ in squared norm by the same grid estimate. Normalize to get the second line. To see the rate, apply a physical buffer $0<d<K^2/2$ to near maximizers of $A-Q$. The buffered kernel weight in the completion equals the limit of the subtracted term by MT200 (6a). Hence $b_K\le e^{-(K^2-2d)g_+}$, and let $d$ decrease to zero. For $g_+<E<\infty$ some raw-normalized generator has weight $w>0$ on $[\delta,E]$ for some $\delta>0$ by totality. It fits for every sufficiently large $K$, so $b_K\ge w e^{-K^2E}$. This proves (4). In particular the limiting norm is unchanged even when the sought number is exponentially small in $K$. The cutoff error is removed **before** growing $K$.

**Counting additional invariants.** Let $s^{(j)}_{m,K}$ denote the $j$th largest eigenvalue of $C_l$ on $\mathbf1^\perp$, counted with multiplicity and padded by zeros, and $d_0$ the dimension of the Hamiltonian kernel orthogonal to the constant. Compactness at fixed cutoff follows already from the finite density bound. For every fixed positive integer $j$,
$$
                \lim_{K\to\infty}\lim_\omega s^{(j)}_{m,K}
                         =\mathbf1_{\{d_0\ge j\}} .                 \tag{4a}
$$
Indeed a positive inner limit at any fixed $K$ gives $j$ orthonormal centered local families with invariant Gram matrix bounded below by a positive multiple of the identity by (1) and min–max. Gauge averaging preserves the projections, and translation into the future and buffering preserve that limiting Gram matrix by polarization of MT200 (6a). Thus $d_0\ge j$. Conversely, if $d_0\ge j$, choose $j$ finite linear combinations of generators with independent centered invariant projections, by density. After a fixed change of basis these projections have limiting Gram matrix $I_j$. Put all raw families inside a common physical cube and take the same spatial average for each inside the growing box, as above. The residual Gram matrix is positive with trace $O_j(K^{-2})$, with constants depending on the families. Every pairing between a residual and an invariant vanishes. Hence on their averaged span the invariant fraction is at least $1-O_j(K^{-2})$ after the inner limit. Min–max and (1) prove (4a). Infinite multiplicity here means every finite count is attained, with no claim distinguishing infinite cardinalities. In particular a uniform trace bound controls multiplicity, while divergent trace alone allows many vanishing eigenvalues.

Only the unselected all-family space is tested. Any conclusion on a physical matched realization needs its identification and appropriate totality. The auxiliary grid can extend beyond every fixed physical box. It is used to estimate the form on one fixed box, never to add new vectors to that completion. Its index $l$ is no physical transfer time. Spectral calculus includes prior physical waits within the completion. Dividing cutoff returns by vanishing norms before passage is a different question.

## 3. A measured pin graph, with no maximization over deterministic pairs

Write $\rho$ for the law of the actual list, and let $q_u$ denote its averaged density against product Haar $dx$. On lists use the reversible kernel
$$
 G(u,dv)=\rho(dv)\int q_u(x)q_v(x)/\pi(x)\,dx,\qquad
 \Phi=\inf_{0<\rho(S)\le1/2}
 \frac{\int_S G(u,S^c)\rho(du)}{\rho(S)(1-\rho(S))} .             \tag{5}
$$
An empty infimum is one. This samples an inner record then redraws the list from its posterior. No arbitrary prior appears. Its operator is the product of conditional expectation and the adjoint, in the opposite order from $C_l$. Hence both centered norms equal $s=s_{m,K}$, and
$$
                         1-s\le\Phi\le 2\sqrt{2(1-s)} .           \tag{6}
$$
The lower uses centered indicators. For the upper take a centered unit with Rayleigh quotient approaching $s$. Subtract a median and split the two signs. Each sign part is supported on at most half the mass, the sum of their squared norms is at least one, and the sum of their Dirichlet energies is at most the original energy. Thus some nonnegative part $h$ has energy per squared norm at most $1-s+o(1)$. For a stationary $G$-step $(U,V)$, integrate half the crossing probabilities of the levels of $h^2$. This gives $E|h(U)^2-h(V)^2|/2\ge\Phi\|h\|^2/2$. Cauchy and $E(h(U)+h(V))^2\le4\|h\|^2$ prove (6). For the trivial one-state case the displayed bounds hold directly.

By (4), simplicity forces $\lim_\omega\Phi=1$ for each $K$ (all normalized cuts are at most one by positivity). An extra invariant forces $\lim_\omega\Phi=O(K^{-1})$. Equivalently it suffices to make $K\lim_\omega\Phi$ unbounded. In each cut the two laws being compared are averages on **complementary subsets of the actual list prior**. Indeed, for $t=\rho(S)$, let $p_S,p_{S^c}$ be the conditional means of $q_U$ on the two parts. The normalized cut in (5) is exactly
$$
      \int\frac{p_S p_{S^c}}{t p_S+(1-t)p_{S^c}}\,dx
          =1-\frac{t}{1-t}\chi^2(p_S\Vert\pi).
$$
By the local bound (7) this is at least $1-t(M-1)/(1-t)$. Thus a cut of size at most $1/2$ requires $t\ge1/(2M-1)$ even for a list of many pins. A single pin pair with tiny harmonic overlap can be irrelevant.

The test also permits the BP232 wall exclusion for $l=\lceil m\rceil$. Reject a list if any of its $l^3$ local pins fails [BP232 (2)](binary232.md). Given the inner reading at any one chosen center, each offending patch costs the bound there. The surrounding padded patch boxes miss this reading, including at all other centers by the pitch. Thus in the hidden-center experiment $P(\text{reject}\mid X)\le \alpha=C l^3r^3\exp(-c\lceil\beta^{1/3+\epsilon}\rceil^3)=o(1)$ for fixed $0<\epsilon<1/6$. Deleting the rejected outer products from $C_l$ without renormalizing costs at most $\alpha I$ by conditional Jensen. This union estimate is for the polynomial grid only.

## 4. Finite matrices from one sample, including the unknown marginal

At $0<e,\zeta<1/4$, independently draw
$$
       L=\left\lceil C_0 M e^{-2}\log(2M/e)\right\rceil,\qquad
       M=\exp[C_\epsilon\beta^\epsilon(r^3/\sqrt\beta+\beta)]       \tag{7}
$$
fields per batch, with $C_0$ sufficiently large and fixed $0<\epsilon<1/2$. By [AD164i (1)](adaptive164i.md) as in [BT232 (3)](tensor232.md), $p_u\le M\pi$ uniformly for each **local** pin. This passes to $a,b,q_U$, including the remote mixture. There is no factor exponential in $R^3$ in (7).

The empirical version of (5) on $L$ list indices is
$$
        G_{ij}=L^{-1}\int q_i q_j/\bar q\,dx,\qquad
                     \bar q=L^{-1}\sum_i q_i.                     \tag{8}
$$
Its second largest eigenvalue estimates $s_{m,K}$. For $b_{m,K}$ form $\bar p=(3L)^{-1}\sum_i(a_i+b_i+q_i)$. In $L^2(dx)$ set $v_{i,c}=c_i/\sqrt{\bar p}$ for $c=a,b,q$ and take the largest positive eigenvalue, zero if none, of
$$
       L^{-1}\sum_i\left[\tfrac12(v_{i,a}\otimes v_{i,b}
                   +v_{i,b}\otimes v_{i,a})-v_{i,q}\otimes v_{i,q}\right].
                                                                    \tag{9}
$$
These eigenvalues use only a finite Gram matrix. For example with the vectors divided by $\sqrt L$ as columns and Gram matrix $D$, diagonalize $D^{1/2}J D^{1/2}$ for block weights $J$ having off-diagonal entries $1/2$ between $a,b$ and diagonal $-1$ on $q$ for each field. The nonzero spectra coincide by polar decomposition. The medians of the respective eigenvalue estimates over $O(\log(2/\zeta))$ independent batches are within $e$ simultaneously with probability at least $1-\zeta$. The empirical cut itself obeys (6) with the empirical second eigenvalue. Thus those bounds also apply to the median of empirical cuts with the median eigenvalue. The operator proof also gives simultaneous error at most $e$ on every ordered eigenvalue for (8), padded by zeros, on the same good batches. No uniform approximation of every population cut by a sampled cut is asserted.

**Proof of the sampling claim.** Use $d=1$ for $q$ or $d=3$ for $(a,b,q)$. First use $\pi$ in the denominator. In the direct sum of $d$ copies of $L^2(dx)$ stack the vectors $c_i/\sqrt\pi$ into $w_i$. Put $H_i=w_i\otimes w_i$, $\widehat H=L^{-1}\sum_i H_i$, $H=E\widehat H$. Then $\|w_i\|^2\le dM$ and $\|H\|\le d$ by Jensen in each probability law and Cauchy over components. Symmetrization with a fresh sample followed by independent random signs gives
$$
 D_0=E\|\widehat H-H\|
 \le (2/L)E\|\textstyle\sum_i\varepsilon_i H_i\|
 \le C\sqrt{dM\log(2L)/L}\sqrt{d+D_0}.                            \tag{10}
$$
For completeness, given the sample work on its span of dimension at most $L$. Replacing signs by independent standard Gaussians $g_i$ costs an absolute constant by conditioning on their signs and Jensen. For $Y=\sum_i g_i H_i$, Gaussian integration by parts gives
$$
 E_g\operatorname{Tr}Y^{2k}
 =\sum_{i=1}^{L}\sum_{j=0}^{2k-2} E_g\operatorname{Tr}(H_iY^j H_iY^{2k-2-j})
 \le(2k-1)\|\textstyle\sum_i H_i^2\| E_g\operatorname{Tr}Y^{2k-2} .
$$
Here the sum is over all sample indices $i$ and $0\le j\le 2k-2$. In the eigenbasis of $Y$ bound each product of eigenvalue powers in absolute value by the weighted arithmetic mean of the endpoint powers $2k-2$, then interchange the two indices using symmetry of $H_i$. For $k=1$ use the identity directly. Iterate with $k=\lceil\log(2L)\rceil$ and take the $2k$-th root. Now use $H_i^2\le dM H_i$ and Jensen, proving (10). The chosen $L$ makes $D_0$ an arbitrarily small constant times $e$ by enlarging $C_0$.

For the actual denominator write $t=(dL)^{-1}\sum_{i,c} c_i/\pi$. At each $x$ it is the mean of $L$ independent variables in $[0,M]$ with expectation one, since the within-field average counts as one variable. The chord bound for $\exp(\pm s y/M)$ on $0\le y\le M$ and Markov with $s=\delta/2$ give
$$
                  P(|t-1|>\delta)\le 2e^{-c L\delta^2/M},
                  \qquad 0<\delta<1/2.
$$
Let $V$ have columns $w_i/\sqrt L$. Changing the denominator multiplies its rows by $1/\sqrt{t}$. On $|t-1|\le\delta$ this changes the operator by at most $2\delta\|V\|$. On the rest the **squared Hilbert–Schmidt** change is at most
$$
     dM\int_{\{|t-1|>\delta\}}(\sqrt t-1)^2\,d\pi ,
$$
since $\sum_{i,c}(c_i/\pi)^2\le MdLt$. The expectation is at most $2dM^2e^{-cL\delta^2/M}$. Take $\delta$ a small fixed multiple of $e$, then $C_0$ large. Markov in this bound and (10), and $\|V\|^2=\|\widehat H\|$, give operator error at most $e/4$ on the entire second moment after changing the denominator, with probability at least $7/8$ simultaneously for both choices of $d$. Indeed the change from $V$ to $V+W$ costs at most $(2\|V\|+\|W\|)\|W\|$ on the second moment. This treats the exceptional rows **after** self-normalization.

For $d=1$ the nonzero eigenvalues equal those of (8), with top one exactly preserved. For $d=3$ extract the symmetric cross block minus the $q$ block, paying at most twice the error. Conjugation by $\sqrt\pi$ identifies the population comparisons with (3), so the variational principle gives the stated accuracies. The chance of a bad median on $j$ odd batches is at most $2^j(1/8)^{j/2}$. This proves the claim.

Taking $e=\zeta=1/m$ at fixed $K$ gives log count $o(m^3)$ for the fields, the recorded links and the number of pairwise Gram integrals. Each local pin has $O(r^3)$ links and each finite law has $O(r^4)$ link variables before integration. The grid costs $l^3$ such local laws per draw, plus two for the lag. The alternative single surface costs $O(R^3)$ recorded links and a filling of $O(R^4)$ variables, queried at $l^3$ centers. The estimates assume exact actual-law draws and exact finite integrals, including the final ratios with the sample mixture. They give no bound on obtaining this law from a finite side, integration accuracy, evaluation time or relative errors on vanishing numbers.

## 5. Adverse tests, comparison and remaining step

* For the independent fair-bit channels of [BP232 §4](binary232.md), with persistence $x$ and $j$ coordinates, (5) has second eigenvalue $x^2$ by the product sign basis. A one-coordinate cut gives $\Phi=1-x^2$ exactly. At $x=j^{-1/4}$ the deterministic opposite pair has vanishing affinity, and the trace in [BT232 §7](tensor232.md) grows, while this normalized cut tends to one. If each grid point supplies fresh independent centered prediction fluctuations, averaging over $l^3$ divides their second moment by $l^3$. A common static bit incurs no such division.
* An observed stationary binary label of mass $0<p\le1/2$ is retained for every $p>0$. For an exact copy the graph splits even when $p\to0$. If $Lp\ll1$, with probability at least $1-Lp$ all sampled lists miss the label, giving second eigenvalue zero in (8) with null records omitted. A noisy copy with both conditional laws strictly positive and error $o(p)$ gives the same miss phenomenon and population eigenvalue tending to one. In these controls $M$ is of order $1/p$. This explains the rare-label scale in (7), without a Wilson lower bound on required draws.
* A static observed label times a reversible sign with persistence $x=\exp(-\mu n/m)$ gives $\|A-Q\|=x$ and static centered norm one. With only the sign the latter is zero. The single-coordinate Gaussian control in SH229 §4 with covariance $(1+|t|)^{-2}$ has no static centered part and $b_K=(1+K^2)^{-2}$ by the Hermite expansion there. Thus (4) permits zero positive edge with a simple vacuum. These are operator controls. They do not supply a Wilson calibration.
* For a Wilson normalization check [the runner](pins233.py) integrates a single free link with six fixed SU(2) staples, all positive central signs or two positive and four negative. The action includes all six incident squares. The exterior prior in this control is prescribed. At $\beta=0.7$ and prior $(0.3,0.7)$ the correctly normalized second eigenvalue is approximately $0.652802$ and pooling the raw weights first gives $0.700082$. Gauss–Chebyshev quadrature for Haar scalar parts at orders 64 and 128 agrees within $2\cdot10^{-11}$, a numerical consistency check without a certified error bound.

**Decision.** Seek a lower bound on (5) that beats $K^{-1}$ by an unbounded factor after the fixed-$K$ limit. For the physical rate seek $b_K\le e^{-cK^2}$ on unbounded $K$ and $b_K>0$ at one $K$. The estimate (1) removes the positive-energy contamination from the static test and (2) removes nonstatic multiplicity at a larger cost. The between-component cut remains uncontrolled. No strict Wilson cut lower, nonstatic match, physical rate, field identification or independent check is obtained. [Finite diagnostics](pins233.py).

**Source comparison.** The active branch at 31d315fc, [GA30](activation30.md), MT200, SH229, [RA231 §5](rare231.md), VP232, BT232 and BP232 were compared. GA30 prices products at many locations in one field by logarithmic heat. Here ordinary averages within one field use only the off-invariant covariance. Independence is used across fields for (7). Main and open PR queries for Wilson pin averaging, Wilson maximal correlation posterior and Wilson invariant vacuum translation yielded no matching argument in the displayed material. The last PR query returned a framework overview. No novelty inference.

Kayo Kinjo and Jun Ohkubo, [§II.2, (4)–(10) and §III.6](https://arxiv.org/html/2611.02731v1), use the marginally normalized matrix of a discrete joint distribution and note the possibility of a local optimum of the tensor-train search. Here the sample index has a finite alphabet, the inner law may be continuous and (10) plus the row estimate controls both sides of the extremum. Compare Mark Rudelson, [lemma preceding (2.1)](https://www.math.cmu.edu/~af1p/Teaching/MCC17/Papers/isotr.pdf), crediting Gilles Pisier for its proof, and Joel A. Tropp, [Theorem 4.1 and §4.8](https://users.cms.caltech.edu/~jtropp/books/Tro15-Expected-Norm.pdf). The conditional rank-one sign estimate concerns fixed vectors and the Gaussian trace proof uses fixed self-adjoint matrices. Here the span restriction precedes the moment argument. The population law need not be isotropic. The random denominator is a separate error.

Reused [the OpenAI reading](reading-openai.md) and [the Alpöge reading](reading-alpoge.md). In the original [Euclidean geometry introduction, lines 60–120](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L60-L120), a common triangle index and three independent edge indices have different prices. In [Arithmetic tensor geometry, lines 432–498](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L432-L498), matching crossing labels gives identity blocks before Frobenius and divisibility error estimates. In (1), sharing the center index as well as the list would keep the full diagonal second moment. In (9), resampling the two lag pins independently would erase their correlation. Neither a divisibility estimate nor a rank-price rule is assumed here. The [December mirror, M94366, w614371](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M94366.lean) keeps the second evaluation fixed while charging rounding on the first with shares in $[0,1]$. In (9) both terms move with the same denominator. A one-sided error control on only one term would fail. No archive verification, Lean replay or arithmetic claim.

