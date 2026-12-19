# TS69. A split minimum defeats pointwise comparison of the two posterior scores

19 December 2026 UTC. Input b7b3f4623. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the finite Wilson bridge calculation [TW66 §§1–2](twist66.md). Independent verification open. This argument is separate from the multiscale estimates of this round.

On the ordinary Wilson circle of period $2k=4d$, $k=2d\ge4$, even spatial side $s\ge8$, take $X=x,Y=y,Z=z$ at $0,d,k$. Write $a$ for the spatial row at time one transported by the intervening temporal links into the frame of $x$. At these pins set
$$
 P=\mathcal L(a\mid x,y,z),\qquad Q=\mathcal L(a\mid x,z),\qquad
 p=E_P u_A-E_Q u_A,\qquad
 \mathcal J(P,Q)=E_P|\nabla_a\log(dP/dQ)|^2 .
$$
All gradients in this note are **unscaled** in the product unit three-sphere metric. The transported row retains the relative entropy of the full step since the first temporal links are independent Haar in these coordinates. The starting score $u_A$ depends only on $x,a$. With $T$ the usual symmetric transfer, the two scores compared across the step are exactly
$$
 \begin{split}
 p&=\nabla_x\log T^d(x,y)-\nabla_x\log T^k(x,z),\\
 \nabla_a\log(dP/dQ)&=\nabla_a\log T^{d-1}(a,y)-
                                      \nabla_a\log T^{k-1}(a,z).
 \end{split}                                                       \tag{1}
$$
Indeed the incoming one-step factors, with their spatial half weights, agree in the two posteriors. Gauge invariance of the later arcs allows the given transport. Thus taking the relative score removes the common terms exactly, but the unknown prediction in the second line is one step nearer its pins.

For sufficiently small absolute $c$, whenever $s^2 k^3\log(2\beta)\le c\beta$, $\beta\ge2$, there are open sets of **positive pin probability** where
$$
 \boxed{\displaystyle
       |p|^2\ge c_1\beta^2 s/k^2,\qquad
       \mathcal J(P,Q)+\beta D(P\Vert Q)\le C\beta s^3 k\log(2\beta).
       }                                                           \tag{2}
$$
In particular neither a pointwise contraction by one step nor even a uniform constant bound of the first quantity by the second holds as $\beta$ grows. This includes jointly growing $k,s$ with $s^2 k^3\log(2\beta)=o(\beta)$. No assertion about the ratio of **unconditional expectations** follows from the probabilities here.

## 1. Two distinct minimizing arcs

Use the constant commuting spatial rows specified by the angles in the table. An entry $\alpha$ means the link $\exp(\mathbf i\alpha/s)$ at every vertex in that direction for a fixed unit imaginary quaternion $\mathbf i$. Put $\theta=1/4$.

| pin | direction 1 | direction 2 | direction 3 |
|---|---:|---:|---:|
| $x$ | $0$ | $\theta$ | $0$ |
| $y$ | $\theta/2$ | $\theta/2$ | $0$ |
| $z$ | $\theta$ | $0$ | $0$ |

In temporal gauge spatial rows $a_t$ on the long bridge go from $x$ to $b_{v,j}=h_v z_{v,j} h_{v+\hat j}^{-1}$. The final $h$ are free vertex Haar variables. Use the nonnegative action $S$ of TW66 with internal spatial deficits and temporal energies $E_e=\tfrac12\sum_{t=1}^k|a_{t,e}-a_{t-1,e}|^2$ per edge. The endpoint spatial terms vanish.

