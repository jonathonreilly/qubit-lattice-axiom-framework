# CW158i. The power-four window for the Wilson pressure and counts

22 December 2026 UTC. OpenAI Codex. Working proof using [BG158i](gauge158i.md), [CT158i](torus158i.md), [WS158i](spectrum158i.md) and [BR158i](ratios158i.md). No independent verification.

## 1. Improvement

All conclusions of CT (1), WS and BR hold with **four in place of eight in the powers of the side or inverse spacing in their coupling hypotheses**. In particular for fixed $\epsilon,d>0$,
$$
 \beta\to\infty,\quad \beta\ge N^{4+\epsilon},\quad R\le(\log\beta)^d
 \quad\Longrightarrow\quad
 P(n)=(1+o(1))\,c_\beta^{3(V-1)}V^{3/2}D^{-3}
                      \frac{\log\beta}{8\pi^2\beta^3}.               \tag{1}
$$
The log powers may be arbitrarily large but fixed. There is still no estimate of the required size when $\beta$ is logarithmic in the side. The following proof treats a quartic remainder by size and a cubic by its cancellations.

Put $J=\log\beta$, $\lambda=\sqrt\beta$, $H=N^2\sqrt J$. Use $P_0$ for polynomial losses in $1+J$ with fixed powers. Thus $P_0 H/\lambda=o(1)$ for any such losses. By the cap bound of CT §2 we may discard $\|F\|_2>K H/\lambda$ with relative error $o(1)$. Apply BG with this cutoff. We may bound above by integration on the enlarged region of BG and below by its smaller angle region, multiplying each by 16. Use common rectangular cutoffs in $\|F(q)\|_2,\|dY\|_2$, each at a sufficiently large polynomial times $H/\lambda$, so the upper integral covers the good fields and the lower one is injective including the signs. Fix a background in this range and put
$$
 T=\lambda\|F(q)\|_2,\qquad W=\lambda Y,\qquad
 \xi=(L_q^*L_q|_S)^{1/2}W ,
$$
where the Gram map is compressed to $S$. The lower bound of CT §2 holds by (4) there and the commuting approximation. Thus $|\xi|\asymp\|dW\|_2$ up to polynomial factors. We integrate fluctuations relative to standard Gaussian $\xi$. Write $\mathcal D$ for their cutoff. It lies in $|\xi|\le P_0 H$ and has Gaussian probability $1-o(1)$ uniformly, by enlarging its polynomial, since the dimension is $9(V-1)$. On it $\|W\|_4\le P_0 H$ by BG (2).

## 2. Determinants and action

In CT (6) the exact volume remains applicable. We improve (7) to
$$
       |\log(j(a,Y)/j(a,0))|\le P_0\|Y\|_2^2 .                       \tag{2}
$$
Normalize the vertex columns by the inverse absolute gradient as in CT. The operator change is at most $P_0\|Y\|_4=o(1)$: for a normalized vertex input, its unnormalized potential has fourth norm at most $P_0$ by the order minus one kernel of BG §2 applied to its gradient. Multiply it by the pointwise adjoint change and use Hölder. Other columns use $\|Y\|_\infty\le\|Y\|_4$. The squared Hilbert–Schmidt norm of the change is at most $P_0\|Y\|_2^2$, since the sum of squared entries at any site of the potential map is bounded by $C V^{-1}\sum_{p\ne0}|u|^{-2}$. The constant and $S$ columns have bounded squared row norms as well. These bounds prove nonsingularity and control terms of degree at least two in the log determinant series after multiplication by the bounded inverse. The trace of the linearization in $Y$ vanishes by translation invariance and the zero mean of $Y$. For the remaining part of the first trace, each link row of the change after subtracting its linearization has Euclidean norm at most $P_0 |Y_i(x)|^2$ by the same row bound and the pointwise Taylor remainder. Contract with the inverse column and sum. This proves (2).

