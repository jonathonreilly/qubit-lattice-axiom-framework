# MT198. All links of a fixed physical box between arbitrary Wilson endpoints

26 December 2026 UTC. Working argument conditional on [HC197 §§2–5](hidden197.md), including its chart, transport and pressure inputs, and the deterministic chart and coupling arguments of [SH40 §§2–3, 5–6](shield40.md), [OA40 §§1, 5](annulus40.md) and [RL40 §1](relative40.md), with changes below. The earlier path moment hypotheses of SH40 §4 and OA40 §§2–4 are bypassed. No independent verification, empirical premise or claim of an interacting limit.

## 1. Estimate

Use probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ for ordinary isotropic four-dimensional pure SU(2), spacing $1/m$, $m\to\infty$,
$$
 m^{2+\epsilon}\le\beta\le m^5,\qquad 0<\epsilon\le3,\qquad
 \lambda=\sqrt\beta,\qquad J=\log\beta .
$$
Use stationary infinite time at each even spatial side $s$, $s/m\to\infty$, with the actual Perron-normalized transfer $R_s$ conjugated to the row law. Write $X_t$ for the row and $P$ for the path law with gauge links restored.

Take all internal links $I$ of a cube of side $l=\lceil r m\rceil$, $r>0$ fixed. Let $Q$ be a concentric free cube of dyadic side $a l\le M<2a l$ for large fixed $a$, with bounded centering adjustments, and $O$ all links other than internal links of $Q$. Embed $Q$ strictly inside a time slab $[0,\ell]$, say $\ell=3M$, with margins at least $M/2$. Use TV in the convention $\sup_E|\mu(E)-\nu(E)|$. Then
$$
 \limsup_m\ \sup_{\|u\|_2,\|v\|_2\le1}
 E_P\!\left[|u(X_0)v(X_\ell)|
       \,\|\mathcal L_P(I\mid O)-\mathcal L_P(I)\|_{\rm TV}\right]
       \le C_\epsilon/a .                                           \tag{1}
$$
The endpoints may depend on the cutoff, have no prescribed energy and have arbitrarily rare support. They are physical row functions. The bound also controls the signed pairing of $\bar u(X_0)v(X_\ell)$ against any jointly measurable bounded test of $(I,O)$ minus its integral in $I$ against the stationary marginal, with factor twice the test bound. There is **no division** by the two-end overlap. The slow-state and vacuum consequences are given in §5. Section 6 gives the unweighted result for thermal rectangles at any diverging physical periods in the stated geometry.

[SL44 (1)](criticslow44.md) gives arbitrary endpoints for smaller boxes subject to $l^2\le R\le\sqrt\lambda$. OA40 gives unconditional raw separation for $\lambda\ge m^{4/3+\delta}$, while HC197 treats fixed smooth readings on slow states. Total variation on the growing raw record requires more than perturbing each smooth reading. We will tilt by a function of the boundary only, and control its own change of measure by the coarse moments needed for harmonic extension.

## 2. A boundary statistic on one compact thermal field

Use the free one-form energy $E(A)^2=\|dA\|_2^2+\|d^*A\|_2^2$ and
$\mathcal M(A)=\sup_{z,b} b^{-1}\|A\|_{\ell^2(B_b(z))}$, $1\le b\le C M$, of SH40 (4). Take
$$
 \delta=\min(\epsilon/16,1/16),\quad
 \mathcal M(A)<M^{1+2\delta},\qquad
 \mathcal M(A)\le M^{1+\delta}\ \text{for the inner cutoff}.
$$
For fixed $r,a$ one has $\lambda\ge M^{1+6\delta}$ eventually. Use SH40 (6), the rooted positive-hemisphere coordinates $U_e(A)=\sqrt{1-|A_e|^2/\lambda^2}+A_e/\lambda$ with independent standard Gaussian divergence on the mean-zero vertex space. Use a corner root. As in RL40 §1 take the common reference $\pi$ on the entire free one-form space obtained by the SH40 §5 extension of the potential in SH40 (10), without exterior plaquettes. Take the extension invariant under global color rotations. The deterministic estimates justifying this construction at this radius are given in §4. Map $\pi$ to $I$ by the link formula, using identity on invalid individual coordinates, then restore the raw orbit by independent Haar rotations at the vertices of $I$. Call this probability $\nu$. It depends on $m,r,a,\beta$ and the fixed chart choices, independently of the ambient volume and the endpoints.

For the ordinary Wilson conditional kernel $K_Q(o,di)$ of $I$ given $O$, put
$$
                 F(o)=\|K_Q(o,\cdot)-\nu\|_{\rm TV}.
