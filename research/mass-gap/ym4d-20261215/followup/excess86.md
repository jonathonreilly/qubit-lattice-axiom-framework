# EX86. The local prediction error and what remains in the spatial limit

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument after 5b878cb. Includes the same-family exploratory check of [BC86](cut86.md) using conditional covariances. Independent verification open.

Use the stationary infinite Wilson law, heat, $\beta$, $X$, $a$, $m$ and $\Sigma$ of BC86. Write $b=2m$, so $b_i=E(F_i\mid X)$ for the original link force $F_i$. Use components in the frame of the derivatives $D_w f(x)=(d/dh)_{h=0}f(\exp(hw)x)$ on each link. Write $D_k$ for the three derivatives at link $k$. The derivatives of vector components below are **ordinary frame derivatives** without connection corrections. For individual links we have
$$
 A_{ik}=D_k m_i=E[D_k a_i\mid X]+\Sigma_{ik},\qquad
                 \sum_k E\|A_{ik}\|_{\rm HS}^2<\infty .            \tag{1}
$$
Indeed differentiate the conditional integral over both halves when varying the link, using the Gibbs density and conditioning on the rest of the plane. The extra covariance is with $a_k+c_k$ and (708) leaves only the first half. Versions along any finite set of links are smooth with bounded derivatives at each fixed size by finite conditional density ratios. The local term has finite range. Use BC86 (2) for the other term.

## 1. Sharp coefficient when the exterior is given

Heat a finite nonempty set $D$ of $n$ links and retain the whole remaining plane exactly. Write $Y^D$ for this record, and
$$
 Z_D(t)=E|m_D(X)-E[m_D(X)\mid Y^D]|^2 .
$$
For every fixed $H<\infty$,
$$
 \boxed{\displaystyle
    \frac{Z_D(t)}{2nt}
          -\frac1n E\|A_{D,D}\|_{\rm HS}^2\longrightarrow0
           \quad(t\downarrow0,\ nt^2\le H).}                     \tag{2}
$$
This applies to arbitrarily shaped sets. A common bound $Z_D(t)\le C_\beta nt$ holds without the size restriction for $0<t\le1$. For the latter, use BC86 §4 with the full two halves and the clean cross $K=(a-m)\cdot(c-m)$ summed over $D$. Its mean under the changed law is at most $C_\beta nt$ by entropy duality, the clean log moment $C_\beta n\lambda^2$ and the entropy cost $C_\beta nt^2$ of [HM86 §2](moments86.md) by interpolation. As in HM86 (5) the mean is a squared prediction error before changing the evaluation point of the local score, which costs $O_\beta(nt)$ in squared norm. Test with $m_D(Y^D)$.

### The symmetrized divergence at a fixed grid

Use the grid of side $l$ and the unheated and heated laws $P,h_G P$ on the plane and $G,G'$ of BC86 (5)–(9). Write $Q=h_G P$ and $Q^\circ=kP$ for the conditionally independent join. Let
$$
 g_i(x,G)=E[a_i\mid X=x,G],\quad
 R=\operatorname{Cov}(g(X,G)\mid X),\quad
 z_i=E[g_i(Y^D,G)\mid X,Y^D].
$$
For fixed $l$, $g_i$ is local and smooth by the finite block integration of BC86 §2. The mean defining $z_i$ uses the actual conditional law at $X$. Reflection gives the same mean in the other half. Uniformly in $D$ as $t\downarrow0$,
$$
 D(Q\Vert Q^\circ)+D(Q^\circ\Vert Q)
       =2t\sum_{i\in D} E\operatorname{tr}\operatorname{Cov}(z_i\mid Y^D)
                                                        +o_l(nt^2). \tag{3}
