# EH98. A growing precision interval at the physical Wilson coupling

20 December 2026 UTC. Same-family working argument from [CG98](comparison98.md). Independent verification open. No empirical or framework input.

Fix the ordinary isotropic four-dimensional SU(2) Wilson model at $t=\beta$ throughout. Use probability Haar, $h=1-\operatorname{ReTr}(U)/2$, even spatial side $s\ge8$, $V=s^3$, $2\le\beta\le V$, even $B\ge6$. Including every gauge-invariant sector, put $R=T/\|T\|$ and $G_B=\log\operatorname{Tr}R^B$. In [CG98 (1)](comparison98.md) denote the cost through precision $u$ by $I_u$. In particular $I_\beta=2G_B-G_{2B}$. We obtain
$$
 \boxed{\quad
 I_u+J_u\le
 \begin{cases}
 C V u^2/\beta^2,&0\le u\le c,\\
 C V (u/\beta)^{1/4},&0\le u\le\beta .
 \end{cases}\quad}                                                   \tag{1}
$$
Both bounds apply on their overlap. $J_u$ is a conditional relative entropy defined below. The first bound removes the unknown $D(\beta)$ from CG98 (8a). The second reaches **every** $u=o(\beta)$ at subextensive cost. These are bounds for parts of the same nonnegative integral at the original coupling. Changing the coupling of the seam, as in [DG98](dyadic98.md), is a different operation.

## 1. Common-gauge likelihoods

Start with the ordinary $2B$ circle $\nu$. At the two opposite seams retain both spatial rows $X_i,Y_i$ in a common frame including the relative time links, $i=1,2$. Thus $H_{i,e}=1-X_{i,e}\cdot Y_{i,e}$ is the true temporal action. One may gauge one end by the time links on its seam, writing the remaining corridor kernels with their vertex integrations. Denote the history by $\omega$. The extra common gauge on each seam is integrated independently. Write $A_i=X_i+Y_i$ as a real quaternion array and
$$
 W_i(g,\omega)=E_G\exp\{g\cdot G A_i-u|A_i|^2/2\},
 \quad \gamma=N(0,u\,1),\qquad F(g)^2=E_\nu W_1 W_2 .
$$
Here $G$ acts by the two endpoint vertex multiplications on each edge, preserving the Euclidean norm. Each $\gamma W_i$ is a probability, a mixture of Gaussians with means $u G A_i$. The factor $-u|A_i|^2/2$ includes the change of the residual crossing. By CG98, with its norm divided by the norm at zero,
$$
 Z=\int F\,d\gamma=e^{I_u/2},\quad q=F\gamma/Z,\quad
 P(d\omega,dg)=\nu(d\omega)\gamma(dg)\,W_1W_2/(ZF),\qquad
 J_u=E_q\,{\rm KL}(P(d\omega\mid g)\Vert\nu).
$$
This is exactly the square-root tilt with the two common gauges marginalized. In particular $I_u,J_u\ge0$. For any positive reference density $W_*$ against $\gamma$ of integral one, let $K={\rm KL}(q\Vert W_*\gamma)$. Direct subtraction gives
$$
 E_P\log(W_1W_2/W_*^2)=J_u+I_u+2K,
 \qquad {\rm KL}(P\Vert\nu\otimes W_*\gamma)=J_u+K .                 \tag{2}
$$

## 2. The small interval without an unknown heat factor

Let $W_*$ be the likelihood at $X=Y=o$ the identity row. Each conditional density $f_\omega=dP(g\mid\omega)/d(W_*\gamma)$ is invariant under vertex gauges acting on $g$. Both its entropy and its relative Fisher integral can therefore be taken against the single Gaussian of mean $2u o$ and covariance $u\,1$ instead of its gauge mixture. Indeed the squared Euclidean gradient is invariant too. From (2), by nonnegative divergence against each $\gamma W_i$,
$$
 J_u+I_u+2K\le 2 E_{P_\omega}{\rm KL}(P(g\mid\omega)\Vert W_*\gamma)
 \le u E_P|\nabla\log f_\omega|^2 .                                   \tag{3}
$$
For the Gaussian inequality, on a standard Gaussian apply the semigroup $P_r f(x)=E f(e^{-r}x+\sqrt{1-e^{-2r}}Z_0)$ with independent standard $Z_0$. Entropy decreases at rate $\int|\nabla P_r f|^2/(P_r f)$ by differentiation and Gaussian integration by parts. This rate is at most $e^{-2r}\int|\nabla f|^2/f$ by Cauchy and invariance. Integrate to infinity, where the entropy vanishes, and rescale. At fixed geometry the densities here and their reciprocals have at most exponential growth in $|g|$ and bounded log derivatives, justifying these operations.