$$
This is a measurable $[0,1]$ function, for example by a countable generating algebra. Only the exterior links of plaquettes touching an internal link of $Q$ enter. Indeed the exterior-only terms cancel in the conditional kernel. The two stationary endpoint factors cancel too. Central vertex rotations are supported away from this boundary, so the kernel has independent Haar restoration on its central orbit. Changes of gauge at the outer boundary are absorbed by changing integration variables. Thus $F$ is a local gauge invariant and the same function on all the volumes below.

Use the compact comparison of HC197 with even $D/m\to d_j$ for fixed $j$, $d_j\to\infty$, $D\ge 10 M$ eventually for the $j$ in use. Let $K=2\lceil J^4\rceil$, $U=K\ell$, $V=UD^3$, $N=\max(U,D)$. On the ordinary thermal rectangle $(U,D,D,D)$ with law $P_0$, place $K$ copies $F_i$ on consecutive slabs alternating in time reflection. Pull back the whole construction including the root and reference. Define
$$
 Z=E_0\exp(a\textstyle\sum_i F_i),\quad
 dP_* = Z^{-1}\exp(a\textstyle\sum_i F_i)dP_0,\quad
 f=K^{-1}\textstyle\sum_i E_* F_i .
$$
Each $F_i$ observes only the boundary layer outside its own internal link set. The margins put **every** $F_i$ outside the internal links of **every** $Q_k$. Consequently all the one-box conditional kernels, including their central Haar restoration, are unchanged under $P_*$. In particular $E_* F_i$ is the expected conditional TV for the tilted law. Also
$$
      0\le\log Z\le aK f,\qquad H(P_*\mid P_0)=aKf-\log Z\le aKf.      \tag{2}
$$
Here $H$ denotes relative entropy. Independent divergence normals may be appended to both laws without changing (2).

## 3. Harmonic moments under this tilt

We claim that under $P_*$ with the independent normals each local chart succeeds inside the inner cutoff except with probability smaller than every inverse power of $M$. Write $A_i$ for its field, set to zero on failure. For arbitrary deterministic color weights $|w_i(e)|\le M^{-3}$,
$$
 \frac1K\sum_i E_*|\langle w_i,A_i\rangle|
           \le C(1+\sqrt{a f})+o(1),\qquad
 (E_*\|A_i\|_2^2)^{1/2}\ \lesssim\ M^2 .                            \tag{3}
$$
Here and below $\lesssim$ permits fixed log powers and fixed $r,a,j$ constants. The leading $C$ is independent of $a,j$, and $o(1)$ vanishes at fixed $r,a,j$. Log losses in the second bound are used only against power savings.

**Local gauge.** Use the marked-integral upper of HC197 §3 with $T=\lambda\|F(q_{\rm bg})\|_2\le J^3$ and exceptions $O(e^{-cJ^6})$. Here $F(q_{\rm bg})$ denotes the plaquette difference at the constant background. Since $Z\ge1$ and $e^{aK}$ costs less than this tail at fixed $a$, the exceptional probability is still negligible. On the retained charts, undo the vertex gauge and signs locally and use the ordered-powers rotation of HC197 (4) based at the local corner. Up to a constant rotation for anchoring, the scaled imaginary parts $B_i$ in this preliminary gauge satisfy
$$
 B_i=O_i W_i(g)+b_i+e_i,\qquad
 \|e_i\|_4\lesssim N/\lambda,\quad
 \|b_i\|_\infty\le C T M/\sqrt V,\quad
 \|B_i\|_4\lesssim N,\quad \|B_i\|_\infty\lesssim1 .                 \tag{4}
$$
Here $W_i$ restricts the linear field of [SC160i (2)](transport160i.md) to the box, with pullback as needed. The rotation $O_i$ is the adjoint in the ordered-powers gauge. These estimates follow from [LS160i (2)–(3)](signal160i.md) with the HC197 aspect. The Gaussian component maximum costs only log powers by the row bound, and that of $W(h(g))$ costs log powers divided by $\lambda$ by the centered quadratic estimate with moments of order $\lceil J^6\rceil$. Thus passing from log to imaginary parts costs $\lesssim N/\lambda^2$ in fourth norm. Reflected links use the actual shifted inverse. One can do the calculation before pullback since divergence, curl and the gauge equation commute with reflection.

Let $G_0=(d^*d)^{-1}$ off constants on the free box, $P_b=1-dG_0d^*$, and let $\eta_i$ be its appended divergence normal in the preliminary color frame. The initial constant rotation needed for the root may be removed throughout (4) and the following calculation by rotating $\eta_i$ correspondingly. Conditional on the original chart data these are still independent standard normals. For absolute scalar tests after undoing this rotation one may sum over the nine fixed scalar-input and color-output pairs. This avoids selecting weights after observing $g$.