$$
Here $o_l$ denotes a vanishing relative error at fixed $l$. Indeed apply the matching-marginal identity BC86 (8) to (5) there. Only $2\sum g_i\cdot g'_i$ in $S_G$ uses both sides. Given $X,Y^D$ the halves are iid in the actual coupling, proving the first-order formula. For the second coefficient, the expectations of any bounded continuous local shape under the two laws differ by $o_l(1)$, uniformly in the mask. To see it for $u(Y^D)v(G)w(G')$, put $V=E[v(G)\mid X]$, $W=E[w(G')\mid X]$. The difference is $E[u(Y^D)\operatorname{Cov}(V,W\mid Y^D)]$. Approximate $V,W$ in second norm by continuous cylinder functions of $X$. The cylinder functions on $Y^D$ have vanishing mean square change uniformly over masks. Thus both conditional variances tend to zero in mean. Finite sums of products are uniformly dense for each local shape by compactness. There are only finitely many translated shapes at fixed $l$. This proves (3) even without a size restriction.

### Computing the variance in (3)

In the following write $Y=Y^D$ and $\xi_k=\operatorname{Im}(Y_k X_k^{-1})$ on the selected links, identifying SU(2) with unit quaternions. These are independent and centered, independent of $X$, with covariance $(1-e^{-8t})I/4=2t I+O(t^2)$ by the degree-two sphere harmonics. The fourth moments of the chord displacements are $O(t^2)$ by the degree-one and degree-two formulas. Taylor expansion gives
$$
 z_D=m_D(X)+B\xi+\text{error},\qquad
 B_{ik}=E[D_k g_i(X,G)\mid X]=A_{ik}-R_{ik} \quad(i,k\in D).
$$
The sum of mean squared errors is $O_l(nt^2)$ by locality, using chords and a bounded quadratic Taylor remainder on the compact group. The last identity follows by differentiating $E[g_i\mid X]=m_i$ as in (1), now taking the covariance with $g_k$. In particular $B$ has bounded range at fixed $l$ even if its entries are functions of the whole plane.

We give details to keep the first-order coefficient independent of the size. Each nonzero entry of $B(X)$ can be approximated arbitrarily closely in second norm by a smooth cylinder $v(X)$. Use finitely many choices up to translation for fixed $l$. Replacing $B(X)\xi$ by $v(Y)\xi$ costs arbitrarily little in squared norm divided by $nt$ as $t$ decreases. First replace $B(X)$ by $v(X)$ using independence. For the second change use bounded derivatives of the chosen cylinders and fourth moments of the displacements. Since $Z_D(t)\le C_\beta nt$, this also suffices in products against the prediction error of $m_D$.

For a single component $\xi_{k,r}$ one has uniformly in $D$,
$$
 E[\xi_{k,r}\mid Y]
       = -2t E[b_{k,r}(X)\mid Y]+O_\beta(t^{3/2}).                 \tag{4}
$$
Condition on all other clean coordinates and their noises first. At fixed $Y_k=y$ the law of the noise rotation $u$ is heat tilted by the conditional density of $X_k$ at $u^{-1}y$. Taylor-expand that density at $y$. Its derivatives through order two relative to its value are bounded by the finite Gibbs rule, and its log gradient is $b_k$ with the other clean coordinates fixed. The centered first moment, covariance and third absolute moment give (4) after replacing this gradient by its clean evaluation at $X_k$ with expected $O_\beta(\sqrt t)$ error and averaging.

Consequently the projection of $v(Y)\xi$ contributes only $O_{l,v}(nt^2)$ to its squared norm. For each scalar term with a component $m_i$ and one derivative $D_{k,r}$, independence, Taylor expansion and (4) give
$$
 E[(m_i-E[m_i\mid Y])v(Y)\xi_{k,r}]
   =2t E[m_i D_{k,r}v+m_i v b_{k,r}]+o_v(t)
   =-2t E[(D_{k,r}m_i)v]+o_v(t).
$$
Here $E[m_i\mid Y]$ tends to $m_i$ in second norm uniformly over masks by the cylinder approximation, and the last equality integrates by parts against the plane conditional. Thus after removing the cylinder approximation we obtain
$$
 \sum_{i\in D} E\operatorname{tr}\operatorname{Cov}(z_i\mid Y^D)
       = Z_D(t)+2t E\big(\|R_{D,D}\|_{\rm HS}^2
                          -\|A_{D,D}\|_{\rm HS}^2\big)+o_l(nt).    \tag{5}
$$
This uses $\|B\|^2-2\langle A,B\rangle=\|R\|^2-\|A\|^2$ on the restricted matrices. The conditional variance is nonnegative. For $nt^2\le H$ the symmetrized divergence in (3) divided by $nt^2$ has upper limit at most $C_{\beta,H} e_l$ by BC86 (5)–(9) with the chosen shift, and $E\|R_{D,D}\|^2/n\le e_l^2/4$. Apply (5) and increase $l$ last to obtain (2).

## 2. Heating the entire plane, with no exact exterior

Write $Y(t)$ for the whole noisy plane. Use the three spatial links at base zero together as the origin $o$. Put
$$
 \mathcal A=\sum_k E\|D_k b_o\|_{\rm HS}^2,\qquad
 \mathcal Z(t)=E|b_o-E[b_o\mid Y(t)]|^2 .
$$
The factor of two in $b=2m$ is now included. For the cube of $V=L^3$ bases let $\Lambda$ be its $3V$ links. Use the **clean** plane force prediction $b_\Lambda$ and put
$$
 C_L(u)=\operatorname{Cov}(b_\Lambda\mid Y_\Lambda(u)),\qquad
 T(t)=\limsup_{L\to\infty}\frac1{Vt}\int_0^t
                             E\operatorname{tr} C_L(u)^2\,du .
$$
Then, as $t\downarrow0$,
$$
 \boxed{\displaystyle
 0\le \frac{M(t)}{2t}
       \ \le\ \frac{\mathcal Z(t)}{2t}-\mathcal A+o(1)
       \ =\ T(t)+o(1),\qquad T(t)\le C_\beta .}                   \tag{6}
$$
Here $M$ is the gain from the remote half-space in [two-slab][two] (895). The same formula holds with lower limit in $T$. In particular if $M(t_k)\ge c\,t_k$ along $t_k\to0$ with $c>0$, there are $\delta,c'>0$ for which on this sequence
$$
 \liminf_{L\to\infty}\frac1{Vt_k}\int_0^{t_k}
   E\sum_{\lambda>\delta/t_k}\lambda^2\,du\ \ge\ c'                 \tag{7}
$$
for all large $k$, using the eigenvalues of the **positive** matrix $C_L(u)$. The same conclusion on some sequence follows if the loss $s-r(t)$ of (895) is at least $c t^2$ along a sequence to zero. Otherwise $M(t)/t\to0$ and integration gives $o(t^2)$.

### The loss of a square prediction under heat

For any bounded vector target $f$ on the clean field and extra observation $B$ held fixed, let $P_u f=E[f\mid Y_\Lambda(u),B]$. Then
$$
 \begin{split}
 E|P_0 f|^2-E|P_t f|^2
             &=2\int_0^t E\|D P_u f\|_{\rm HS}^2\,du ,\\
 D_k P_u b_i &= P_u D_k b_i+
          \operatorname{Cov}(b_i,F_k\mid Y_\Lambda(u),B)
                                  \quad (k\in\Lambda).            \tag{8}
 \end{split}
$$
Use either no $B$ or $B=B_j$ as in HM86. For the first identity the numerator density of the prediction and its denominator both solve the heat equation. Differentiate the integral of the numerator squared divided by the denominator and integrate by parts. For the second differentiate the original conditional integral at fixed off-plane links, then commute frame derivatives with heat and use the quotient rule. The bounded derivatives in (1) permit this at finite size. With no $B$, the covariance is the corresponding block of $C_L(u)$ by conditioning first on $X$.

Use $f=b_\Lambda$ without $B$. At each fixed $u$ the average error per base tends to $\mathcal Z(u)$ by conditioning on centered growing cubes away from the boundary, then on the whole observed plane. The error at zero tends to zero. Thus
$$
 \frac{\mathcal Z(t)}{2t}
   =\lim_{L\to\infty}\frac1{Vt}\int_0^t E\|P_u D b_{\Lambda}
                                               +C_L(u)\|_{\rm HS}^2\,du
$$
with both indices restricted to $\Lambda$. By [PR75 (1)](predict75.md) the left side is bounded near zero. The first term inside the norm has squared average at most $\mathcal A$. Its squared average tends to $\mathcal A$ in the order $L\to\infty$, $t\downarrow0$, since for each fixed displacement the clean entry can be approximated in second norm by a continuous plane cylinder. The same cylinder on the available displays predicts it with at most arbitrarily small additional error for small $t$ off a fixed rim. Increase the displacement cutoff using (1). The triangle inequality now gives bounded $T$. The cross inner product tends to zero in this order. On a fixed range use bounded entries and the same approximation of $b_i$ to make each conditional covariance small in mean. On the rest use Cauchy with the square tail of (1) and bounded $T$. This proves the last equality in (6), for both upper and lower limits.

For the first inequality, the projection of $F_o-b_o$ on $(Y(t),B_j)$ tends to zero in second norm as $j\to\infty$. Indeed its norm is at most that on $(X,B_j)$ by the independent noise, and one uses (733). Consequently $\mathcal Z(t)-M(t)$ is the limiting squared error of predicting $b_o$ with these additional remote observations. In (8) take $f=b_o$, centered cubes, and $B=B_j$. The error at $t$ is at least the right hand side in the first line, since the initial error is nonnegative. Keep only the derivative entries in a fixed neighborhood. For these $P_u D_k b_o$ tends in second norm to $D_k b_o$ as $t\downarrow0$ uniformly for $u\le t$, large cubes and all $j$, by testing the same continuous cylinders as above. The covariance with the bounded $F_k$ tends to zero in second norm by the prediction of $b_o$ itself. Increase the cube first, then $j$, decrease $t$ and finally enlarge the fixed neighborhood. This gives
$$
               \liminf_{t\downarrow0}
                     \frac{\mathcal Z(t)-M(t)}{2t}\ge\mathcal A.
$$
This proves (6). Finally $E\operatorname{tr} C_L(u)/V$ tends to $\mathcal Z(u)\le C_\beta u$ for small $u$. The eigenvalues at most $\delta/t$ in the integrated square therefore cost at most $C_\beta\delta$ after the spatial limit, by bounded convergence at fixed $t$. Take $\delta$ sufficiently small to get (7).

Formula (6) subtracts the unavoidable local loss in [PR75](predict75.md). It does not show that the remaining term vanishes. In (2) a growing finite experiment always discloses the clean exterior. Neither this disclosure nor the bound on $nt^2$ is present in (6).

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
