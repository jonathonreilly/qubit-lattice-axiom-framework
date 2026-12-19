# SD76. The signed response to observing the outgoing step

19 December 2026 UTC. OpenAI Codex, owner-assigned lane ID GPT-6.3-Astra/max gap-20261215-mini63. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round76.md), [input test](sources71.md#unsuccessful-tests). Working proof, independent verification open.

Use the actual torus and posteriors of [RC76](recovery76.md) throughout. The observer knows $X,Z$ and sees
$$
  H_t=t\,a_*+W_t,\qquad a_*=(\sqrt\beta\,\Pi_{X_i}a_i)_i
$$
in independent standard Brownian noise. Work in ambient coordinates with the tangent spaces fixed given $X$. The known spatial term in the starting score may be subtracted. Let $p_t$ be the posterior mean of $a_*$ with $Y$ minus that without $Y$, both including $H_t$. Thus $p_0=p$ of RC76. Put
$$
 U(t)=E|p_t|^2,\qquad U=U(0)=Nu,\qquad
 \ell(q)=1+\max(0,\log(1/q)).
$$
At fixed coupling the following bounds have constants independent of all sizes. Products with $q\ell(q)$ use the continuous value at zero.

1. **Full label.** At the unperturbed Wilson endpoint,
$$
 \boxed{\quad U'(0)\ge -C_\beta U\ell(u)
       -\tfrac1{16} \inf_{b,c}E(|p|^2-b(X,Z)-c(Y,Z))^2 .\quad}       \tag{1}
$$
Use arbitrary square-integrable real functions. In particular one can take the conditional variance given $X,Z$ averaged over the pins. The expression is sensitive to collective fluctuations across links, even though all single-link terms are bounded.
2. **Every scalar test.** Take any bounded real $f(Y,Z)$, $g_t=E(f\mid X,Z,H_t)$, $k_t=\operatorname{Cov}(a_*,f\mid X,Z,H_t)$, $g=g_0,k=k_0$. Write $K(t)=E|k_t|^2$, $K=K(0)$ and $R=E(f-g)^2$. Then
$$
 \boxed{\quad K'(0)\ge
  \frac{K^2}{E\operatorname{Var}(g\mid Z)}
       -C_\beta K\ell(K/(N R)).\quad}                              \tag{2}
$$
Use zero for both terms if $K=0$. There is no additional variance cost in (2), and every link sees the entire row. Both statements remain true if $Y$ is a randomized reading of the original $Y$ with channel allowed to depend on $Z$. The kernel mixtures then use the posterior of the original pin under this reading.

The starting point in round 71 gives a negative covariance term. [VA67 (1)](variance67.md) bounds its absolute contribution by $O(N)$ for $\beta\ge1$. Here we compare it against the positive term. The cancellation happens in the integral over the actual starting row. These estimates are at zero observation time. Extending them to an interval would require controlling the change in conditional law.

## 1. The two responses

Use $M_y,M$ for the two conditional covariance matrices of $a_*$ given $X,Y,Z$ and $X,Z$ respectively, $\Delta=M_y-M$, and $\bar a=E(a_*\mid X,Z)$. Put
$$
 B=E[(a_*-\bar a)(a_*-\bar a)^t(f-g)\mid X,Z].
$$
Transposes here are matrix operations. With Hilbert–Schmidt matrix norms,
$$
 U'(0)=E\|\Delta\|^2-2E p^t M p,\qquad
 K'(0)=E\|B\|^2-2E k^t M k.                                       \tag{3}
$$
Indeed the Gaussian likelihood at $h$ is proportional to $\exp(a_*\cdot h-t|a_*|^2/2)$. For either list the posterior mean of any bounded signal has differential equal to its posterior covariance with $a_*$ applied to $dH_t-E_t(a_*)dt$. This follows by Itô on the normalized expectation, using the backward heat equation for numerator and denominator. In that list the innovation has zero conditional drift and identity bracket. Differentiate the difference of expected mean squares of $a_*$ and use $E(M_y+pp^t\mid X,Z)=M$ to get the first equality. The differential of $k_t$ has diffusion matrix the updated $B$ and drift $-M_t k_t$ by the product rule for the two means in the covariance. This gives the second. Bounded signals at each finite size justify taking the right derivatives, also $\int_0^\infty K(t)\,dt\le R$ by the martingale $g_t$. Similarly $\int_0^\infty U(t)\,dt\le 2I(a;Y\mid X,Z)$, since the derivative of $I(H_t;Y\mid X,Z)$ is $U(t)/2$ by taking the expected log ratio of the two likelihoods (each expected log has derivative half its expected squared posterior mean).

## 2. Geometry of the true conditional density

Write $D=\nabla/\sqrt\beta$ for the scaled round covariant derivative and $J_\rho b=\operatorname{div}(\rho b)/(\sqrt\beta\,\rho)$ for weighted divergence. Let $\rho_y$ be the density of $X$ given $Y,Z$, $\rho$ that given $Z$. Let $V$ be the full spatial exponent at $X$. For a list of scalars $r_i$ write $[r]=\bigoplus_i r_i I_3$. Use
$$
 m_i=E_Q(X_i\cdot a_i),\quad d_i=(E_P-E_Q)(X_i\cdot a_i),\qquad
 e_i=E[(f-g)X_i\cdot a_i\mid X,Z].
$$
Then
$$
 \begin{array}{ll}
 Dp=\Delta-[d], & D^2\log\rho_y=M_y+M+L_y,\quad L_y=D^2V-[2m+d],\\
 Dk=B-[e], & D^2\log\rho=2M+L,\qquad L=D^2V-[2m].                 \tag{4}
 \end{array}
$$
Here $p=D\log(\rho_y/\rho)$ and $k=Dg$. Differentiate the two arc mixtures, each with one temporal factor per link. A derivative of a posterior expectation inserts the centered $a_*$. Differentiating the projected coordinate itself gives minus the radial mean times the metric on its link. In the density there are two such contributions, from the two arcs. These facts give all four identities, including the centering of both coordinates in $B$. Along any geodesic the second derivative of one spatial face is bounded by $\beta$ times the square of the sum of its four speeds. Four spatial faces meet each link. Thus $\|L_y\|_{\rm op},\|L\|_{\rm op}\le18$.

For a gradient field $b$ on the product of three-spheres with any positive smooth weight $\sigma$,
$$
  E_\sigma (J_\sigma b)^2=
  E_\sigma \|Db\|^2+E_\sigma b^t((2/\beta)I-D^2\log\sigma)b .        \tag{5}
$$
Integrate one divergence onto the other, commuting the derivative past the divergence of the gradient. The derivative of the drift gives the Hessian of the log weight, the connection commutator gives Ricci $2I$ on each unit three-sphere, and the remaining weighted rough Laplacian integrates to the derivative square. Equivalently apply the product rule to the weighted Laplacian of half the gradient square and integrate. Compactness removes boundary terms.

Apply (5) with $\sigma=\rho_y,b=p$. In (3) the uncancelled covariance in the quadratic form is $M_y-M=Dp+[d]$. Integrating $p^t Dp\, p$ by parts gives exactly
$$
 \begin{split}
 U'(0)={}&E\{(J_{\rho_y}p)^2-\tfrac12 |p|^2 J_{\rho_y}p\}\\
 &+E p^t(L_y-(2/\beta)I+[d])p
       +2E\langle\Delta,[d]\rangle-E\|[d]\|^2 .                   \tag{6}
 \end{split}
$$
The divergence has conditional mean zero given $Y,Z$ by integration. It also has conditional mean zero given $X,Z$, since the average of $\rho_y p$ over $Y$ given $Z$ vanishes as a field in $X$. Subtract $b+c$ from the square multiplying the divergence and complete the square. For the scalar reading, (5) applied to $\rho,k$ instead gives
$$
 K'(0)= E(J_\rho k)^2+E k^t(L-(2/\beta)I)k
                  +2E\langle B,[e]\rangle-E\|[e]\|^2 .             \tag{7}
$$
In particular the first term is at least $K^2/E\operatorname{Var}(g\mid Z)$ when $K>0$ by integration against $g-E(g\mid Z)$ and Cauchy.

## 3. Paying only for the diagonal blocks

By [RC76 (1),(3)](recovery76.md) at one link,
$$
 E\|[d]\|^2\le C_\beta U,\qquad
 E\sum_i\|\Delta_{ii}\|^2\le C_\beta U\ell(u)^2 .
$$
For the second inequality use changes of second moments and changes of first moments times bounded means. If $u\ge 1/2$ use boundedness. Only the diagonal blocks enter the last two terms of (6). Thus Cauchy proves (1).

For clarity here are the signed-measure details needed in (7). Fix $Z,X_{\ne i}$, and delete the $i$th temporal factor of the forward reference as in RC76 §1. Write $\nu$ for the resulting probability on $a_i$, $G=K_\beta\nu$ for its one-link exponential transform. Under that deleted law let $c_0$ be the mean of $f$ and $\eta$ the signed marginal weighted by $f-c_0$, of mass zero. The other forward variables, including $Y$, are integrated. For every restored $x=X_i$,
$$
 g(x)-c_0=K_\beta\eta(x)/G(x),\qquad
 \|\eta\|_{\rm TV}^2\le \operatorname{Var}_{\rm deleted}(f)
                     \le e^{2\beta}\operatorname{Var}(f\mid X,Z).
$$
Here TV is total mass of the variation. Use the restored mean as trial constant and compare densities. In fact $\eta$ has squared Haar density norm at most $C_\beta\operatorname{Var}_{\rm deleted}(f)$ by conditional Jensen and the one-link supremum on $\nu$ from RC76 §3. Since the numerator has zero Haar integral and $D_i g=k_i$, the Poincaré argument of RC76 (4) gives
$$
       E\|K_\beta\eta\|_{H^1}^2\le C_\beta E|k_i|^2 .
$$
The normal derivative of the ratio is $\beta e_i$ on the sphere. Thus (5) of RC76 gives $E\|[e]\|^2\le C_\beta K$. For each degree at most two test $H$ in a fixed basis of the one-link polynomials, its centered insertion is
$$
 E[(f-g)H(a_i)\mid X,Z]
       = K_\beta(H\eta)/G-(g-c_0)E_Q H .
$$
Use the cutoff of RC76 §4 at any integer $n\ge1$ on the first term. The squared low part costs $C_\beta(1+n)^2E|k_i|^2$, the high part costs $C_\beta e^{-2n}R$ by the density norm above. The second term costs $C_\beta E|k_i|^2$. This controls every entry of $B_{ii}$ with bounded multipliers even though the tangent projections and the posterior means depend on $X$. Sum to obtain
$$
 E\sum_i\|B_{ii}\|^2\le C_\beta((1+n)^2 K+N e^{-2n}R).
$$
Choose $n=\lceil\ell(K/(NR))\rceil$ when $K>0$ and apply Cauchy in (7). If $K=0$, (3) suffices. This proves (2).

## Scope

A sum of (2) for a basis of fixed tests naturally weights the **square** of a label density. In a discrete example with an orthonormal indicator basis at fixed $Z$, each $|p_y|^2$ receives weight $\Pr(y\mid X,Z)^2/\Pr(y\mid Z)$ instead of $\Pr(y\mid X,Z)$. The latter weights occur in (1). Rescaling the basis at each $X$ invalidates $k=Dg$. Nor does boundedness of $|p_i|$ make the variance in (1) extensive. Even $N$ copies of one bounded random square can have sum variance of order $N^2$. This is an obstruction to that estimate alone. There is no claim that these copies model Wilson predictions. The full endpoint rate remains open.
