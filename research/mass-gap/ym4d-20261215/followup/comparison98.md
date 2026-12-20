# CG98. A common Gaussian field gives a positive connected Wilson comparison

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, comparison98. Working proof at f0cbe4049bfa1e5e5c73eaf00516cfb498cbf441. Same-lineage self-check only. No empirical inputs or framework axioms. Independent review open.

Use [CM97c](common97c.md) and [MS97c](mixed97c.md) notation for ordinary unrestricted four-dimensional isotropic pure SU(2), even spatial side $s\ge8$, $V=s^3$, $N=3V$, even period $B\ge6$, $\beta\ge2$, normalized Haar, $h_p=1-\operatorname{Re}U_p$ in quaternions, half spatial weight $b$. The physical transfer is $R=T/\|T\|$, $T=T_\beta$, including temporal-link integration. Write $K=T^{B-1}$, $z_j(t)=\operatorname{Tr}[(K T_t)^j]$, $D(t)=2\log z_1(t)-\log z_2(t)$, where $T_t$ changes just one temporal crossing. The comparison below has four features.

* The cost for every $0\le t\le\beta$ is exactly a **nonnegative integral of connected correlations**. Each observation uses the same field on the two seams of one $2B$ circle.
* For $t\le c$ and $\beta\le V$, a plaquette covariance in that same law recovers $\sqrt{D(t)}$ with error $C\sqrt V t^{5/2}/\beta$. Keeping the gauge integral in a ball of radius $m\ge5$ instead reduces this error by $e^{-cm}$. The ball localizes the measured function only. Both long corridors and the full conditioning stay.
* At the true crossing $t=\beta$, (8a) controls the initial field interval by connected temporal plaquettes or the corresponding local common-gauge mean.
* The proof controls the tilted spatial moments without assuming a weak-seam bound on $D$. The bound on the connected integral at physical times remains open.

## 1. The exact interpolation

Use $u\in[0,t]$, $g\in\mathbb R^{4N}$ and $\gamma_u=N(0,uI)$, a point mass at zero if $u=0$. Write $X,Y$ for the two spatial rows $x,y$ acted on by independent Haar vertex gauges. A dot denotes the sum of Euclidean quaternion products. Define
$$
 S_{u,g}(x,y)= b(x)b(y)\,E_{\rm gauges}
  \exp\{(t-u) X\cdot Y+g\cdot(X+Y)-(t+u)N\},
 \qquad H=K^{1/2}S_{u,g}K^{1/2},\quad F=\|H\|_{HS}.
$$
At $u=0,g=0$ one redundant common gauge cancels and $S=T_t$. In general $S$ is positive semidefinite by the exponential series in $(t-u)X\cdot Y$, multiplication by the separate weights and gauge averaging. At $u=t$ it has rank one. Put
$$
 Y_u=\int F\,d\gamma_u,\qquad q_u(dg)=F\,\gamma_u(dg)/Y_u .
$$
Use $E_j$ at fixed $(u,g)$ for the normalized $j$-corridor law with partition $\operatorname{Tr}H^j$, retaining the gauge variables of each changed seam. Thus the density in $q_u$ uses the **square root** of the two-corridor partition. With $A_i=X_i+Y_i$ at seam $i$, set
$$
 C_u(g)=E_2(A_1\cdot A_2)-|E_2 A_1|^2 .
$$
Then
$$
 \boxed{\displaystyle D(t)=\int_0^t E_{q_u} C_u\,du,\qquad
 0\le E_{q_u}C_u\le \min\{4N,2N/u\}.}                                      \tag{1}
$$

