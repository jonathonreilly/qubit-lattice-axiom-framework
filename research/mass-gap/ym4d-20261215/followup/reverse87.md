# RV87. A reverse entropy cost for heating the whole Wilson plane

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof from b8be822535. Independent check requested. No framework inputs.

Use the stationary SU(2) Wilson Gibbs law of [PL75](plane75.md), at each fixed $0<\beta<\infty$ in four dimensions, probability Haar and log weight $\beta$ times each plaquette half trace. Use the ordinary plane reflection and conditional tail of [two-slab][two] (708), (733), as in [BC86](cut86.md). We use [EX86](excess86.md) (1), (6) and [PR75](predict75.md) (1). All derivatives below act in fixed invariant frames, with no covariant correction when differentiating components.

## 1. What the remote half cannot predict

Let $X$ be the spatial plane, $Y=Y(t)$ its display under independent unit three-sphere heat of duration $t$ on **every** link, $A,C$ the two entire reflected halves excluding $X$. Use the three spatial links at a base together. Write $a,c$ for the two half scores at $X$, each from the incident temporal faces on that side and half the spatial exponent. Write
$$
 F=a+c,\quad m=E[a\mid X]=E[c\mid X],\quad b=2m,\quad
 \Sigma=\operatorname{Cov}(a\mid X),\qquad
 \mathcal S=\sum_k E\|\Sigma_{ok}\|_{\rm HS}^2,\quad
 \mathcal A=\sum_k E\|D_k b_o\|_{\rm HS}^2 .
$$
Here $o$ denotes the three links at the origin, $k$ ranges over all spatial links. Both sums are finite. Put
$$
 Z(t)=E\operatorname{tr}\operatorname{Cov}(b_o\mid Y),\quad
 e(t)=Z(t)-2t\mathcal A,\qquad
 h(t)=E|E[b_o\mid Y,A]-E[b_o\mid Y]|^2 .
$$
The gain $h$ equals that with just the whole first step of $A$ by screening at row one. The remote gain $M$ of (895) satisfies $0\le M(t)\le h(t)$ by the last projection argument of EX86. In particular this compares predictions of $b$, not of a complete force that the first step itself partially discloses.

For $S_i$ the single-link conditional Laplacian of the original density divided by that density, put
$$
 d_0=\lim_{L\to\infty}V^{-1}E\left(\sum_{i\in D} S_i\right)^2,\qquad
 D=[0,L)^3,\quad V=L^3,\quad d_*=d_0-4\mathcal S.
$$
In sums over links use all three per base of $D$. Only coincident links and pairs sharing a face can contribute, by conditional centering. Thus $d_0$ exists and is finite. We will obtain $d_*\ge0$.

At each fixed $0\le v\le1$, as $t\downarrow0$ **after the spatial limit**,
$$
 \boxed{\displaystyle
 \int_0^t [e(u)+h(u)]\,du
     \le (1-v)t e(t)+v^2 d_* t^2+o_v(t^2).}                       \tag{1}
$$
In particular for some $c_\beta>0$,
$$
 \int_0^t [e(u)+M(u)]\,du
      \le t e(t)-c_\beta e(t)^2+o(t^2).                           \tag{2}
$$
The same bound holds for $h$ in place of $M$. Indeed $e(t)/t$ is bounded by PR75 and bounded below by $-o(1)$ by EX86. Optimize (1) along each converging subsequence of this quotient with $v$ a sufficiently small constant times its nonnegative limit. In EX86 notation $e(t)=2t T(t)+o(t)$. For example, if $T(t)\to z>0$, (2) gives
$$
 \limsup_{t\downarrow0}\frac1{t^2}\int_0^t M(u)\,du
       \le z-4c_\beta z^2 .
$$
Thus saturating the EX86 upper in the integrated test at a positive limiting coefficient is impossible. The result permits a positive coefficient below this ceiling.

## 2. The two entropy directions

Fix an integer strip depth $k\ge2$. Retain the original closed strip over $D$ up to distance $k$ on both sides, including both terminal rows, assigning links by bases in reflected coordinates. Denote its two open-side lists by $A_D,C_D$. Write $P_t$ for the marginal with only $X_D$ displayed as $Y_D$. Let $R_t$ use the same display law, then draw the two side lists independently from their true conditionals given that display. The spatial exterior is absent. Put $J_L(t)=D(P_t\Vert R_t)$, conditional mutual information. Write $Q$ for the symmetric spatially periodic strip comparison with the square roots of the two true terminal marginal densities from PL75 §1. Denote its heated version by $Q_t$. By PL75 (2) and data processing,
$$
 D(P_t\Vert Q_t)\le C_{\beta,k} L^2,\qquad J_L(0)\le C_{\beta,k}L^2 .
