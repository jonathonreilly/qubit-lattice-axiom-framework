# CP100. One common Gaussian field for all transfer powers

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, periods. Same-family working argument. Independent verification open. Inputs are the ordinary Wilson law and the cited branch estimates. No framework axiom, numerical premise or arithmetic theorem enters.

Take the full gauge-invariant isotropic pure Wilson SU(2) transfer $T$ of [CG98](comparison98.md), $R=T/\|T\|$, even spatial side $s\ge8$, $V=s^3\ge\beta\ge2$, even period $B\ge6$, $N=3V$, $D=4N$. Write $Z_j=\operatorname{Tr}T^j$ and $h_j=\log\operatorname{Tr}R^j$. Use the two opposite readings $G,Z$ and $U=G_u$ of [OC99 §1](opposite99.md) on a single ordinary $B$ circle, with $0\le u\le\beta$. The earlier and terminal readings on the first seam use **the same** Brownian path.

For every integer $p\ge2$, and also for $p=\infty$, there is a nonnegative nondecreasing initial cost $L_p(u)$ with
$$
 \begin{split}
 L_p(\beta)&=h_B-h_{pB}/p,\\
 0\le L_p(\beta)-L_p(u)&\le \mathsf I(G;Z\mid U),\\
 L_p(u)&\le CV (u/\beta)^{3/8},\qquad
 L_p(u)\le CVu/\beta\quad(0\le u\le c).
 \end{split}                                                       \tag{1}
$$
Here $h_{pB}/p=0$ at infinity. Constants are absolute and independent of $p$. In particular
$$
 \boxed{\quad h_B\le CVu/\beta+\mathsf I(G;Z\mid G_u)\qquad(0\le u\le c).\quad} \tag{2}
$$
The coefficient of the conditional information is one for **absolute** log heat. For $p=2$, $2L_2=I_u$ in OC99, with stronger initial powers in [EH98](entropy98.md) and [AF99](anchors99.md). Those two estimates and $h_{2B}\le h_B$ also give $h_B\le CVu^2/\beta^2+2\mathsf I(G;Z\mid U)$ at small $u$. Section 6 improves the absolute bound further on the single circle.

## 1. A common period and its cost

Use the positive seam $S_{u,g}$ of CG98 §1 with $t=\beta$ and $g\in\mathbb R^D$. Set
$$
 K=T^{B-1},\quad H=K^{1/2}S_{u,g}K^{1/2},\quad
 F_p=\|H\|_p,\quad Y_p(u)=\int F_p\,d\gamma_u,\quad
 q_p=F_p\gamma_u/Y_p,\quad L_p(u)=\log(Y_p(u)/Y_p(0)).
$$
The norm is Schatten, with operator norm at infinity. The Gaussian $\gamma_u$ has covariance $uI$. At zero $H=T^B$. At $\beta$ the seam has rank one, and $\int H\,d\gamma_u=T^B$ for all $u$. This gives the endpoint formula in (1). All limits in $p$ here are at fixed geometry, by $F_p\le\operatorname{Tr}H$ and the ordinary trace integral. In particular $0\le h_{pB}\le h_B$ for finite $p$.

For finite $p$ the trace $\operatorname{Tr}H^p$ uses a single period $pB$ with the **same** $g$ at its $p$ distinguished seams. In its normalized law given $g$, let $A_i$ be the two incident spatial link arrays summed in the common gauge at seam $i$. Covariances below use the Euclidean dot product. Write $C_r(g)=\operatorname{Cov}(A_0,A_r\mid g)$ and $M(g)=E[A_0\mid g]$. Then
$$
 \frac{d}{du}\log Y_p=\frac12 E_{q_p}\sum_{r=1}^{p-1}C_r,\qquad
 C_r\ge0,\qquad
 E_{q_p} E[|g-uA_0|^2\mid g]=Du-u^2 E_{q_p}\sum_{r=1}^{p-1}C_r .       \tag{3}
