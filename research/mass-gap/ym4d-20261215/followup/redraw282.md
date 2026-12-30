# MR282. Persistent Wilson readings through a sequence of parallel redraws

30 December 2026 UTC. Working argument on [AR281 §1](annuli281.md), with [BC280 §3](binary280.md) for the physical conclusions. [Checks](redraw282.py). Same lineage, no independent or formal verification. No empirical premise.

## 1. A single reading for all schedules

Use the actual unselected Wilson law of AR281, isotropic SU(2), probability Haar and cost $\beta(1-\operatorname{Tr}U_p/2)$ per positive square, both spatial half weights, temporal links integrated and division by each cylinder's Perron value. First take stationary time, then local spatial limits at fixed mesh. Use the stated Wilson conditionals. For the BC280 surface event of mass $0<p\le1/2$ and positive normalized reflected covariance $b$, use the AR281 predictors $F_i$ and variances $v_i$ at **unit** radial spacing. Put
$$
 N=\lfloor(n-1)/2\rfloor,\quad L=\log(1/b),\quad
 f_i=(F_i-p)/\sqrt{v_i},\qquad
 G=\sum_{i=0}^{N-1}f_i,\qquad W=G/\|G\|_2.
$$
Require $N\ge1$. Keep shells through $2N$. In particular $v_i\ge p(1-p)b^2$, and $E f_i f_j=\sqrt{v_j/v_i}$ for $i\le j$. Bin $\tfrac12\log(v_0/v_i)\in[0,L]$ by integer part. All terms in the norm are nonnegative and those in the same bin are at least $1/e$. Hence
$$
 \|G\|_2^2\ge N^2/[e(1+L)],\qquad
 E|W|\le 2\sqrt{2e(1+L)p}/b.                                      \tag{1}
$$
The second estimate uses $E|F_i-p|\le2p$. This reading is gauge invariant and supported within radius $r+N-1$.

Start the field $X_0$ in this law. At stage $j$ choose a finite link set $A$ with probability $a_{j,A}(X_{j-1})$ depending only on the links **off that particular set**, summing to one over sets. Use fresh coins. Redraw all links on $A$ from the actual conditional filling with its own normalizer. Join links of $A$ on a common plaquette. Each component may meet surface indices among $0,\ldots,2N$ of span strictly less than $h_j$, where $1\le h_j\le N$ is a prescribed integer. Empty intersections are free. No bound on the number of components, tangential reach or overlap between stages. The deterministic probability functions may change with the stage, without other dependence on the past.

For every such finite sequence,
$$
 \boxed{\quad E\max_{0\le u\le J}|W(X_u)-W(X_0)|^2
 \le 80e\,\frac{L(1+L)}{N^2}\sum_{j=1}^J h_j^2.\quad}              \tag{2}
$$
In particular this controls the process up to any stop within the budget. Neither an area factor nor an inverse event mass occurs.

Write $P_A$ for the conditional expectation given the complement. For fixed $A$ at one stage put $h=h_j$. Split $G$ by residues modulo $h$. Given the complement, the component fillings are independent. Within one residue, different $f_i$ depend on disjoint collections of these components and have zero conditional covariance. For a given $i$, condition further on all components missing surface $i$. Its conditional variance is unchanged because those components are independent of the ones it uses. Now $F_{i+h}$ is known, since no component meeting $i$ reaches $i+h$. Comparison to $(F_{i+h}-p)/\sqrt{v_i}$, averaging back and Cauchy across residues give
$$
 P_A[(G-P_A G)^2]\le h\sum_{i<N}P_A[(F_i-F_{i+h})^2/v_i].
$$
Multiply by $a_{j,A}$, integrate and sum. Exterior measurability removes the conditioning on the right, then the weights sum to one. The resulting mean conditional variance is bounded by
$$
 h\sum_{i<N}(1-v_{i+h}/v_i)
 \le h\sum_{i<N}\log(v_i/v_{i+h})\le 2h^2 L.                     \tag{3}
$$
This is why the extra shells were kept.

