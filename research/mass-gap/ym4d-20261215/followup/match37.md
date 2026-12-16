# MP37. Spatial information in the time vacuum and preparation by one slice

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, matching37. Working derivation for isotropic four-dimensional Wilson SU(2). Lead37 incorporated the additional entropy and forest arguments from phasecheck37, also OpenAI GPT-6.3 Astra at max. Same family, no independent verification. The only estimates imported for §1 are the one-axis moment argument in [GA30](activation30.md) and the raw bounded local limit in [MC35](matching35.md). No heat bound is used through §4.

## 1. Zero entropy forces a fixed reading

Take the stationary Perron cylinder, $a\to0$, $L=na\to\infty$, with a convergent countable family of uniformly bounded gauge-invariant local words and rational translates and reflections as in [P17](phase17.md). Use its factorial mesh for exact rational group identities. Products and continuous functions of a fixed finite list are allowed. Write $U$ for translation by one physical unit along one coordinate in raw probability, with the corresponding rounded unit on the lattice.

**Claim.** In this raw law the Pinsker algebra of $U$ equals its fixed algebra. More explicitly, every binary measurable $B$ with $UB\ne B$ in probability has strictly positive Shannon entropy rate along this axis, even when $B$ itself has no local representative. In particular this holds for every moving binary label in the time-invariant algebra when the axis is spatial. A purely static phase mixture can still have many vacua.

Take a real local $|F|\le1$ and $G=(1-U)^2F/4$. Choose a fixed integer stride $l$ large enough that the lattice stride is at least ten times the width of $G$ on this axis. Write $G_j=U^{lj}G$, $0\le j<M$. For every deterministic $|z_j|\le1$ and integer $r\ge1$,
$$
 \mathbb E\left|M^{-1}\sum_j z_j G_j\right|^{2r}
       \le (Cr/M)^r .                                                \tag{1}
$$
Use real coefficients and take $B$ to be $0,1$-valued. This holds already on the cylinder when the grid with one full stride per site fits. For a spatial axis first take a sufficiently long ordinary time circle and then the Perron limit at fixed cutoff. For the time axis the same argument uses that circle directly. In the expansion with $2r$ labels, the single-axis Cauchy discs of GA30.3–4 give an absolute expectation bounded by $C_0^{2r}\prod_j(1+D_j)^{-2}$ with one factor per label, $D_j$ the distance in cyclic grid units to its nearest other label. A repeated label has distance zero. The unused part of the circle only increases the actual last gap. This bound uses the mixed second derivatives at the singletons of **one** product on one field, before squaring. For $r\le M$ the one-axis count in GA30.4 gives (1) since the exponent 2 exceeds $4/3$. For larger $r$ use boundedness. It passes to the raw limit at each $M,r$.

For an arbitrary coupled vector $Z$ in $[-1,1]^M$ write $S=M^{-1}\sum Z_j G_j$. With independent draws of the two vectors, expanding the exponential in (1) and using $r!\ge(r/e)^r$ gives $\mathbb E_{\rm ind}\exp(MS^2/(2eC))\le2$. The relative entropy inequality (Jensen after changing density) therefore gives
$$
 I(Z;G_{[M]})\ \ge\ M(\mathbb E S)^2/(2eC)-\log2 .                \tag{2}
$$
This is also valid with the divergence of the two scalar laws of $S$ in place of mutual information. No independence along the line is assumed.

If $UB\ne B$, then $(1-U^{-1})^2B\ne0$ by unitarity. Density gives a local $F$ as above with $c=\mathbb E BG\ne0$. Use $Z_j=U^{lj}B$ in (2). The entropy of the consecutive $lM$ binary readings dominates the mutual information, so the entropy rate is at least $c^2/(2eCl)$. The rate exists by subadditivity. Fixed events have zero rate, proving the claim. The factor assertion follows by considering the binary partitions of any zero-entropy invariant subalgebra.

