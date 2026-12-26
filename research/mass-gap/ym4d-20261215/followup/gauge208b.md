# AG208b. A common random gauge at all couplings for Wilson box exchange

26 December 2026 UTC. Working proof, with [GT176i (1)](gauss176i.md) as a mathematical input, pending independent verification. Use the ordinary isotropic four-dimensional SU(2) Wilson torus, probability Haar, plaquette cost $\beta |1-U_p|^2/2$ in unit quaternions. The transfer includes both spatial halves and integrated temporal links. No empirical premise. This is a bound on actual Wilson weights in the calculation of [SC178i](screen178i.md).

## 1. Claim and application

Let $R\ge 2$ be dyadic. Use a spatial cube $[0,R]^3$, spatial and time periods greater than $4(R+1)$ and any $\beta>0$. Write $x_t$ for the spatial links in the cube at row $t$. A random vertex gauge $q_v=q_v(x_t,\xi)$ will use a seed $\xi$ independent of the field. On the boundary it depends only on the tangential links of the boundary and that seed. Set
$$
 H(x_t)=\beta E_\xi\sum_{e=vw}|1-q_v^{-1} x_e q_w|^2
$$
with all positive spatial links of the cube. Uniformly in the parameters and in a set $T$ of $n$ distinct rows,
$$
 \|H(x_t)\|_2\le C R^3,\qquad
 \Pr\{\sum_{t\in T}H(x_t)>C_0 n R^3\}
             \le \exp[-c n/R^{3/2}].                              \tag{1}
$$
In fact the mean cost per link is bounded, also for high $\beta$ on cubes much smaller or much larger than $\sqrt\beta$. Only the field has the ordinary law here. If two copies are conditionally independent given any record that includes the common wall links, the **same seed** can be used for both, giving identical boundary gauges. After averaging over the record, apply (1) to each marginal. A fixed arbitrary wall is not covered.

In [SC178i §3](screen178i.md), on dyadic cubic partitions and the periods above, this replaces its all-coupling (1) by
$$
 V^{-1} I(A;Y\mid J,W,Z)
       \le C\exp[-c w e^{-C R^3}] .                               \tag{2}
$$
Here $V$ counts spatial sites and $w$ counts steps of the band. Both side measures may still couple different boxes. This improves the sixth power in that estimate. Retain SC178i (2) in its faster, restricted regime. For $R^3\le c_0\log m$ with $c_0$ small, the conditional cost at $w$ proportional to $B\sim C_* m\log L$ is exponentially small even in $B/\sqrt m$. The wall itself can carry information. There is no unconditional heat bound in (2).

## 2. Rounding the spatial vertices and averaging transport

We can use the identity gauge at $\beta<4$. Otherwise let $D$ be the largest dyadic integer at most $\min(R,\sqrt\beta)$. The following auxiliary choices will be **integrated**, before normalizing a quaternion. Starting at $v$, for $d=1,2,4,\ldots,D/2$, move from the $d$ grid to the $2d$ grid by leaving even multiples of $d$ alone and rounding odd multiples up or down by $d$ with equal probability. Use fresh fair bits at each scale and in each direction, and use the **same** bits for different starting vertices. Traverse the coordinate runs in a fixed order, staying in the cube. If $D=R$ append a fixed coordinate path from the final corner to zero. In this case there is just one terminal label $p=0$. In the other case $p$ is the terminal grid point. In both cases boundary starts use only boundary links. In the corner case the appended path runs on edges of the cube.

Let $U(P_v)$ be the ordered product along this path, oriented from $v$ to $p$. Define a vector of quaternions
$$
 k_{v,p}=E_{\rm bits}[1_{\{P_v\ \mathrm{ends\ at}\ p\}}U(P_v)].
$$
Before the optional appended path, each coordinate ends at one of its two enclosing $D$ grid points by nesting. Thus at most eight labels occur at each vertex. Let $\xi_p$ be independent standard four-dimensional real Gaussian quaternions. Use
$$
 X_v=\sum_p k_{v,p}\xi_p,\qquad
 q_v=X_v/|X_v|
$$
with value one at zero. This is the boundary-compatible choice in (1). Randomizing separately at the two ends of a link would give mean squared chord two even at the flat field.

For deterministic coefficient vectors $k,l$, write $X=k\xi$, $Y=l\xi$ with left quaternion multiplication. If $\|k\|\ge a>0$, then
$$
 E_\xi \left|X/|X|-Y/|Y|\right|^2\le C a^{-2}\|k-l\|^2.                       \tag{3}