The rows of $G_0d^*$ have $4/3$ norm at most a log power by [BG158i §2](gauge158i.md). Hence $G_0d^* O_i W_i(g)$ has coordinate standard deviations at most log powers by SC160i (2). Also $\|b_i\|_4\lesssim1$ and the suprema of $G_0\eta_i,dG_0\eta_i$ cost only log powers by the Green kernel squares of SH40 §2. All these Gaussian bounds can be taken simultaneously at the above exception cost. In particular $\|G_0d^* B_i\|_\infty\lesssim 1$.

For detail on the nonlinear correction write the additional anchored gauge as $(1+u/\lambda)/|1+u/\lambda|$ and $A_i=B_i-du+\mathcal R$. Use SH40 §2's edge Taylor expansion. In the norm $\|du\|_4$ on rooted potentials, $\|u\|_\infty\lesssim\|du\|_4$, and $dG_0d^*$ is bounded up to logs on fourth norms. On a ball $\|du\|_4\lesssim N$ the remainder is Lipschitz to fourth norm with constant $\lesssim N/\lambda$. Thus
$u=[G_0d^*(B_i+\mathcal R)-G_0\eta_i]_{\rm root}$
is a contraction on a sufficiently enlarged such ball. In the pointwise Taylor estimate the pure gauge term vanishes at equal vertices and zero link, so
$$
 \|\mathcal R\|_4
   \le (C/\lambda)(\|B_i\|_4+\|du\|_4)
                         (\|B_i\|_\infty+\|u\|_\infty).
$$
Using the row estimate again absorbs the $\lesssim N/\lambda$ coefficient of $\|u\|_\infty$ in the equation for $u$. Therefore $\|u\|_\infty\lesssim1$ and in this color frame
$$
       A_i=P_b O_i W_i(g)+P_b b_i+dG_0\eta_i+e'_i,\qquad
                            \|e'_i\|_4\lesssim N/\lambda .          \tag{5}
$$
In particular the fourth norm is $\lesssim N$, so $\mathcal M(A_i)\le C\|A_i\|_4\le M^{1+\delta}$ eventually and $\|A_i\|_2\lesssim M^2$. The chart is unique by §4, so its success and its field in the anchored frame are functions of the actual local links and normals. This is essential for the conditional resampling. On the exceptional set a successful chart still has polynomial bounds by its defining radius.

**No logarithmic loss on the volume averages.** In (5) the error costs $o(1)$ per cell since $\|w_i\|_{4/3}\le C$. The Gaussian linear map to the $K$ scalar tests has operator norm bounded by an ordinary constant, including all fixed color pairs. Indeed $\|w_i\|_2\le C/M$, and the free spectral bound gives
$$
       |\langle w_i,P_b z\rangle|\le C\|dz\|_2
$$
by co-closedness of $P_b z$ and the free one-form spectral minimum $\ge c/M^2$. The collection of curls $d(O_i W_i)$ has bounded operator norm by HC197 (5). The linearized plaquette is an isometry on the Gaussian input and the patches have disjoint faces. Its derivative replacement costs $\lesssim N/\lambda$ even summing log powers. The projection eliminates constant one-forms and avoids the large inverse at the lowest temporal frequencies. The normal terms have the same bound since $\|dG_0\|_{\rm op}\le C M$. The deterministic contributions have sum at most
$$
       C K T M^2/\sqrt V\le C\sqrt K\,T
$$
by $D\ge10 M$ and $U=3KM$. They need to be paid before dropping the angular weight.

Let $Y=\sum_i|\langle w_i,A_i\rangle|$. To avoid an exponential cost on exceptions use a restricted moment. In the upper chart comparison take the actual good event of admitting at least one good chart representation. Its complement has $P_0$ probability $O(e^{-cJ^6})$ by HC197. Denote by $Y_0$ the actual $Y$ on this good event and zero elsewhere. For every fixed $p>0$,
$$
             \log E_0 e^{pY_0}\le C K(1+p^2)+o(K).                  \tag{6}
$$
Indeed for the linear terms use the $2^{O(K)}$ signed sums and the Gaussian exponential formula, then Cauchy against the chart weight as in HC197 §3. For the angular term absorb $C p\sqrt K\,T$ by a fixed fraction of the remaining positive quadratic cost in $T$ and $C' p^2 K$. The reduced angular decay has bounded relative integral there. The good-event upper uses the sum over charts, with no need for uniqueness of the global parametrization. The local statistic is the same in all good representations. Polynomial bounds on the complementary event suffice in first moment under $P_*$. No truncated exponential of a polynomially large exceptional value is used.

By Jensen applied to the relative density, $p E_*Y_0\le H(P_*\mid P_0)+\log E_0e^{pY_0}$. Use $p=\sqrt{1+a f}$, with (6) uniform on the compact range at fixed $a$ by the same proof. This proves (3). The estimate holds for the average of the individual suprema over deterministic weights as each can be chosen separately before sampling.

## 4. Coupling inside the free box