Each transition with its selected set marked has symmetric joint law, since the two configurations given the exterior and the mark are independent identical fillings there. Thus the stationary path run backwards has the reversed list of marked transition kernels. Write $B_j=P_A G(X_{j-1})=P_A G(X_j)$ for the current mark. The differences $G(X_j)-B_j$ are forward martingale differences and $G(X_{j-1})-B_j$ backward ones, with marks revealed at the corresponding step. Both second moments are bounded by (3). Their difference is the increment. Doob's squared maximal bound costs four for the forward prefix sums and at most sixteen for the backward prefix sums, since the latter are differences of two backward partial sums. Twice their sum, then (1), gives (2). Choosing a set after looking at its own interior without the weight condition can break stationarity.

## 2. Physical order, rare hits and support

Use the same near-maximizing indicator as BC280 (4) at each cutoff on the nonempty centered completion, $\beta\asymp\log m$. Define $D_{m,K}$ as the supremum of the left side of (2) for $\sum h_j^2\le m^2$, taking zero on empty tests. Let $D_K=\lim_\omega D_{m,K}$ for sufficiently large $K$ where $b_K=\lim_\omega b>0$ and set $L_K=-\log b_K$. First let the mesh vanish at fixed $K$, then increase $K$. Since $N/m\to K^2/2$ and $L_K/K^2\to g$,
$$
 D_K\le 320e L_K(1+L_K)/K^4,\qquad
 \limsup_{K\to\infty} D_K\le 320e g^2.                             \tag{4}
$$
Thus a lower $a>0$ along an unbounded sequence gives norm contraction at most $\exp[-u\sqrt{a/(320e)}]$ at every fixed physical increment $u>0$ on the full centered buffered completion, including normalized survivors of any earlier wait. If a second invariant exists, the SH229 estimate used in BC280 gives $1-O(K^{-2})\le b_K(1-\log b_K)$, hence $L_K=O(K^{-1})$ by expanding $(1+x)e^{-x}$ at zero. Then $D_K=O(K^{-5})$. Unbounded $K^5D_K$ would already give simplicity.

For rare events $p\to0$ at fixed $K$ on this limit, $E|W|\to0$. For any one schedule let $d$ be its maximal squared displacement in expectation in (2), and choose a sign with $V=(\pm W)_+$ of second moment at least $1/2$. For $t\ge\sqrt{E|W|}$ use $H_t=\{V>t\}$. These have mass at most $\sqrt{E|W|}$. Integrating their initial masses against $d(t^2)$ gives at least $1/2-E|W|$. The analogous integral for initial hits that exit at any time is at most
$$
 E[V(X_0)^2-\min_{0\le j\le J} V(X_j)^2]\le2\sqrt d.
$$
Consequently some positive-mass threshold has exit probability conditional on a hit at most $2\sqrt d/(1/2-E|W|)$, when the denominator is positive. The threshold may depend on the schedule. The same distribution on thresholds proportional to initial masses times $d(t^2)$ works in expectation against every schedule. Under $g=0$ this exit bound vanishes in the indicated order. Even without rarity, under initial bias $W^2$ the probability of ever moving by more than $\alpha |W(X_0)|$ is at most $d/\alpha^2$. This includes a rare event with extremely small absolute covariance. No totality of bounded probes is used.

### Sum of single-link errors on a nearby reading

Let $\epsilon=2eL(1+L)/N^2$. Sweep all links once in eight colors (axis and parity of the sum of the other coordinates), updating each color in parallel. No two links of one color share a face. To keep the schedule finite include every link with both endpoints within radius $r+N+8$. Conditional expectation on one color can enlarge the support by at most one lattice unit, so $Y$ obtained by the eight projections of $W$ is supported within radius $r+N+7$. For each color projection $P$, (3) gives $\|(I-P)W\|^2\le\epsilon$. Telescoping contractions gives $\|Y-W\|\le8\sqrt\epsilon$, and at stage $j$ the norm of the removed part is at most $j\sqrt\epsilon$. Consequently
$$
 \sum_e\|(I-P_{\{e\}})Y\|^2\le 18^2(1-\|Y\|^2)\le18^2\cdot204\epsilon.   \tag{5}
