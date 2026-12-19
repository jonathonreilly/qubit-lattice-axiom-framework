# QS73. Exponentially small loss at finite precision on the ordinary circle

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 4435197e8. Working proof. A comparison with active connections in two copies is motivated by [Alberto Gandolfi](https://arxiv.org/abs/1804.04247). We give the required calculation here. The readings are on the **original** Wilson links, with no change of input law as in [HR73](refresh73.md).

## 1. Uniform observation error

Use the ordinary periodic SU(2) circle of [FL64](flow64.md). Spatial side $s\ge8$ even, $N=3s^3$, temporal circumference $4d=2B$, $d\ge16$, $\beta>0$, probability Haar and exponent $\beta$ times the sum of plaquette half traces. At each link independently, with probability $p\le1/8192$ report a missing symbol. Otherwise report its cell in a fixed Borel partition of the unit quaternions with Euclidean diameters at most
$$
                         a=1/(512\sqrt{1+\beta}).
$$
One can use $O((1+\beta)^{3/2})$ symbols per link. Take a maximal $a/2$-separated net and nearest centers with fixed tie order. Disjoint balls of radius $a/4$ have Haar volume at least $c a^3$ by the sphere volume element. Drop null cells. The observations need not be gauge invariant. There is no gauge fixing of the input.

Write $O_v$ for the closed strip of these readings from $v-w$ to $v+w$ including all spatial links and the intervening temporal links. Take $1\le w\le\lfloor d/8\rfloor$. Write $X_v$ for the exact spatial row. For any two lists $F,H$ of data outside the open strip, including possibly the exact end rows and independent outside randomizations,
$$
 \boxed{\quad I(X_v;F\mid O_v,H)\le E,\qquad
                   E= C\beta N\,2^{-w} .\quad}                  \tag{1}
$$
Here outside means measurable using the closed complementary arc and external randomization independent of the observation coins inside. All constants in this note other than in the imported large-coupling lower bound are absolute. This is a mean conditional information, with the true law of the observations. There is no exclusion of an unfavorable spatial volume, configuration or holonomy. It also holds with zero deletion probability.

Let $P$ denote the periodic spatial transfer divided by its Perron value and $G_n=\log\operatorname{Tr}P^n$. For two opposite recorded strips,
$$
 \boxed{\quad
  G_{4d}-2E\le I(O_0;O_{2d})\le 2G_{2d-2w}-G_{4d}.
 \quad}                                                         \tag{2}
$$
For the exact pin put $X=X_0,Y=X_d,Z=X_{2d}$ and $A$ the first spatial row $X_1$ together with the temporal links from time zero. Let $t=\lfloor d/2\rfloor$. Then for three recorded strips,
$$
 \boxed{\quad
 I(A;Y\mid X,Z)-3E\ \le\
       I(O_t;O_d\mid O_{3d})\ \le\
              I(X_{t+w};X_{d-w}\mid X_{3d})+E .
 \quad}                                                         \tag{3}
$$
In particular the [FL64 §§2–3](flow64.md) force bound gives
$$
 j(0)\le C\beta\sqrt{\frac{I(O_t;O_d\mid O_{3d})}{N}
                                          +C\beta 2^{-w}}.       \tag{4}
$$
No continuous pin occurs on the right. The conditioning strip in (3) is on the *other arc*. A large persistent common signal in distant rows need not contribute its full entropy to this conditional test.

## 2. Why the loss is exponentially small

Fix the observed strip including the holes. Also fix its two spatial end rows consistently with the cells, and optionally a list of earlier spatial links on its central row in a fixed ordering. The latter exact links will be held identical across comparisons. Given the ends the law inside is the Wilson rule restricted by the observations, independently of exterior information. We compare two arbitrary choices for the ends.

Use as one-link priors the restricted Haar measures, unrestricted at missing entries. At each plaquette in the closed strip with all four reports present, split its log factor into a constant, four one-link functions, and a remainder. Use fixed representatives in the four cells, including those on the end rows. The one-link functions are the changes on varying that link alone from the representatives. The remainder has absolute value at most $6\beta a^2$. Indeed change the four links in order. For each change, subtract its one-link change, telescoping the changes of its predecessors. A mixed difference with one predecessor is bounded by $\beta a^2$ by real multilinearity of the half trace, quaternion norm multiplicativity and the isometric linear conjugation used for an inverse. There are six pairs.

Absorb the one-link terms into the priors. These priors on the free links are identical for the two end assignments. Subtract the fixed lower bound of the remainder and write its exponential as $1+v_p$, where $0\le v_p\le e^{12\beta a^2}-1$. Expand by a binary mark at each such plaquette, with weights $1,v_p$ for inactive and active. Given the links these marks are independent and have activation probabilities at most $12\beta a^2$. Declare every plaquette touching a missing link active, using its original unsplit weight. Plaquettes wholly on an end can be included, as they affect no free link.

Take two independent samples with their own marks at the two end assignments. Connect links by the plaquettes active in **either** sample. Off the event that a tested link connects to an end row, exchange the two samples on its entire connected component, interchanging also both marks of each active plaquette there. Inactive factors are one. No active plaquette on that component can touch an end. All other fixed values agree between the samples. Thus this involution preserves the joint law and exchanges the tested links on the disconnected event. Formally partition first by the two finite mark lists and use product measure invariance under the fixed coordinate exchange on each part. The union of active plaquettes is unchanged. This bounds the total variation of the two one-link marginals by the connection probability.

A shortest connecting sequence has at least $w$ plaquettes, since one plaquette changes the base time by at most one. Consecutive plaquettes share a link and nonconsecutive ones share none. The number of possible sequences of length $n$ is at most $6\cdot20^{n-1}$ from a specified link. For a fixed mask keep only the odd plaquettes on such a path. Bound each factor by one for a plaquette with a hole and by $24\beta a^2$ otherwise. The product bounds the probability of that path uniformly in the two assignments, the earlier fixed values and the cell observations, by conditioning on both link samples before drawing the marks. Thus we may take the worst boundary comparison **before** averaging the mask. The retained plaquettes have disjoint link lists, so the expected product is bounded by
$$
       (4p+24\beta a^2)^{\lceil n/2\rceil}
           \le (1/40)^{n}.
$$
Summing over $n\ge w$ bounds the mean of the worst one-link variation by $C2^{-w}$. There is no assumption of independent plaquette activations after the links are integrated out.

For the information chain, expand the central row one link at a time, keeping the earlier exact links. At each term the two conditional laws being compared, with and without $F$, are mixtures over the ends just treated. Given all other links, the density in the central cell relative to its normalized prior lies between $e^{-12\beta}$ and $e^{12\beta}$, by the six original plaquettes. This remains true for both mixtures. Thus their log ratio has absolute value at most $24\beta$. Their divergence is at most the sum of the two directional divergences, bounded by $48\beta$ times their total variation by integrating that log ratio against the signed difference. Average the mask bound above and sum the $N$ links. This proves (1).

## 3. Full pressure and the conditional pin

For clarity the raw bounds in (2) are [two-slab (343)][trace]. The opposite exact rows have joint density $P^{2d}(x,y)^2/\exp G_{4d}$ against Haar. Its square root pairs with the square root of the product of its marginals by at most $e^{-G_{4d}/2}$, by the transfer norm. Jensen gives $I(X_0;X_{2d})\ge G_{4d}$. Enlarge each record by its observation strip and expand the chain first on those strips. The remaining terms are at most $2E$ by (1). For the other direction, the raw windows of width $2w$ have two intervening kernels $P^{2d-2w}$. Each is bounded by the geometric mean of its two diagonal entries by positivity. With the leading-power normalized internal weight of each window, the integral of the product of the two diagonal square roots at its ends is at most $\exp G_{2d-2w}$ by the norm of $P^{2w}$. Compare to the product of these two separately normalized window laws and then process the observations. This proves (2).

For (3) write $T=X_t$, $Q=X_{3d}$ and $O=O_{3d}$. Given $X,Z$ the two arcs are independent. The row $T$ screens the first step from $Y$ on the first arc. Thus
$$
 \begin{split}
 I(A;Y\mid X,Z)&\le I(T;Y\mid X,Z)= I(T;Y\mid X,Z,O)\\
              &\le I(T;Y\mid Z,O)\\
              &\le I(T;Y\mid O)+I(T;Z\mid Y,O).
 \end{split}
$$
The middle inequality uses $I(X;Y\mid T,Z,O)=0$ by cutting at $T,Z$. For the last term cut at $Y,Q$. The parts of $O$ on the two arcs are separate observations given these cuts, so $I(T;Z\mid Y,O,Q)=0$. Hence $I(T;Z\mid Y,O)\le I(T;Q\mid Y,O)\le E$ by (1) at $3d$. Enlarge $T,Y$ by their own observations, expand first in the two observation strips given $O$, and pay at most $2E$ by (1). This proves the first inequality of (3). In particular the removal of both exact conditioning rows did not use monotonicity of conditional information in the conditioning field.

Conversely,
$$
      I(O_t;O_d\mid O)\le E + I(O_t;O_d\mid O,Q)
$$
by (1) at $3d$ for the cost of $Q$. Given $Q$ we have an open chain from $3d$ around the circle to $3d$. Enlarge $O_t,O_d$ to their raw strips. The observations in $O$ are on the two outer ends of this chain. Each outer piece, conditional on the adjacent raw strip and $Q$, is independent of the farther strip and the opposite outer piece. The report at $Q$ itself contributes only independent randomization given $Q$. By the chain rule dropping one outer piece at a time can only increase the mutual information between the raw strips. Their information given $Q$ is exactly that of their facing rows, by the same open-chain screening. This finishes (3).

Finally FL64 (3), (5) and its flow estimate $V^2\le4 C_1\beta^2N\mathcal I$ use $V=N j(0)/2$, $\mathcal I=I(A;Y\mid X,Z)$. Substitution gives (4).

## 4. A lower bound that remains after independent deletions

Take $w=\lfloor d/8\rfloor$. Under [RE71 (2)](rate71.md), for each fixed $\epsilon>0$ and sufficiently large $\beta$, with $\ell=\beta^{17/36}/\log^A(2\sqrt\beta)$ as there, $s,B\ge C_\epsilon\ell$,
$$
             \frac{I(O_t;O_d\mid O_{3d})}{N}
                 \ge c_\epsilon\ell^{-4}e^{-\epsilon B/\ell}.   \tag{5}
$$
Indeed (3) loses at most $C\beta 2^{-\lfloor B/16\rfloor}$ per link. Relative to the indicated lower envelope this tends uniformly to zero since $\ell/\log\beta\to\infty$. This applies with $p=1/8192$ as well as without erasures. It rules out a uniform exponential decay on this length for the **conditional finite-alphabet** information, even with the stated positive fraction of entries missing in expectation.

The exponential upper proved here concerns the observation loss. The main terms of (2)–(4) still require upper bounds on the actual recorded information. The alphabet grows with $\beta$. Neither the group of physical observables nor a continuum calibration has been identified by the observation comparison.

## 5. The conditional information is summable over dyadic scales

There is an unconditional upper bound in terms of **decreases** of log heat. In particular, at every positive coupling with $w=\lfloor d/8\rfloor$ and $t$ as in (3),
$$
 \begin{split}
 C_d&=I(O_t;O_d\mid O_{3d}),\\
 \sum_{k\ge4}\frac{C_{2^k}}{N}&\le C[1+\log(1+\beta)] .
 \end{split}                                                     \tag{6}
$$
The spatial side stays fixed throughout the sum, with an absolute constant independent of that side. One may take pointwise subsequential limits of these terms before summing, by the bound on each finite partial sum. At fixed $\beta$ also $C_d/N\to0$ along every sequence with $d\to\infty$ and $d/s\to0$, on the usual thermodynamic pressure input (345). This result allows a positive residual.

Indeed set $a=t+w$, $b=d-w$, $c=3d$, $n=4d$, and let $g_i$ be the three cyclic gaps between $a,b,c$. Put $R_i$ for the exact rows there. Their joint density is the cyclic product of three kernels $P^{g_i}$ divided by $e^{G_n}$. Each kernel is at most the geometric mean of its diagonal values. At a vertex the resulting two square roots integrate to at most $\exp[(G_{g_{i-1}}+G_{g_i})/2]$ by Cauchy–Schwarz. Thus the divergence to the product of the normalized vertex densities is at most $\sum_i G_{g_i}-G_n$. The total correlation, divergence to the product of the actual marginals, is no larger.

Each pair of rows at separation $h$ has information at least $G_n$ by (343). Indeed the density is $P^h(x,y)P^{n-h}(x,y)/e^{G_n}$. Use Cauchy–Schwarz in the affinity bound of §3 with these two kernels instead of two identical ones. Subtract the two pair informations involving $R_3$ from the total correlation. This proves
$$
       C_d\le E+ I(R_1;R_2\mid R_3)
                   \le E+\sum_i (G_{g_i}-G_n)
                   \le E+3(G_{\lfloor d/4\rfloor}-G_{4d}).       \tag{7}
$$
The first inequality is (3). All gaps are at least $d/4$. This uses (343) for pairs and a direct three-row calculation. Compare [SP68 §1](spectrum68.md) for the separate first-step estimate using PA66.

On powers of two each heat decrement occurs at most four times after expanding in successive dyadic differences. Thus the sum of the heat terms is at most $12 G_4$. The raw $G_4/N$ is at most $C[1+\log(1+\beta)]$. Indeed with each plaquette weight shifted to maximum one, the unnormalized trace at period four is at most one. The top eigenvalue is at least $\exp\{-CN[1+\log(1+\beta)]\}$ by testing the constant and restricting all links of one step to balls of radius $1/(1+\beta)$ about identity. Each plaquette costs a bounded exponent there by the product distance bound, and there are $O(N)$ links with ball probability at least $c(1+\beta)^{-3}$. The shift cancels on normalizing.

For the error term, in fact **all** uses of (1)–(3) allow the alternative
$$
        E'= C N[1+\log(1+\beta)+w]\, 2^{-w}.                    \tag{8}
$$
In the information chain of §2, remove the tested link's own report from the conditioning for that term alone. This increases the term in the weak sense because the report is obtained from that link by an independent channel. Explicitly the difference is the information of the report with $F$ given the remaining conditioning. Treat the link as missing in both samples. The path estimate of §2 changes by at most a factor of $40^2$, since at most one of the odd plaquettes contains the tested link. Thus the two posterior densities for the link have mean total variation at most $C2^{-w}$. Now they are relative to **unrestricted Haar**, with upper bound $M=C(1+\beta)^3$ by integrating the full one-link weight on a ball of radius $1/(1+\beta)$ about its maximizer. The six plaquettes cost at most a bounded exponent there. Mixtures preserve the bound since no own report remains.

For any two such densities at variation $u$, their entropy difference in absolute value is at most $u\log(M/u)+H_2(u)$, with $H_2$ binary entropy in nats. Split off the common minimum of mass $1-u$. The two remaining normalized densities have entropies between $-\log(M/u)$ and zero. Mixing in the common component changes the weighted entropy by between zero and $H_2(u)$, by adjoining the mixing bit. The endpoints follow by continuity or directly. Average the difference of the conditional entropies and use concavity of this bound in $u$. For large $w$ the bound is increasing up to the mean upper bound, and bounded $w$ are covered by the individual entropy bounds. This proves (8), including for arbitrary shapes of the partition cells. In (4) the term $C\beta 2^{-w}$ can therefore also be replaced by $C[1+\log(1+\beta)+w]2^{-w}$.

Summing (8) on the dyadic widths proves (6). For $d\to\infty$ with $d/s\to0$, divide (7) by $N$. The finite spatial correction of (345) is $O_\beta(d/s)$ by cutting and rejoining periodic spatial faces at fixed bare coupling. The two infinite-volume pressures $a(\lfloor d/4\rfloor)$ and $a(4d)$ have the same limit, so their difference vanishes. No rate of approach for that difference has been shown. In contrast the unconditional opposite-strip information in (2) divided by $s^3$ converges to $a_\infty$ in that order.

The bound (6) does not imply exponential decay. Even a summable sequence on these scales can decay as a power of $d$.

[trace]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6fb75b7de63015f03d20abf38f9ea84b0e1c0829/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#thermal-density