$$
Indeed $(\partial_u+\Delta_g/2)H=0$. Apply this operator to $(\operatorname{Tr}H^p)^{1/p}$. The ordered pairs of different factors give $\frac12 F_p\sum_{r=1}^{p-1}E[A_0\cdot A_r\mid g]$. The power derivative contributes $-\frac12 F_p(p-1)|M|^2$. Gaussian differentiation gives the first equality. For each coordinate $a$, center its insertion by $J_a=\partial_{g_a}H-M_a H$. The covariance times $\operatorname{Tr}H^p$ is the sum over $a$ of $\operatorname{Tr}(H^{r-1}J_a H^{p-r-1}J_a)$, nonnegative by self-adjointness and positivity of the powers. Exponent zero denotes identity. Positivity of $H$ alone would not justify using an oriented nonsymmetric mark.

By cyclicity $\nabla\log F_p=M$, and $\Delta\log F_p=p^{-1}\operatorname{Var}(\sum_i A_i\mid g)=\operatorname{Var}(A_0\mid g)+\sum_{r\ne0} C_r$. Integration of the Gaussian score gives $E_{q_p}|g-uM|^2=Du-u^2 E_{q_p}\Delta\log F_p$. Add the conditional variance to prove (3). Differentiation at interior $u$ is justified by bounded seam variables and Gaussian tails at fixed sizes and $p$. Continuity extends the monotonicity to the endpoints and then to $p=\infty$. In (3) the sum has $p-1$ terms. Bounding each separately could lose all uniformity.

## 2. Ordinary sampling at intermediate precision

Use the exact factorization from OC99 §1. For its terminal likelihood vector $L_g^{\rm seam}$ put
$$
 k_g(z)=\langle T^{B/2-1} L_z^{\rm seam},L_g^{\rm seam}\rangle,\qquad
 f_g=k_g/\|k_g\|_{L^2(\gamma_\beta)},\qquad
 \rho_h=E[|f_G\rangle\langle f_G|\mid U=h].