$$
In this display absolute bars around a normalized difference denote its Euclidean norm. Indeed the distance is at most $2|X-Y|/|X|$ even with the zero convention. The covariance of $X$ is $\|k\|^2 I_4$ and that of $X-Y$ is $\|k-l\|^2 I_4$. Hölder with powers $3,3/2$ bounds the expectation by the sixth positive and third inverse moments, with the latter finite in four dimensions. No independence between $X$ and $Y$ is assumed. For a link take $l=x_e k_w$. At a zero $Y$ the convention for the transported unit is immaterial to the bound.

## 3. Charging the chords

Use $Z_P=\beta |1-U(P)|^2/b_P$ for an axis rectangle $P$ of longer side $b_P\le R$ in the spatial cube. Say that a nonnegative variable is bounded by a rectangle average if it is at most $\sum_P a_P Z_P$ with deterministic $a_P\ge0$ of sum at most an absolute constant. We claim
$$
 \beta\|k_v-x_e k_w\|^2\le C+M_e,\qquad
 \{\|k_v\|<1/6\}\subset\{M_v\ge c\beta/D\},                         \tag{4}
$$
where $M_e,M_v$ are rectangle averages with $b_P\le \min(R,C D)$. Times, if present, apply to all links in the display.

For the first estimate compare two coupled paths. At scale $d$, the current vertices coincide or differ along the original axis by $d$. Conditional on still differing, exactly one of the two coordinates on that axis is rounded. They agree at the next scale with probability $1/2$. Other coordinates stay identical. The probability of still differing at $d$ is $1/d$. Insert the straight oriented connector between them at each scale. The change of this connector over the two rounding paths costs a bounded number of rectangle chords of side at most $C d$. To see it, the two words have a bounded number of axis runs. Sort each by axis, interchanging two neighboring runs at the price of the rectangle they form and cancelling adjacent inverse steps. Every intermediate run stays inside the coordinate ranges of the two words, by interchanging distinct axes only. The sorted words agree. Unit quaternions on either side preserve the norm. When the two vertices already agree the change is zero. Apply the same argument at the final corner stage if present. In the other case, differing terminal labels in the coefficient vector cost at most two.

Take the triangle inequality **after summing the costs with their bit probabilities**, before squaring. For $\sqrt\beta\|k_v-x_e k_w\|$ the total coefficient of $\sqrt{Z_P}$ over all rectangles at scale $d$ is at most $C\sqrt d/d$. This is summable over dyadic $d$. The terminal error is at most $2\sqrt\beta/D$ when $D<R$, hence at most four. Weighted Cauchy proves the first inequality. Squaring the costs before taking the path average would instead charge order one per scale.

For the second estimate replace every path by the direct fixed axis order from $v$ to its terminal label. The replacement coefficient vector has norm at least $1/\sqrt8$, as the label probabilities sum to one. Compare the two paths by sorting the accumulated prefix after each scale, starting with the already sorted previous prefix and the three new runs. At stage $d$ every extent is at most $C d$, and the number of interchanges is bounded. The optional final path costs at most the same order at $D$. Thus the sum of coefficients of $\sqrt{Z_P}$ in the bound for $\sqrt\beta$ times the error is at most $C\sum_{d\le D}\sqrt d\le C'\sqrt D$. Weighted Cauchy proves the second inclusion.

## 4. Time concentration including bad normalizations

By (3) and (4) each summand of $H$ is bounded by
$$
       C(1+M_e)+4\beta\,1_{\{M_v\ge c\beta/D\}} .                   \tag{5}
$$
This holds for the shared gauge on one field after integrating only the independent Gaussian seed. It suffices to estimate each fixed link or vertex pattern. Color the times into $q\le C\sqrt D$ groups so that members of one group have cyclic time distance greater than the transverse thickening of any of these rectangles, using greedy coloring. If $C D$ occurs in the estimate, a larger absolute coloring constant suffices. The actual longer side is always at most $R$. For any subset $S$ of a single color, [GT176i (1)](gauss176i.md) and convexity over deterministic rectangle choices give
$$
               E\exp(c_1\sum_{t\in S} M_t)\le C_1^{|S|}.           \tag{6}