Here we spell out which estimates in the SH40 coupling survive the change of scale and of law. Use one cell at a time, in its pullback orientation. Denote by $L_i$ one plus the supremum in (3) for that cell only. All the estimates below hold after averaging over its actual exterior under $P_*$. In particular no bound is assumed on the field at a prescribed boundary.

**Uniform deterministic bounds.** Write $d^*T_A$ for the derivative on vertex parameters vanishing at the root, with target mean-zero divergence. In the uniqueness and linearized arguments of SH40 §§2–3 the relevant small norm is bounded by a fixed log power times $M^{1+2\delta}/\lambda\le M^{-4\delta}$. This follows from SH40 (4) applied to the difference of two anchored gauges, whose edge differences are bounded by the two chart fields divided by $\lambda$. Thus both the chart uniqueness argument and the inverse hold. The density (10) there on the chart includes the **rooted** determinant, the independent divergence weight, the hemisphere density and internal Wilson plaquettes. Indeed changing the vertex Haar parameters of a tree representative into the prescribed divergence gives $|\det d^*T_A|$ in the forward field density. The old vertex parameters can be composed with the new ones by Haar invariance. Exterior action terms touch only boundary links and the vertex variables. The added tilt is constant on every internal fiber. We condition on these vertex variables during interior updates.

After subtracting $E^2/2$, the Hessian of the local part costs $C M^{-\delta}$ in energy norm by SH40 (12). The cubic summation by parts uses $\|A v\|_2\lesssim\mathcal M(A) E(v)$ and the normal end values controlled by $E$ on the free box. The quartic and higher terms use this twice. The unseparated determinant Hessian costs $C\lambda^{-2}\|v\|_2\|w\|_2$ by SH40 (11), hence $C M^2/\lambda^2$ in energy norm. Extend as in SH40 §5 and RL40 §1 to the full potential with Hessian within $C M^{-\delta}$ of the identity in energy coordinates, understood as convexity and Lipschitz gradient bounds. The extension only needs this property globally. No locality of the extension is used outside the chart.

The improvement in OA40 (2) for test variation $v$ supported in an interior cube and $w$ separated from it by at least $cM$, the root also at least $cM$ from $v$, is
$$
       |V_{\rm det}''[v,w]|\le C_{c,\delta}M^{-1}
                                      \lambda^{-2}\|v\|_2\|w\|_2 .     \tag{7}
$$
Specifically, the unrooted inverse iteration in OA40 (3) now has norm $\rho\le M^{-3\delta}$ in both second and sup norms. For a unit second-norm source on the interior, the solution before anchoring has second norm $O(M)$ and bounded supremum. Its sup $H(b)$ outside distance $b$ satisfies $H(b)\le C/b+C b^{-3}\|A\|_2 M/\lambda+\rho H(b/3)$. For $b$ a fixed fraction of $M$ the first two terms are $O(1/M)$ by $\|A\|_2\le C M^{2+2\delta}$. Iterate $\lceil 2/\delta\rceil$ times. The root correction $-L L(q)^{-1}z(q)$ of OA40 has the same small size. This bounds the rows of the inverse restricted to the distant source columns. Insert this row estimate on one of the two Hilbert–Schmidt factors of the differentiated trace, using bounded rows for the other. The local second derivative vanishes across disjoint supports. This proves (7) at the new radius. A fixed twelve iterations would be insufficient for arbitrarily small $\epsilon$.

**Two marginals and the chart boundary.** Use as first marginal the tilted record with normals restricted to success of the local chart and as second marginal an independent sample from $\pi$. Restriction costs less than every inverse power by §3. For $\pi$ the energy Poincaré inequality with constant two and rotation symmetry give zero coordinate means and
$\|\langle w,A\rangle\|_2\le C\|w\|_{E^*}$. The dual norm is bounded for individual edges by the Green diagonal and for $|w|\le M^{-3}$ by $\|A\|_2\le C M E(A)$. Iterating Poincaré on powers gives bounded moments of each fixed order on individual edges. A union bound at $M^{\delta/2}$ therefore puts $\pi$ inside the inner cutoff except with probability smaller than every inverse power, since $\mathcal M(A)\le C M\|A\|_\infty$.

For an interior resampling with fixed outside data the first conditional is a restriction of the global conditional of the extension. The restriction can be removed and restored at negligible **averaged** cost by SH40 §5. Indeed let $p$ be the global conditional mass of the chart and $b$ the restricted conditional fraction beyond its half-radius. A cutoff equal to one inside half-radius and zero off the chart has uniformly bounded energy Lipschitz constant by SH40 (4). Its variance is at least $p(1-b)(1-p)$ and at most $C p b$ by Poincaré. Thus $1-p\le C'b$ for $p>0$, also when $b\ge1/2$. On averaging, $b$ is negligible by the inner cutoff. The global conditional moments needed on failures are polynomial by the uniform convexity and the polynomial bound for the gradient at any admissible chart completion, as in SH40 §5. Cauchy therefore permits these failures even for the polynomial norm estimates. The second conditional already uses the global extension.