$$
The reference at zero has conditionally independent halves. In general, with $\Delta_t f=E_{P_t}f-E_{R_t}f$,
$$
 J_L(t)+D(R_t\Vert Q_t)
          =D(P_t\Vert Q_t)+\Delta_t\log(Q_t/Q).                   \tag{3}
$$
Indeed $P_t,R_t$ integrate every single-side function with the display identically, including $\log Q$ and $\log R_t$. All densities use product Haar. Using the comparison in the reverse term avoids a conditional independence assumption on the original finite cube.

We claim the following spatial limits and expansions. They hold for every fixed strip depth above.
$$
 \begin{split}
 J(t)&=\lim_L J_L(t)/V
      =2\mathcal S t^2+\tfrac12\int_0^t[e(u)+h(u)]\,du+o(t^2),\\
 \lim_L\Delta_t\log(Q_t/Q)/V
      &=4\mathcal S t^2+\tfrac12 t e(t)+o(t^2).                  \tag{4}
 \end{split}
$$
In the second line an upper or lower limit suffices and is understood if necessary.

### Forward loss

Differentiate the four entropies of the display with both lists, each one, or neither. Their derivatives are Fisher informations by heat integration by parts. The score at a displayed interior link predicts the original $F_i$, since differentiating before heat gives the conditional score and right convolution commutes with the frame. Boundary contributions divided by $V$ vanish by boundedness. For a fixed time the averaged squared prediction norms converge to the whole-plane ones. Squeeze between predictions from a fixed centered box and from all the corresponding observations, then enlarge the centered box. The terms are bounded, so one can also integrate over the time. With $X$ known the clean scores with both, one or neither side are $F,a+m,b$ by (708). Their respective prediction losses at time $u$ are the mean conditional variances of these vectors at $o$ given the corresponding displays and side lists. The whole one-side list may be reduced to the first step by (708) at row one. Denote these three losses by $Z_2,Z_1,Z$ in the same order. At zero the signed sum of the four clean Fisher informations is zero by the iid property. Hence
$$
                    J(t)=\int_0^t (Z_2-2Z_1+Z)(u)\,du.            \tag{5}
$$

Here is a useful local calculation. For a smooth bounded local vector $w=w(X,A)$ and observations $(Y,A)$, the squared prediction error is $2u E\|D w\|_{\rm HS}^2+o(u)$, and its error inner product with that of $b_o$ is $2u E\langle D w,D b_o\rangle+o(u)$. The same holds with both sides for a local vector using both, with the corresponding observations. In the formulas $D$ on a function means the full plane derivative. To see this put $\xi_i=\operatorname{Im}(Y_i X_i^{-1})$. These independent centered rotations have covariance $2u I+O(u^2)$ and fourth chord moment $O(u^2)$. Replace $w$ by $w(Y,A)-D w(Y,A)\xi$ with second-norm error $O(u)$. The conditional mean of each $\xi_i$ is $O_\beta(u)$ uniformly, even with the sides. Condition first on all other originals and on both sides and Taylor-expand the single-site tilted heat kernel as in EX86 (4). For any fixed local smooth scalar $v(Y,A)$,
$$
 E[(b_o-E[b_o\mid Y,A])v(Y,A)\xi_{i,r}]
                  =-2u E[(D_{i,r} b_o)v(X,A)]+o(u)
$$
componentwise. For detail the product before subtraction has expectation $2u E[b_o D_{i,r}v]+o(u)$. The conditional noise mean given all clean data except $X_i$ and the display equals $-2u F_{i,r}$ in the averaged formula with error $O_\beta(u^{3/2})$ in first norm, by the single-link expansion and replacing the evaluation at the display by the clean one. Thus subtraction adds $2u E[b_o v F_{i,r}]+o(u)$, since the prediction of $b_o$ converges in second norm by continuous cylinders. Integrate by parts at $X_i$. This proves the asserted cross formula, using $Z(u)=O(u)$ for the Taylor error.

Apply this calculation to $a_o$ and $F_o$. As the prediction loss for $b_o$ with one side is $Z-h$,
$$
 \begin{split}
 Z_2(u)&=2u E\|D F_o\|^2+o(u),\\
 Z_1(u)&=2u E\|D(a_o+m_o)\|^2+\tfrac14[e(u)-h(u)]+o(u).
 \end{split}
