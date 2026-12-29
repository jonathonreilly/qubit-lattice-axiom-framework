# TI269. An exact positive countable product representation of the normalized Wilson transfer

29 December 2026 UTC. Working proof. [Controls](isometry269.py). Same-family work. No empirical assumption.

## 1. The target and what changes

Take ordinary isotropic four-dimensional pure Wilson SU(2) with probability Haar, $\beta\ge2$, periodic spatial cube $s\ge4$, integrated time links and both spatial half actions. Write $n=3s^3$, $R=T/\|T\|$, $\Omega$ the positive unit Perron vector, $Z(M)=\operatorname{Tr}R^M$. There is an explicit product isometry $U$ from the full row into one countable alphabet per link. It commutes with translations using the same local rule. With respect to the indicated product probability,
$$
 R'=URU^*\ \text{has strictly positive entries},\quad
 R'\ge0,\quad \Omega'=U\Omega>0,\quad
 (R')^d=UR^d U^*,\quad \operatorname{Tr}(R')^M=Z(M).                \tag{1}
$$
This includes all positive integer powers. The only possible additional transfer eigenvalues are zeros, corresponding to no positive-time survivor. For fixed small $\eta$ below the labels have expected description length $O(\log(2+\beta))$ bits per link on stationary and thermal rows. [CT216](cubature216.md) gives an exponentially accurate finite joint rule with a uniform per-level error. Here the common rule is local and exact before taking any limit, even for the entire trace. It need not act positively on arbitrary functions or preserve pointwise multiplication.

## 2. A shared signed linear functional

Partition $S^3$ into eight charts by largest absolute coordinate and its sign, ignoring null ties. Use the ratios of the other three coordinates to the absolute largest as coordinates in $[-1,1]^3$, recovering the sphere by radial normalization. Split each into equal cubes of side at most $h=\eta/\beta$ using $\lceil 2/h\rceil$ divisions per axis. Here $\eta>0$ is a sufficiently small absolute constant or smaller. Call these root cells. Choose a root with its Haar mass and use its conditional Haar probability $\mu$. The parametrization on a root rescaled to the unit cube has first derivatives bounded by $C h$.

Use seven real orthonormal mean-zero wavelets on each dyadic descendant $B$ of level $j\ge0$, supported on $B$ and constant on its eight children, with inner product in $L^2(\mu)$. Include the root at level zero. The constant and these functions form a basis by successive orthogonal differences of the dyadic partitions and density of step functions. For each wavelet $w$ on $B$, assign probability $p_w=2^{-j}\mu(B)/28$. This totals $1/2$. On the remaining base label use $\Lambda f=\mu f$. On choosing $w$, draw one independent fair sign and set
$$
 \Lambda f=\mu f\ \pm\ p_w^{-1/2}\mu(wf),\qquad
 E[\overline{\Lambda f}\Lambda g]=\mu(\bar f g).                    \tag{2}
$$
The same label including the sign occurs on both sides of the inner product. Averaging independent labels would keep only root means. The identity is Parseval after sign averaging. Tensor these maps and include the root choices for $U$. The reference measure is the resulting product law.

Although the signed measures can have arbitrarily large variation, in rescaled root coordinates
$$
 |(\Lambda-\mu)f|\le C2^{-j/2}\|\nabla f\|_\infty .                 \tag{3}
$$
Indeed subtract a value of $f$ on $B$, use its diameter and $\int |w|d\mu\le\sqrt{\mu(B)}$. In a tensor product of differences indexed by a subset of links, subtract in each index and integrate a directional derivative once per index. The bound is the product of those coefficients times the supremum of that mixed derivative.

## 3. Why all entries are positive simultaneously

Fix the temporal links and the roots on **both** rows of one transfer. Transform both rows at once. Divide by the strictly positive value of the integrand at all root centers. The result before applying the functionals is $\prod_f(1+u_f)$, one factor per spatial or temporal face, where $1+u_f$ is the exponential of the change of its signed action, including the spatial half weights. Each $u_f$ and each mixed directional derivative using at most one unit direction on each of its row links has supremum at most $C\eta$. Indeed the quaternion word is multilinear in the ambient coordinates, the change of exponent is $O(\beta h)$, and an order-$l\ge1$ mixed derivative of the exponent is $O(\beta h^l)$. Apply the product rule to the exponential up to order four.