For each edge let $\delta_e$ be the spherical distance from $x_e$ to $b_e$ and $q_e=|x_e-b_e|^2$. By left translation TW66 (2) applies with minimum $F(q_e)=k(1-\cos(\delta_e/k))$. Use its convex tangent in $q$ at the constant-link squared chord in each direction. In direction one the sum of the chord excesses bounds $\tfrac12\sum|\partial_1 h|^2$ by TW66 (3). In direction two the chord is $|x_e h_{v+\hat2}-h_v|$ and the same inequality holds, by reversing the line and using left multiplication instead of right. Explicitly the cross term is bounded by $2\sin(\theta/s)/(2\sin(\pi/s))$ times the line difference square by subtracting the line mean. The third direction gives the full difference square. Since $F'\ge1/(2k)$,
$$
  S_*=2s^3 k(1-\cos(\theta/(sk))),\qquad
  D=S-S_*\ \ge\
       \sum_e (E_e-F(q_e))+\frac1{4k}\sum|\partial h|^2
                          +\text{internal spatial deficits}.      \tag{3}
$$
Here $\partial h$ is the ordinary spatial difference. Equality at the minimum requires constant $h$ and the shortest interpolations. Their links in directions one and two at time $t$ are respectively
$$
 \exp(n\,t\theta/(sk)),\qquad
 \exp(\mathbf i(1-t/k)\theta/s),\qquad n=h\mathbf i h^{-1}.