$$
Use Hilbert–Schmidt norms and $D m_o=E[D a_o\mid X]+\Sigma_{o,\cdot}$ from EX86 (1). Conditional independence of $D a_o,D c_o$ gives
$$
 E\|D F_o\|^2-2E\|D(a_o+m_o)\|^2+\mathcal A=2\mathcal S .
$$
Substitute into (5) to obtain the first line of (4). This keeps the prediction with **one** real half throughout.

### The sum of both directions

Write $S=\Delta Q/Q$ with the plane Laplacian and use
$$
 \log(Q_t/Q)=tS+\tfrac12 t^2 T+O_\beta(Vt^3),\qquad
           T=\Delta S+2F\cdot D S .
$$
Here the local expressions use the periodic seam. As in BC86 (5), inserting the polynomial in the log heat equation gives residual bounded by $C_\beta Vt^2$ by bounded incidence. Exponentiate upper and lower barriers with a cubic error and use positivity. Both $S,T$ are sums of bounded local terms. Local expectations under $R_t$ have spatial limits in the bulk, by convergence of conditional projections from growing display cubes for products of side tests. At $t\downarrow0$ these limits agree with the original law. Indeed for a side test its clean mean given $X$ can be approximated by a continuous plane cylinder, then by that cylinder on $Y$, and (708) identifies products at zero. Products with bounded continuous display tests and finite sums suffice by compactness. Thus $\Delta_t T/V$ tends to zero in this order.

Only $2a\cdot c$ in $S$ uses both sides. For an interior base, in the spatial limit its contribution to $\Delta_t S/V$ is twice the mean conditional variance given $Y$ of
$$
 z_o=E[a_o(Y,A)\mid X,Y]=m_o(X)+B\xi+O_{L^2}(t),
 \qquad B=E[D a_o\mid X]=D m_o-\Sigma_{o,\cdot}.
$$
Use the actual iid law at $X$ before averaging. The finite support coefficients of $B$ can be replaced by smooth cylinders on $Y$ up to arbitrarily small error in the squared norm of $B\xi$ divided by $t$. First approximate on $X$ using independence of $\xi$, then use fourth moments and smoothness, as in EX86 (5). The local noise calculation above, now with neither side observed, gives the variance as
$$
 \tfrac14 Z(t)+2t\big(E\|B\|^2-2E\langle B,Dm_o\rangle\big)+o(t)
                =2t\mathcal S+\tfrac14 e(t)+o(t).
$$
This proves the second line of (4), including the expansion
$$
                   \lim_L\Delta_t S/V=4t\mathcal S+e(t)/2+o(t).    \tag{6}
$$

## 3. Paying for the local part twice

