# EH85. An all-period bound and escape of the heat integral on true tori

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent review.

Use [CI62](circle62.md) at any $\beta\ge1$, $s$ even at least eight, $d\ge2$, $B=2d$, $N=3s^3$. Write $\tau=h/\beta$ for the ordinary heat time, $H=\min(h,\beta)$. With absolute constants, for the **actual Wilson law**
$$
 \boxed{\begin{aligned}
  j(h/\beta)/\beta &\le C\frac{1+\log(1+H)}{1+h},\\
  0\le L(0)-L(h/\beta)&\le C N\log(1+H).
 \end{aligned}}                                                     \tag{1}
$$
In particular the first estimate avoids the $\log\beta$ loss of CI62 (2) on bounded scaled intervals. The second estimate has just one logarithm even when the interval grows.

**Counterexample to dropping the size condition.** For fixed $d$ take $s\to\infty$ with $s^3=o(\log\beta)$. By [WT85](winding85.md), $L(0)\sim\tfrac32\log\beta$. For every $h$ with $s^3\log(1+h)=o(\log\beta)$, even if $h\to\infty$, (1) gives
$$
                  L(h/\beta)/L(0)\longrightarrow1.                 \tag{2}
$$
Thus arbitrarily little of the total integral lies in this window. For instance take $\beta=\exp(s^6)$ and $h=\exp(s)$. This is a different limit from QU85. There is also a growing-period example by the same argument whenever $d\,s^3\log(2s)=o(\log\beta)$, using WT85 with the indicated error. In the preceding example take $d=s$. Then $h/d\to\infty$ yet (2) holds, so [GW85](growing85.md)'s capture conclusion would fail without a size restriction. Neither example reverses the physical exponential criterion in FR62.

## 1. A comparison averaged on the other circle

Put $K=T^d$ with symmetric positive semidefinite physical transfer $T$. On a **pair** of rows let $x$ have the adjacent-pin marginal of the long circle,
$$
             \mu(dx)= K(x_0,x_1)T^{3d}(x_1,x_0)\,dx/Z_{4d}.
$$
For any random pair of rotations independent of the sampled rows and acting by left multiplication on the links (the two rotations may be correlated with each other),
$$
                        E_\mu[K(g x)/K(x)]\le1 .                   \tag{3}
$$
Indeed for fixed rotations the integral in the numerator is a trace of $T^{3d}$ paired with $T^d$ between two Haar unitaries. Schatten Hölder at $4/3,4$ gives the bound $Z_{4d}$, by positivity. Equivalently in the eigenbasis bound each product of two unitary entries by the mean of their squared moduli and use $\lambda_i^{3d}\lambda_j^d\le(3\lambda_i^{4d}+\lambda_j^{4d})/4$. This uses only the long adjacent marginal.

Use product geodesic distance $D$ and set $r^2=(1+H)/\beta$. For a small absolute $a>0$ average $K$ against the product density proportional to $\exp[-a D(x,w)^2/r^2]$ in $w$, calling the result $\bar K(x)$. The logarithm of $K$ has covariant Hessian at least $-C\beta I$ because at fixed hidden links the two-end action has that lower bound for the log weight by bounded incidence, and mixing adds a positive covariance. Thus
$$
 K(v)\le \bar K(x)\exp\{C_a N[1+\log(1+H)]+2a D(x,v)^2/r^2\}.         \tag{4}
$$
Indeed integrate over the product of balls of radius $\beta^{-1/2}$ around $v$. The uniform mean of $\log K$ there is at least $\log K(v)-C N$ by cancellation of the linear term in normal coordinates. Each ball has mass at least $c\beta^{-3/2}$, and the density normalizer per link is at most $C_a r^3$. Use $D(x,w)^2\le2D(x,v)^2+2D(v,w)^2$ and Jensen.

From here use four rows and write $P_0(x)=K(x_0,x_1)^2 K(x_2,x_3)^2/Z_B^2$, and $\bar P(x)$ with both kernels replaced by $\bar K$, with the **same** denominator. Thus $\bar P$ need not integrate to one. By (3) and Jensen,
$$
                 E_{U_0}\log[\bar P(X)/P_0(X)]\le0 .               \tag{5}
$$
Uppercase $X$ now denotes the four clean pins together, $Y$ their heat displays. We use the actual long joint law when taking expectations in the next estimates.

## 2. Two bounds about a common centre