Use the graph of faces sharing a transformed link. Its degree is at most $16$ since each row link meets at most five factors. For any connected set $\gamma$ of $k$ faces the activity
$$
 z_\gamma=(\otimes\Lambda)\prod_{f\in\gamma}u_f
 \quad\text{satisfies}\quad |z_\gamma|\le(C_1\eta)^k.              \tag{4}
$$
In fact expand each functional as its mean plus its difference. There are at most $4k$ sites. Each derivative in (3) can fall on at most five factors. This costs at most $5^{4k}$ assignments, with the same $C\eta$ bound on every resulting factor, whether differentiated or not. The expansion and derivative constants are absorbed in $C_1$. If one site functional is replaced by its difference alone the same estimate has the additional factor $2^{-j/2}$ when used there.

For a set $S$ of faces let $L(S)$ be the transformed product restricted to $S$ after division by the corresponding center value. Expand the product. Distinct components factor because their transformed supports are disjoint. Thus for $i\in S$,
$$
 L(S)=L(S\setminus i)+\sum_{\gamma\subset S:\ i\in\gamma}
             z_\gamma L(S\setminus N[\gamma]),                       \tag{5}
$$
summing over connected sets and using their closed graph neighborhoods. Induct from $L(\varnothing)=1$ to prove every deletion ratio $L(S)/L(S\setminus i)$ lies in $[1/2,3/2]$. Indeed the number of such sets of size $k$ is at most $16^{2k-2}$ by walking a spanning tree from $i$ and back. Removing the remaining neighborhood costs at most $2^{17k}$ by induction. Thus the ratio differs from one by at most
$$
 \sum_{k\ge1}16^{2k-2}(C_1\eta)^k2^{17k}\le1/2
$$
for small enough $\eta$. This is a small-activity argument **inside fixed roots only**. It proves strict positivity before integrating the temporal links. The same argument with one endpoint left fixed proves $U R$ has strictly positive kernel. Since $R\Omega=\Omega$ this gives $\Omega'>0$. Isometry proves the remaining assertions in (1). Integration of the kernels against the finitely many signed functionals for each entry is legitimate, each having finite variation. The extension by zero on the orthogonal complement of the image creates no slow signal.

A useful refinement for changing just one base label to a detail of depth $j$ is
$$
        \left|\frac{R'(\text{changed})}{R'(\text{base})}-1\right|
                     \le C_2\eta\, 2^{-j/2}.                         \tag{6}
$$
Indeed subtract the two expansions. Any changed component must contain a face using the changed site. There is at most one such component in a term. Sum (4) with its additional factor over the at most five possible starting faces, and bound $L(S\setminus N[\gamma])/L(S)$ for the base by $2^{17k}$. The unchanged remainder does not see the modified site. Integrate the pointwise comparison with positive base weights. Reduce $\eta$ so the right side is at most $1/4$. The bound passes to every positive power by changing the indicated endpoint in the outermost step, and to $\Omega'$ by the positive eigenfunction equation.

## 4. A simultaneous tail, including unbounded normalized survivors

Let $l$ be zero for the base label and $j+1$ for a detail. Under the reference law $\Pr(l\ge a)=2^{-a}$ for integers $a\ge1$. Under a thermal row $(R')^M(x,x)/Z(M)$ or the stationary row $(\Omega')^2$, the conditional density of a detail relative to the reference given its root and every other entry is between fixed positive constants by (6) on two endpoints. So the conditional moment of $2^{l/2}$ is bounded by an absolute $C_3$. A direct code uses $O(\log(2+\beta/\eta))$ initial bits for the root, then a unary depth, three bits per descendant choice, three for the wavelet and one for the sign. At fixed small $\eta$ this gives the stated expected length.

For **any unit vector** $v$ on levels of $R'$ at least $\rho>0$, write $v=R'a$ with $\|a\|\le1/\rho$. Pointwise $|v|\le R'|a|$, also with an auxiliary Hilbert space by the triangle inequality. The square of the upper bound, normalized by its integral, satisfies the same conditional moment bound by (6). Successive conditioning and Markov therefore give
$$
  \int_{\sum_i l_i>Ln}|v|^2\ \le\
              \rho^{-2}(C_3 2^{-L/2})^n .                           \tag{7}