Put $L_i=\nabla\log W_i$, $\delta L_i=L_i-\nabla\log W_*$. The score in (3) is $\delta L_1+\delta L_2-E_P[\delta L_1\mid g]$ by seam symmetry. Let $S$ sum the squares of the temporal and end-row spatial plaquette actions on the two seams. With $0<u\le c$,
$$
 E_P S\le C(V/\beta^2+J_u/\beta),\qquad
 E_P\sum_i|\delta L_i|^2\le Cu(V/\beta^2+J_u/\beta).
$$
For the first assertion [AT97c (3)](arithmetic97c.md) gives $\log E_\nu e^{c\beta S}\le CV/\beta$ by expanding the product using $e^{c\beta h^2}\le1+(C/\beta)e^{\beta h/4}$, as in CG98. Apply the entropy bound for the marginal of $\omega$ whose divergence is at most $J_u$. For the second use the conditional argument of CG98 §3b with the improved moments. In detail, spatial translation symmetry gives each action second moment at most $C d^2$ for $d^2=\beta^{-2}+J_u/(\beta V)$. The conditional field estimate CG98 (4) still holds given $\omega$, since both scores and the log gradient of $F$ cost at most two per link. The common-gauge mean difference has linear term $-g_e H_{i,e}/2$ of second norm at most $C\sqrt u\,d$ and remainder of second norm at most $Cu^{3/2}d$ by the tree-angle and conditional separation bounds there. Those steps use only the action second moments, the conditional field bound and $\beta\le s^3$.

Now (3) gives $J_u+I_u\le Cu^2(V/\beta^2+J_u/\beta)$. Absorb for small fixed $c$. Thus **all three** estimates of CG98 (8a) hold with $d_\beta$ replaced by $1/\beta$, including the exponentially small free-ball approximation error.

## 3. A reference law for the growing interval

For $u>0$ apply the entropy inequality $E_P f\le{\rm KL}(P\Vert Q)+\log E_Q e^f$ with $Q=\nu\otimes W_*\gamma$ and $f=(3/2)\log(W_1W_2/W_*^2)$. Using (2) and Cauchy between the two seams gives
$$
 \tfrac12 J_u+\tfrac32 I_u+2K
 \le \log E_\nu\int W_1^3/W_*^2\,d\gamma .                          \tag{4}
$$
This choice of power controls the change of the history law as well as the cost. We build $W_*$ independently of the history. It randomizes a spatial grid offset and a single common gauge, and uses wider Gaussians on a small set of links.

**One translated grid.** In coordinates $[0,s)^3$ with the selected origin separate the three sets of wrapping links. Intersect with the nested dyadic cubes based at zero, up to the first side $\ge s$. Give a nonwrapping edge level $r$ if $r$ is the first cube size containing both ends. There are at most $CV/r$ such edges, since each crosses a boundary of the grid of side $r/2$. To each vertex assign the product of $X_1$ along the path through the lower corners of its successive ancestor cubes, from largest down to the vertex. Join consecutive corners by monotone coordinate paths in fixed order. These products give a vertex gauge $D$ on the row, applied also to $Y_1$.

For an edge at level $r$, the chord $|1-(D X_1)_e|$ is that of a closed path of length at most $Cr$ in the common cube. The common path prefix cancels up to conjugation. Sort the steps and cancel inverses. At most $Cr^2$ plaquette chords enter with repetitions, by telescoping and bi-invariance. Squaring costs another $Cr^2$ by Cauchy. **Average over the spatial origin** before estimating congestion. For each occurrence in the fixed coordinate list its translate is uniform among faces of its orientation. Thus with $Y(X_1)$ the spatial action and $\sigma$ a uniform shift,
$$
 E_\sigma\sum_{\text{level }r}|1-(D X_1)_e|^2
 \le C(V/r)r^4 Y(X_1)/V=C r^3 Y(X_1).                             \tag{5}
$$
This uses no pointwise bound on how many loops visit one face.