Fix a grid side $l\ge8$ and take $k=l+1$. In each half hide disjoint blocks of links as in BC86 §2, at depths through $l$ with a two-base spatial rim, retaining the plane. Denote the two visible side grids by $G,G'$. Use only full blocks off the spatial seam in the finite box, revealing the other links. Conditional integration under $Q$ over the hidden variables factors by blocks and by sides, with the true local Gibbs rules. Write $g_i=E[a_i\mid X,G]$, $g'_i=E[c_i\mid X,G']$, using these rules, and put
$$
                   K=2\sum_i(a_i-g_i)\cdot(c_i-g'_i).
$$
At the display the same functions are evaluated on its coordinates. Conditional on the plane and the grids, $K$ is the part of $S$ left by subtracting the projections on each single hidden side and adding back the common mean. Set $U=E_Q[K^2\mid X,G,G']$. This is a sum of bounded local terms at fixed $l$, since contributions are independent centered block sums. The same projection holds in the infinite law for a sum over any finite set of links, using the infinite grids.

In infinite-volume notation let $\Sigma_G=\operatorname{Cov}(a\mid X,G)$ and $R=\operatorname{Cov}(g\mid X)$ so $E[\Sigma_G\mid X]=\Sigma-R$. Average over grid offsets within a cell, denoted by brackets, and set
$$
 \mathcal S_l=\left[\sum_j E\|(\Sigma-R)_{oj}\|^2\right].
$$
At fixed $l$ one may use all spatial sizes by dropping partial boundary blocks. The spatial average gives precisely the offset average. Then
$$
 \mathcal S_l\longrightarrow\mathcal S,\quad
 \lim_L E_{P_0}U/V=4\mathcal S_l,\qquad
 \lim_L\Delta_t K/V=4t\mathcal S_l+o_l(t).                         \tag{7}
$$
For the first assertion use BC86 (3), (6) with grid offsets averaged. The diagonal prediction gain tends to zero by (733) away from a vanishing relative rim. Trace comparison with $\Sigma$ and the square-summable row tails then give vanishing averaged squared row norm of $R$. For the second use the two conditionally independent grids given $X$ and the product of their conditional covariance matrices. For the third use the calculation of (6) with $a-g$ in place of $a$. Its conditional mean given $X$ is zero. Its mean derivative given $X$ equals $-(\Sigma-R)$ by differentiating that zero, or by the derivative formula for $g$ in EX86 (5). The local Taylor error now has no product with $m$. In particular the coefficient uses the square of the **average** of $\Sigma_G$ given $X$.

We specify a convention for expectations of extensive squares in the calculation below. Take the clean infinite law and the full grid. Sum over links based in $D$ using unwrapped interactions, with incomplete hidden blocks omitted in $K$. Then
$$
 V^{-1}E S^2\to d_0,\quad V^{-1}E SK=V^{-1}E K^2\to4\mathcal S_l .
$$
Indeed the second identity is orthogonal projection on both hidden sides. Equivalently condition on all grids and the plane and center both copies. This proves $d_0\ge4\mathcal S_l$ and hence $d_*\ge0$. These unwrapped squares evaluate **local** derivative averages by integration by parts. We never square a sum of periodic seam errors under the original marginal.

## 4. A tilted reference for the reverse divergence

Take $0\le v\le1$, $r=1-v$ and a real $w$ fixed for now. Tilt the initial $Q$ by $\exp(-wtK)$, dividing by its expectation conditional on the plane and both grids. Then heat the plane by duration $rt$, obtaining a probability $\widetilde Q$. The log ratio has the uniform expansion
$$
 \begin{split}
 \log(\widetilde Q/Q_t)={}&-t(v S+w K)\\
 &+t^2\left[\tfrac{r^2-1}2 T-rw(\Delta K+2F\cdot D K)
                       -\tfrac{w^2}2 U\right]+O_{l,w,\beta}(V t^3).  \tag{8}
 \end{split}
$$
Indeed the conditional normalizer is a product of finite block factors, each with zero first derivative and second log derivative $w^2$ times the block variance. All fixed orders of the plane derivatives of the log factors are locally bounded at fixed $l$ by compactness and positivity. Apply the same log heat comparison as above to this initial log density. The first heat derivative is $S-wt(\Delta K+2F\cdot D K)+O_l(Vt^2)$ and the second is $T+O_l(Vt)$, with constants allowed to depend on $w,\beta$. This gives (8) without expanding a volume-sized likelihood as a polynomial.

The divergence $D(R_t\Vert Q_t)$ dominates the $R_t$ expectation of (8). For the terms of degree two use their clean local expectations in the indicated order. In the linear terms use $E_{R_t}=E_{P_t}-\Delta_t$. For the first term on the right of this substitution the expectation of $S$ or $K$ at zero vanishes per volume, and the first heat coefficients are $d_0$ and $4\mathcal S_l$, respectively. To see this, Taylor-expand the heat of each local summand under the true law and integrate the plane Laplacian back onto the clean density in the unwrapped convention above. For $K$ leave a fixed additional rim for its plane derivatives. Likewise the clean expectations per volume of $T$ and $\Delta K+2F\cdot D K$ are $-d_0,-4\mathcal S_l$ since integration of $F\cdot D$ gives minus the integral of the Laplacian. All rim errors in these local averages vanish at fixed $l$.

Use (6), (7). The lower bound per volume is thus
$$
 vt(4t\mathcal S+e(t)/2)+4wt^2\mathcal S_l
 -\tfrac{t^2}2\{v^2 d_0+(2vw+w^2)4\mathcal S_l\}+o_l(t^2).
$$
Choose $w=1-v$. Subtract $vt e(t)/2$, divide by $t^2$, take the lower limit at zero and then increase $l$. By (3)–(5) the left side before this last limit is independent of the fixed positive strip depth in the expansion. This gives the reverse lower
$$
            2\mathcal S t^2+vt e(t)/2-v^2 d_*t^2/2+o_v(t^2)
$$
in the sense of (3)–(4). Substitution proves (1). There is no interchange of a grid growing with $t^{-1}$ and a Taylor remainder.

The subtraction $4\mathcal S$ is needed to retain the reverse cost after removing the local part of the prediction error. The dissipative term in (2) alone still admits $e(t)=a t$, $h(t)=b t$ for $0<b<a$ sufficiently small relative to the available constants when $d_*>0$. Such scalar profiles are not Wilson examples. This argument leaves open whether the excess or the remote gain actually has a nonzero linear part.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