$$
This includes any normalized physical-band survivor at $\rho=e^{-b/m}$ after arbitrary waits. The corresponding thermal probability has the same bound without $\rho^{-2}$. For fixed large $L$ and fixed $\eta$ there are at most $(C_L\beta^3)^n$ retained records by stars and bars and the indicated code. No multiplication by the spectral rank is required.

## 5. No accumulated multiplicity penalty in the finite heat

Let $Q$ project onto these retained records and $R_c=Q R' Q$. Put $\delta=(C_3 2^{-L/2})^n$ and choose $L$ large. Since $\|(1-Q)\Omega'\|^2\le\delta$, the Rayleigh quotient on $Q\Omega'$ gives $1-2\delta\le\|R_c\|\le1$ by expanding its numerator and keeping the nonnegative quadratic term. In the normalized $M$-circle the trace ratio $\operatorname{Tr} R_c^M/Z(M)$ is exactly the probability of retention on **every** row. Positivity and the union bound give a lower $1-M\delta$. Hence
$$
 \left|\log\operatorname{Tr}(R_c/\|R_c\|)^M-\log Z(M)\right|
                         \le 6M\delta,\qquad M\delta\le1/4 .          \tag{8}
$$
The argument works for arbitrarily large fixed $L$ with a corresponding larger alphabet constant. In particular one finite compression independent of $M$ has exponentially small error in spatial volume throughout $M\asymp s$ at any coupling. For individual levels, (6) applied to $R'|a|$ for every unit input also gives $\|(1-Q)R'\|\le\sqrt\delta$, so $\|R'-R_c\|\le2\sqrt\delta$. The trace estimate uses the full positive circle in addition. No convergence of stationary vectors under this finite compression is assumed.

At $s=2M$, $8\mid M$, $M/m\to A_0>0$ on [UV235](outside235.md), [KL269 (4)](stationary269.md) applies directly to the ordinary rows of the finite rule with its own Perron divisor, giving the [OR263](orbit263.md) implication on the original system via (8). The finite states can first disclose the roots and then all remaining details. Conditional on the roots in the **uncut** rule, relative to the reference on any one detail, each conditional density under stationary pairs, independent stationary rows and the ordinary circle pair is $1+O(\eta)$ uniformly even after arbitrary other pins. Indeed (6) bounds two incident factors, integration preserves the ratio and normalization completes the estimate. Thus each of the two conditional relative entropies at that reveal is $O(\eta^2)$ by the chi-square upper bound. For the finite rule this argument works with all other details fixed, relative to the restricted one-link reference. With partial pins the remaining depth budget also matters.

Moreover the root laws are exactly the corresponding original Wilson laws with only the root cells disclosed. In fact for any union of product root cells the indicator intertwines $U$ with multiplication by its label indicator, by support of every functional. Insert these multiplications between the powers and telescope $U^* U=1$ in the uncut circle trace or the stationary pairing. This also explains why dropping all the root terms would be unjustified. For nonconstant insertions within a cell the same intertwining is not asserted.

For the uncut rule all detail charges together therefore cost at most $C n\eta^2$ deterministically in the stationary test. One may make this arbitrarily small with $\eta=c/\sqrt n$ and small fixed $c$, at extra root cost $\tfrac12\log_2 n$ per scalar chart coordinate up to constants, or $o(1)$ with $c\to0$. This option increases the cardinality in (7)–(8) by the corresponding factor $O(\eta^{-3})$ per link. It does **not** eliminate the root charges. With a fixed root mesh parameter the extensive upper cannot be dropped.

## 6. Source transfer, replication and failure tests

