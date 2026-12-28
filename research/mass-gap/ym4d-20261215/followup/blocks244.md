# BL244. The Wilson inverse exceeds its Gaussian benchmark at every energy

28 December 2026 UTC. Use [PB241](pin241.md) and the local estimates of [WI243](inverse243.md), [DW243](dyadic243.md) and [RJ243](joins243.md). Supplied isotropic four-dimensional Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per face, even spatial side $s\ge8$, $\beta\asymp\log m$ and $N=1+\lfloor m/\sqrt\beta\rfloor$. Use the actual stationary open path in temporal gauge, both spatial half weights, Perron ends and divisor $\lambda^N$. Work before the spatial and cutoff limits. Same-family working deduction.

For **any** real centered invariant row $f\in L^2(\pi)$ use PB241's $H,V,A,w_i$ and let $c_i(E)$ be the covariance of $H$ with row $i$ for an eigenunit of ratio $r=e^{-E}$. Thus $c_0=c_N=0$ and
$$
 c_i(E)=\sum_{k=1}^{N-1}r^{|i-k|}-C(r)(r^i+r^{N-i}),
 \qquad C(r)=\frac{\sum_{k=1}^{N-1}r^k}{1+r^N}.
$$
Put
$$
 B(f)=\int\sum_{i=1}^{N-1}\frac{c_i(E)^2}{2\beta\sinh E\, w_i}\,d\|f_E\|^2.
$$
Any killed component contributes zero to $B$. For finite positive-ratio lists this is exactly $\langle H,A^{-1}H\rangle$ for independent flat linear Gaussian coordinates of those energies and amplitudes with temporal precision off-diagonal $-\beta$, by PB241 §5 and additivity. The Wilson assertion is, uniformly for all sufficiently large parameters,
$$
 \boxed{\quad\langle H,A^{-1}H\rangle\ \ge\
                   (1+c/\sqrt\beta)\, B(f) .\quad}              \tag{1}
$$
Here $c>0$ is independent of the side, the spectral support and the overlaps. In particular the excess in RJ243 persists for **every bounded physical energy**, even well above a proposed positive edge.

## 1. Save energy on a block without changing invariant pairings

Take any interval $I=[a,b]$ of $L=\lceil\beta\rceil$ interior rows. Use the unweighted form $\mathcal D_I^0=E\sum_{i\in I}|\nabla_i\cdot|^2$. For a centered real invariant $G$ of finite positive-ratio spectral support put
$$
 D=2\beta\int \sinh E\,d\|G_E\|^2,\qquad
 U_I=\sum_{i=a}^{b-1} u_i(G)
