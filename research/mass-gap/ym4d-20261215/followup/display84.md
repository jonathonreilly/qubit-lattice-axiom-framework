# DP84. A uniform integrated degree tail for the actual Wilson prediction

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent check open.

## 1. Statement and endpoint loss

Use [TL84](tiles84.md) at any fixed $\beta>0$, the scaled starting-row heat $H_t$ with generator $\sum\Delta_i/\beta$ of [AR83](area83.md), and **only** the two exact labels $Y,Z$. Write $U=X(t)$, $p=m_Y-m$, and
$$
 F_t=E[p\mid U,Y,Z],\qquad J_*(t)=N^{-1}E|F_t|^2 .
$$
Project in the actual second norm onto [DG83](degree83.md) weight at most $L$ in $U$, with arbitrary coefficients in $Y,Z$. Write $\Pi_{L,t}$ for this projection. At every fixed $0<T<\infty$ uniformly in both sizes $s,d$ and $L\ge1$,
$$
 \boxed{\quad
 \int_0^T N^{-1}\|(1-\Pi_{L,t})F_t\|_2^2\,dt
        \le C_{\beta,T}\log^{-1/28}(2+L)=:a_L .\quad}               \tag{1}
$$
The approximations used below for $d\le\sqrt R$ can even be taken on disjoint spatial tiles of side at most $2\lceil L^{1/8}\rceil$ (per component, retaining all of $Y,Z$). This applies to the **prediction of the clean change**, including the term involving the opposite bridge. It does not replace the two scores by derivatives of heated amplitudes.

To quantify exactly what passing to zero costs here, put $e_L=N^{-1}\|(1-\Pi_{L,0})p\|_2^2$. For $0<t\le T$,
$$
 e_L-a_L/t\ \le\ J_*(0)-J_*(t)\
       \le\ e_L+(1-e^{-12Lt})J_*(0).                               \tag{2}
$$
Indeed $J_*$ is decreasing in the weak sense by the heat coupling. Any polynomial test at a displayed time pulls back by heat to a clean test at the same weight and no larger norm. Consequently the projected energy at any time is bounded above by the projected energy at zero. Integrate up to $t$ to give the left inequality. The inverse lift [DG83 (2)](degree83.md) on the whole row with $Y,Z$ gives the right one by testing against the lift of the clean projection, or bounded-coefficient approximants. Thus uniform vanishing of $e_L$ is equivalent to uniform continuity of this energy at zero, since $J_*(0)$ is uniformly bounded. At zero the full three-label two-arm tail per link is at most $4e_L$ by using the difference of the two approximants. A drop arbitrarily near zero is still possible **under the estimates**. In particular (1) does not prove that $e_L$ vanishes uniformly.

## 2. A spatial bound on the joint score

Take integers $4\le R$ and $M\ge 4R$. Make outer tiles $D_0$ of scale $M$ as in TL84 and partition each further into inner tiles $S$ of scale $R$. Subdivide integer side lengths by division with remainder, using a single interval for a short side. A tile denotes its starting links. If $d>\sqrt R$ use zero in (1), since [FL64 (1)](flow64.md) with $k=1$ and projection give
$$
               J_*(t)\le J_*(0)=j(0)/(2\beta)\le C_\beta R^{-1/4}.
$$
In the rest take $d\le\sqrt R$. Use $b=D\log T_0^B(X,Z)$ on the inner tiles. By TL84 (1), $E|m-b|^2/N\le C_\beta R^{-1/4}$.

At fixed $Y,Z$ let $\rho$ denote the density of $X$, $\rho_t=H_t\rho$ and $\rho_{t,D_0}$ its displayed marginal on an outer tile. The Markov decomposition gives $D\log\rho=m_Y+m$. The heat commutes with the invariant derivatives. Therefore
$$
 F_t=D\log\rho_t(U)-2E[m\mid U,Y,Z].                                \tag{3}
$$
For the first term set $w_{D_0}=D_{D_0}\log(\rho_t/\rho_{t,D_0})$. Then
$$
       \int_0^T E\sum_{D_0}|w_{D_0}(U)|^2\,dt\le C_\beta d N/M .    \tag{4}
$$
Indeed the initial relative entropy to the product of the marginals is at most the relative entropy to the outer-cut product law of $X$ given $Y,Z$, by the product divergence decomposition. Compare the entire circle at fixed pins and project. The number of deleted terms is at most $C d N/M$ and normalization costs at most the same log bound as the weights. The divergence to the product of the evolving marginals decreases at the rate in (4), by integrating the heat equation by parts in each entropy. Equivalently the marginal score is the conditional mean of its block of the full score, so the difference of squared norms is the squared difference. This proves (4), including when there is a single outer tile.

## 3. Recovering a local posterior from a displayed density

