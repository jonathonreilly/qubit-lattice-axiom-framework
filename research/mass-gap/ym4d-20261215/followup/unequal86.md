# UC86. Weighted divergence at unequal Wilson pins

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Same-family exploratory slab calculation integrated by the lead. Working proof at 27cd68e208. Independent verification open.

Use the ordinary isotropic four-dimensional Wilson SU(2) circle of [TL84](tiles84.md) with exponent $\beta$ times each real plaquette half trace, probability Haar, $N=3s^3$ spatial links per row and period $4d$. Read $X,Y,Z$ at times $0,d,2d$. Heat only $X$ by generator $\Delta/\beta$ to get $U$ at scaled time $t$. Write $\rho_t$ for the conditional density of $U$ given $Y,Z$. Use
$$
 K(h)=\frac{2}{N\beta^2}\int_0^h E\|\nabla^2\log\rho_t\|_{\rm HS}^2\,dt
$$
from [NW84](window84.md) (2). We obtain uniform vanishing for $h\sqrt N\to0$ and an identity up to linear error for the dependence on the particular label $Y$. See [RF84](refresh84.md) for direct substitution, [DP84](display84.md) for prediction, [SL85](slab85.md) for the restricted small-coupling regime and [SP84](spike84.md) for the altered example.

## Size bound

Set $D=\nabla/\sqrt\beta$, $L=\Delta/\beta$, $S_t=D\log\rho_t$, $R_t=L\rho_t/\rho_t$. Expectations include the original $Y,Z$ and the displayed row. Covariant norms are in orthonormal coordinates. In estimates below $C_\beta$ is independent of $s,d$. For $d\ge2$, even $s\ge8$ as in [CT85](transport85.md), and fixed $\beta>0$,
$$
 E R_t^2\le C_\beta N,\qquad
 \frac{1}{\beta^2}E\|\nabla^2\log\rho_t\|_{HS}^2
 = E R_t^2-\tfrac12 E R_t|S_t|^2-\tfrac2\beta E|S_t|^2. \tag{1}
$$
Indeed fix all original links off $X$. The conditional density $q$ has the two incident temporal steps and the spatial plaquettes. Write $Lq/q=\sum_i r_i$ over starting links. Each $r_i$ is bounded by $C_\beta$, has mean zero given all other links by integration and depends only on links in incident faces. Thus only boundedly many terms per index survive in the second moment. Now $R_t$ is the conditional mean of this sum given the display and pins, by linearity and heat commutation. Similarly $S_t$ predicts the original complete score. The identity is integration of $\tfrac12L|S_t|^2$ via the product sphere Bochner formula of NW84 §4, substituting $L\log\rho_t=R_t-|S_t|^2$ and integrating by parts.

Hence $K(h)\le C_\beta h\sqrt N$ by $|S_t|^2\le C_\beta N$, and in fact
$$
 \left|K(h)+\frac1N\int_0^h E R_t|S_t|^2\,dt\right|\le C_\beta h.\tag{2}
$$
Along any sequence with $h$ tending to zero and $K(h)$ bounded below by a positive constant one needs $\int_0^h\sqrt{E\operatorname{Var}(|S_t|^2\mid Y,Z)/N}\,dt$ bounded away from zero, since $E[R_t\mid Y,Z]=0$. In particular the needed covariance involves the square of a posterior mean. Replacing it by the posterior mean of a local square loses the conditional variance.

## Which conditional covariance is needed

Write $a,c$ for the complete first-step half scores at $X$ as in RF84, with $a$ on the arc through $Y$. Use $m_Y=E[a\mid X,Y,Z]$, $m=E[c\mid X,Y,Z]=E[a\mid X,Z]$ and $p=m_Y-m$. Set $v=a+c$, $b=a-c$, $\mathcal D=(U,Y,Z)$ and $\mathcal D_0=(U,Z)$. Put
$$
 F_t=E[b\mid\mathcal D],\quad M_t=E[c\mid\mathcal D],\quad
 C_t=\operatorname{Cov}(v\mid\mathcal D).
$$
These are invariant-frame components throughout. Here $F_t$ agrees with DP84 since $E[b\mid X,Y,Z]=p$ and $E[c\mid X,Y,Z]=m$. Put $A_Y=\operatorname{Cov}(a\mid X,Y,Z)$ and $B=\operatorname{Cov}(c\mid X,Y,Z)=\operatorname{Cov}(a\mid X,Z)$. The actual unequal arms give
$$
 C_t=E[A_Y+B\mid\mathcal D]+\operatorname{Cov}(m_Y+m\mid\mathcal D),\qquad
 B=E[A_Y+pp^*\mid X,Z].                                           \tag{3}
$$
In particular the display posterior adds a covariance even when one has estimates on the two clean conditional covariances.

For $0<h\le1$ we get
$$
 \left|\sqrt{K(h)}-\left(\frac2N\int_0^h E[F_t^* C_t F_t]\,dt\right)^{1/2}\right|\le C_\beta\sqrt h.       \tag{4}
$$
Indeed let $D w$ denote the scaled covariant derivative of a vector field and $\operatorname{div}_D$ its trace. Since each invariant frame derivative commutes with heat, and connection coefficients are constant in these frames,
$$
 \mathsf H_t=D S_t=C_t+E[Dv\mid\mathcal D],\qquad
 R_{F,t}=\operatorname{div}_D F_t+S_t\cdot F_t
      = E[\operatorname{div}_D b+v\cdot b\mid\mathcal D].
$$
The derivative inside each expectation holds the other original links fixed. The second formula follows by differentiating $\rho_t F_t$ before dividing by $\rho_t$. The same per-link centering as for (1) gives $E R_{F,t}^2\le C_\beta N$. Bounded incidence gives $\|Dv\|_{op}\le C_\beta$.

