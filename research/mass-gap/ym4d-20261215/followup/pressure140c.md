# GP140. Pressure cost of forbidding every negative Wilson plaquette

21 December 2026 UTC. Working proof on [NG140](gate140c.md), [AC140](cutoff140c.md) and [LS139 (2)](localsigns139.md). Ordinary isotropic four-dimensional pure SU(2), probability Haar, cost $\beta h_p=\beta(1-\operatorname{ReTr}U_p/2)$. Independent verification open.

## 1. A thermodynamic comparison uniform through a hard constraint

On an ordinary periodic rectangle of even sides at least four, use the raw partition integral $Z_a$ at additional cost $a 1_{\{h_p>1\}}$ on every face, $0\le a\le\infty$, with $a=\infty$ meaning deletion of the negative traces. Let $p_a(\Lambda)=|\Lambda|^{-1}\log Z_a$. Write $p_a$ for its limit along diverging even sides and $p=p_0$, $p_+=p_\infty$. Then
$$
  0\le p_a(\Lambda)-p_a\le C(1+\beta)\sum_i L_i^{-1},\qquad
                          p_a\downarrow p_+\quad(a\to\infty),       \tag{1}
$$
where $L_i$ are the side lengths. In particular, on the original theory
$$
  \boxed{\quad p-p_+=\exp[-(I+o(1))\beta]\quad(\beta\to\infty) .\quad} \tag{2}
$$
Here $I$ is the **one-face** variational cost of AC140.

To see (1), read one direction of length $L$ as time, with $V$ transverse sites. Use the raw kernel $T_a$ with both spatial halves including the penalty, temporal link integrations and gauge projection. The kernel is symmetric and lies pointwise between zero and one. Its operator norm $r_a$ is at least $e^{-C(1+\beta)V}$ by testing the constant vector and restricting all links of the step to a fixed small neighborhood of identity. Thus
$$
             r_a^L\le Z_a=\operatorname{Tr} T_a^L
                   \le r_a^{L-2}\|T_a\|_{\rm HS}^2\le r_a^{L-2}
$$
for even $L$, regardless of the sign of any eigenvalue. Power norms decrease, so the pressure decreases in each even side. Its drop on enlarging one side is at most $2|\log r_a|/(LV)$. Enlarge all four in turn. The lower bound is uniform in $a$, and finite-volume dominated convergence followed by the uniform approximation proves the second assertion of (1).

## 2. One prescribed defect and the pressure

Let $G_w$ be the event that every plaquette of a **closed** lattice cube of side $w$ in links has nonnegative trace. On an ordinary four-torus of side $s=2^j w$,
$$
        \frac{Z_\infty}{Z_0}=\Pr_s(G_s)\ge \Pr_s(G_w)^{(s/w)^4}.     \tag{3}
$$
Indeed for an event in a closed half along one axis, its intersection with its reflection at the end wall has probability at least the square of its original probability. On the ordinary torus this follows immediately by conditioning on the two cutting rows. The half fields are then independent and identically distributed up to reflection, so use Jensen. Shared row data are permitted. Reflect a gate first to double its length in one direction and repeat, always using at most the closed half before the next doubling. Then repeat in the other directions. Every elementary face lies in at least one of the closed pieces, and a shared indicator squares to itself. At the last doubling in one axis the interval becomes periodic. The event still only uses the specified closed intervals in the other axes. This proves (3) without assuming reflection positivity of the constrained transfer.

For an upper on $p-p_+$ take fixed $w$, for instance four. For every $\epsilon>0$ and sufficiently large $\beta$ the ordinary probability of failure is at most $C_w\exp[-(I-\epsilon)\beta]$ on all sufficiently large $s$. This is NG140 §2 with a fixed witness and LS139's moment bound. Apply (3), take logs, divide by $s^4$ and send $s\to\infty$ at fixed $\beta$. This proves the upper in (2).

For the lower, fix $\epsilon>0$ and the resampling cube from NG140 §2, with conditional defect probability at least $b\exp[-(I+\epsilon)\beta]$ on its good boundary data. Pack $N\ge c s^4$ separated copies in the ordinary torus. If a boundary is bad then the sum of the $k$ face costs $h_p$ in its cube is at least a fixed $\eta>0$, by compactness and flatness in a box. For any fixed $j$ cubes the probability that all are bad is at most $(2^{2k}e^{-\eta\beta/2})^j$ by LS139 (2) on their disjoint face sets. Thus by summing over subsets the probability of at least $N/2$ bad boundaries is at most $e^{-c'\beta N}$ for all sufficiently large $\beta$. Conditional independence of the resampled interiors now gives
$$
   \Pr_s(G_s)\le e^{-c'\beta N}
              +\exp[-(b N/2)e^{-(I+\epsilon)\beta}] .
$$
Take the spatial and temporal limit at this fixed coupling. This gives $p-p_+\ge c'' e^{-(I+\epsilon)\beta}$ and proves (2). The constants for the last two bounds may depend on $\epsilon$.

## 3. No exponent loss at the two calibrations

At either the [CQ111 (5)](calibrate111.md) first finite or [MP112 (1)](match112.md) first phase coupling on their stated inputs, with their own $\beta_m$ and the same $\delta$,
$$
              0\le p-p_+\le\frac{16\log(4/\delta)+o(1)}{m^4}.      \tag{4}
$$
The factor 16 can be replaced by one when the calibration gate contains the closed cube of side $m$. The estimates apply separately, without a comparison between the selected couplings.

For the first finite crossing use $s=m^{12}$, $w=m/2$ to avoid any endpoint convention in the unit gate. Its success probability is at least $\delta/4$ by NG140. Equations (1),(3) give
$$
  p-p_+\le w^{-4}\log(4/\delta)+C(1+\beta_m)/s .
$$
The remainder is $o(m^{-4})$ by MP112 (2). The same bound holds for the difference of the ordinary and hard-constrained log Perron values per spatial site on that spatial $s^3$, by the even-time proof of (1).

For the phase crossing, fix $m$ and its selected translation-invariant Gibbs law with the site reflection tests of MP112. Reflection Cauchy with the constant gives $\Pr_\mu(G_L)\ge(\delta/4)^{(L/w)^4}$ for $L=2^j w$, by the same doubling. Take a fixed **finite** penalty $a$. The exponential of minus $a$ times the count of negative faces of the closed cube dominates $1_{G_L}$. Compare its expectation in the Gibbs law with the periodic ratio $Z_a/Z_0$ of side $L+2$ by conditioning all links based in that enlarged cube. Only $O(L^3)$ unmarked boundary terms change in the ordinary density and its normalizer. The additional penalty may omit $O(L^3)$ periodic faces. Each omitted factor costs at most $e^a$ in this upper comparison. Thus
$$
 \Pr_\mu(G_L)\le e^{C(1+\beta_m+a)L^3}\, Z_a/Z_0 .
$$
Take logs per site and let $L\to\infty$ first, then $a\to\infty$ by (1). This proves (4) also for the phase calibration. Using an infinite penalty directly in the boundary comparison would not justify that limit.

The estimates bound a bulk pressure shift. The $O(m^{-4})$ price still allows an order-one log partition change on a fixed physical four-box. It cannot be inserted for the thermal excess after subtracting the two different Perron contributions. In particular [IS140 (7)](isolated140c.md) still requires its strict margin. [Algebraic checks](pressure140c.py) test even powers including negative levels, the doubling grid with shared walls and the penalty comparison. For the underlying reflection mechanism compare [NF138 §1](match138.md). NG140 records the positive plaquette literature contact. No universality input is used.