Indeed $(\partial_u+\Delta_g/2)H=0$ since $|X+Y|^2/2=N+X\cdot Y$. In particular $\int H\,d\gamma_u=H(0,0)$. For $H_i'=\partial_{g_i}H$, differentiating the norm gives
$$
 2(\partial_u+\Delta_g/2)F
 =F\sum_i\left(\frac{\|H_i'\|_{HS}^2}{F^2}
             -\frac{\langle H_i',H\rangle_{HS}^2}{F^4}\right)
 =F C_u .
$$
The squared norm reads two different seams. The squared scalar uses their common mean. All kernels are bounded at fixed $g$, $K$ is positive trace class, and differentiated integrals have Gaussian-integrable exponential growth in $|g|$. The log derivatives needed below are bounded for fixed geometry by boundedness of $A$. Gaussian integration by parts therefore gives $2(\log Y_u)'=E_{q_u} C_u$. The endpoint values are $\sqrt{z_2(t)}$ and $z_1(t)$, using rank one at the latter. This proves the identity and its sign.

By the same Hilbert-space square, covariance between the two seams is positive semidefinite as a bilinear form on real observables symmetric under exchanging the ends of a seam. This includes vector observables with the inner product summed over coordinates. Its quadratic value is bounded by the single-seam variance by ordinary Cauchy. At fixed $g$, $\Delta\log F=\operatorname{Var}_2 A_1+C_u$ with variance summed over coordinates. The identity
$$
 E_{q_u}|g/u-\nabla\log F|^2=4N/u-E_{q_u}\Delta\log F
$$
follows by integrating the divergence of the score. This proves the second bound in (1). In particular the last interval $[(1-\rho)t,t]$ costs at most $2N\log(1/(1-\rho))$ for $0<\rho<1$. This estimate alone remains extensive.

## 2. Two moments under the changed law

Write $\mathbb E$ for $q_u E_2$ and $\nu_t$ for the ordinary single $B$ circle with one layer at $t$. For any bounded nonnegative function $f$ of just one adjacent row,
$$
 \mathbb E f(x)\le e^{D(t)/2} (E_{\nu_t} f(x)^2)^{1/2}.                        \tag{2}
$$
In fact the numerator at fixed $g$ is $\operatorname{Tr}(H_f H)$, $H_f=K^{1/2} f S K^{1/2}$ with multiplication by $f$. Its absolute value is at most $F\|H_f\|_{HS}$. Factoring at $S^{1/2}$ and bounding by the product of Hilbert-Schmidt norms gives $\|H_f\|_{HS}\le\operatorname{Tr}H\,(E_1 f(x)f(y))^{1/2}$. This is bounded by $\operatorname{Tr}H\,(E_1 f(x)^2)^{1/2}$ by symmetry. Integrate, use Cauchy and $\int S\,d\gamma_u=T_t$, and divide by $Y_u\ge\sqrt{z_2(t)}$.

For any distinct spatial faces $J$ on that row,
$$
 E_{\nu_t}\exp\{\beta\textstyle\sum_{p\in J} h_p/3\}\le 2^{|J|}.
$$
Apply the crossing comparison of [AT97c (3)](arithmetic97c.md) in the **three spatial axes**. In each axis halve the marked crossing couplings, costing $2^{3/2}$ per crossing by [KT27 (2)](decoded27.md) and trace Hölder. The background is translation invariant in that axis and its other factors, including the changed time coupling, stay positive semidefinite. Hölder over axes counts every spatial face twice. Since $0\le h\le2$, $e^{c\beta h^2}\le1+(C/\beta)e^{\beta h/3}$ for small $c$, by $e^v-1\le v e^v$ and boundedness of $z^2 e^{-z/6}$. Expand the product to bound the log moment of $c\beta\sum_p h_p^2$ by $CV/\beta$. Apply (2) with half the exponent and Jensen, then use spatial translation symmetry after averaging $g$. For either row and each spatial plaquette,
$$
 \mathbb E h_p^2\le C d^2,\qquad
 d^2=\beta^{-2}+D(t)/(\beta V).                                             \tag{3}
$$

For $u\le1$ another estimate holds even conditional on **all** rows and other link fields $g_{e'}$. The density of $g_e$ relative to its centered Gaussian is a tilt with log gradient bounded by 6. Indeed the joint law $\gamma_u(dg)$ times the two unnormalized corridors divided by $F Y_u$ gives two terms bounded by 2 each and one such term from $F$. This also works after integrating gauges. Comparing the tilt to its value at zero above and below gives
$$
 \mathbb E[|g_e|^k\mid\text{rows},g_{e'},\ e'\ne e]\le C_k u^{k/2}             \tag{4}
$$
for each fixed integer $k\ge1$. Consequently mixed moments over distinct edges cost the product of these bounds by successive conditioning. No independence under $q_u$ is assumed.

## 3. Uniform connected remainder and a local version

For fixed $t$ define the seminorm
$$
 \|L\|_*^2=\int_0^t E_{q_u}\big[E_2 L_1\cdot L_2-|E_2 L_1|^2\big]\,du          \tag{5}
$$
for symmetric seam functions. A function of $(u,g)$ alone can be subtracted freely. Given all rows and $g$, the two gauge integrations are independent. Thus $\|M\|_*^2=D(t)$ for $M_e(x,y)=E_{\rm seam}(X_e+Y_e)$, using the conditional gauge density in $S$. Let $M^{[m]}_e$ use only the edges induced by the ball of graph radius $m$ about the endpoints of $e$, with free boundary. **Keep $q_u,E_2$ unchanged in (5)**. For an oriented spatial square $p$ write $g_p$ for its ordered product of field quaternions using quaternion conjugation on backward edges. Define
$$
 W_e(x,y)=-\frac1{64}\sum_{p\ni e}(h_p(x)+h_p(y))\nabla_{g_e}\operatorname{Re}g_p .
$$
There are universal $C,c>0$ such that for $2\le\beta\le V$, $0\le t\le c$, $m\ge5$ integer,
$$
 \boxed{\begin{aligned}
 \|W\|_*+\sqrt{D(t)}&\le C\sqrt V\,t^2/\beta,\\
 |\sqrt{D(t)}-\|W\|_*|&\le C\sqrt V\,t^{5/2}/\beta,\\
 |\sqrt{D(t)}-\|M^{[m]}\|_*|&\le C\sqrt V\,t^{5/2}e^{-cm}/\beta .
 \end{aligned}}                                                             \tag{6}
$$
The second line keeps the leading covariance in the tilted two-corridor law. It does not replace this covariance uniformly by its limit at $t=0$.

### Proof of (6)

For one edge $e$, write $\delta L=L(x,y)-L(o,o)$ with identity rows $o$. We prove
$$
 \|\delta M_e-W_e\|_{L^2(\mathbb E)}\le C t^2 d,\qquad
 \|\delta(M_e-M_e^{[m]})\|_{L^2(\mathbb E)}
 \le C t^2 d\,e^{-cm}.                                                      \tag{7}
$$
By (3)–(4), $\|W_e\|_{L^2(\mathbb E)}\le Ct^{3/2} d$. Hence (7) first gives $D(t)\le CV t^4 d^2$. Absorb $Ct^4D(t)/\beta$ on the left, recovering $d\le C/\beta$. Sum the squared errors over edges, integrate in $u$, and use the triangle inequality in (5) for (6).

**Gauge law and separation estimate.** Keep $x,y,g$ fixed. Each vertex variable is a pair of SU(2) gauges, with product Haar reference. Multiply all interactions
$$
 U_b=(t-u)X_b\cdot Y_b+g_b\cdot(X_b+Y_b)
$$
by $\alpha\in[0,1]$, and write $M_e(\alpha)$ for the resulting mean of $A_e=X_e+Y_e$. The letter $b$ as a subscript here denotes an edge. Set $a_b=2(t+|g_b|)$. A single vertex conditional, even a mixture over unrevealed neighbors, differs in total variation from any other such conditional at that vertex by at most
$$
 p_v=\min\{1,C\sum_{b\ni v} a_b\}.
$$
This follows by taking the ratio of the two Haar densities and their normalizers.

For disjoint sets of vertices $I,J$ of bounded size, the change of the law on $I$ when fixing different values on $J$ is bounded by the sum over simple paths from $I$ to $J$ of the products of $p_v$ on the internal vertices, capped at one. The same bound works for a free cut, with $J$ the inner boundary and arbitrary size. Here is the coupling argument, following van den Berg and Maes. Treat the boundary as potentially disagreeing. Explore one unrevealed neighbor of a disagreement at a time, maximally coupling the two true conditional marginal densities there, using their common minimum and residuals. Use a fresh independent uniform per vertex, with disagreement only below $p_v$. If no frontier remains, all remaining conditional laws coincide by the nearest-neighbor factorization, and can be sampled together. Any discrepancy has a simple path back to the boundary. For a free cut one can first reveal the whole inner boundary with arbitrary coupling, then apply the same argument. This proves the bound for these continuous variables.

With $I$ of bounded size, separation $\ell$, the path bound has conditional $L^4$ norm at most $C e^{-c\ell}$ in $g$ given the rows in $\mathbb E$. In fact for a path with $k$ distinct internal vertices, expand the product of the sums defining $p_v$. There are at most $6^k$ choices, each edge used at most twice. By (4) its product norm is at most $(C\sqrt t)^k$. Count paths by $C6^{k+1}$ and take $t$ small enough. The estimate holds uniformly in both gauges' background rows, the interpolation parameter and the finite region. This last uniformity refers to a deterministic bound by the same function of $g$, independent of those choices.

Here and below cumulants are joint derivatives at zero of a log moment generating function under this gauge law. For at most seven edge functions with supports of diameter $r$ in graph distance, their joint cumulant is bounded by a constant times their sup norms multiplied together and a factor of conditional $L^4$ norm $\le C e^{-cr}$. For bounded $r$ use the ordinary finite moment formula. Otherwise split the at most seven supports into two nonempty groups at distance $\ge r/20$ by joining edges whose supports are closer than $r/20$ and using that a chain of six joins cannot span $r$ for large $r$. Replace the two groups by independent groups with their correct marginals. Every product moment changes by at most twice the product of the corresponding sup norms times the preceding path bound. The cumulant for the independent groups vanishes since the log generating function splits. Apply the finite moment formula
$$
 \kappa(B_1,\ldots,B_j)=
 \sum_{\pi}(-1)^{|\pi|-1}(|\pi|-1)!\prod_{S\in\pi}E\prod_{i\in S} B_i
$$
over partitions. The same argument bounds the change of any such cumulant between the full and free laws for observables at distance $\ell$ from the cut, with factor $Ce^{-c\ell}$ in conditional $L^4$.

**Recovering the plaquette cost.** Fix a shortest-path spanning tree rooted at an endpoint of $e$ and gauge the two rows separately to tree identity. This does not change the gauge averages, also in a free ball. Interpolate every remaining link from the identity along its great circle with parameter $\tau\in[0,1]$. Denote its angle by $\theta_b$ using the larger of the two row angles at that edge. If $b$ is at distance $r$ from the root,
$$
 \|\theta_b^2\|_{L^2(\mathbb E)}\le C(1+r)^C d .                              \tag{8}
$$
Indeed the fundamental cycle including the tree paths has length at most $2r+4$. If this is below $s$, sorting steps and canceling inverses uses $O((1+r)^2)$ plaquettes, possibly repeated. The chord triangle inequality and (3) prove (8). Otherwise use $\theta_b\le\pi$ and $1/d\le\beta\le s^3\le(2r+4)^3$. This handles every winding without imposing flat holonomy.

The derivative in $\tau$ of any component of $M_e(\alpha)$ is zero at $\tau=0$, by independent conjugation of the background rows. This remains true after differentiation in $\alpha$ and after free truncation. Hence one may apply $\delta$ by integrating the second $\tau$ derivative against $1-\tau$. Derivatives of order $j\le2$ of $U_b$ and $A_e$ are bounded by $C a_b\theta_b^j$ and $C\theta_e^j$ respectively, with exponent zero interpreted as one.

Taylor expand $M_e(\alpha)$ through order three at zero and evaluate at one. The fourth derivative in the integral remainder is the sum over four ordered edges of $\kappa(A_e,U_{b_1},\ldots,U_{b_4})$. Take two $\tau$ derivatives as just described. Each derivative either differentiates one argument or appends another argument $\alpha\partial_\tau U_{b}$ summed over $b$, by differentiating the log generating function. Thus each term contains at most seven arguments, at least four factors $a_b$, and two angle factors, possibly on the same edge. For a tuple of diameter $r$ the separation estimate and conditional Cauchy in $g$ give a conditional $L^2$ bound
$$
 C t^2 e^{-cr}(\theta_i^2+\theta_j^2).
$$
Indeed the product of the four to six $a_b$ factors has conditional $L^4$ norm at most $Ct^2$ by (4), including coincident edges. Now use (8). The number of tuples with that diameter grows only polynomially in $1+r$ since $e$ is fixed and the graph is three-dimensional. This bounds the $\delta$ of the integral remainder by $Ct^2d$ in second norm. For the difference from the free ball, tuples reaching distance $m/2$ already give $Ct^2d e^{-cm}$ with a smaller exponent. For nearer tuples use the free-cut cumulant estimate with distance at least $m/2-O(1)$, absorbing polynomial counts. This gives the second error of (7) for the remainders.

**Taylor terms.** At zero only connected supports containing $e$ contribute by product Haar. An acyclic support is gauge equivalent to identity on both rows, so its $\delta$ vanishes. The first possible cycle uses four distinct edges on one elementary square, hence only occurs at order three. Terms containing at least one factor $t-u$ from $U_b$ already cost $O(t^2 d)$ in second norm by (4), (8) and the two-angle argument applied separately to these gauge-invariant coefficients. Without such a factor the two rows decouple. For one row the square contribution to the log integral is
$$
 \frac1{64}\operatorname{Re} x_p\,\operatorname{Re} g_p .
$$
This is [MS97c §4](mixed97c.md)'s four fundamental contractions extended by real multilinearity in the field quaternions. Lower products on the square vanish by integrating a leaf. Differentiating in $g_e$ inserts $X_e$ and the ordered Taylor multiplicity cancels $3!$. Both rows and the subtraction at $o$ give exactly $W_e$. All cubic and earlier coefficients coincide for the free and full laws since the connected supports fit into the ball. This completes (7).

For fixed geometry, $g/\sqrt u$ tends in law and moments to the standard Gaussian as $t\downarrow0$ along $0<u\le t$, by the finite integral and Gaussian domination. At zero the two corridors are independent with the open law of MS97c (4), and each seam touches one end of each corridor. In (5) the distinct squares on a fixed edge are orthogonal in the Gaussian field, and each squared gradient has expectation $4^3 u^3$ under $\gamma_u$. Each square is counted four times. Thus (6) reproduces $D(t)/t^4\to(1/32)\sum_p\operatorname{Cov}_{\rm open}(h_p(x),h_p(y))$. This last limit alone has no uniform error claim.


## 3b. A weak field interval at the true coupling

There is also a version at **$t=\beta$**. Here the two endpoint rows in a seam are already strongly coupled when $u$ is small. Use the same $q_u E_2$ and write $\|\cdot\|_{*,w}$ for (5) with upper integration limit $w$ in place of $\beta$, leaving the kernel parameter $t=\beta$. Define
$$
 I_w=\int_0^w E_{q_u} C_u\,du,\quad
 H_e=1-X_e\cdot Y_e,\qquad P_e=-\tfrac12 g_e H_e .
$$
In this section $H_e$ is the temporal plaquette action before integrating the relative gauge. Conditionally on $X,Y$ up to a **common** vertex gauge, average $A_e=X_e+Y_e$ over that common gauge $G$ with density proportional to
$$
 \exp\bigg(\sum_b g_b\cdot (G X_b+G Y_b)\bigg).
$$
Here $G X_b$ denotes the usual left and right vertex action on link $b$. Call this mean $L_e$, and $L_e^{[m]}$ its free-ball computation as in §3. Both are symmetric and independent of the choice of common representative. The remaining factor $\exp((\beta-u)X\cdot Y)$ is unchanged by $G$, so this is the exact common-gauge conditional law on the full graph. One may introduce a redundant Haar common gauge to see this without choosing quotient coordinates. In particular $\|L\|_{*,w}^2=I_w$.

For $0\le w\le c$, $2\le\beta\le V$, $m\ge5$, put $d_\beta^2=\beta^{-2}+D(\beta)/(\beta V)$. Then
$$
 \boxed{\begin{aligned}
 \sqrt{I_w}+\|P\|_{*,w}&\le C\sqrt V\,w\,d_\beta,\\
 |\sqrt{I_w}-\|P\|_{*,w}|&\le C\sqrt V\,w^2 d_\beta,\\
 |\sqrt{I_w}-\|L^{[m]}\|_{*,w}|&\le C\sqrt V\,w^2 d_\beta e^{-cm}.
 \end{aligned}}                                                           \tag{8a}
$$
In particular
$$
 D(\beta)\le\frac{\int_w^\beta E_{q_u} C_u\,du+CVw^2/\beta^2}
                 {1-Cw^2/\beta}                                             \tag{8b}
$$
for small $w$. Thus the occurrence of $D(\beta)$ in (8a) is absorbable. Keeping the local connected term in (8a) avoids the extensive leading error in (8b).

**Proof.** For a subset $J$ of the changed seam edges the insertion $f=\exp(\beta\sum_{e\in J}H_e/4)$ on one seam keeps its weighted kernel positive semidefinite. Indeed each residual dot-product coefficient on $J$ becomes $3\beta/4-u\ge0$. For such an insertion $H_f$ denoting the corresponding sandwiched operator obeys $\|H_f\|_{HS}\le\operatorname{Tr}H_f$. The proof of (2) therefore gives
$$
 \mathbb E f\le (z_1(\beta)/Y_u) E_{\nu_\beta} f
 \le e^{D(\beta)/2} E_{\nu_\beta} f.
$$
The Gaussian integral restores the ordinary temporal plaquette with the insertion because $H_e$ depends only on the relative gauges. The true one-circle moment on the right costs at most $2^{3|J|/2}$ by halving crossing couplings in the time direction and $H_e\ge0$. Use $e^{c\beta H_e^2}\le1+(C/\beta)e^{\beta H_e/4}$ for small $c$, expand the product, and pay $e^{D(\beta)/2}$ once for the sum. Jensen and translation symmetry now give $\mathbb E H_e^2\le C d_\beta^2$. Equation (3) applies with $d=d_\beta$ to spatial actions. The proof of (4) holds for $u\le1$ regardless of $t$, also conditioning on all the original gauge variables. Thus it holds with the common-orbit representatives fixed.

Apply the argument for (7) to just the common gauges with interactions $\alpha g_b\cdot (G X_b+G Y_b)$. Now $a_b=2|g_b|$, so every interaction costs $C\sqrt u$ in fixed moments. Choose the tree gauge making $X$ trivial on the tree and apply that same gauge to $Y$. The squared angle of each $Y_b$ is bounded by a constant times the squared angle of $X_b$ plus $C H_b$ by the chord triangle inequality. This gives (8) with $d_\beta$ for both rows. The derivative in their joint angle path at zero still vanishes by simultaneous conjugation.

The zeroth and second Taylor terms vanish since flipping the gauges by the central minus sign on one bipartite class negates every transformed link. At first order distinct edges give zero by a leaf integral. On $e$, the common Haar action sends $X_e+Y_e$ to a uniform point of radius $|X_e+Y_e|$ in four real coordinates, with the zero vector allowed. The linear term is therefore $g_e |X_e+Y_e|^2/4=g_e+P_e$. After subtracting the value at identity rows only $P_e$ remains. The third derivative remainder uses three interaction factors and at most six cumulant arguments after the two angle derivatives. The identical separation and free-cut estimates give $C u^{3/2}d_\beta$ in second norm for the subtracted remainder, with extra factor $e^{-cm}$ for its change under truncation. Since $\|P_e\|_{L^2(\mathbb E)}\le C\sqrt u\,d_\beta$, integration proves (8a).

At fixed geometry the initial coefficient is particularly simple,
$$
 \lim_{w\downarrow0} I_w/w^2
  =\tfrac12\sum_e \operatorname{Cov}_{2B,\beta}(H_{e,1},H_{e,2}) .
$$
Indeed $E_{\gamma_u}|g_e|^2/4=u$, and after scaling $g$ by $\sqrt u$ the fixed-geometry law tends with moments to independent Gaussian noise and the ordinary $2B$ circle. Equation (8a) justifies the leading substitution. Neither (8a) nor (8b) estimates the entire remaining integral.

## 4. Replication, costs and adverse controls

At uniform $u$ in $[0,t]$, draw $g$ under $q_u$. Draw **two independent** full $2B$ histories given the same $(u,g)$. The bounded read
$$
 \frac t2(A_1-A'_1)\cdot(A_2-A'_2)
$$
has mean $D(t)$ and magnitude at most $8Nt$. Copying the first history gives zero. Replacing the second seam by a second copy of the first observable within each history gives the single-seam variance. Drawing unrelated fields for the two histories adds the variance of the conditional mean at fixed $u$. Thus $\lceil64N^2 t^2/(\epsilon^2\eta)\rceil$ independent complete trials suffice by Chebyshev for absolute error $\epsilon$ and failure probability $\eta$, with $t=0$ deterministic. Repeating only the inner step need not reduce the variance of the conditional mean over fields.

Here is a coarse exact preparation bound assuming exact Haar, Gaussian and uniform draws and exact real arithmetic. Let $b_g=\sum_e |g_e|$, propose $g$ from $\gamma_u$ tilted by $e^{2 b_g}$, with normalizer $C_u^*\le e^{CN(1+u)}$. For instance use independent Gaussian blocks of variance $2u$ with rejection, by $2|z|-|z|^2/(4u)\le4u$ per block. At fixed $g$ the full two-corridor Haar weight divided by $e^{4 b_g}$ lies between $e^{-C\beta BN-8 b_g}$ and one. A Haar proposal and uniform comparison thus give a coin of mean $p=F^2 e^{-4 b_g}$. To accept $g$ with probability $\sqrt p$, draw a positive integer $J$ with generating function $1-\sqrt{1-z}$ (positive binomial coefficients in this expansion summing to one), and stop at first success or after $J$ fresh coins. Accept if any succeeded. This uses $1/\sqrt p$ coins on average by summing survival probabilities. The stopping cap can be generated sequentially by its conditional survival probabilities. The resulting field density is $q_u$, with acceptance $Y_u/C_u^*$. The two subsequent independent histories are obtained by independent retries at the accepted field, costing $2/p$ proposals in conditional mean. Since $Y_u\ge e^{-C\beta BN}$ by the unmodified-field lower bound on $\sqrt{z_2(t)}$, the displayed bounds and Gaussian moments give expected work at most $O(BN)\exp(C\beta BN)$ per trial, including failed preparations. This upper gives no efficiency guarantee. It never requires computing $F$.

At $t=\beta$, put $G_B=\log\operatorname{Tr}R^B$ and let $r_1$ be the largest eigenvalue below the simple finite-volume Perron root. By positivity
$$
 G_B\le D(\beta)=2G_B-G_{2B}\le2G_B,\qquad
 r_1^B\le e^{D(\beta)}-1 .
$$
Hence an upper $D(\beta)\le e^{-g_0 aB+o(aB)}$, $g_0>0$, at $aB\to\infty$ bounds every centered normalized wait by $r_1$ per step and gives physical lower edge at least $g_0-o(1)$. At $aB\sim C_*\log L$, $L=as\to\infty$, the weaker allowance $D(\beta)\le L^{\delta+o(1)}$, $0\le\delta<1$, suffices for [GA30](activation30.md) under its separate bounded-probe and matching assumptions.

For $n\asymp L^3$ independent two-state transfers of physical energy $M$ with $MC_*>3$, the exact comparison is $n[2\log(1+e^{-MaB})-\log(1+e^{-2MaB})]=o(1)$. A single extra factor at energy $L^{-2}$ contributes $\log 2+o(1)$, escaping the growing allowance. The massless Bose control with zero oscillator omitted has $\gtrsim(L/(aB))^3$ nonzero modes of energy at most $1/(aB)$, hence at least that order of $D$. These are spectral controls, without any inference of Gaussian seam geometry for the Bose control.

**Decision, 20 December 2026.** Retain (1) for the whole path. Use (6) for the weak-seam test and (8a) for the true initial field interval. Radius $m\asymp\log(V/\epsilon)$ suffices for error $\epsilon$ in the square root at weak $t$, choosing the constant sufficiently large. Changing $t$ changes the entire interpolation. The weak test at $t=c$ does **not** pay for the segment $u\le c$ at $t=\beta$. Next bound the two-seam covariance under the square-root-tilted field at $t=\beta$, first with $u/\beta$ in a compact interior interval. Check whether the common-gauge estimate (8a) persists at such field strengths. A large connected contribution on that interval would itself obstruct the heat target, by (1). The present argument proves neither uniform decay there nor the required endpoint estimates. The full physical gap, continuum vacuum uniqueness and nontrivial matched construction remain open.

## 5. Reading and verification record

Read [the earlier OpenAI record](reading-openai.md), [AT97c](arithmetic97c.md), [DR49](drift49.md), CM97c, MS97c and GA30. DR49 observes the sum across one crossing and controls an opposite shift in a neutral stationary posterior. Here the outer law is the square root of the **two**-corridor partition and the interpolation ends at rank one on the full space. Searched default-branch code for seam covariance, open ym4d PRs, selected working records for Gaussian seam and purity comparisons, and the literature for Wilson replica interpolation, Gaussian posterior localization and disagreement percolation. No exhaustive search or priority claim.

Selected original OpenAI mathematical source passages at d8a83e95f2784780115951f4e26343f0de305676 were re-read directly from **openai/math**, following AT97c. These are proof-design comparisons only. The following statements describe the manuscripts, without certifying their dependencies or using any of their arithmetic conclusions.

* [Euclidean, introduction 75–130](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex#L75-L130) prices a shared triangle bit at half its perimeter and the three independent wires at the full perimeter. The two-cut ranks $(2,1),(1,2)$ also show why averaging log ranks fails the direct-sum test. Here the two seams use one $g$, while the repetitions of the conditional law must be independent.
* [Arithmetic, 2373–2458](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2458) assumes a modular spectral flat. Common permutations with independent signs and a balancing last sign project onto the shared-label line. Power $b$ uses $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ independent samples at cosine $\gamma$ in that argument. For the swap cosine $e^{-D}$ this count is exponential in $bD$. Equation (1) takes a logarithmic derivative of a norm before the independent repetitions. Its conditional sampler still has the costs above.
* [Adelic, 14326–14393](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14326-L14393) uses a conditional typical-set estimate on independent labels, random bins and dyadic rebalancing for balanced readings. Equation (4) replaces the independence step here. [Simultaneous, 957–1031](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L957-L1031) halves the off-diagonal coefficient before the midpoint limit and obtains the first-order price via concavity and monotone convergence under common scale-one laws. No such concavity of Wilson cost is assumed. The density itself changes with $u$.
* [Dedekind, 6069–6208](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L6069-L6208) fixes the optimizing sector before summing places, and uses $k\log(eD_f/k)\le Rk+D_f e^{-R}$ in the surplus bound. The normalization lesson here is to retain one field for the alternative local observations in (5). There is no product formula, integrality or zeta implication in this argument.

For background see Bobby Shi, Kevin Tian and Matthew S. Zhang, [§§2–3](https://arxiv.org/pdf/2510.04460#page=5) on Gaussian tilts and martingales, and J. van den Berg and Christian Maes, [Theorem 1, pp. 753–754](https://ir.cwi.nl/pub/1472/1472D.pdf#page=5) on disagreement paths for finite alphabets. The coupling for the present continuous variables is included above. [Self-check](comparison98.py) uses deterministic floating quadrature on an asymmetric two-state example with tolerances in the code, and exact basis counting for the gradient multiplier. It tests the square root, repeated samples and leading coefficient. It certifies no integral error or general theorem.