Choose $r_0\ge1$. Let $h_e=H\max(1,(r/r_0)^6)$ for a nonwrapping edge, and $h_e=H(1+u)$ on a wrap, where $H\ge1$. Define the reference probability $W_*\gamma$ by taking a uniform shift and independent Haar vertex gauges $G$, and then independent four-dimensional Gaussians of mean $2u(Go)_e$ and covariance $u h_e\,1$ on the edges. For each offset
$$
 \sum_e\log h_e\le C V[\log H+1/r_0+\log(1+u)/s].
$$
Indeed $\sum_{r>r_0}r^{-1}\log(r/r_0)\le C/r_0$ on dyadic scales. Let $S_1=Y(X_1)+\sum_e H_{1,e}$. From (5), $|X_1-Y_1|^2=2\sum H_{1,e}$, and a trivial bound on the wrapping links, for at least half the shifts
$$
 u\sum_e|(D A_1)_e-2|^2/h_e
       \le (C/H)[u r_0^3 S_1+V/s].                                \tag{6}
$$
Here $2$ denotes twice the identity quaternion. The gauge on the two rows must be the same.

For these shifts couple the numerator Gaussian to the reference with the same $G$, using means $u G D A_1$. Its marginal averaged over $G$ is still $\gamma W_1$ for each shift, by Haar invariance. Restricting the reference mixture to the good half and renormalizing costs at most four in the cubic integral. Then use joint convexity of $p^3/q^2$ for $p\ge0,q>0$ by the perspective of $x^3$. This use of a good set conditional on the history does **not** change the reference in (4). On one link the integral of the cube of the numerator density divided by the square of the reference density is, by completing the square,
$$
 \left(\frac{h_e^3}{3h_e-2}\right)^2
 \exp\left(\frac{3u|(D A_1)_e-2|^2}{3h_e-2}\right).
$$
Multiplication, (6) and the entropy cost of the grid now yield
$$
 \log\int W_1^3/W_*^2\,d\gamma
 \le C V[\log H+1/r_0+(1+\log(1+u))/s]+C u r_0^3 S_1/H+C.           \tag{7}
$$

By AT97c (3), $\log E_\nu e^{\beta S_1/4}\le CV$ and the log moment at coefficient $z\in[0,\beta/4]$ is at most $CVz/\beta$ by convexity. For $c\le u\le c_1\beta$ take $H=1$ and $r_0=(\beta/u)^{1/4}$, choosing $c_1$ small enough for $C u r_0^3\le\beta/4$. For $c_1\beta<u\le\beta$ take $r_0=1$ and $H$ a sufficiently large absolute constant. In the first range $(1+\log(1+u))/s\le C(u/\beta)^{1/4}$ because $u\ge c$ and $\beta\le s^3$. Combine (7), (4) and §2 for the second bound of (1). At zero both quantities vanish.

## 4. What remains

These estimates bound the **actual** initial observation cost and its conditional change of law, not the likelihood under a different Wilson coupling. The remaining terminal fraction $[(1-\rho)\beta,\beta]$ costs at most $2N\log(1/(1-\rho))$ by CG98 (1). Even if both extremes cost $o(V)$, a fixed interior fraction can carry extensive cost. In particular no statement here beats the massless Bose contribution of order at least $(as/(aB))^3$ at $aB\sim C_*\log(as)$, or rules out a single extra level of energy $(as)^{-2}$. Both that level and one at fixed positive energy fit the upper allowances. [CG98 §4](comparison98.md) specifies independent repetitions and the normalization costs. The translated grids above are a mathematical mixture in a bound, not independent Wilson samples.

**Decision.** Keep the positive two-seam integral. At $u/\beta$ bounded away from zero and one, estimate the covariance of the two **conditional mean differences** before bounding their individual squares. Their common conditional mean cancels exactly. A lower of massless size on any such subinterval would rule out the desired GA30 allowance for that sequence. An interior upper must also control both boundary intervals on the much smaller physical scale. Nontrivial total matching, vacuum uniqueness and the physical edge remain open.

**Sources and verification.** Extends the searches and common-field argument in CG98. Compare the local gauge geometry of [TW97b §9](improved97b.md), the distinct deterministic interpolation in DG98, and the global smoothing obstruction in [OL98](outside98.md). The normalized conditional entropy calculation and the Gaussian comparison are derived here. [Finite tests](entropy98.py) and [output](ENTROPY98.txt) test the powers, the mixtures and the translated-grid count. The initial finite trial with anticorrelated binary seams gave negative log cost. It violates reflection positivity and is retained as a failure control alongside the positive symmetric example. The Gaussian quadrature is a floating diagnostic on a finite interval, without certified error. No independent or formal standing.