For the weighted divergence, one integration by parts gives $E R_{F,t}^2=-E F_t\cdot D R_{F,t}$. Commuting derivatives in the divergence gives the Ricci term, then integrating the derivative of $D F_t$ once more cancels the term containing $S_t\cdot D F_t$. Thus
$$
 E R_{F,t}^2=E\operatorname{tr}((D F_t)^2)+\frac2\beta E|F_t|^2-E F_t^* \mathsf H_t F_t .
$$
The trace differs from $\|D F_t\|_{HS}^2$ by $-2\|\operatorname{skew} D F_t\|_{HS}^2$. Since $S_t=F_t+2M_t$, the skew norm is at most $2\|D M_t\|_{HS}$. In fact
$$
 \int_0^h E\|D M_t\|_{HS}^2\,dt\le C_\beta Nh .
$$
To see this take each component as the quotient of heated densities $H_t(\rho m_i)/\rho_t$. Differentiating its weighted second moment gives minus twice the expected squared scaled component gradient by integration by parts. The total drop is at most $C_\beta Nh$ by RF84 (1) with the middle label averaged, testing with $m(U,Z)$. Passing from component to covariant gradients adds at most $C_\beta E|M_t|^2$ after a factor two, since the connection acts separately per link. Integrating the divergence identity therefore compares $\int E\|D F_t\|_{HS}^2$ and $\int E F_t^* C_t F_t$ to within $C_\beta Nh$. Replacing $D F_t$ by $\mathsf H_t$ in the integrated norm costs at most $C_\beta\sqrt{Nh}$ by the triangle inequality. This proves (4).

## Same and resampled labels

The opposite score at $\mathcal D_0$ is $2E[m\mid\mathcal D_0]$. RF84 §4 and NW84 (4) on this law give
$$
 \int_0^h E\|\operatorname{Cov}(v\mid\mathcal D_0)\|_{HS}^2\,dt\le C_\beta Nh,\qquad E\operatorname{tr} B^2\le C_\beta N,
$$
by subtracting the bounded local Hessian, then dividing by $h$ and sending it to zero at each finite volume, where $\operatorname{Cov}(v\mid X,Z)=2B$. Let $C'_t$ be evaluated with a fresh $Y'$ from the original conditional given $\mathcal D_0$, independent of $Y$ there. By the covariance decomposition and Jensen,
$$
 E[C_t\mid\mathcal D_0]\preceq\operatorname{Cov}(v\mid\mathcal D_0),\qquad E[F_t F_t^*\mid\mathcal D_0]\preceq E[pp^*\mid\mathcal D_0]\preceq E[B\mid\mathcal D_0].
$$
Consequently $\int_0^h E F_t^* C'_t F_t\,dt\le C_\beta Nh$ by taking the trace of the product and applying Cauchy–Schwarz. For $C_t$ itself the two factors have the same $Y$, so their expectation need not factor. The conditional covariance over $Y$ of the two matrices, contracted by the trace, is precisely what the resampling loses in (4).

There is also an identity for the size of this variation, with a linear error,
$$
 \left|K(h)-\frac1N\int_0^h E\|C_t-C'_t\|_{HS}^2\,dt\right|\le C_\beta h .
$$
Indeed replacing $\mathsf H_t$ by $C_t$ in the squared norm costs at most $C_\beta N$ at each time since $C_t$ is positive with trace at most $C_\beta N$ and the remainder has bounded operator norm. The integrated squared norm of $E[C_t\mid\mathcal D_0]$ is at most $C_\beta Nh$ by the preceding order bound. Subtract it and use the conditional two-copy variance identity.

At zero the comparison can be made solely on the genuine short arm,
$$
 E\operatorname{tr} A_Y^2= E p^* A_Y p+O_\beta(N),\qquad E\operatorname{tr} A_Y^2\le C_\beta N^{3/2}.                \tag{5}
$$
Indeed $D p=A_Y-B+L_1$, $\mathsf H_0=A_Y+B+L_2$ for bounded-operator-norm local averages $L_i$. The cross terms with $L_i$ cost $O_\beta(N)$ by the trace bound. Both $E\operatorname{tr}(A_Y B)$ and $E p^* B p$ are at most $E\operatorname{tr} B^2$ by (3). Apply the weighted divergence identity at $t=0$ with $F_0=p$ a gradient, then (1) at zero. Even at $d=2$ this keeps the full SL85 §2 law of the first spatial row $a_1$ and the last temporal array $g$. Specifically $A_Y$ is $\beta$ times the covariance of the entries $\langle e_k X_e,a_{1,e}\rangle$ for imaginary unit basis $e_k$, with the $a_1$ spatial plaquettes and the $a_{1,e}\cdot(g_zY_e g_{z'}^{-1})$ terms present. $B$ still has a four-step arm.

For SP84 one can use the auxiliary microscopic law carrying both independent sign vectors given $X$, with local half scores $DV/2$ plus each arm's sign score and the observed label channel depending only on the first signs. At fixed signs the log factors $\log(1+\lambda\sigma_i t_i)$ have bounded derivatives and disjoint supports within each arm. Hence the same centering and local derivative bounds apply, coloring by overlapping letter supports as well as incident faces. Here $m=DV/2$ is local, so its substitution bound and the opposite score bound follow directly from expected link displacement and NW84 (4). Thus (1)–(5) and the independent-label estimate also hold in that representation. SP84 (2) forces a positive lower limit for the normalized same-label integral in (4) through $n^{-2/5}$. The size bound allows it. This tests the inference only. No proof here controls the same-label integral uniformly on the actual Wilson slab outside the SL85 regime.