For CT (9) keep the sharper dependence from (4) there,
$$
          |\log K(a)-\log K(a^c)|\le P_0 N^2 T/\lambda .             \tag{3}
$$
We will absorb this into a small change of the constant-mode weight. A uniform $o(1)$ substitution for the whole energy cutoff in (3) would be unjustified.

Let $B_q$ be the quadratic Taylor coefficient of $F(e^Y q)$, including the factor $1/2$. In
$$
 \tfrac12\|\lambda F(e^{W/\lambda}q)\|_2^2
  =\tfrac12 T^2+\tfrac12|\xi|^2+C_q(\xi)+\mathcal R,\qquad
 C_q(\xi)=\lambda^{-1}\langle L_qW,B_q(W,W)\rangle ,
$$
one has on $\mathcal D$
$$
        |\mathcal R|\le C\left(
              T\|W\|_4^2/\lambda+\|W\|_4^4/\lambda^2\right).         \tag{4}
$$
Indeed the linear cross with the constant vanishes. The constant paired with the full nonlinear remainder uses its $\ell^2$ bound by $C\|W\|_4^2/\lambda$. After the cubic the other terms have at least four factors at the links of a face, with extra powers of $W/\lambda$ uniformly small. Use the bounded number of occurrences and Hölder on those four factors. This also follows by expanding the scalar squared norm after removing the constant.

## 3. Gaussian cancellation on the full cutoff

We give the concentration argument to specify the dimension dependence. For standard Gaussian $g$ and differentiable $f$ with the expectations below finite,
$$
 \mathbb E e^{v(f(g)-\mathbb E f)}
              \le \mathbb E e^{(\pi^2/8)v^2|\nabla f(g)|^2}.         \tag{5}
$$
Take an independent copy, apply Jensen to the subtracted mean and integrate the derivative along $g\cos u+g'\sin u$, $0\le u\le\pi/2$. Use Jensen for the normalized angular integral. At each angle the velocity is an independent standard Gaussian, giving (5) after conditioning. Lipschitz functions follow by smoothing, or by applying the argument at almost every point. In particular a Lipschitz function of constant $l$ has tail above its mean at most $\exp(-c x^2/l^2)$ at excess $x$ by optimizing $v$.

Set $U=\|W\|_4$. Each component has variance $\le P_0$ by the Fourier inverse bound of CT §4. Thus $\mathbb E U\le P_0 N$. Also $U$ is $P_0$-Lipschitz by BG (2) and the lower symbol bound. For any fixed polynomial $P_0$ and fixed $k>0$,
$$
        \mathbb E[1_{\mathcal D}\exp(k P_0 U^4/\lambda^2)]
                        =1+o(1).                                    \tag{6}