$$
Here $M$ denotes either type and a zero rectangle cost can pad the total coefficient to a common constant. The thickened rectangles are vertex-disjoint by the time coloring, and every extent is less than half its period. This use of (6) does not assert a joint bound for overlapping rectangles on one row.

For the bad events $E_t$ in (5), it follows that $\Pr(\bigcap_{t\in S}E_t)\le(C e^{-c_2\beta/D})^{|S|}$. Expand $\prod_{t\in S}(1+(e^{\lambda\beta/D}-1)1_{E_t})$ at $0<\lambda<c_2/2$. Its mean is at most $\exp(C |S|/D)$ since $\beta/D\ge D$. Also (6) at exponent $c_1/D$ costs at most $\exp(C |S|/D)$ by concavity. Combine the two bounds by Cauchy, apply Hölder over colors, and average over links by convexity. This gives
$$
 E\exp\left(\frac{c}{q D R^3}\sum_{t\in T}H(x_t)\right)
           \le\exp(C n/(qD)).
$$
The tail in (1) follows. For the second moment use (6) at one row and $\beta^2 e^{-c\beta/D}\le C$, since $D\le\sqrt\beta$. Summation in $L^2$ finishes (1).

## 5. Applying the estimate to the actual transfer

Use [SC178i §§1–2](screen178i.md) with its exact conditioning, decomposition into positive kernels, and $w$ single-step windows. For the two paths across one step use one independent seed at the output row for both copies and leave the input gauge unchanged. Change the two sets of private temporal links by the corresponding output gauges. Haar is preserved since the spatial rows are fixed in the step integral. If the wall temporal links are held fixed, evaluate their common transformed values using the same output boundary gauge. They stay identical even after the exchange. Equivalently no transformed wall variable is integrated. Changing either output affects no other step of the comparison.

At fixed seed and transformed temporal links take the minimum of the straight and crossed two-copy time weights, as in SC178i (4). Integrate over the seed and temporal links to get a symmetric subkernel, bounded by both products. On an ordinary paired path, conditional on all actual raw links, drawing the seed and accepting with the minimum divided by the straight weight realizes this subkernel. By the triangle inequality for each changed time face, its pair's action increase is at most a constant times the straight time actions there plus $C\beta$ times the sum of the squared distances of the two transformed output spatial links from one. Consequently the seed-averaged success probability is at least
$$
      \exp[-C(B_t+H(x_t)+H(x'_t))],
$$
by Jensen, with $B_t$ the sum of the two straight time actions in the box at this step. No charge for the two spatial actions enters, since they cancel in the pair. Averaging the gauge inside the exponent in this direction uses positivity. Dropping either step normalization, or taking independent boundary seeds in the two products, would invalidate the comparison.

Apply (1) separately to both marginals on the $w$ steps. For $B_t$ use (6) for single time faces, with a bounded coloring and Jensen over faces, or [TM138](tails138.md). Except on an event of probability $C e^{-c w/R^{3/2}}$, at least half of the steps cost at most $C R^3$. Conditional on the actual paths use independent seeds and acceptance coins at the different steps. Hence the no-success probability $p_i$ of SC178i (4) satisfies
$$
 E p_i\le C\exp[-c w e^{-C R^3}].
$$
For the crossed ratio $r_i$ there, use a single fixed step instead, exchange the suffix without truncation and integrate the ratio of crossed to straight weights. Its conditional mean given the paired caps and the record is $e^{-r_i}$. Jensen and the same mean action bound yield $\|r_i^+\|_2\le C R^3$. On $p_i\le 1/2$ use $r_i^+\le 2 p_i$ and on its complement Cauchy. Summing SC178i (3) over $V/R^3$ boxes proves (2).

**Scope and checks.** This method retains a common label through successive changes of scale. A single realization of the route does not give the estimate from the same majorants. The spatial rotation uses the normalized Gaussian projection idea in Jop Briët, Fernando Mário de Oliveira Filho and Frank Vallentin, [Algorithm A steps 3–4 and Lemma 2.1](https://arxiv.org/pdf/1011.1754#page=6). Their matrix has independent real entries. Quaternion multiplication here ties the entries, so (3) was proved directly. [Finite diagnostics](gauge208b.py) test path coupling, quaternion transport, boundary equality and a false independent choice. Proof of the imported rectangle tails and the annealed passage through the exchange remain review obligations. A power-law thermal lower is compatible with (2). The next target is the transmission through the common boundary on two ordinary posterior copies.