Let $\mathcal I_0$ be the time-invariant algebra, which equals the unit-time fixed algebra and represents the entire buffered zero space by MC35 §3 and time Cesàro averaging. If its action has zero entropy for each unit spatial translation, each acts trivially there. The same holds for every rational spatial shift. Indeed a root of a trivial action has finite order on that algebra, so has zero entropy there. Apply the proof with that rational unit and a correspondingly larger stride. Thus all time phases are spatially stationary up to a null set. This rules out nonstationarity carried only by zero-entropy spatial data. It does not force $\mathcal I_0$ itself to be trivial.

There is a cutoff test with **fixed-width lines**. If a time-invariant $B$ moves under the unit spatial shift, choose a continuous local approximation $A$ of modulus at most one within $|c|/2$ in raw second norm. Translate it wholly into the past. The $M$ copies of $A$ at the stride above and the corresponding $M$ copies of $G$ in the future obey
$$
 \liminf_{a\to0} I_a(A_{[M]}^-;G_{[M]}^+)
      \ \ge\ Mc^2/(8eC)-\log 2                                       \tag{3}
$$
at **every** positive integer physical gap, even a different fixed gap for each $M$. Indeed the raw expected score stays at least $|c|/2$ in modulus by time invariance of $B$. Use (2) at the cutoff before taking this limit. Sublinear information along an unbounded sequence of lengths for each such local pair, at any such gaps, suffices for spacetime stationarity of the phases. The gap cannot first tend to infinity at fixed cutoff. [GI35](geom35.md) uses two differenced strings to test a positive spectral threshold. Here a single differentiated line charges an arbitrary factor, including labels measurable only in the limiting law.

## 2. A common nontrivial atom from a weighted overlap

On the trajectory of MC35 §4 assume its named D15 and BL27 inputs. Include its real future difference $D$ with $|D|\le2$, $T=(J_0D)D$, $q_a=\mathbb E_a T\to q>0$. Alternatively use a bounded calibrated buffered time difference with the corresponding bounds. Every allowed extension here is by uniformly bounded gauge-invariant words of fixed physical support on the same mesh, retaining the preceding translates and joint limits before conditioning. Write $X$ for the slice at zero with law $\pi_a$ and $d(X)=\mathbb E_a[D\mid X]$. Reflection and the Markov property give $\mathbb E_a[T\mid X]=d(X)^2$ and hence $\int d^2d\pi_a=q_a$. In the raw limit $q_z=\mathbb E[T\mid\mathcal I_0]$ is nonnegative by conditional reflection positivity, and at most $Q=16/729$ for the MC35 detector.

Let $Y$ consist of the links in the future box $[-R,R]^3\times[S,S+2R]$ in physical units, with integer $R,S\ge1$ on the common mesh. Gauge orbits suffice. Write $J$ for the actual joint law of $X,Y$, $P$ for the product of its marginals. For two probabilities their meet has the smaller of their densities against their sum. Define
$$
 O_a(R,S)=\int d(X)^2\,d(J\wedge P),\qquad
 \eta=\inf_{R\ge1}\sup_{S\ge1}\liminf_{a\to0} O_a(R,S).              \tag{4}
$$
All indices $R,S$ are integers. This is the overlap of the true conditional future box with its stationary marginal, weighted by the excitation at the initial slice. It is bounded by $q_a$ at finite cutoff. No unbounded number of independent draws is counted as a single record.

**Atom bound.** In every converging countable extension and further subsequence, writing $p_i$ for the probabilities of the positive-mass atoms of $\mathcal I_0$ and $q_i$ for their conditional reflected norms squared,
$$
             \eta\le \sum_i p_i^2 q_i\le\sup_i p_i q_i .              \tag{5}
$$
The empty sums and supremum here are zero. Since $\sum_i p_iq_i\le q$, also $\eta\le q\sup_i p_i$. Thus $\eta=q$ forces a simple unconditioned vacuum. A strictly smaller positive lower bound in (4) can coexist with a diffuse remainder, unbounded vacuum rank and unbounded heat.

