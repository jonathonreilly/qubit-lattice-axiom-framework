# CR112. How many directions remain after a thermal measurement

20 December 2026 UTC. Same-family exploratory calculation on [EO111 §§1,4–5](euclid111.md), [PA66 §3](pair66.md) and [HD66 (1)](drop66.md) at 416677b8f. No independent verification or empirical input. The estimates concern the price of replacing a whole row on average. They do not give the physical purity estimate.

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

## 4. A sufficient thermal test with one common binary label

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

Consequently, at $B/m\sim C_*\log S$, a common binary label with $I(U;Z\mid A)=O(S^{-4/5})=O(m^{-44/5})$ suffices for [RL111 (2)](refine111.md). At $C L=13/4$ in [FT112 §5](fourier112.md) the analogous allowance is $O(S^{-1/8})=O(m^{-11/8})$. One can also use $\sum_i c_i\ge1-O(S^{-2p})$ with the appropriate exponent. Without any label it suffices to bound the full information by $(\log 2)/2+O(S^{-2p})$. No such late Wilson bound follows from (1)–(2). For each fixed label, a chain rule can expand the conditional information by revealing the links of $U$ successively, retaining the label and the whole preceding list at every stage. Choosing a new hidden label independently in each summand would not prove (3).

For the positive two-state transition $yI+(1-y){\bf1}{\bf1}^t/2$ as the half-circle kernel, $0<y<1$, the exact purity is $(1+y^4)/(1+y^2)^2$. A single-cell affinity bound in (3) tends to $1/4$ as $y\uparrow1$, while using the sign itself gives exactly $1/2$. This remains true after replacing each state by equally weighted indistinguishable copies. Thus the two-cell test admits a persistent sign at the level of a transfer list. The simultaneous motion and transverse count in FT112 remain essential.

[Finite control](critic112.py) · [output](CRITIC112.txt). Python 3 and NumPy. The checks include 132 positive matrix examples, 924 rank choices, sharp uniform blocks, the selected rare output and the hidden sign with redundant copies. They verify finite algebra only.