$$
with PB241's Gaussian midpoint prediction. There exists a function $Y_I$ of just these rows with
$$
 \mathcal D_I^0(Y_I)\le (1-c_2/\sqrt\beta) L D,\qquad
 E[(Y_I-U_I)H']=0                                               \tag{2}
$$
for every square-integrable $H'$ invariant under independent selected-parity gauge rotations at each row. This includes $H$. There is no upper bound on the energy of $G$ in this assertion.

Write $p,M,d_0,d$ as in WI243 §1 with input $G$, $T=E|\Pi_Xp|^2$. By conditional independence of the two neighbors given each row,
$$
 \mathcal D_I^0(U_I)=(L-2)(T+\|d_0\|^2)/2+T/2,\qquad
 \|d_0\|^2\le T\le E|p|^2\le D-(8\beta)^{-1}E\|M\|^2_{\rm HS}.
$$
The endpoint rows have just one half derivative each. Choose $h$ the largest power of two below $c_1\sqrt\beta$, $\sigma^2=h/\beta$, with $c_1$ small as in RJ243. If the energy is at most $(1-c_0\sigma^2)LD$, take $Y_I=U_I$. Otherwise put $\delta=\beta^{-1}+c_0\sigma^2$. The displayed inequalities give the first three estimates of WI243 (1) with this $\delta$. In particular $E|p-d_0(X)|^2=E|p|^2-\|d_0\|^2$. The parity projection and lag estimates of WI243 (2), (4), (6) therefore apply and
$$
 E\sum_{i\in I}|\nabla_i U_I-d(X_i)|^2\lesssim L\delta D .
$$
This pays $O(D)$ for both ends. No approximation to a global inverse has been used.

For each start $j$ in the middle third of $I$ use the test $F_j$ of DW243 §1, including both exterior amplitudes, and put $F=\sum_j F_j$. The windows $[j-1,j+h+1]$ stay inside $I$. We need
$$
 E[H'F]=0,\qquad -E\sum_{i\in I}d(X_i)\cdot\nabla_i F\gtrsim L\sigma^2D,
 \qquad \mathcal D_I^0(F)\lesssim L\sigma^2D.                   \tag{3}
$$

* Condition as in DW243 §1 on all representatives, the raw past through $j$ and increments from $j+h$ onward. The endpoint imaginary product is centered with the actual independent conditional spin increments. This proves the first identity even for $H'$ using rows outside $I$.
* Use WI243 §3 with all weights equal to one. Row divergences and one-end factors vanish in the centered pairing, and only temporal scores inside the window remain. DW243 (14) gives $Z_j\gtrsim\sigma^2 D$. Also $Z_j\lesssim\sigma^2D$ since $\theta a^2\le aa'$ and the proof of DW243 (13) works directly with $aa'$ in place of $b_*^2$, with the identical two-end tilt bound. In RJ243 (2) the relative pairing error is $O_K(\sqrt{h\delta}+\eta\sqrt h)$, $\eta=64 h/\beta$. The varying-weight term vanishes. Choose $c_1$ small for the ramp and then $c_0$ small. This gives the second assertion, retaining the reversal cancellation before applying the two-end weight.
* DW243 §3 with unit row weights bounds the energy by $C\sum_j Z_j$. Exterior pairs have bounded multiplicity, the interior price uses $h\eta=O(1)$, the exterior derivative uses $h\delta=O(1)$, and the cutoff pays $e^{-h}$ before the factor $h+1$. The argument uses no windows outside this list.

Replacing $d$ by $\nabla U_I$ in (3) costs at most $C\sqrt\delta\,\sigma LD$, absorbed by decreasing $c_0$ since $\delta/\sigma^2=1/h+c_0$. Now $Y_I=U_I+tF$ works for a small fixed positive $t$, by expanding the square. This proves (2). Only the finite Gaussian budget $D$ entered for this input.

## 2. Optimize each disjoint block on one path

Partition the rows at distance at least $\lceil\beta^3\rceil$ from either end into disjoint length-$L$ blocks, dropping the final fragment. Only the gradient slots are orthogonal. For any choices of test functions $Y_I$ on these blocks, optimizing the scalar multiples of their sum in the dual Dirichlet formula gives
$$
 \langle H,A^{-1}H\rangle
 \ge\sum_I\frac{\langle H,Y_I\rangle^2}{(\max_I w)\mathcal D_I^0(Y_I)}
$$
with zero contributions for constants. By PB241 §3 the discrepancy of $u_i(G)$ from the mean of the two endpoint readings of $G$ is orthogonal to every one-row reading, so
$$
 \langle H,U_I\rangle=\sum_E C_I(E)\langle f_E,G_E\rangle,\qquad
 C_I(E)=\tfrac12(c_a+c_b)+\sum_{a<i<b} c_i .
$$
Use (2) with $G_E=C_I(E)f_E/(2\beta\sinh E)$ on an arbitrary finite subset of positive ratios. Increasing those subsets gives the lower
$$
 \frac{1}{1-c_2/\sqrt\beta}\int
       \sum_I \frac{C_I(E)^2}{L(\max_I w)\,2\beta\sinh E}\,d\|f_E\|^2 .
$$
It requires no bound on $\int\sinh E\,d\|f_E\|^2$ for the original input. At any finite cutoff $H$ is an $L^2$ source since $C(r)$ is bounded.

By [GI242 §1](inverse242.md) the $c_i$ for each $E>0$ are positive in the interior, symmetric and concave with zero ends. The same holds for $w_i$. By the chord inequalities the maximum over $I$ divided by the minimum is at most $1+L/\beta^3$ for each. Thus
$$
 \frac{C_I(E)^2}{L\max_I w}\ge
 (1-1/L)^2(1+L/\beta^3)^{-3}\sum_{i\in I} c_i(E)^2/w_i .
$$
On the first half the weights $c_i^2/w_i$ are $1/i$ times the increasing sequence $c_i^2/(N-i)$. Hence the omitted initial fraction is at most the omitted harmonic fraction, by comparing the weighted averages of this increasing sequence on the two pieces. Reflect for the last half. Omitting at most $\lceil\beta^3\rceil+L$ at each end costs $O(\log\beta/\log N)=o(\beta^{-1/2})$ uniformly in $E$. This proves (1).

## 3. Reassess the physical test

For an eigenunit, $B/V=J_{\rm flat}$ exactly and $2\beta J_{\rm flat}=1+O((NE)^2)$ when $NE=o(1)$ by PB241 §5. Hence $2\beta J\ge 1+c'/\sqrt\beta$ even on $mE\le c_3\beta^{1/4}$ with $c_3$ sufficiently small, by integration with weights $V_E$. The proposed RJ243 upper would still suffice if proved on the slowest unit conditional on $0<m E_{\min}\le1$. But it **cannot** follow for all logarithmic tunings together with a nontrivial strongly continuous match on even one such tuning. Indeed a surviving centered normalized reading with return at least $a>0$ at $\lfloor tm\rfloor$ for fixed $t>0$ forces $mE_{\min}$ bounded, by spectral calculus. Such a return at small positive time is necessary under convergence of normalized centered Grams to a nonzero strongly continuous system. Reindex those same transfers by $m'=\lfloor b m\rfloor$ with fixed $b>0$ sufficiently small, passing to a subsequence. Then $m'E_{\min}\le1$, while $\beta\asymp\log m'$ even with the same limiting leading coefficient if one existed. Apply (1) using $N'$ at that scale. This changes a calibration and says nothing against a test on a **specified** calibrated trajectory.

**Decision.** Retire improvements of this common excess as a way of separating the physical bands by themselves. An upper must use scale information. Try a uniform order-$m$ bound on the alternating divergence cost of a single row, preserving its signed cross term and allowing an unknown positive physical rate. Keep PB241 (7) as a separate calibrated test with both pins. The fixed-wait conclusion, simple unselected vacuum, nontrivial interacting match and general group problem are open. The flat gapped and massless modes give equality to the benchmark, so the Wilson rotation step is essential. A genuine massless Bose field fails [GA30.5](activation30.md#limits-and-discrimination) and fixed-increment loss after arbitrarily long waits. A hidden independent zero label can defeat the vacuum condition without spoiling that heat exponent.

## 4. Source comparison and cost

Used the saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) records and [218](sources218.md). The [OpenAI originals](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) were consulted in the respective build files. Euclidean intro.tex 64–106 distinguishes common labels from independent wires. Arithmetic main.tex 466–510 finds a block with small relative squared error before using divisibility of a minor. Adelic main.tex 421–468 bounds the sum of expected local losses by height, simultaneous main.tex 958–1002 halves the coefficient of the off-diagonal choices under a common comparison, and Dedekind main.tex 5878–5924 prices activated tap degrees in a near-maximizing sector. Here orthogonal **gradient slots** allow the exact simultaneous sum in §2. The off-diagonal gradient terms vanish identically even though the paths used in every block agree. Repeating one block $k$ times multiplies the quadratic cost by $k^2$ at equal coefficients. There is no Wilson divisibility or compatible-place bound assumed.

Separately [Levent Alpöge's outline](https://alpo.ge/remark.pdf) pp. 1, 4 items 8–10, 12, 14–16 uses iterated theta lifts for multiplicity, charges the lifts and seeks averaging over characters preserving a common Bessel period. Our common pairing survives (2) but each block pays its maximum weight and two half ends. For the distinct December Alpöge–Anonymous–Claude release see the [source index](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [verification page](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html). Read [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P) M29208 and M13249 lines 15–68 where present for the nonnegative shares, displaced finite sum and joining implications. M71675, M56340, M62381 and M98999 lines 69–111 give selected metric and number-field conditions, scale hypotheses, square-root rounding and displacement splitting. No archive equivalence, Lean replay or arithmetic conclusion is assumed. The discarded harmonic fraction here is charged on the same input at every scale.

Independent replication of $k$ entire paths pays $\lambda^{-kN}$ and the endpoint factors on each. Additive inverse costs add by the product generator. At fixed representatives and exterior data the independent spin redraws in (3) estimate only the conditional centered test. For $K$ independent draws of a full bounded reading $|Z|\le M$, the sample mean has variance at most $M^2/K$. Reuse of one path supplies no such reduction. No uniform sampling claim.

Main and open-PR searches for Wilson bridge inverse profile, alternating divergence Wilson slice and Hankel scalar Wilson plaquette returned no matches. Literature search on Wilson temporal gauge, inverse Poisson and spectral gap gave no input to (1). [Finite diagnostics](blocks244.py) use rational covariance profiles and test the loss of disjointness and the two-orbit control. They confer no independent or formal verification.