To prove this take any finite invariant partition $E_1,\ldots,E_k$. Approximate its vector of indicators in raw second norm within $\epsilon$ by a continuous cylinder probability vector, using projection onto the simplex. Use time translates $A^-$ strictly in the past and $A^+$ inside $Y$, for all sufficiently large fixed $R$ and each fixed $S$. The same approximation error holds by invariance. Put $g(X)=\mathbb E_a[A^-\mid X]$. Conditional independence gives
$$
 \mathbb E_a\|g-A^-\|^2\le \mathbb E_a\|A^+-A^-\|^2,
 \qquad \mathbb E_J[g\cdot A^+]=\mathbb E_a[A^-\cdot A^+] .
$$
The inequality uses the minimum mean-square predictor from $X,A^+$, which is $g$. The right sides have limit at most $4\epsilon^2$ and at least $1-2\epsilon$, respectively. Split the meet integral according to the randomized match $g\cdot A^+\in[0,1]$. Charge a failure to $J$ and a match to $P$, giving
$$
 O_a(R,S)\le 4(1-\mathbb E_J[g\cdot A^+])
       + \mathbb E_a[d^2 g]\cdot \mathbb E_a A^+ .
$$
Now $\mathbb E_a[d^2 g]=\mathbb E_a[Tg]$ differs from $\mathbb E_a[TA^-]$ by at most $8\epsilon+o(1)$ in Euclidean norm. Thus (4) is at most $\sum_i \mathbb P(E_i)\mathbb E[T1_{E_i}]+O(\epsilon)$. The limiting error is uniform in the chosen fixed $S$. First let $\epsilon\downarrow0$, then refine the partitions to generate $\mathcal I_0$. In this countably generated probability algebra the probability of the cell containing a given label decreases to its atomic mass almost surely. Bounded convergence proves (5), also along extensions since taking a subsequence cannot decrease the liminf.

Two finite estimates illustrate the different costs. Let $J_d=d^2J/q_a$ and $P_d=d^2P/q_a$ for $q_a>0$. Jensen on $\sqrt{dP_d/dJ_d}$ and Cauchy on the smaller and larger densities give
$$
 O_a\ge(q_a/2)e^{-D_{\rm KL}(J_d\Vert P_d)}
      \ge(q_a/2)\exp[-4 I_a(X;Y)/q_a].                             \tag{6}
$$
For the last step condition on $X$. Its two tilted marginals agree and the conditional divergence is nonnegative. This only requires a bounded **local** information cost after taking a suitable fixed gap for each box. In the other direction, if $\sup_R\inf_S\limsup_{a\to0}D_{\rm KL}(P\Vert J)<\infty$, the original unconditioned vacuum is simple. For a nontrivial binary invariant partition the randomized mismatch above tends to zero under $J$ as $\epsilon\downarrow0$ but to $2p(1-p)>0$ under $P$. Binary relative entropy diverges. Neither estimate uses a positive edge.

A stronger conclusion holds when the ordinary forward cost
$C_0=\sup_R\inf_S\limsup_{a\to0} I_a(X;Y)$ is finite. Every invariant partition as above has Shannon entropy at most $C_0$. Indeed sample two conditionally independent finite labels with respective probability vectors $g(X)$ and $A^+(Y)$ given $X,Y$. Their disagreement is at most $2\epsilon+o(1)$ and both marginal laws approach the invariant partition probabilities to within $O_k(\epsilon)$. Use data processing, then finite-alphabet continuity and send $\epsilon$ down to zero, taking near-minimizing fixed gaps separately for each large box. Refinements force pure atomicity, since a nonzero diffuse component admits arbitrarily many equal subcells. The atomic probabilities satisfy $H(p)\le C_0$. Setting $r_i=p_iq_i/q$ gives
$$
 H(r)\le \sum_i r_i\log(1/p_i)\le Q C_0/q,
 \qquad \max_i p_iq_i\ge q\exp(-Q C_0/q).
$$
Use nonnegativity of relative entropy and $H(r)\ge-\log\max_i r_i$. Apply this estimate in the diagonal extension below to use the sharper excitation bound there. No such cutoff-independent information bound is assumed in (5).

## 3. No finite rank or largest extension assumption

Suppose $\eta>0$. There is a subsequence and a common remote slice event of probability tending to $p>0$ such that in **every further jointly convergent countable extension** its conditioned limit has a simple time vacuum, rational spacetime stationarity and a centered excitation of squared norm at least $\eta/p$. For the MC35 detector $p\ge\eta/Q$.