Used the saved [OpenAI](reading-openai.md) and [separate Alpöge](reading-alpoge.md) readings. These are targeted mathematical comparisons. The [linked primary locations](sources266.md#2-what-transferred-from-the-two-source-lines) include the revisions used here.

* OpenAI math d8a83e95f2784780115951f4e26343f0de305676. Euclidean intro.tex 56–86 distinguishes the common binary label on a triangle from separate edge labels, at half and full perimeter respectively. Arithmetic main.tex 2075–2125 forces small distance errors on each fixed pair by repeated wires on a dense set, a uniform bound from gathering, and a pointed ultralimit. Additional probes for simultaneous upper bounds pay their lengths. Adelic main.tex 400–446 subtracts a nonnegative weighted product comparison from the norm budget of a nonzero number-field tensor. Simultaneous main.tex 948–991 uses opposite improved entries of the two enlargements to halve an off-diagonal weight, with a power limit at each step. Dedekind main.tex 6150–6219 keeps the sectors fixed before differentiation, bounds the binomial term by $R k+D e^{-R}$ and charges the old sensors too.
* The concrete operation in (2) takes the two opposite signs **before** contracting. It cancels both mixed terms and retains the entire quadratic error as a positive sum over details. The lifted mass $p_w$ pays exactly the inverse square of the multiplier. Uniformly for repeated applications the weighted local tail in (7) is then controlled by a single exponential budget. There is no verified all-place height, modular flat or divisibility input for these Wilson amplitudes. No arithmetic theorem is used.
* Separately, Levent Alpöge's [original outline pp. 1, 4](https://alpo.ge/remark.pdf#page=4), items 8–10, 12, 14–16, describes multiplicity through square-root length chains of theta lifts on definite unitary groups, pricing norms and level against divisibility, then a common Bessel period via seesaw and averaging across characters. Here the same functional must be used at an incoming and outgoing transfer leg. For $k$ independent copies, $k$ such contractions preserve heat $Z(M)^k$, the log error in (8) costs $6kM\delta$ and the mean bit budget multiplies by $k$. A shared sample across different copies changes the quadratic moment. No theta lift, arithmetic multiplicity gain or independent sampling algorithm is supplied.
* The distinct December Alpöge–Anonymous–Claude [source inventory](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [Sutherland project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) were read separately. Lean readings used only the unofficial Deicyde mirror at e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, no archive comparison or Lean replay. Under Arithmetic/project-zeros/src/P, M40988 lines 8–31 uses the integrated fourth-power taper, M29208 16–44 distinguishes the exact and displaced statements with positive shares, M56340 36–64 fixes the growth parameters, M62381 112–155 uses the share upper and the slack $1/2-\delta$ to absorb log powers before dividing by a square-root scale, M98999 103–132 prices the displaced argument and finite cutoff. Here omitting the accumulation over $M$ in (8) could leave an uncontrolled total error. None of the Galois-field inputs is presumed.
* For the separate bounded-degree expansion compare Tyler Helmuth, Will Perkins and Guus Regts, [Algorithmic Pirogov–Sinai theory, pp. 24–25, Theorem 4.1 and (16)–(18)](https://arxiv.org/pdf/1806.11548#page=24). They state an incompatibility-sum criterion of Kotecký and Preiss and use a ratio expansion to pass from external contours to compatible families. Here components factor directly at given roots, with signed activities and the elementary proof (4)–(5). No convergence condition for the **sum over roots** has been shown. Main and open PR searches for Wilson positive wavelet isometry returned no matches. No priority inference.

The finite controls test an interacting positive two-link transfer, the exact sharing of a signed detail and the error when it is shared in the wrong place. For a sufficiently large variation inside a fixed root even a one-link positive kernel can acquire negative entries. Positivity uses the small mesh. Under (1) an independent static bit doubles heat, and a bit with eigenratio $e^{-1/m^2}$ gives a contribution tending to one above the vacuum at $M/m\to A_0$. An added bit with physical gap $g>0$ contributes $e^{-gA_0}$ in this limit. By (8) none of these order-one effects is lost in the controlled compression. More generally the six unit modes of [CR266](crit266.md) alone violate the $10/9$ upper in the zero-mode-deleted massless control. An exact isometry or a vanishing log error cannot repair that failure. No assertion that the compact wavelet construction applies unchanged to a noncompact field.

**Decision.** Use the common signed label construction for the full positive transfer when a product alphabet and exact normalization matter. At $s=2M$ on UV235, first try the uncut root predictions with $\eta=o(n^{-1/2})$ and slack in [KL269 (4)](stationary269.md), since the details then have a deterministic vanishing total cost. For fixed $\eta$, keep the details or use the finite volume budget in (8). All remaining root laws still contain the interacting system. The required probability upper on failures, total nontrivial matching, unconditional unselected uniqueness, physical edge and general-group result remain open.