$$
For $0<t<k$ the links commute only if $n=\pm\mathbf i$, by the quaternion cross product with both sines nonzero. Both choices attain the minimum. Their first rows in the starting frame are distinct. Denote them by $a_1^+$ and $a_1^-$. The prescribed midpoint $y$ lies on the plus arc. In particular the two short minimum actions from $x$ to $y$ and $y$ to $z$ add to $S_*$ by concatenation. This degeneracy exploits different trivial directions at the two ends. The strictly ordered boundary domain of [Lüscher, Narayanan, Weisz and Wolff, §5.2, (5.8)](https://arxiv.org/pdf/hep-lat/9207009#page=33) does not include these pins.

## 2. The midpoint selects a sign quantitatively

For a long path let $h_*$ be a unit quaternion nearest the spatial mean of $h$. Put $n_*=h_*\mathbf i h_*^{-1}$, $b^*=h_* z h_*^{-1}$ and let $m_t^*$ be the interpolation in §1 with $n_*$ in place of $n$. By torus Poincaré and (3),
$$
 \sum_v|h_v-h_*|^2\le Cs^2 kD,\qquad
            \sum_e|b_e-b_e^*|^2\le C kD .
$$
In the second estimate replace the neighboring transport by the one at the base and use the factor $|1-z_e|\le\theta/s$ when varying the conjugation. We need both
$$
    \sum_e |a_{1,e}-m_{1,e}^*|^2\le CD,\qquad
    \sum_e |a_{d,e}-m_{d,e}^*|^2\le C kD .                          \tag{4}
$$
On $\delta_e\le\pi/2$ subtract the minimizing arc to the actual $b_e$. TW66 (2) bounds the **sum of squared differences** of this error path by $C(E_e-F(q_e))$, by the Dirichlet sine eigenvalue there. Thus the error at step one costs that amount in square and the midpoint costs at most $k$ times that by Cauchy. Moving $b_e$ to $b_e^*$ costs $C/k$ times their distance at step one and $C$ times at the midpoint by the smooth hemisphere logarithm. On the other edges $|b_e-b_e^*|$ is bounded below, so their count is $O(kD)$. Use bounded distance at the midpoint, and $|a_{1,e}-x_e|^2\le 2E_e$ with $F(q_e)\le C/k$ at step one. This proves (4).

Extend any short path from $x$ to $y$ by the fixed plus second half in its terminal frame. Its terminal vertex transports remain $h_v$, so $a_{d,e}=h_v y_e h_{v+\hat j}^{-1}$. Now $D$ is just the short path excess over its own minimum. The estimate for $b-b^*$ also applies to this midpoint with $y$ in place of $z$. On direction two the prescribed midpoint conjugated by $h_*$ has axis $n_*$, whereas the comparison midpoint in (4) has axis $\mathbf i$. Hence
$$
 s^3\sin^2(\theta/(2s))|n_*-\mathbf i|^2\le C kD.
$$
At the first step the cost of changing $n_*$ to $\mathbf i$ in $m_1^*$ is therefore at most $C D/k$ in summed square. This proves
$$
                    \sum_e |a_{1,e}-a_{1,e}^+|^2\le CD              \tag{5}
$$
for the short path without choosing a gauge inside its probability law.

## 3. The pin price and the shifted score

Write $H_*=s^3 k\log(2\beta)$. For any of the bridge lengths here and any endpoints, include both spatial half deficits in the action. After subtracting its minimum the partition integral is between $\exp(-C H_*)$ and one. This is uniform by taking radius $1/\beta$ Haar balls at a minimizer in the temporal gauge variables, as in TW66 §2. The number of variables and affected terms is $O(s^3 k)$. In particular the mean excess under the short law is at most $C H_*/\beta$ by nonnegativity of entropy relative to product Haar.

For the unit direction $w_{v,j}=s^{-3/2}\mathbf i\,1_{j=1}$ the starting score is $\beta s^{-3/2}\sum_v\mathbf i\cdot\operatorname{Im} a_{1,v,1}$ in this test, since $x$ is flat and its direction-one links are identity. Its long-law mean vanishes **exactly**. Spatial reflection in axis one preserves $x$, takes $z$ to a globally conjugate terminal row, and negates the sum after reindexing the reversed edges. On the short arc (5) puts its mean divided by $\beta$ within $C\sqrt{H_*/\beta}$ of $s^{3/2}\sin(\theta/(sk))$. This gives the first inequality of (2).

Write $S_l^*(v,w)$ for the minimum action with endpoints $v,w$ at distance $l$, with both half terms. For every first row $a$,
$$
   S_{k-1}^*(a,z)\le S_{d-1}^*(a,y)+S_d^*(y,z),\qquad
   S_k^*(x,z)=S_d^*(x,y)+S_d^*(y,z).
$$
Thus (1)'s ratio before taking gradients, namely
$T^{d-1}(a,y)T^k(x,z)/(T^{k-1}(a,z)T^d(x,y))$, has logarithm at most $C H_*$ by the integral bounds. Transfer constants cancel since the lengths balance. This proves the entropy upper.

For the Fisher term, keep the whole short bridge law and compare it to a long bridge drawn by taking **the same first-row law $P$**, followed by the true long continuation given $a$. This changed long path has entropy $D(P\Vert Q)$ relative to the original long path by the chain rule. To control its mean excess, write its entropy relative to the long Gibbs law as relative entropy to product Haar plus $\beta E D$ plus the log of the minimum-subtracted integral. This is where a uniform bound for every continuation would be unnecessarily strong.

On either whole path
$$
              |\nabla_a S|^2\le C(S-\min S).
$$
Indeed the Hessian operator norm in the first internal row is bounded by an absolute constant by incidence, uniformly in all other variables. Take a geodesic step opposite the gradient of length proportional to its norm and compare to the global minimum. The marginal score at $a$ is $-\beta$ times the conditional mean of this internal gradient. For the long score the changed law uses exactly the original conditional continuation, so the formula for $\nabla\log Q$ applies under that law as well. Jensen and the two excess bounds now give $\mathcal J(P,Q)\le C\beta H_*$. Compactness and smooth strict positivity at finite parameters give continuity of all three quantities in (2), hence the open sets after relaxing constants. The same estimates hold along, for example, even $s,k$ comparable to $\beta^{1/10}$.

## 4. The reference measure also has an exponentially bad Poincaré constant

Put $b_0=\min(s/k^2,1/(sk))$ and assume $H_*\le c\beta b_0$ with a sufficiently small absolute $c$. This includes each fixed $s,k$ at large coupling and both growing as in §3. On the two-pin reference $Q$ at $x,z$ the optimal constant in
$\operatorname{Var}_Q f\le C_Q E_Q|\nabla_a f|^2$
satisfies
$$
                C_Q\ge c' (s/k^2)\exp(c''\beta b_0).              \tag{6}
$$
To see the barrier put $U=s^{-3/2}\sum_v\mathbf i\cdot\operatorname{Im}a_{1,v,1}$ and $v_0=s^{3/2}\sin(\theta/(sk))$. If $|U|\le v_0/4$, then either $D\ge c_2s/k^2$ or $|\mathbf i\cdot n_*|\le1/2$ by (4). In the latter case the direction-$12$ plaquettes of $m_d^*$ have chord
$2\sin^2(\theta/(2s))|n_*\times\mathbf i|$
by the quaternion commutator. Their summed squared chord is at least $c_3/s$. The corresponding actual plaquettes have summed squared chord at most $2D$ by (3). The sum of squares of the differences of the two plaquette arrays is at most $C kD$ by (4), telescoping four unit factors and using bounded incidence. Hence $D\ge c_4/(sk)$ in this case. The long-law probability of the central interval is therefore at most $\exp(C H_*-c_5\beta b_0)$ by the minimum-subtracted integral estimate.

Take a smooth odd function of $U/v_0$ equal to the respective signs outside $[-1/4,1/4]$, with bounded derivative. The mean vanishes by reflection. Its variance is bounded below and its gradient is supported on the central interval with norm at most $C/v_0$, since $|\nabla_a U|\le1$. This proves (6). The same test persists on open sets by continuity, with the neighborhoods of pins allowed to shrink with $\beta$. For the first-step measure this excludes a uniform Poincaré constant even on the indicated growing sides and periods.

This refutes the proposed **uniform pointwise** comparison of the actual posteriors, even though the midpoint is on a minimizing arc and the relative score cancels the common action exactly. It leaves open a comparison after integration over the true law of $(X,Y,Z)$, a contraction with constants depending on $\beta$ in the large-size regime, and the rate itself.

## 5. How much of the actual average can these examples occupy?

There is a uniform upper for the part of the average just exhibited. Fix the threshold $c_1$ from (2), let $\mathcal B=\{|p|^2\ge c_1\beta^2 s/k^2\}$, and decrease the absolute $c$ there if necessary. Then uniformly in $Z$,
$$
 \Pr(\mathcal B\mid Z)\le e^{-c_6\beta s/k^2}.
                                                                    \tag{7}
$$
Indeed for each deterministic unit vector $v$, $v\cdot p$ is the conditional expectation of $v\cdot(u_A-u_C)$ given $X,Y,Z$. By Jensen and TW66 (6) its exponential moment given $Z$ is at most $e^{9\beta t^2}$ at parameter $t$. A half-net of at most $5^{3N}$ directions in the real tangent coordinate array detects at least half the length, by the usual packing of disjoint quarter balls. The union bound costs $\exp(C s^3-c_7\beta s/k^2)$. The size condition in (2) absorbs the entropy of the net. This covers even the union over gauges and spatial rotations of the examples, without fixing the direction in advance.

At arbitrary pins $|p|\le2\beta\sqrt N$ and $\mathcal J(P,Q)\le4\beta^2 N$ since in either difference in (1) only the forward temporal terms remain. Also $D(P\Vert Q)\le2\pi\beta N$ by integrating the gradient of the log ratio over the diameter $\pi\sqrt N$ and using normalization. Thus the contributions from $\mathcal B$ to the normalized $j(0)/\beta$, $\delta$ and $E\mathcal J(P,Q)/(\beta N)$ are each $O(\beta e^{-c_6\beta s/k^2})$. This estimate only applies on the size family in (2). At fixed $\beta$ it does not control the relevant tail as $k,s$ diverge. In particular it cannot justify removing all pins with poor conditional Poincaré constants, which need not have this large a starting score.