For a converging family use the number $s=\sum_i p_i^2$ of its time-invariant algebra. This collision probability decreases under extension and strictly decreases whenever an atom splits, including splitting off diffuse mass. At stage $j$ choose a further converging countable extension and subsequence whose $s$ is within $2^{-j}$ of the infimum over all such continuations of the preceding stage. Take the countable union and a diagonal subsequence preserving every preceding joint limit. Every further extension, including this union itself, has collision probability between $s_j-2^{-j}$ and $s_j$ for every $j$. Thus no atom of the union can ever split. Minimizing the **unweighted** collision probability matters, since a zero-excitation child would be invisible to an excitation-only refinement test.

By (5) some atom has $p q_i\ge\eta$, since a positive supremum is attained as $p_i\to0$ along any infinite enumeration. Its spatial translates are atoms of the same mass, a finite orbit. The action of $\mathbb Q^3$ on that orbit is trivial since this group is divisible and its finite image has finite exponent. Conditioning on the atom preserves time reflection positivity and time ergodicity by MC35 §3. This gives its simple vacuum and the time-differenced excitation has conditional mean zero. No assumption on entropy of the other phases is needed here.

Use the remote event construction of [VM36 §3](matching36.md) on this unsplit atom. In detail, approximate its indicator by cylinder events with null boundary in their limiting laws and translate each twice into the remote past, leaving a separating slice. Diagonalize the pairwise intersection probabilities for all approximants up to an index increasing sufficiently slowly. The two copies then disagree with probability tending to zero. Conditional independence across the separating slice bounds the mean-square error of the conditional probability of the later event given that slice by this disagreement probability. Threshold at $1/2$. For each fixed earlier approximant the limiting symmetric difference is the error of that approximant, so the same slice events realize conditioning on the atom in every joint extension. Interior Wilson specifications are unchanged. No claim of finite-cutoff stationarity under that conditioning.

## 4. A local Wilson estimate independent of total volume

Take all links in the future box in the ordinary unfixed Wilson cylinder, before passing to gauge orbits. Let $B$ consist just of its $k$ links belonging to faces with a link outside the box. Then $k\le C(1+R/a)^3$ since these lie in a boundary layer of bounded lattice thickness. For sufficiently small $a$ at fixed $R,S$ this box does not wrap and does not meet the initial slice. With $V_B$ its incident vertices and $c_B$ its number of connected components put $h=k-|V_B|+c_B$. Put $K=C_1(1+\beta)^{3/2}$ with an absolute $C_1$. At every finite such cutoff,
$$
 I_a(X;Y)\le h\log K,\qquad
 O_a(R,S)\ge q_a^2/(4K^h).                                         \tag{7}
$$
The same bounds hold after taking gauge orbits. Indeed given $B$ the interior of $Y$ is independent of $X$, by splitting the Wilson face weights. Both $J$ and $P$ are obtained from their projections onto $X,B$ by the same interior channel. The prediction $d(X)$ is gauge invariant. Information decreases and the weighted meet increases upon discarding further data.

Relative to probability Haar, a link conditioned on all others has density proportional to $\exp(u\cos\theta)$ around its staple direction, $0\le u\le6\beta$ by [BL27.1](independent27.md). On $0\le\theta\le(1+u)^{-1/2}$ the exponent is at least $u-1/2$ and the Haar mass is at least $c(1+u)^{-3/2}$ by the sine-squared density. Thus the conditional density is at most $K$. Conditioning on fewer other links preserves the bound by averaging. Given $X$, each gauge rotation on $V_B$ preserves the conditional law because these sites do not meet the initial slice. On any spanning forest of $B$ this forces joint product Haar law, also conditionally on $X$. Integrate over independent vertex gauges, peeling one leaf at a time. Order these $|V_B|-c_B$ links first. Only the $h$ remaining links cost $K$ each. The chain rule gives a density $f_x$ of $B$ given $X=x$ of at most $K^h$ even when the face sets intersect. These local specifications apply in the Perron process by its finite-slab formula. With $f=\int f_x d\pi_a(x)$ the mutual information is the mean divergence to Haar minus the marginal divergence to Haar, proving the first estimate.