$$
Indeed expand colors into single-link projections. Immediately after link $e$ its residual is zero. Commuting subsequent projections cannot increase this residual. Each noncommuting one raises its norm by at most the norm removed at that step, by the triangle inequality. Only 18 cofacial neighbors can contribute and each removed norm is counted at most 18 times after Cauchy. Squared removed norms telescope. Omitted links have zero final residual. This is the argument of Anshu, Arad and Vidick, [Lemma 2](https://arxiv.org/pdf/1602.01210#page=3). The projections need only act on a Hilbert space with the stated commutation graph. In (5) the norm is raw, with no new normalization or box law.

## 3. A direct lower on Wilson action readings

A single parallel step can already move a large class of scalar readings by a fixed relative amount. For any finite list of distinct unoriented elementary faces and real coefficients, put $Z=\sum_p c_p\operatorname{Tr}(U_p)/2$. For an absolute $c>0$ and a deterministic set $A$ of disjoint, noninteracting opposite-link pairs with $h=2$,
$$
 E\operatorname{Var}_A Z\ge c(1+\beta)^{-2}\sum_p c_p^2.              \tag{6}
$$
Here $\operatorname{Var}_A$ is conditional variance given the complement. Choose opposite links in each face. Color the faces so pairs in the same class have no common link and no face incident to both pairs. Bounded incidence gives a fixed number of colors, so keep a class with at least a fixed fraction of the squared coefficients. Each selected pair spans at most one radial step. Given the exterior, the pairs are independent and $Z$ is additive over them. On one pair $(u,v)$ the corresponding summand is $c_p u\cdot Rv$ plus separate functions of the two variables, with $R$ orthogonal by the quaternion formula. No other square contains both links.

For clarity, the following conditional estimate is uniform in every pin. Let $s$ be log unnormalized pair density on $S^3\times S^3$. Its Hessian has norm $\le C\beta$ as at most twelve unit multilinear terms enter. Integration by parts gives $E|\nabla s|^2=-E\Delta s\le C'\beta$. At least half the mass has $|\nabla s|\le C''\sqrt{1+\beta}$. From such a pair take independent uniform unit tangent directions $a,b$ and move either or both variables geodesically a distance $\delta=(1+\beta)^{-1/2}$. At every resulting corner the density is at least a fixed fraction of its starting value by Taylor's formula. Each randomized shift preserves Haar by rotational invariance. Thus the expected sum of the four squared deviations from the conditional mean, restricted to good starts, is at most a fixed multiple of the conditional variance.

The alternating corner sum kills all separate terms and equals $c_p(u'-u)\cdot R(v'-v)$. Its conditional mean square over directions is at least
$$
 c_p^2\sin^4\delta\,\operatorname{Tr}[(I-uu^t)R(I-vv^t)R^t]/9
 \ge (2/9)c_p^2\sin^4\delta .
$$
This keeps only the term odd in both directions. The two rank-three tangent spaces in four dimensions intersect in dimension at least two. Cauchy bounds this squared sum by four times the sum of squared deviations. Integrating over good starts proves (6).

Hence no normalized centered such array with $\operatorname{Var} Z\le C(1+\beta)^{-2}\sum c_p^2$ for fixed $C$ can approximate $W$ in raw second norm as $m\to\infty$ at fixed $K$ with $b_K>0$. Indeed for $N\ge2$, (3) with $h=2$ forces $\|(I-P_A)W\|\to0$ while (6) gives a positive lower on the other residual. This excludes bounded susceptibility at that scale for such an approximation. It leaves arbitrary nonlinear processing, unbounded susceptibility and approximation only after reflection open.

## 4. Controls and decision

In the AR281 Bernoulli example with stationary mass $p\le1/2$ and retention $u=\exp(-E/m)$ per lattice step, take the hit at zero and its copy at $n$. Then $f_i$ is the centered unit hit of layer $i$, and $b=u^n$. For $E>0$ fixed, even $p\to0$ permits a strictly positive lower in (4). Indeed take integral $m$ a multiple of four, and in one step redraw all interiors of consecutive complete intervals of length $m$ inside $[0,N-1]$, keeping their endpoint signs. This costs $h^2=m^2$. Each interior conditional variance of its contribution to $G$ has expectation at least $c_E m^2$. To see this, both endpoints are cold with probability at least $1/4$. Given those endpoints, the path is all cold with probability at least $e^{-E}$. With conditional probability at least
$$
 (1-e^{-E/4})^2 p(1-p)e^{-E/2}
$$
the central half is all hits, by refreshing in the first quarter to finish it hot, retaining through the middle and refreshing in the last quarter to finish cold. The denominator for conditioning on the final cold state is at most one. Comparing independent copies on the two alternatives proves the claim since the separation is at least $m/(2\sqrt{p(1-p)})$. The total variance of $G$ is at most $N(1+u)/(1-u)$, and the conditional variances add. The expected squared displacement is twice the mean conditional variance after normalization. The lower therefore persists at large $K$.

For $E_m\to0$ the same tests have $D_K=0$ by (2). For a simple vacuum without a gap in the ordinary product reconstruction, use a countable product of independent such chains at positive rates $2^{-l}$ with fair or rare stationary signs. Finite products of the centered normalized signs, including the empty product, are total with strictly positive nonconstant energies. This control allows the index to depend on $K$ only after the mesh limit. A larger completion also permitting it to diverge with the cutoff can have extra invariants. Taking $l\to\infty$ with $K$ so $2^{-l}K^2\to0$ makes $L_K\to0$ for these tests. For a hidden-signal challenge append an independent slowly refreshing rare coordinate to any fast control. Products retain the conditional factorization across disjoint components. The extra hit defeats the proposed lower as its rate collapses, even though every test using only the fast coordinates is unchanged. No such extra sector is identified in Wilson theory.

Compare [MA61 (1)](match61.md) on gradients of smoothed predictors, [CR61 §1](critic61.md) on a periodic row sum at fixed stride, [sources195 (1)](sources195.md) on sweep gradients and [CB246](critic246_bond.md) on small gradients with a positive edge. Here a common unsmoothed test survives the whole inhomogeneous path, including interior times and state-dependent marks of the specified kind. A gradient estimate alone is not used to infer error through a redraw.

Searched default code and open PRs for Wilson detectability, relaxation with frustration-free dynamics, Rokhsar–Kivelson and conditional Fisher posterior gradient without returned matches. In the external search, Rintaro Masaoka, Tomohiro Soejima and Haruki Watanabe, [PRX 15, 041050 (2025), §§II–IV](https://arxiv.org/html/2406.06415v3), use the Gosset–Huang bound with power-law ground-state correlations for frustration-free systems and local reversible dynamics. Our physical claim imports no critical exponent, power law or finite-state assumption. For the path maximum compare Assaf Naor, Yuval Peres, Oded Schramm and Scott Sheffield, [final remark 8, p. 23](https://arxiv.org/pdf/math/0410422#page=23) on maximal Markov type for stationary reversible finite chains. Here the marked conditional laws give forward and backward differences directly. No homogeneous chain result is applied to changing kernels.

**Decision.** Test the following single schedule before optimizing (4). Set $H=\lfloor m\rfloor$ and freeze the surfaces at $0,H,2H,\ldots$ through the last multiple below $N$, redrawing all intervening open strips together, including links joining a pin to the open strip. Different strips do not share a plaquette using active links on both sides. The expected squared displacement is twice the normalized sum of the mean conditional variances of the interior $f_i$ sums with both endpoint surfaces fixed. Seek a positive lower as $K$ grows on the same UV235 trajectory. This works in the rare refresh control. A hidden collapsing sector escapes. If frozen endpoints determine the interior sum even at a positive edge, retain the larger class of (2) instead. No Wilson lower in (4), unselected simplicity, total interacting match or physical edge has been proved.