Let $P_\tau$ be the heat of $P_0$ and $k_\tau$ the product heat kernel. Uniformly for all $x,y$,
$$
 \begin{aligned}
 \log P_\tau(y)&\le\log\bar P(x)+C_a N[1+\log(1+H)]
                                 +8aD(x,y)^2/r^2,\\
 \log P_\tau(y)&\ge\log P_0(x)-C N[1+\log(1+H)]-C D(x,y)^2/\tau .
 \end{aligned}                                                     \tag{6}
$$
These formulas use $\tau>0$. In the first inequality one may even replace $P_\tau(y)$ by
$$
 \int P_0(v)k_\tau(v,y)
            \exp[c\tau|\nabla_y\log k_\tau(v,y)|^2]\,dv             \tag{7}
$$
for an absolute $c>0$.

For the upper, insert (4) twice, square, and split the distance via $y$. Under $k_\tau(y,v)dv$ the exponential of $16a D(v,y)^2/r^2$ costs at most $e^{C N}$ by the Gaussian tail per link from [QL85 §1](lower85.md) for $\tau\le1$ and compactness for $\tau>1$. Indeed $r^2\ge\min(\tau,1)$. The kernel score in (7) has per-link exponential moment with coefficient $2c\tau$ by the Brownian projection of [FP85 §1](force85.md), in unscaled time. For a fixed terminal point the norm of the terminal score equals that of the initial score by radial symmetry. Apply Cauchy–Schwarz and take $a,c$ small enough.

For the lower, the one-link density is bounded below by
$$
    c_0\min(\tau,1)^{-3/2}\exp[-C_0 D(v,y)^2/\tau].
$$
For small $\tau$ and distance at most $2$ this follows from the image formula in QL85 §1, with the central term dominant. For arbitrary distance split the time in half and integrate over a ball of radius $\sqrt\tau$ around a geodesic midpoint. For $\tau$ bounded below, propagate the positive minimum at a fixed small time by the semigroup. Integrate the product lower over balls of radius $\min(\beta^{-1/2},\sqrt\tau)$ around $x$. Use the average log bound as for (4) on the original $P_0$. The ball masses times the kernel prefactors cost at most $C N[1+\log(1+H)]$ in negative logarithm. This proves (6).

## 3. The two scores and the integrated loss

Write $A=1+\log(1+H)$. Under the long joint law $E D(X,Y)^2\le C N\min(\tau,1)$ by the coordinate heat expectation or the chord identity. From (5)–(7), conditional Jensen on the actual paired posterior gives
$$
              \tau E_{U_\tau}|\nabla\log P_\tau|^2\le C N A .
$$
The same bound for $U_\tau$ with $A$ replaced by one follows immediately by the Brownian projection. This proves the first line of (1) for $h\ge1$.

For $0<h\le1$, $\log P_\tau$ has Hessian at least $-C_0\beta I$ because it mixes isometric rotations of $P_0$. Starting at $y$ follow the geodesic for initial vector $\nabla\log P_\tau(y)/(K_0\beta)$ to time one, with $K_0$ a sufficiently large absolute constant. The gain in log density is at least $|\nabla\log P_\tau(y)|^2/(2K_0\beta)$. Use the upper of (6) at that endpoint and the lower at $y$. In the upper distance square, the gradient contribution is at most $16a|\nabla\log P_\tau(y)|^2/(K_0^2\beta)$ since $r^2\ge1/\beta$. Absorb it, then average using (5). This gives $E_{U_\tau}|\nabla\log P_\tau|^2\le C N\beta$. For the long score use heat contraction and the initial face moments as in CT85. The same geodesic argument at $\tau=0$ uses (4) directly or take continuity at finite sizes. Apply the squared difference bound and CI62 symmetry.

For the second line of (1), $h\le1$ follows by integration. For $h\ge1$ write the loss as
$$
 E[\log U_0(X)-\log U_\tau(Y)]
                   +E[\log P_\tau(Y)-\log P_0(X)].
$$
The second expectation is at most $C N A$ by (5) and the first inequality of (6). The first expectation is the ordinary entropy gain. Its derivative in ordinary time is the long displayed Fisher information, bounded by $C N\min(\beta,1/\tau)$ as above. This gives $C N A$ up to time one. Thereafter the additional entropy gain is at most $C N$ by the bounded one-link heat kernel at time one and the entropy maximum of product Haar. This proves (1). No factor from the total number of intervening time rows was paid.