We need the prediction of $b$, which is local on the **clean** inner tiles. Fix $S\subset D_0$ and a scalar component $u$ of $b$ on $S$. Fix the labels and the displays off $S$. Let $P,Q$ be the two densities of clean $X_S$ conditioned on the labels and respectively all off-$S$ displays or only the displays on $D_0\setminus S$. Set $P_t=H_t^S P,\ Q_t=H_t^S Q$, with heat on $S$ only. These are the two corresponding displayed conditional densities on $S$. The densities $P,Q$ depend on $t$ through the data and conditioning rule. **No time differentiation of them** will be used.

Put $n=|S|\le C R^3$. All four densities lie between $\exp(\pm C_\beta n)$, by conditioning further on all other original links, counting incident plaquettes, then mixing and heating. With Haar second norms on $S$ put $z=\|P_t-Q_t\|_2$ and $z_0=\|P-Q\|_2$. We have
$$
        z^2 \le e^{C_\beta n}\int |(w_{D_0})_S|^2 P_t .            \tag{5}
$$
In fact the ratio has mean one under $Q_t$. Use the minimizing constant in that weighted variance, test with the Haar mean, use the Haar Poincaré inequality (first nonconstant sphere eigenvalue three, also on a product by expansion), and differentiate the ratio. Its scaled log gradient on $S$ is exactly $(w_{D_0})_S$. The density comparisons absorb the changes of weights.

By [AP84 (4)](approx84.md) there is a polynomial $h$ on $S$ with
$$
 \|u-h\|_\infty\le R^{-1},\qquad \|h\|_\infty\le C_\beta,\qquad
           \text{weight}(h)\le K=C_\beta R^6\log^2(2R).
$$
There is a dimension-free spectral estimate in Haar norm,
$$
          \|H_t^S[h(P-Q)]\|_2\le C_\beta e^{2TK} z^{1/3} z_0^{2/3}.   \tag{6}
$$
To see it, use product sphere harmonics and call $\sum_i j_i(j_i+2)/\beta$ the energy at multidegree $j$. Multiplication by a polynomial term of degrees $k_i$ only connects indices $j,j'$ with $|j_i-j'_i|\le k_i$. The upper degree bound follows from polynomial multiplication on each sphere and the reverse by interchanging input and output in the integral. Thus for an output of energy at most $A$, input above $2A+2K$ cannot contribute, by $(x+y)(x+y+2)\le2x(x+2)+2y(y+2)$. The low output norm is bounded by $C_\beta e^{2t(A+K)}z$ by inverting the heat on the retained input. The high output norm is bounded by $C_\beta e^{-tA}z_0$. Take $tA=\frac13\log(z_0/z)$, using injectivity of heat if $z=0$ and direct multiplication at $t=0$.

The two posterior means using $h$ are $H_t^S(hP)/P_t$ and $H_t^S(hQ)/Q_t$ by heat symmetry. Subtract, keeping the second ratio bounded by $\|h\|_\infty$. Use (6), $z\le z_0\le 2e^{C_\beta n}$, and the lower density bound. Returning to $u$ gives
$$
 \int |E[u\mid U,Y,Z]-E[u\mid U_{D_0},Y,Z]|^2 P_t
       \le C R^{-2}+\exp[C_{\beta,T}(K+n)]z^{2/3}.                 \tag{7}
$$
The integral is in the remaining displayed coordinates $U_S$. This comparison would be unjustified by a direct replacement of clean densities by displayed ones.

## 4. Averaging and the degree budget

Integrate (7) and average over components per starting link. Each inner tile appears at most $3n$ times. By (5), (4) and concavity of the cube root the result is bounded by
$$
 C_T R^{-2}+\exp[C_{\beta,T} R^6\log^2(2R)](R^3 d/M)^{1/3}.          \tag{8}
$$
The first term of (3) is now approximated by outer marginal scores via (4). Replace $m$ in the second term by $b$ by conditional contraction, then use (8). Both local functions remaining on each outer tile have uniform polynomial approximation error $C_\beta\exp(-c_\beta\sqrt L/M^3)$ at weight $L$ by AP84 §2. For the posterior use its rotation-integral expression, with the clean Wilson weight and insertion $u$ on the rotated inner tile. This insertion is itself a bounded analytic ratio on the same tube after reducing its radius by a fixed factor. Rotations preserve real norms and bound complex perturbations by a constant times the sum of the angle increments, so the denominator argument there applies to both ratios. The labels are frozen throughout.

Take $M=\lceil L^{1/8}\rceil$, $R=\lfloor\log^{1/7}(2+L)\rfloor$ for sufficiently large $L$. Then $R^6\log^2(2R)=o(\log L)$ and $d\le\sqrt R$ in the nonzero construction. The errors from (4), (8) and polynomial approximation are $O_{\beta,T}(R^{-1/4})$ or smaller. The same bound holds for the projected error of $m$ and for the long-period case above. Adjust constants on the bounded remaining range using zero. This proves (1). The factor $1/t$ in (2) prevents this argument from controlling the clean endpoint by taking $t$ down to zero first.