$$
The joint density of $G,Z$ against $\gamma_\beta^{\otimes2}$ is $k_g(z)^2/Z_B$. Let $(C v)(z)=\langle T^{B/2-1}L_z^{\rm seam},v\rangle$, so $C^*C=K$. By polar decomposition $C S_{u,h} C^*$ and $H$ have the same nonzero spectrum. Completing the Gaussian square as in OC99 (3) gives the kernel $\int k_g(z)k_g(z')\,\gamma_{\beta-u}(dg-h)$ of $C S_{u,h} C^*$. Dividing it by its trace gives $\rho_h$, and its trace divided by $Z_B$ is the density of $U$ against $\gamma_u$. Consequently
$$
             Y_p(u)/Z_B=E_U\|\rho_U\|_p.                              \tag{4}
$$
For $r_h=E[f_G^2\mid U=h]$, the conditional density of $Z$, we have
$$
 \|\rho_h\|_p\ge\|\rho_h\|_\infty
 \ge E[\langle f_G,\sqrt{r_h}\rangle^2\mid h]
 \ge \exp[-\mathsf I(G;Z\mid U=h)] .
$$
The middle inequality tests a unit vector. For the last, Jensen under $f_G^2$ bounds its affinity below by $\exp[-{\rm KL}(f_G^2\Vert r_h)/2]$, then apply Jensen in $G$. Apply Jensen again in (4). This proves the terminal assertion.

For finite $p$ the conditional trace $\operatorname{Tr}\rho_h^p$ equals the expectation of $\prod_{i=1}^p\langle f_{G_i},f_{G_{i+1}}\rangle$ for cyclic indices and **conditionally independent** $G_i$ given the same $h$. Each product is in $[0,1]$. For $m$ independent groups given $h$ the relative variance of its sample mean is at most $[(\operatorname{Tr}\rho_h^p)^{-1}-1]/m$. The $p$th root in (4) precedes the outer average. At $u=0$, $\operatorname{Tr}\rho_0^p=\exp(h_{pB}-p h_B)$. Even this bounded estimator admits an exponential price. Orthogonal equiprobable labels attain the variance bound, since all labels must agree. Reusing a draw or taking unconditional replicas at intermediate $u$ changes the experiment. Neither exact posterior sampling nor the evaluation of the overlaps is free.

## 3. Ordinary history and the entropy price

Let $\nu$ be the ordinary $pB$ history including relative seam gauges. Denote by $X_i,Y_i$ the two rows in a common frame, before an extra Haar vertex gauge $\mathcal G_i$, and by $A_i=\mathcal G_i(X_i+Y_i)$ the retained sum. Set
$$
 W_i(g)=E_{\mathcal G_i}\exp\{g\cdot A_i-u|A_i|^2/2\},\quad
 (F_p/F_p(0,0))^p=E_\nu\prod_i W_i(g),\quad
 d\mu_g=\frac{\prod_i W_i(g)}{E_\nu\prod_i W_i(g)}\,d\nu .
$$
The factorization is the Gaussian completion in EH98 §1 on every distinguished crossing. In (3) the extra gauges are drawn from their true posterior given $g$ and the history. Let $J=p^{-1}E_{q_p}{\rm KL}(\mu_g\Vert\nu)$. For any positive normalized reference $W_*\gamma_u$, cyclicity and subtraction give
$$
 L_p+J+{\rm KL}(q_p\Vert W_*\gamma_u)
       = E_{q_p\mu_g}\log(W_i/W_*) .                                 \tag{5}
$$
Write $h_f=|1-U_f|^2/2$ for a plaquette action. We use [AT97c (3)](arithmetic97c.md), namely $E_\nu e^{(\beta/4)\sum_{f\in S}h_f}\le 2^{3|S|/4}$ for any subset of distinct plaquettes. Let $S_i$ denote the sum of the row-$X_i$ spatial actions and the temporal actions $1-X_{i,e}\cdot Y_{i,e}$ on that seam. The $p$ lists are disjoint. Testing the joint exponential against $\mu_g$, dividing by $p$ and integrating gives
$$
             E_{q_p\mu_g} S_i\le C(V+J)/\beta .                       \tag{6}
$$
This use of a local Wilson bound on **all** repeated seams is essential.

## 4. Small precision uniformly in the power

Use $W_*$ for the same gauge likelihood at $X=Y=1$ on all links. For $0<u\le c$ there are nonnegative functions $b_f(g),r(g)$ independent of the history such that for every seam
$$
 \log(W_i/W_*)\le r(g)+\sum_{f\ {\rm in}\ S_i} b_f(g)h_f,\qquad
 \|b_f\|_{L^2(q_p)}\le Cu,\qquad E_{q_p}r\le CVu e^{-c's}.             \tag{7}
$$
Use the same functions for corresponding faces at each seam.

Here are details of the local estimate to specify the uniformity. The field law $q_p$ satisfies $|\nabla_{g_e}\log F_p|\le2$. Comparing the conditional tilt for $g_e$ above and below to its value at zero gives $E_{q_p}(|g_e|^k\mid g_{e'}, e'\ne e)\le C_k u^{k/2}$ for every fixed integer $k\ge1$. Successive conditioning gives product bounds on distinct links. This is a statement on $q_p$ **before** specifying any history.

At a single seam let $V_e=g_e\cdot\mathcal G(X_e+Y_e)$. The log Haar integral of $\exp\sum V_e$ equals
$$
 \int_0^1(1-t)\sum_{e,b}\kappa_t(V_e,V_b)\,dt
$$
by Taylor expansion at zero, as the first derivative vanishes. Here $\kappa_t$ denotes cumulants for the Haar gauge tilted by $\exp(t\sum V_e)$. The deterministic action term in $\log(W_i/W_*)$ adds $u\sum_e(1-X_e\cdot Y_e)$.

For each ordered pair with first index $e$ put $X$ in a shortest-path tree gauge rooted at one endpoint of $e$, transforming $Y$ together with it. Each covariance is unchanged by Haar invariance. Interpolate both transformed rows from identity along great circles, at parameter $\tau$. Use $\theta_j$ for the larger of the two angles at link $j$. The first $\tau$ derivative at zero vanishes by simultaneous quaternion conjugation of all row links. Indeed the differential there is invariant under the common adjoint rotation of every imaginary tangent vector, so has zero rotation average. The difference of the endpoint covariances is the integral of the second derivative against $1-\tau$. Differentiating a cumulant differentiates each argument or appends an argument $t\partial_\tau V_j$ summed over $j$. Thus the resulting tuples have two to four arguments, with bounds by a constant times the product of their $|g_j|$ factors and $\theta_k^2+\theta_l^2$ for two differentiated indices, possibly equal.

For a tuple with endpoint set of graph diameter $d$ the cumulant bound also has a factor depending only on $g$ and the tuple, of $L^4(q_p)$ norm at most $Ce^{-c'd}$. To recall the [CG98 §3](comparison98.md) argument, for large $d$ split the at most four supports into two groups a distance at least $d/20$ apart. Replacing them by independent groups kills the cumulant. The finite partition formula for cumulants bounds the error by a constant times the product of sup norms and the change in joint probabilities. Coupling conditional vertex marginals outward from one group bounds the latter by the sum over simple paths to the other group of products over internal vertices of
$$
                 \min(1,C\sum_{j\ni v}|g_j|).
$$
Indeed every possible one-vertex law given any unrevealed neighbors is a mixture of conditionals with this total variation diameter by the Haar density ratio. Disagreements can be explored along the boundary of those already exposed, with common sampling beyond agreement. The path bound is uniform in both rows and $t,\tau$. Each path with $k$ internal vertices costs at most $(C\sqrt u)^k$ in fourth norm by the conditional field moments, since a chosen edge is used at most twice. This sums over the exponentially many paths for small absolute $u$. For bounded $d$ use the finite cumulant bound directly. Cauchy with the two to four $|g_j|$ factors now gives coefficient norm at most $Cu e^{-c'd}$ in $L^2(q_p)$.

When $2d+1<s$, the tree loops from this root have length at most $2d+1$ and close in the lift. Sorting the steps fills each with $O((1+d)^2)$ elementary squares, allowing repetitions. The chord triangle inequality, including the temporal discrepancy for $Y$, bounds each squared angle by $C(1+d)^C$ times the sum of nearby actions from $S_i$ within distance $C(1+d)$. Otherwise use $\theta_j\le\pi$ and charge the tuple to $r$. For each fixed face there are at most polynomially many roots and index tuples at each diameter contributing to its coefficient in three dimensions. The winding sum over all roots has a further factor $O(V)$. Summing the absolute coefficient bounds proves (7), decreasing the exponential constant as needed. No supremum over histories is taken after estimating a conditional moment of $g$.

For fixed $g$ insert (7) into the $p$-fold history identity. When $b_f\le\beta/4$, use
$$
 e^{b_f h_f}\le1+(4b_f/\beta)(e^{\beta h_f/4}-1).
$$
Expanding over randomly selected subsets with independent inclusion probabilities $4b_f/\beta$ and applying AT97c (3) costs log at most $C\sum b_f/\beta$. For larger coefficients use $b_f h_f\le 2 b_f\le8b_f^2/\beta$. Taking the $p$th root cancels the repeated count. Hence
$$
 \log\frac{F_p}{F_p(0,0)W_*}\le r+C\beta^{-1}\sum_{f\ {\rm in}\ S_0}(b_f+b_f^2).
$$
The $q_p$ expectation on the left equals $L_p+{\rm KL}(q_p\Vert W_*\gamma_u)$. Use (7) and $\beta\le s^3$ to absorb the winding term. This proves the small-precision part of (1).

## 5. Growing precision uniformly in the power

For $u\ge c$ put $x=u/\beta$. It suffices to handle $x$ smaller than a sufficiently small absolute constant. For larger $x$ use $L_p\le h_B\le2h_B-h_{2B}\le CV$ by AF99 (1) at $u=\beta$. For small $x$ use a dyadic $l\asymp x^{-1/8}$ and change the chord radius in the coarse reference of AF99 §§1–4 to
$$
                \delta=l^2/\sqrt\beta .
$$
We have $l\le s/8$ and $\delta\le1$ after taking the small-ratio cutoff sufficiently small because $u\ge c$ and $s\ge\beta^{1/3}$. The AF99 geometric comparison gives, for each fixed history, a subset of the coarse reference variables of negative log mass at most $a_i$ with
$$
 a_i=C(V+\beta S_i)/l^3,\qquad
 |(X_i+Y_i)^k-2Q|^2\le C l^2(V/\beta+S_i)                           \tag{8}
$$
for a vertex gauge $k$ depending on the history and the coarse variables. Here $Q$ is the reference link array before its fresh Haar gauge.

For clarity, AF99 uses the random grid offset, coarse links with Haar density proportional to $(1+|1-P|/\delta)^{-6}$, and corner quaternions with piecewise affine weights. In the proof of AF99 (5) the part depending on the nonwrapping coarse discrepancy at dyadic level $j$ is bounded by the sum of $C|1-D_f|^2/(\delta^2 j^4)$. There are at most $CV/(l^3 j)$ such edges, with offset-averaged squared discrepancy at most $C(jl)^4 S_i/V$. Summing gives $Cl S_i/\delta^2=C\beta S_i/l^3$. The constants and $\log j$ cost $CV/l^3$. Wraps cost $CV\log(2+\beta)/(sl^2)\le CV/l^3$. AF99 (6)–(9) give squared error at most $C(V\delta^2/l^2+l^2 S_i)$ on the selected subset, including the temporal discrepancy. Indeed one can take offsets with the sum of the normalized nonnegative costs bounded by a fixed multiple of its mean, then corner draws with squared error at most twice its conditional bound. The corner trial density costs at most $2^{O(V/l^3)}$. These are the two changes of scale needed for (8). Only the reference subset varies with the history. Its parent law is fixed.

Take $W_*\gamma_u$ to be the resulting full reference mixture with means $2u\mathcal G Q$. For a selected choice, couple its Haar gauge to the true prior Haar gauge by composing with $k$ so as to preserve the discrepancy (8). This gives two paired arrays $A=A_i,A'$ with $|A-A'|^2\le C l^2(V/\beta+S_i)$. At fixed history and $g$ use the true conditional gauge posterior in the variational lower bound for the reference log integral, keeping the normalized selected coarse law. The gauge entropy cancels that in the true log integral. Equivalently, lower bound the reference by its selected mass times the paired integral, divide by $W_i$ and use Jensen under that posterior. Thus
$$
 \log(W_i/W_*)\le a_i+
 E\big[(g-uA)\cdot(A-A')+\tfrac u2 |A-A'|^2\mid g,\text{history}\big].
$$
The choice of $k$ is made before drawing the common gauge. Averaging by (5), using (3), (6), (8) and Cauchy, yields
$$
 L_p+J\le C(l^{-3}+xl^2)(V+J)+C l\sqrt x\,\sqrt{V(V+J)}.
$$
All coefficients are $O(x^{3/8})$. Absorb the $J$ term for small $x$. This proves (1) for finite $p$, and the endpoint limits in §1 finish the argument. There is no exchange of a differentiated operator norm with its degenerate spectrum.

## 6. Absolute heat from a single circle

The operator-norm endpoint also has an exact variational formula. For $P$ the **ordinary** joint law of $(U,G,Z)$,
$$
 h_B-L_\infty(u)
     =\inf_{\nu\ll P}\{D_{\rm KL}(\nu\Vert P)+\mathsf I_\nu(G;Z\mid U)\}.
                                                                    \tag{9}
$$
Indeed at fixed $U=h$ the square-root joint density of $(G,Z)$ has squared operator norm $\|\rho_h\|_\infty$ by the column construction in §2. Use the product of the two conditional marginals as reference, absorbing their square roots by isometries. At $u=\beta$ the first label is deterministic. The squared norm is the maximum squared affinity to a product probability. One may take the singular vectors nonnegative by kernel positivity and compactness. For fixed product $Q$ the negative log squared affinity to $P_h$ is the minimum of
$D_{\rm KL}(\mu\Vert P_h)+D_{\rm KL}(\mu\Vert Q)$,
by subtracting twice the divergence to the normalized geometric mean. The minimum over products in the second term is the information under $\mu$, by taking its marginals. One can choose the maximizing vectors measurably by iterating the positive square of the kernel on the constant one and normalizing, then taking its image on the other side. Compactness, positivity and nonzero overlap with a top vector give the limit by spectral decomposition. Equivalently use a countable dense family of positive simple tests and take arbitrarily near maximizers. Finally tilt the $U$ marginal by $\|\rho_h\|_\infty$, applying the ordinary entropy variational identity to (4). This proves (9). The change of law cannot discard its divergence price.

For the absolute heat alone there is a **stronger initial estimate** than (2). Write $d(u)=\mathsf I(G;Z\mid U)$ and
$$
       A(u)=
       \begin{cases}
        (u/\beta)^2 & 0\le u\le c,\\
        (u/\beta)^{3/5} & c<u\le\beta.
       \end{cases}
 \qquad
       h_B-CV A(u)\le d(u)\le h_B-B h'_B .                         \tag{10}
$$
The upper and $h_B\le d(0)$ follow from [ES100 (1)](entropy100.md), the latter also from (4). The chain rule gives $d(0)-d(u)=\mathsf I(U;Z)$. Introduce a fresh common gauge on the first seam. This does not change the joint law after averaging because the opposite seam uses disjoint ends. Conditional on the original history the new $U$ now has density $W_1\gamma_u$ with the gauge averaged, and is independent of the opposite reading. Hence
$\mathsf I(U;Z)\le E_{\nu_B}D_{\rm KL}(W_1\gamma_u\Vert W_*\gamma_u)$
for any fixed normalized reference on the ordinary $B$ circle.

For small $u$ take the identity-row reference of §4. The ratio is gauge invariant, so by the Gaussian argument of EH98 §2 applied against a single component of the reference, the divergence is at most
$$
       \tfrac u2\int W_1|\nabla\log(W_1/W_*)|^2\,d\gamma_u .
$$
The common-gauge estimate of CG98 §3b gives an expectation of the integral at most $C V u/\beta^2$. In detail its linear difference is $-g_e(1-X_e\cdot Y_e)/2$ on each edge, and the remainder has second norm $C u^{3/2}/\beta$ or smaller. Its hypotheses apply since the history is ordinary, all action second moments are $O(1/\beta^2)$ by AT97c (3), and even at fixed history the bounded log gradient of $W_1$ gives the conditional field moments used there. For $u\ge c$ use Jensen to bound divergence by $\frac12\log\int W_1^3/W_*^2\,d\gamma_u$. Apply AF99 (4) with dyadic radius comparable to $(\beta/u)^{1/5}$ and use $E_{\nu_B} S_1\le CV/\beta$. For bounded $\beta$ above the small interval, a centered Gaussian reference costs at most $2Nu$. This proves (10). The improvement is for the sum of the two costs. It gives no such initial powers for each $L_p$ by itself.

### A directional test for extending a terminal estimate

Pietro Caputo, Zongchen Chen and Daniel Parisi, [Lemma 3.2 and (3.9)–(3.10), pp. 11–12](https://arxiv.org/pdf/2503.19419#page=11), control entropy loss for their finite-spin localization by a deterministic bound on the largest covariance eigenvalue under all exponential tilts. Their proof uses the squared difference of two means in the Itô drift. Here is a direct comparison on the Wilson Gaussian experiment which only tests directions selected by the second reading.

At precision $w<\beta$ put $b=\beta-w$, $h=U_w$, $\Delta=E[A\mid h,Z]-E[A\mid h]$, $A$ the starting signal. Suppose a nonnegative deterministic integrable $\kappa(w)$ bounds the variance in direction $\Delta/|\Delta|$ of $A$ under the posterior given
$$
               U_w=h+\theta b v,\qquad
               v=\Delta/(1+b\kappa(w)),\quad 0\le\theta\le1 ,
$$
for a.e. $(w,h,Z)$ up to $u<\beta$, omitting zero directions. Then
$$
          d(u)\ge (1-u/\beta)e^{-\int_0^u\kappa(w)\,dw}d(0).      \tag{11}
$$
Indeed given $h$, the terminal reading $G=h+bA+N(0,bI)$ uses fresh independent noise. Tilting this law by $\theta v$ shifts the posterior parameter of $A$ by $\theta b v$. Its log moment generating function along $v$ therefore has second derivative at most $(b+b^2\kappa)|v|^2$. The conditional entropy inequality testing $G$ along $v$ against its distribution with $Z$ specified yields
$$
 D_{\rm KL}(P_{G\mid h,Z}\Vert P_{G\mid h})
 \ge b v\cdot\Delta-\tfrac12(b+b^2\kappa)|v|^2
 =\frac{|\Delta|^2}{2(1/b+\kappa)}.
$$
Average and use $-d'(w)=E|\Delta|^2/2$ from ES100 §2, then integrate. The trivial $\kappa=4N$ loses the volume. ES100 §5's hidden sign has covariance eigenvalue of order dimension at zero field. A size-uniform integrated estimate in the stated directions is open. Do not replace it with a typical unconditioned variance.

## 7. What would discriminate a gap

For $a\downarrow0$, $L=as\to\infty$, $aB\sim C_*\log L$, (2) suffices for [GA30 (5)](activation30.md) if for some $0\le u\le c$ both $Vu/\beta$ and $\mathsf I(G;Z\mid G_u)$ are at most $L^{\delta+o(1)}$, $0\le\delta<1$. There is no estimate here of the second term on this sequence. GA30 still needs its own matching, totality and vacuum hypotheses. A stricter bound $h_B\le e^{-g aB+o(aB)}$, $g>0$, would give the uniform finite-volume energy lower bound $g-o(1)$ on the entire complement, since each nonvacuum eigenvalue contributes $e^{-EaB}\le e^{h_B}-1$. This bound also applies to every normalized nonzero centered state after an arbitrary prior wait.

To see the distinction, a two-level normalized positive transfer with eigenvalues $1,e^{-aE}$ can be realized on two signs by a symmetric Markov kernel. Then $h_B=\log(1+e^{-aBE})$ and a centered unit vector has normalized return $e^{-a j E}$ at increment $j$ after every wait. For $E=g>0$ the stricter bound holds. For $E=L^{-2}$ the log heat tends to $\log 2$ while the return tends to one at every fixed physical increment. This tests the inference from heat alone. It does not supply any Wilson construction. The nonlocal [NL99](control99.md) also cautions against using the terminal estimate at a single precision as a bound on the whole residual.

## 8. Source and search record

The starting points on codex/ym4d-gap-20261215 are [the saved reading](reading-alpoge.md), [L25](lift25.md), [AL28](alpoge28.md), [GA30](activation30.md), [PER51](period51.md) and [the round 99 handoff](sources99.md). L25 already gives independent equal-half-circle sewing and its relative error cost. CG98 §1, EH98 §1, AF99 §§1–4 and OC99 §1 supply the interpolation, common gauge, geometric comparison and posterior used above. Their file blob prefixes as read were cf6d5ba8, 5f557b11, 29d30c2f and 7b8e3fdd. A targeted default-branch search for “common Gaussian field” with “Schatten” and open PR search for “Wilson” with “Schatten” returned no hits. A literature search combining Wilson SU(2), Gaussian transfer, Schatten heat, conditional information and posterior purity did not identify this estimate. No priority inference follows.

* In [Alpöge's original note](https://alpo.ge/remark.pdf), p. 1 and p. 4 items 8–10, the reported multiplicity $m$ is produced by iterated lifts between definite unitary groups with $m$ of order $\sqrt X$. Norm, level and divisibility enter the cost. Item 12 identifies a common Bessel period via a seesaw. Items 14–16 describe the need for division, gluing across characters and approximate column orthogonality. Page 3 footnote 4 explicitly qualifies the timeline. The Wilson argument above asks which common quantity survives replication and pays for every separated insertion. There is no transfer of arithmetic divisibility.
* For the separate December work by Alpöge, an anonymous collaborator and Claude, [the MIT distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) lists the archives received 12 December. [Andrew Sutherland's project-zeros report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) gives the precise target under ExtendedRiemannHypothesisProvedB. It concerns an entire continuation of $(s-1)\zeta_F(s)$ for each number field with all zeros of positive real part on the line $\Re s=1/2$. We read selected modules in the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src) without archive comparison or Lean replay.
* In that mirror P/M40988 defines the integral of $(1-(1-y)_+^4)/y$. P/M29208 defines the Frobenius shares and the two displaced-scale inequalities w536640 and w238839. P/M56340 w621260 takes five arithmetic hypotheses and reaches the square-scale error $C\ell^{2c+8}/m$. P/M62381 w525077 uses a further hypothesis, takes $m=\lceil\sqrt x\rceil$, brackets the second scale between $q(m^2-6m)$ and $q(m^2-4m)$ and absorbs the logarithms for $0<\delta<1/2$. P/M98999 w979540 separately charges the omitted primes and displacement by $12\log(4)X/Z$ and $12\log(4)(X-x')/x'$ at $X=qx$. P/M13249 and P/M58923 join this comparison to the nonvanishing assertion defined in P/M87040. The final module assigns w493061.w765667 via P/M80051 w012975. The mirror reading identifies specific arguments only. Its scale comparison supplies no decay of the Wilson information in (2).

[Exact finite tests](period100.py) and [output](PERIOD100.txt) compare the normalized drift with symbolic matrix powers and explicit cyclic label sums. They do not validate the geometric estimates or conditional information bounds.