**Harmonic extension and translation.** Couple conditional resamplings by the synchronous stationary diffusions of SH40 §5, restoring the first restricted draw upon failure. Keep the original exterior $O_i$ fixed on the first side. Given both old records outside each update cube the coupling has the two correct conditional marginals. Thus each step preserves the first marginal conditional on $O_i$ and the second marginal $\pi$ even given $O_i$.

For the discrepancy $W$ (second minus first) define $B(W,J^+)=\|\nabla W\|_{2,J^+}+M^{-1}\|W\|_{2,J^+}$ on an interior cube $J^+$. Update a smaller cube $J_0$ and measure inside $J^-$ smaller yet, all margins fixed fractions of $M$. Write $h$ for the componentwise harmonic extension from outside $J_0$ and $W'$ for the updated difference. In the notation of SH40 (18), OA40 §5, we get
$$
 E_{\rm pair} E(W'-h)
 \le C_\epsilon M^{-\delta} E_{\rm pair} B(W,J^+)
                              +O_{\log}(M^2/\lambda^2)+o(1).         \tag{8}
$$
Here $E_{\rm pair}$ means expectation, with $E$ alone the energy norm. The quadratic drift damps the component orthogonal to $h$ at unit rate. On the chart the local remainder and the near determinant term cost $C_\epsilon M^{-\delta}$ times the old $B$ plus the current energy error, using the projection bound for $h$ and a cutoff supported in $J^+$. For the far determinant (7) cancels the $M$ in the testing variation's second norm. Its mean cost is thus bounded by $C_\epsilon\lambda^{-2} E_{\rm pair}\|W_t\|_2$, giving the displayed log loss by (3) and stationarity. Outside the chart use the global gradient bound and the averaged failure estimates. Integrating the scalar damping inequality up to time $M$ and restoring gives (8).

Harmonic averaging as in SH40 (19) gives
$$
 E_{\rm pair}\left(M\|h\|_{\infty,J^-}
              +M^2\|\nabla h\|_{\infty,J^-}\right)
              \le C_\epsilon(L_i+E_{\rm pair} E(W'-h)).
$$
Indeed at any intermediate interior point harmonic evaluation uses deterministic weights of size $C_\epsilon M^{-4}$ by cutting off the Green column. In $h=W'-(W'-h)$ the first term uses the **restored** two marginal bounds on the $M^{-3}$ tests and the second uses the energy bound. A second averaging into $J^-$ with the value and first-difference kernels gives the suprema without taking a maximum of random test values. Thus after one step the expected inner $B$ is at most $C_\epsilon(L_i+M^{-\delta} E_{\rm pair}B(W,J^+))+o(1)$. Starting at $\lesssim M^2$ use $\lceil4/\delta\rceil$ nested steps between sides $3M/4$ and $M/3$, then one further step. Since $L_i\le C K(1+\sqrt a)+o(K)$ by (3), this last energy error vanishes. On the concentric cube $P_8$ of side $8l$ we obtain
$$
 E_{\rm pair}\big(\|\nabla W'\|_{2,P_8}
                   +l^{-1}\|W'\|_{2,P_8}\big)
                           \le C_\epsilon L_i/a+o(1).                \tag{9}
$$
The harmonic bounds contribute $C_\epsilon L_i[(l/M)^2+l/M]$ and SH40 (4) controls the error. Leading constants here are independent of $a$.

Finally fix these two records, choose a cutoff $\chi$ equal to one on $I$, zero outside side $3l$, with differences $O(1/l)$, and resample side $4l$ using fresh conditional draws. Translate the first global conditional field by $k=(1-\chi)W'$. This translates the exterior data into the second and **does not move any coordinate of $I$**. For the translated law $\rho$ against the second conditional $\pi_b$, Poincaré on $\sqrt{d\rho/d\pi_b}$ bounds TV by $C(E_\rho\|\nabla\log(d\rho/d\pi_b)\|_{E^*}^2)^{1/2}$ as in SH40 §6. On simultaneous chart membership the score is bounded by $C$ times the quantity in (9) before averaging plus $C_{a,\epsilon}\lambda^{-2}\|W'\|_2$. Indeed truncate $k$ in $P_8$ for the local terms and apply (7) outside $P_8$, now with separation a fixed multiple of $l$. If the two old records and the new draw satisfy the inner cutoff the translation stays within the chart by $3M^{1+\delta}<M^{1+2\delta}$ and $|1-\chi|\le1$. Otherwise use the global Lipschitz bound and the negligible failure probabilities. Take the conditional square root before averaging. By (3) and (9) this costs $C_\epsilon L_i/a+o(1)$ including restoration. Mixing over the paired records given $O_i$ preserves the required marginals. Project to the central gauge orbit and apply the same Haar kernel on both sides, restoring also the negligible first restriction. This proves
$$
 E_* F_i\le C_\epsilon L_i/a+o(1),\qquad
 a f\le C_\epsilon(1+\sqrt{a f})+o(1).                              \tag{10}
$$
Errors are uniform over the cells at fixed $r,a,j$. The nonlinear chart approximations served to bound moments. No continuity of any test of $I$ or $O$ has been used.

## 5. Transfer, superpositions and the limit

Let $B_G v(x)=E[G v(X_\ell)\mid X_0=x]$ for a slab mark and write $x_s(t)=\log\|B_{\exp(t F)}\|$ on side $s$, likewise on $D$. From (2), (10), $\limsup_m K^{-1}\log Z\le C_\epsilon$ with the same bound for every sufficiently large fixed $j$. The alternating trace of HC197 (2) therefore gives $\limsup_m x_D(a)\le C_\epsilon$, since $\log\operatorname{Tr}R_D^{U}=O_j(J)$. HC197 (7) applies to this bounded measurable boundary mark. The spatial pressure charge there is $O(\ell/D)+o_{m;j}(1)$, so after taking $m$ first and $j$ large,
$$
           \limsup_m x_s(a/8)\le C_\epsilon .
$$
Positivity and $F\le(8/a)e^{(a/8)F}$ give the desired $C_\epsilon/a$ estimate against $|u(X_0)v(X_\ell)|$ with $\nu$ in place of $\mathcal L_P(I)$. Taking $u=v=1$ bounds the distance of $\nu$ to this marginal. Since $E_P|u(X_0)v(X_\ell)|\le1$, the triangle inequality gives (1). The argument works also with further exterior delays at either end by the Markov property and contraction.

For unit $v$ with $\langle v,(1-R_s^{\lceil m\rceil})v\rangle\le\eta_m\to0$ replace $|v(X_0)v(X_\ell)|$ by $|v(X_0)|^2$ at first-norm cost at most $\sqrt{2\lceil\ell/\lceil m\rceil\rceil\eta_m}$. This uses the nonnegative transfer spectrum. Thus (1) holds under every such row weight. The conditional law given the exterior is unchanged. The row may also be moved a fixed physical distance at this cost. No diagonal choice of $a$ growing with $m$ was used.

More generally let $\Pi_m=1_{[0,\eta_m]}(1-R_s^{\lceil m\rceil})$ and $G_m(I)$ be **any** gauge-invariant matrix mark of operator norm at most one, allowing both matrix dimensions to grow. Use a fixed slab of length $d=O_r(m)$ containing $I$, and denote its insertion by $B^{[d]}$. Then
$$
 \left\|(\Pi_m\otimes1)B^{[d]}_{G_m}(\Pi_m\otimes1)
                      -\Pi_m\otimes E_P G_m\right\|\longrightarrow0 .  \tag{11}
$$
For unit vector-valued endpoint functions in the projected spaces move the two row arguments out to the ends of the larger slab. The bilinear pairing changes by $O_{r,a}(\sqrt{\eta_m})$ by the same displacement bound summed in squares. Apply (1) to the two pointwise vector norms and to the matrix element between their pointwise directions, defined as zero at a zero vector. Replacing $G_m$ by $E_P G_m$ thus costs at most $2C_\epsilon/a$ in upper limit. The remaining row transfer on the band differs from identity by at most $\lceil\ell/\lceil m\rceil\rceil\eta_m$. Let $a\to\infty$ last. This covers products, bounded postselection functions and coherent superpositions with the stated matrix norm control. It gives no estimate after division by a selection probability tending to zero.

**Unbounded local words against the vacuum.** For fixed small $\eta>0$ let $P_\eta=1_{[0,\eta]}(1-R_s^{\lceil m\rceil})$. If $g=g(I)$ is centered, $\|g\|_{L^2(P)}\le1$, in a fixed physical future box, write $H_g=E[g\mid X_{\rm cut}]$ on its initial row. The distance of the cut from the box is bounded in physical units. Then, uniformly even over cutoff-dependent unbounded $g$,
$$
             \limsup_m\sup_g\|P_\eta H_g\|_2^2\le C_{r,\epsilon}\sqrt\eta .
                                                                        \tag{12}
$$
Enlarge $r$ first to include the cut if needed. Place row zero of the comparison slab before the cut at distance $O(M)$ in lattice units. For any unit $v$ in the band put $D_O=\|K_Q(O,\cdot)-\mathcal L_P(I)\|_{\rm TV}$ and $x=E_P|v(X_0)|^2D_O$. By (1), replacing one absolute endpoint at a cost estimated **with** the weight,
$$
 x\le C_\epsilon/a+o(1)+\sqrt{x}\sqrt{2\lceil\ell/\lceil m\rceil\rceil\eta}.
$$
This uses $D_O^2\le D_O$. Hence $x\le C_{r,\epsilon}(1/a+a\eta)+o(1)$. Since the total mass of the variation measure of the conditional difference is $2D_O$ and it is dominated by the sum of the two probabilities, Cauchy gives
$$
 \left|E_P\overline{v(X_0)}g(I)\right|
 \le \sqrt{2x}\left(E_P\int |g|^2[dK_Q(O)+d\mathcal L_P(I)]\right)^{1/2}
 \le 2\sqrt{x}.
$$
Moving $v$ back to the desired face at distance $n_0$ lattice steps costs at most $\sqrt{2\lceil n_0/\lceil m\rceil\rceil\eta}\,\|g\|_{L^2(P)}=O_r(\sqrt{a\eta})$ by Cauchy in the original path law. The same proof with the slab reflected covers the final rather than the initial face. Take $a=\eta^{-1/2}$ fixed during the cutoff limit. This proves (12) by duality. Only a single local word has been given arbitrary raw second-norm normalization, with the other leg an arbitrary slow vector. No bound on (11) for unbounded matrices is asserted.

With $u=v=1$, (1) gives decorrelation of any two uniformly bounded local words under **every** sequence of diverging physical time separations, by taking each fixed $a$ first. All products in a common bounded region count as one test. Thus in any compatible countable reflected limit generated by such local readings, including cutoff-dependent ones, the full time-invariant space **of that reconstruction** is the constants. Indeed all centered future words have reflected returns tending to zero at integer physical times by (1). Their projections on the invariant space vanish by the spectral theorem, and the words are total by the definition of that reconstruction. This uses the buffered positive time realization as in [SH40 §7](shield40.md). By (12) the same simplicity holds when the dense generating **words** have uniformly bounded raw second norms, even without uniform integrability of their squares. In fact at integer physical time $n$ their centered returns are bounded in upper limit by their uniform squared norm times $C_{r,\epsilon}\sqrt\eta+(1-\eta)^n$ using the row prediction and its spectral split. Take $n\to\infty$ first and $\eta\downarrow0$ last. For any diverging lattice waits in physical units the upper limit also vanishes by the same split. Bounds on individual letters alone do not imply second-norm bounds for their products. A bounded Osterwalder–Schrader norm $\|H_g\|_2$ alone also gives no such raw bound because conditional projection can annihilate arbitrarily large fluctuations. This does not construct regular spacetime translations for an arbitrary choice of moving words. On including the radial reading of [SH197](sharp197.md) with its stated inputs the local space is nontrivial and massless. That reading already rules out strict relative contraction over a fixed increment after arbitrarily long waits. This is the power calibration above, with a Maxwell sector. Neither continuum identification for all normalizations nor an interacting calibration follows.

## 6. The entire raw record on growing thermal rectangles

Keep the coupling window, $I,Q,O$ and $a$ of §1. Now use the ordinary periodic thermal law $P_n$ on $n=(H,s,s,s)$ with $s\ge H$, $H/m\to\infty$, both periods even. Then
$$
   \limsup_m E_n\|\mathcal L_n(I\mid O)-\mathcal L_n(I)\|_{\rm TV}
                                      \le C_\epsilon/a .               \tag{13}
$$
No upper growth bound on the periods or smallness hypothesis on the spatial pressure difference of [TS196 (1)](stack196.md) is needed. This is an unweighted result and uses the same chart and pressure estimates as above. It does not assert (1) for arbitrary endpoints on the thermal circle.

Use the shortening of [EX197 §2](exterior197.md), with comparison length $K\ell$ and cell width $\ell=3M$ in our notation. In each direction of length at least $K\ell$ use $K$ reflected cells on the shortened period $K\ell$. In every unchanged direction use one placement. Each margin fits since even the shortest original period divided by $M$ diverges. Write $k=K^4,K^3$ or $1$ for the number of placements, $n'$ for the comparison rectangle, $V$ for its volume and $N$ for its maximum length. The mark is precisely $F$ of §2. Its support fits strictly inside a cell, and every reflected mark again reads only links outside every open interior. For $k>1$, with $\tau=J^2/k$ and $Z'=E_{n'}\exp(\tau\sum_i F_i)$, the reflected-tilt comparison of EX197 (2) gives
$$
                    J^2 E_n F\le\log Z'+O(J).
$$
That comparison uses the bounded local mark itself. Its proof has no centering or smoothness requirement. In the three shortened directions the same thermal bulk term at length $H$ cancels between spatial pressure corners, as there. For $k=1$ take $\tau=0$ and $n'=n$.

Repeat §§2–4 on this one comparison rectangle with tilt coefficient $\tau$ in place of $a$ and $k$ cells in place of $K$. To check uniformity, eventually $\beta^{1/5}\le N\le K\ell$, the aspect is bounded by a fixed log power, and $V\ge k M^4$. Thus the retained chart with $T\le J^3$ and exceptions $O(e^{-cJ^6})$ still works, now against a tilt at most $e^{J^2}$. For the ordered-powers gauges the bound $C T M/\sqrt V$ in (4) uses a path of length $O(M)$ inside each cell. It requires no ratio of $M$ to the shortest period times a growing log power. The collective curl bound still follows by restricting the isometry to disjoint face sets in [EX197 §3](exterior197.md), even for $k=K^4$, since all additional log powers multiply errors with a power margin. The angular contribution in (6) now uses $C k T M^2/\sqrt V\le C\sqrt k\,T$. The signed Gaussian sums cost $O(k)$ in the logarithm at $p=1$. Hence with $f'$ the tilted average of the $F_i$, the per-cell mean of the $L_i$ is at most $C+\tau f'+o(1)$ by the entropy bound $H\le\tau k f'$. For $k=1$ an $O(1)$ factor from the chart integration is included in $C$. All local resamplings remain unweighted inside their respective boxes. Equations (8)–(10) therefore give $a f'\le C_\epsilon+o(1)$ since $\tau\le1$ and $f'\le1$. For $k>1$ use $\log Z'\le\tau k f'=J^2 f'$. For $k=1$ we have $E_n F=f'$ directly. Replacing $\nu$ by the thermal marginal costs at most another $E_n F$. This proves (13) including sequences switching between the three cases.

Consequently for any uniformly bounded centered marks of fixed physical support with all conditioning observations outside every fixed enlargement eventually, their conditional means tend to zero in second norm. This follows by conditional Jensen, (13) and boundedness, taking $a$ large last. It holds uniformly for an ordered list if the separation is uniform, including independent private coins used with earlier marks. No summation of the individual errors over the number of observations is needed.

## 7. Alternative and controls

Daniel Lacker and Fuzhong Zhou, [A hierarchical entropy method for the delocalization of bias in high-dimensional Langevin Monte Carlo, pp. 3–4, (LSI), (A.1–2), Theorem 1.3 (1.10)](https://arxiv.org/pdf/2509.08619#page=4), control marginal relative entropy by initial entropy on a Poisson-enlarged graph neighborhood for a Euclidean Langevin diffusion. Test their scale on a single color of the free one-form energy in link coordinates, holding the boundary fixed. The Dirichlet scalar Laplacian has eigenvalues $4\sum_{j=1}^4\sin^2(\pi k_j/(2(M+1)))$, $1\le k_j\le M$, so the Gaussian logarithmic Sobolev constant in their convention is of order $M^{-2}$ (already bounded above by the first eigenvalue using translated Gaussians). The gradient Lipschitz constant has order one. The strongly convex choice for their conditional transport assumption is $\gamma=1$. With these parameters a fixed damping in (1.10) requires time of order $M^2$, by which point the Poisson mean has order at least $M^4$ and the graph has diameter $O(M)$. The bound loses localization even on this free control. In energy coordinates the free quadratic becomes a product, but link restrictions become linear combinations and the rooted determinant has no assumed sparse dependency graph. There is no application of their theorem to Wilson diffusion or physical time here. The useful change was to charge the **actual** tilt entropy only on a list of harmonic tests, then close it by (10).

A static local sign revealed also outside would have expected TV $1/2$ and violates (1). A stationary symmetric sign with correlation $e^{-\gamma t}$, $\gamma>0$, has TV $e^{-\gamma t}/2$ against a single distant sign and a positive rate. A continuum of positive rates with density $E^3e^{-E}/6$ has return $(1+t)^{-4}$ and late fixed-increment ratio tending to one. Absolute mixing alone does not distinguish these rates. More sharply, tensoring a stationary model with an independent static sign invisible to its whole local record preserves (1) for that record by conditioning on the sign and using Cauchy on the endpoint norms. It doubles the vacuum space on the enlarged Hilbert space. This abstract control does not assert such a sign in Wilson theory. Identification of all physical vectors with a local reconstruction is a genuine further requirement.

**Decision.** Use the boundary tilt to test proposed interacting constructions only with a replacement for §§3–4. At logarithmic growth of $\beta$ in $m$, $M/\lambda$ no longer tends to zero. Both the initial free chart and the small Hessian iteration lose their estimates. Even a successful analogue would need a separate relative spectral bound and a proof of total matching. The [finite controls](match198.py) test algebraic parts, failure of changed assumptions and the competing rates. They give no verification of the chart inputs or asymptotics. Searches of main and open pull requests for Wilson boundary harmonic coupling, raw endpoint total variation and conditional Maxwell comparison yielded no matching derivation. Compare also the earlier finite-list total variation argument [CR45](critic45.md).
