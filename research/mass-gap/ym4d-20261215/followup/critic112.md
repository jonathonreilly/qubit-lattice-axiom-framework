# CR112. How many directions remain after a thermal measurement

20 December 2026 UTC. Same-family exploratory calculation on [EO111 §§1,4–5](euclid111.md), [PA66 §3](pair66.md) and [HD66 (1)](drop66.md) at 416677b8f. No independent verification or empirical input. The short-period obstruction concerns the price of replacing a whole row on average. At the physical period, §6 **rules out** the near-perfect binary fit of §§4–5. The full purity estimate remains open.

## 1. An averaged obstruction with a selected subspace

Use the actual isotropic four-dimensional pure Wilson SU(2) torus with spatial side $s$, probability Haar and cost $\beta(1-\operatorname{ReTr} U_p/2)$. In the full positive symmetric transfer $T$ keep both spatial half weights and integrate every temporal link. For an integer $h\ge1$ put
$$
 H=T^h/\sqrt{\operatorname{Tr} T^{2h}},\qquad
 G=\log\operatorname{Tr}(T/\|T\|)^{2h}.
$$
Thus $\|H\|_{HS}=1$, $\|H\|=e^{-G/2}$ and the actual opposite rows $Z,U$ on the $2h$ circle have joint density $H(z,u)^2$. When $h=1$ retain both temporal transitions. Write $p$ for their common marginal. Disintegrate the reference row as $du=\int\mu_y\,d\nu(y)$. This includes a random reading $Y$ of $U$ using independent randomization. In tree gauge one may use the Haar lift of EO111 §1 and restore the omitted tree gauges independently, since $H$ is invariant under each row gauge. The input is the ordinary conditional law. A stand-alone quadrature with no such reference average is a different question.

Write
$$
 \theta_y(z)=\|H(z,\cdot)\|_{L^2(\mu_y)},\qquad
 L_y=\int\theta_y^2\,dz,\qquad p_y(z)=\theta_y(z)^2/L_y .
$$
The output law is $L_y d\nu$ and $p_y$ is the true conditional law of $Z$. For any measurable choice of orthogonal projections $P_y$ of rank at most $M$ on $L^2(\mu_y)$ put
$$
 D=\int d\nu(y)\int dz\,\|(I-P_y)H(z,\cdot)\|^2 .
$$
For every probability density $q(z)$ independent of $y$, with affinity $A(q,p)=\int\sqrt{qp}$,
$$
 \boxed{\qquad
   \left(\int L_y A(q,p_y)^2\,d\nu\right)^{1/2}
     \le \sqrt{M}\,e^{-G/2}+\sqrt D .\qquad}                         \tag{1}
$$
Here $D$ measures squared truncation error against the true joint density. One may choose even the best subspace separately after seeing each output. It must still be common to all the opposite rows at that output.

For the proof fix $y$, omit the subscript and form the unit vectors $\phi_z=H(z,\cdot)/\theta(z)$ and positive trace-class operator
$$
 W=\int \sqrt{q(z)}\theta(z)|\phi_z\rangle\langle\phi_z|\,dz.
$$
Its trace equals $\sqrt L A(q,p_y)$. The inner products of the unit vectors lie in $[0,1]$. Their squares are bounded by the inner products themselves, so
$$
 \operatorname{Tr} P W\le\sqrt M\|W\|_{HS}
     \le\sqrt M\left\|\int\sqrt{q(z)}H(z,\cdot)\,dz\right\| .