$$
Indeed below twice a polynomial upper on the mean the exponent is $O(P_0' N^4/\beta)=o(1)$. Above that threshold, enlarged by a factor $J$, the tail in (5) dominates: up to $U\le P_0' H$, the exponent is at most $P_0'' H^2 U^2/\lambda^2$, whose coefficient is smaller than any inverse log power. Integrating the tail proves (6), including the enlarged low range. The same holds for $P_0\|W\|_2^2/\lambda^2$ since $\|W\|_2^2\le C N^2 U^2$.

For the cubic, the symmetric trilinear form of $C_q$ has operator norm at most $P_0/\lambda$ by $\|L_qW\|_2=|\xi|$ and BG (2) on the other two inputs. Its Hilbert–Schmidt norm is at most $P_0 N^2/\lambda$. Indeed in normalized Fourier coordinates the three frequencies sum to zero by translation invariance. The factor $L_q W$ costs at most one and the other two at most $P_0/|u|$ per input. The product and sum over sites supply $V^{-1/2}$. Thus the squared norm is bounded by
$$
            \frac{P_0}{\lambda^2 V}
                  \left(\sum_{p\ne0}|u(p)|^{-2}\right)^2
                     \le P_0' N^4/\lambda^2 .
$$
Symmetrizing does not increase the norm. Shifts in the local products give only phases. Contraction of two slots is a translation-invariant linear form on a space with no zero mode, hence zero. Gaussian fourth moments therefore give $\mathbb E|\nabla C_q|^2\le C P_0 N^4/\lambda^2$ (the two cross pairings for the quadratic derivative).

Choose $M=P_0 H$ containing $\mathcal D$ in $|\xi|\le M$ with $M\ge H$. Multiply $C_q$ by a smooth radial cutoff one through $M$ and zero from $2M$, with first two derivative bounds $C/M,C/M^2$. Call the result $f$. It is odd. The operator bound on the trilinear form gives $\|\nabla^2 f\|\le P_0' M/\lambda$ everywhere by the product rule. Also $\mathbb E|\nabla f|^2=o(1)$ by the last paragraph, since the extra cutoff derivative is bounded by $P_0' M^2/\lambda$ on a set of probability $\le\exp(-cM^2)$ by the Gaussian squared-norm moment generating function for large $J$. Apply (5) first to $|\nabla f|$, which has vanishing mean and Lipschitz constant. Its squared exponential moment at each fixed coefficient tends to one by the resulting Gaussian tail. Apply (5) again to $f$ and $-f$. We obtain
$$
 \mathbb E e^{v f}=1+o(1),\qquad
 \mathbb E[1_{\mathcal D}|e^{-C_q}-1|^2]=o(1)                        \tag{7}
$$
for every fixed real $v$, using the cases $v=-1,-2$ for the last assertion. All bounds are uniform over the background range. Oddness alone would not give (7).

## 4. Completing the integral

Use Young's inequality in (3) and (4) to bound their terms involving $T$ by
$$
     C J^{-1}T^2+P_0(N^4+U^4)/\lambda^2.
$$
In the joint density relative to the CT Gaussian with $K(a)$ replaced by $K(a^c)$, the correction other than $e^{-C_q}$ is therefore between $e^{\pm(C T^2/J+B)}$ in the sense of lower and upper signs, with $B\ge0$ satisfying $\mathbb E[1_{\mathcal D}e^{k B}]=1+o(1)$ for every fixed $k>0$ by (2), (6). Cauchy–Schwarz and (7) squeeze the fluctuation integral between $(1+o(1))e^{\pm C T^2/J}$ times its indicated Gaussian factor. This only changes the coefficient of $Q=T^2/2$ in CT §5 to $1+O(J^{-1})$. Dilating $x$ by the fourth root of that coefficient changes the integral by a relative $1+o(1)$ using CT (12), with the same inner radius and curvature deletion argument. On the inner box $K(a^c)=1+o(1)$ by CT (10), and elsewhere it is uniformly bounded by WS (1). This proves (1). The Perron bracket in WS uses only fixed extra log powers and a reduction of $\epsilon$ to $\epsilon/2$, so all the stated consequences follow.

A useful measure statement follows as well. Up to total variation $o(1)$ after pushing to links, one may sample independent uniform signs, pinned Haar gauges and the following joint distribution. Take $x$ with density proportional to $e^{-Q(x)}$ on $\max |x_i|\le\beta^{1/4}e^{-\sqrt J}$, recover $a$ by CT §5 using the small arcs, and conditionally take standard Gaussian $\xi$ as above. One may discard backgrounds above the curvature cutoff first to define the inverse. Indeed this inner part exhausts the mass by the upper and lower integrations. On bounded $T$, (2)–(7) bound the expected absolute difference of the density correction from one by $o(1)$ there, including the sinc change of variables of CT §5. For large $T$ the integrated tail is uniformly small using $e^{-Q/2}$ and CT (12). The inner charts for all signs are disjoint on the fluctuation cutoff by BG §5 and the Gaussian mass outside it vanishes. This proves the assertion also for uniformly bounded tests varying with the lattice.