Pointwise $\min(f_x,f)\ge f_x f/K^h$. Put $g=\int d(x)^2 f_x\,d\pi_a(x)$, so $g\le4f$ and its Haar integral is $q_a$. The weighted overlap is at least $K^{-h}\int gf\ge(4K^h)^{-1}\int g^2\ge q_a^2/(4K^h)$. This proves (7). The use of boundary links removes the dependence on the whole slice but its cost still diverges on MC35. It cannot certify (4) there.

## 5. Scope and controls

* In a stationary process with a static phase label of probabilities $p_i$ read perfectly by the two endpoints, and conditionally independent other records, the weighted meet is exactly $\sum_i p_i^2 q_i$. A static fair sign therefore passes a positive-overlap test and fails the reverse-divergence test. An atomic sector with $q_i=0$ plus a diffuse excited part defeats unweighted selection. Conversely a surviving excited atom plus a diffuse remainder permits (5) even as ordinary information diverges. A stationary iid spatial sign field frozen in time gives moving labels of positive entropy and a linear line cost. These controls are probability models, not identifications with Wilson theory.
* On the selected generated space, **if** [GA30.5](activation30.md) holds at the same calibration, MC35 supplies $m=3(1-\delta)/C_*$ and the spectral theorem gives $\langle v,e^{-(t+s)H}v\rangle\le e^{-ms}\langle v,e^{-tH}v\rangle$ for every $v\perp\Omega$, $t\ge0$, $s>0$. Without that input the selection allows a gapless limit. A positive measure with density $3E^2$ on $[0,1]$ has fixed-increment ratio tending to one. A cutoff mode of energy $L^{-2}$ with vanishing overlap can dominate at sufficiently late waits. None of the absolute estimates asserts uniform relative errors at moving waits.
* A finite unconditional lower estimate on the **full** slice overlap illustrates why locality is still needed. In temporal gauge the one-step kernel is proportional on each row to $e^{\beta x\cdot y}M(y)\psi(y)$ on $d_0=3n^3$ unit quaternions as in [TH36](theta36.md). Relative to the probability proportional to $M\psi$ every row is at least $e^{-2\beta d_0}$. Hence any two rows after $b$ steps differ in total variation by at most $(1-e^{-2\beta d_0})^b$ by splitting off this common probability at every step. Averaging the second row and applying the future channel gives $O_a(R,S)\ge q_a[1-(1-e^{-2\beta d_0})^b]$ for $b$ steps to the box. Use gauge-invariant records, or average boundary gauges before the channel. At fixed physical $S$ on MC35 this bound tends to zero. Sending $b$ to infinity first would give a spurious certification. Next estimate the conditional **local box** overlap (4) at physical separation on the same tuning and test physical heat there. Identification and coverage of the continuum observables remain open.

[Finite diagnostic](match37.py) and [output](MATCH37.txt) test the score, entropy, meeting densities, refinements and order of limits. No Wilson sampling or formal verification.

Search at d57c4a4eb01a282061d53fd80cb12ddfbf2b3701 included the goal, part and research record, MC35, VM36, TH36, GA30, GI35, P17, H16, D17, D15, BL27 and sources35–36. Limited main code queries for vacuum atom, ergodic decomposition Wilson and conditional overlap phase, and open PR queries for Wilson vacuum, ergodic decomposition and absolute regularity found no matching bound in the inspected results. For entropy conventions see Ya. G. Sinai, [Metric Entropy of Dynamical System](https://web.math.princeton.edu/facultypapers/Sinai/MetricEntropy2.pdf), p. 1 on finite partitions of a measure-preserving discrete system. Cosma Rohilla Shalizi and Aryeh Kontorovich, [Predictive PAC Learning and Process Decompositions](https://arxiv.org/pdf/1309.4859), p. 6 before Theorem 3, discuss the limiting absolute-regularity coefficient for mixtures of absolutely regular processes via the phase collision probability. Equation (5) uses only a one-sided inequality, finite local data, excitation weighting and conditional independence at a Wilson slice. No absolute regularity of the limiting components or mixing theorem is assumed.