$$
For the rest use $\|(I-P)\phi_z\|^2\le\|(I-P)\phi_z\|$ and Cauchy against $\sqrt q$. This costs at most $(\int dz\,\|(I-P)H(z,\cdot)\|^2)^{1/2}$. Add in second norm over $\nu$. The norm of the first integral there is $\|H\sqrt q\|_2\le e^{-G/2}$. This proves (1). Equivalently the minimum $D$ is one minus the thermal mean of the mass of the largest $M$ eigenvalues of the conditional density operator with kernel $\int H(z,u)H(z,u')\,dz/L_y$ on the fibre. This last statement follows by spectral decomposition and the projection trace bound. Inequality (1) needs no measurable selection of optimizing eigenvectors.

## 2. Short scalar orbits on true thermal rows

If each fibre cuts into at most $M$ pieces on each of which $\log H(z,u)$ oscillates by at most $\epsilon$ for all $z$, use the projection onto piecewise constants. Then $D\le(1-e^{-\epsilon})^2$ by comparing to the piece minimum. There is a sharper estimate in this case,
$$
      \int L_y A(q,p_y)^2\,d\nu\le M e^{2\epsilon-G}.                \tag{2}
$$
Indeed the root sum of the fibre integrals of $H^2$ is bounded by the sum of their square roots. On one piece of mass $a>0$ its square root is at most $e^\epsilon a^{-1/2}$ times the integral of $H$ on the piece. Integrate against $\sqrt q$, square the sum at cost $M$, and apply Cauchy on each piece to remove $a^{-1}$. Now integrate over the reference outputs and use $\|H\sqrt q\|^2$. This bound also holds on any subset of outputs satisfying the size hypothesis, with the left integral restricted to that subset and the same right side. Restricting after seeing $y$ cannot create success at large original probability. In particular the thermal probability of $A(q,p_y)\ge\eta$ among such outputs is at most $M e^{2\epsilon-G}/\eta^2$.

For the $b$ residual circles of EO111 with integer coefficients bounded by $D_0\ge1$, at $N=3s^3$ links a mesh with
$$
         M\le \left\lceil C bD_0(\beta N/\epsilon)^3\right\rceil^b
$$
pieces suffices, by the folded-angle Hölder estimate there and log cost $3\beta$ per unit link displacement of one endpoint of $T^h$. This requires the true Haar-averaging lift or another stated disintegration. For $h=1$ at the [RL111 (1)](refine111.md) crossing, $s=m^{12}$ and $\tfrac14\log m<\beta\le m^{25/4}$ imply $s\ge C\beta\log^5(2\beta)$ eventually. Hence $G=G_2\ge G_8\ge G_8-G_{10}\ge c s^3$ by [HD66 (1)](drop66.md) and monotonicity. For fixed $\epsilon$ and $\log M=o(s^3)$, (2) falls exponentially. At $q=p$ this excludes a typical comparison even of the **normalized two-step diagonals** on the true thermal rows. In fact $\|p_y-p\|_{\rm TV}\ge1-A(p,p_y)$, and the joint and product laws of $(Z,Y)$ have affinity at most $\sqrt M e^{\epsilon-G/2}$. For the unnormalized test the same bound holds on
$$
 E_{z\sim p,\,y\sim\nu}\sqrt{\theta_y(z)^2/p(z)}
$$
by Cauchy on $y$. The ratio here is exactly the unnormalized conditional diagonal divided by the original diagonal. A short orbit can still have an exceptional output. The estimate at $h=1$ gives no comparable obstruction at $2h=B\sim C_*m\log S$ without a lower for that heat.

## 3. Outside method and tests of sharpness

Amedeo Roberto Esposito, Michael Gastpar and Ibrahim Issa, [Sibson α-Mutual Information and Its Variational Representations, arXiv:2405.08352v3, pp. 7–8, Definition 3.1 and Theorem 3.1 (23),(25)–(27), Remarks 3.2–3.3](https://arxiv.org/pdf/2405.08352v3#page=7), give the optimization over the second distribution at order $\alpha\in(0,1)\cup(1,\infty)$. Here all relevant laws are dominated by the product of their true marginals and have positive finite density ratios at each finite geometry. At $\alpha=1/2$ the squared left side of (1) at $q=p$ is $\exp[-I_{1/2}(Z,Y)]$. The order matters. Indeed Cauchy over output densities shows that the maximum joint affinity against $p(z)\widetilde q(y)$ is this left side, by choosing the output density proportional to $L_y A(p,p_y)^2$ relative to $\nu$. Freeing $q$ as well gives the two-factor optimization of their §4.4.3, Definition 4.6 (82), p. 18. Before any coarsening that maximum is exactly $\|H\|$ by the nonnegative Perron vectors. The bound on the effect of coarsening in (1) is proved above. No information inequality supplies the Wilson heat input.

* For the uniform diagonal pair on $n$ letters let the output identify a block of $M$ letters, $M\mid n$. Here $G=\log n$, $D=0$ and the left side at the uniform density is $\sqrt{M/n}$. Thus the factor $\sqrt M$ in (1) is necessary. Strict positive symmetric transfers approximate this example by mixing identity with a uniform transition, then taking the mixing probability to zero.
* Selection can matter even for positive symmetric transfers. On $n+1$ letters, take the Euclidean matrix with upper $n$-square block $I_n$, last column above its diagonal equal to $a{\bf1}/\sqrt n$, and last diagonal $a^2$, $a=n^{-1}$. It is the Gram of the unit coordinate vectors and $a{\bf1}/\sqrt n$. Add $n^{-6}{\bf1}{\bf1}^t$ to make all entries positive. Normalize the entrywise square by the squared Hilbert–Schmidt norm. Then $G=\log n+o(1)$, the marginal is asymptotically uniform on the first $n$ letters, and conditional on the exceptional last output the opposite row has that same limiting law in variation. The output itself has probability $\sim n^{-3}$. No deterministic exclusion for every $y$ follows from the averaged calculation.
* A free massless Bose control without its zero oscillator has $G\gtrsim(S/\log S)^3$ by the mode cube of [GA30](activation30.md#limits-and-discrimination) at period $C_*\log S$. For mass $\mu>3/C_*$ the same free heat tends to zero by [MC107 §4](match107x.md). A hidden almost stationary sign contributes at most $\log 2$. Neither (1) nor these spectra test a zero sector invisible to the chosen observables.

All statements concern finite normalized transfers or the displayed controls. The long-period Wilson estimate at the selected crossing, physical matching and continuum Yang–Mills identification remain open.

## 4. What one common binary label would imply

Set $2h=B$ at the actual crossing. Read one or two cells $i=A(U)$ of a measurable partition of **one** row, under the ordinary $B$ circle. Write $p_i=P(A=i)>0$, $q_i=p_{U\mid i}$, $I_i=I(U;Z\mid A=i)$ in nats, and
$$
 c_i=p_i E_{Z\mid i}\, A(q_i,p_{U\mid Z,i})^2.
$$
Here $A(\cdot,\cdot)$ denotes affinity as in (1), distinct from the label. There is no freedom to change the law of the opposite row after evaluating an affinity. For $k=1,2$ cells,
$$
 \boxed{\quad
 P_B=\|H^2\|_{HS}^2
 \ \ge\ \sum_i c_i^2
 \ \ge\ \sum_i p_i^2 e^{-2I_i}
 \ \ge\ k^{-1}e^{-2 I(U;Z\mid A)} .\quad}                         \tag{3}
$$
In fact the vector $\sqrt{q_i}$ has norm one and these vectors are orthogonal by disjoint supports. Direct integration of the square-root joint density gives $\|H\sqrt{q_i}\|^2=c_i$. Taking just those diagonal entries of $H^2$ gives the first inequality. For two probability densities $a,b$, Jensen applied under $a$ to $\sqrt{b/a}$ gives $A(a,b)^2\ge e^{-D(a\Vert b)}$. Apply this to the actual conditional law against $q_i$, then use convexity of the exponential under $Z\mid i$. The last step follows from Cauchy and the same convexity under the cell probabilities. The same information bound holds with a random binary observation of $U$ conditionally independent of $Z$ given $U$. Enlarge that one row by a fresh uniform variable used to draw the label. This is an isometric lift on the input side of $H$, preserving its singular values. Use $H^*H$ for the lifted Gram. The extra uniform variable adds no information about $Z$ after disclosing $U$ and the label.

The following proposed uses will be tested in §6. At $B/m\sim C_*\log S$, a common binary label with $I(U;Z\mid A)=O(S^{-4/5})=O(m^{-44/5})$ suffices for [RL111 (2)](refine111.md). At $C L=13/4$ in [FT112 §5](fourier112.md) the analogous allowance is $O(S^{-1/8})=O(m^{-11/8})$. One can also use $\sum_i c_i\ge1-O(S^{-2p})$ with the appropriate exponent. Without any label it suffices to bound the full information by $(\log 2)/2+O(S^{-2p})$. No such late Wilson bound follows from (1)–(2). For each fixed label, a chain rule can expand the conditional information by revealing the links of $U$ successively, retaining the label and the whole preceding list at every stage. Choosing a new hidden label independently in each summand would not prove (3).

For the positive two-state transition $yI+(1-y){\bf1}{\bf1}^t/2$ as the half-circle kernel, $0<y<1$, the exact purity is $(1+y^4)/(1+y^2)^2$. A single-cell affinity bound in (3) tends to $1/4$ as $y\uparrow1$, while using the sign itself gives exactly $1/2$. This remains true after replacing each state by equally weighted indistinguishable copies. Thus the two-cell test admits a persistent sign at the level of a transfer list. The simultaneous motion and transverse count in FT112 remain essential.

[Finite control](critic112.py) · [output](CRITIC112.txt). Python 3 and NumPy. The checks include 132 positive matrix examples, 924 rank choices, sharp uniform blocks, the selected rare output and the hidden sign with redundant copies. They verify finite algebra only.

## 5. Choosing the bit without a gauge convention

There is an exact optimization for the information criterion, and a weaker requirement using just two ordinary reference rows. For a row $u$ put $g_u(z)=H(z,u)^2/p(u)$, the conditional density of the opposite row. The best binary information cost $J_2$ satisfies
$$
 J_2=\min_{A} I(U;Z\mid A)
     =\min_{a_1,a_2}\int p(u)\min_i D(g_u\Vert a_i)\,du .           \tag{4}
$$
The first minimum permits even randomized binary readings of $U$. The second uses the closed convex hull of the $g_u$ in uniform norm. This set is compact by uniform boundedness and equicontinuity at fixed finite geometry, with a common strictly positive lower bound. Hence the objective is continuous and attains its minimum. For any reading $A$ and candidate densities the expected divergence to $a_A$ is exactly
$$
 I(U;Z\mid A)+\sum_i p_i D(p_{Z\mid i}\Vert a_i)
$$
by inserting $p_{Z\mid i}$ inside the logarithm. The conditional means belong to the hull. For fixed densities the better assignment simply chooses the smaller divergence, with a fixed tie convention. These two observations give (4), including attainment, and the decision uses only the sign of $\int g_u\log(a_1/a_2)$. Both endpoint gauges leave this test invariant. A label chosen by the value of the opposite row after it is drawn would change the conditional independence required in (4).

Compare Alankrita Bhatt, Bobak Nazer, Or Ordentlich and Yury Polyanskiy, [Information-Distilling Quantizers, arXiv:1812.03031v2, §II (9) and footnote 4, p. 5](https://arxiv.org/pdf/1812.03031v2#page=5) and [§V (112)–(115), pp. 27–28](https://arxiv.org/pdf/1812.03031v2#page=27). They quantize an observation $Y$ by an $M$-valued function for a joint law of $(X,Y)$. Independent randomization cannot increase the optimum retained mutual information. For finite $X$ and log loss, a given cell is represented by the conditional distribution of $X$ in that cell. Here $X=Z$ is an entire continuous row, so (4) proves the needed compact version directly. The finite-alphabet bounds do not give a two-cell guarantee on these rows.

More concretely take two reference rows $v_i$ and set
$$
 h(u,v)=A(g_u,g_v)=
 \frac{T^B(u,v)}{\sqrt{T^B(u,u)T^B(v,v)}},\qquad
 R_2=\max_{v_1,v_2}\int p(u)\max_i h(u,v_i)^2\,du .
$$
Then
$$
            R_2\ge e^{-2J_2},\qquad P_B\ge R_2^2/2.                \tag{5}
$$
Indeed in a cell use the mean operator $\rho_i=E_{U\mid i}|\sqrt{g_U}\rangle\langle\sqrt{g_U}|$. Its quadratic form on $\sqrt{p_{Z\mid i}}$ is at least $e^{-I_i}$ by Jensen. Draw one row independently in each occupied cell according to that conditional law. The mean squared overlap with a new row from the same cell equals $\operatorname{Tr}\rho_i^2\ge e^{-2I_i}$. The maximum over references is at least this integrated score. Average the cell lower bounds and use Jensen. For the other direction, the projection on the span of both reference vectors captures at least the larger squared overlap at each $u$, so its trace against the full mean $H^2$ is at least the score. Cauchy in Hilbert–Schmidt norm costs at most $\sqrt2$. This proves (5). Thus the sufficient estimate $1-R_2=O(S^{-2p})$ only asks to fit each normalized positive bridge to one of two fixed bridges in **thermal mean**. One cannot choose the reference pair separately for every row. The exact comparison for the ordinary $h$ is also the endpoint quantity tested in [the two-anchor calculation](tensor112.md). Section 6 shows that no such pair can attain this accuracy on the moving calibration.

## 6. Reversal at the physical crossing

In fact a sufficiently accurate fit by two directions is incompatible with the calibrated motion. Use the **unconditional** finite motion and transfer geometry of [FT112 §§1–3](fourier112.md), without assuming its purity hypothesis. Take $B/m\sim C\log S$ and let $\lambda_j=r_j^B/Z_B$ be the eigenvalues of $H^2$ in decreasing order starting at $j=0$. Put
$$
  t_2=\sum_{j\ge2}\lambda_j,\qquad
  \alpha_0=\frac{C\log(2/\delta)}{17/4}-3 .
$$
For every $\alpha>\max(0,\alpha_0)$,
$$
       S^\alpha t_2\longrightarrow\infty,\qquad
       t_2\le1-R_2,\qquad t_2\le1-e^{-J_2}\le J_2.                \tag{6}
$$
The first assertion rules out even an infinite subsequence at the corresponding power tolerance.

Indeed suppose $t_2=O(S^{-\alpha})$. Then $Z_B=(1+r_1^B)/(1-t_2)\le 2+O(S^{-\alpha})$, $\sum_{j\ge2}r_j^B=O(S^{-\alpha})$ and $E_2$ is bounded below by a positive constant. Take $E_*<(3+\alpha)/C$ with $(17/4)E_*>\log(2/\delta)$. The number of levels through $E_*$ is at most $2+O(S^{-\alpha})e^{E_* B/m}=o(S^3)$. On a further subsequence either $E_1\to0$ or $E_1$ is bounded away from zero.

In the first case the rest of FT112 §3 applies unchanged. The first two eigenspaces are simple. Even transverse translations fix their span pointwise. In the second case use just the ground line as the low subspace, without any simplicity assumption on the second level. In either case the time difference $X=F-\tau_{wm}F$ in FT112 has vanishing compression there for each spatial transfer. The excluded subspace has a fixed positive lower energy. Thus FT112 (4)–(5) bound each triple of spatial Fourier labels by $O(J^{-3})$ in squared raw norm, with $J=S/w$. Pair the low outer states only with the $o(S^3)$ inner levels through $E_*$. For any $\eta>0$, on $\eta\le E_b\le E_*$ the multiplier $|r_a^{wm}-r_b^{wm}|^2$ is bounded below since every retained $E_a\to0$. By the nonnegative reflected sum FT112 (6), this part of the original mark has vanishing weight. The excluded outer sum is exponentially small by its fixed energy and $Z_B=O(1)$. The remaining two-delay difference is at most $4\eta+e^{-(17/4)E_*}+o(1)$ by the original buffer and the same division by $Z_s$. Sending $\eta$ to zero contradicts motion. This proves the lower on $t_2$.

For any rank-at-most-two projection $Q$, $\operatorname{Tr}(QH^2)\le1-t_2$ by ordering the eigenvalues. Apply this to the projection of (5) to get the bound on $R_2$. For a deterministic binary label apply it to the input vectors in (3), giving $\sum_i c_i\le1-t_2$. At the optimizer of (4), $\sum_i c_i\ge e^{-J_2}$ by Jensen. This proves (6).

At $C=C_*$, $\alpha_0=13/17<4/5$. At $C L=13/4$, $\alpha_0=1/17<1/8$. **Reject** the proposed power-small conditional information, the corresponding near-perfect two-reference fit, and the same near-perfect two-vector capture for any subspace at either tolerance. The half-purity inequality still permits a larger tail compensated by unequal leading weights. A remaining test is the full $\sum_i c_i^2$ in (3), retaining the imbalance, or a one-cell bound $I(U;Z)\le(\log 2)/2+O(S^{-2p})$. The lower in (6) alone does not reject either of those. The sign example has exactly $t_2=0$ and lacks the simultaneous motion and spatial Fourier inputs. There is no unconditional upper on the Wilson thermal residual here.
