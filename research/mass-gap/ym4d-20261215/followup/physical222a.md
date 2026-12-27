# PS222a. Averaging only the second Wilson arm

27 December 2026 UTC. Working extension of [PS222 (12)](physical222.md), with exactly the same premises. In its notation,
$$
 \liminf_{s\to\infty}s^{-3} i_{s,u}(\nu_{\rm Gibbs})
          \ge c\beta^{-2} R^{-13}e^{-Cu/R},\qquad u\ge1 .            \tag{1}
$$
The improvement by four powers comes from the variance in a spacetime box. The two-arm entropy calculation needs disjoint spatial supports only on the first arm.

First, write $C_B(x)$ for the stationary covariance of the centered twelve-face magnetic scalar of PS222, $x$ a spacetime displacement. For $4\le l=\|x\|_\infty\le R$,
$$
 C_B(x)=C_{{\rm G},B}(x)+O(l^{-4}R^{-4}+R^{-8}),\qquad
             |C_{{\rm G},B}(x)|\le C l^{-8}.                       \tag{2}
$$
Indeed use a maximizing coordinate first on the PS222 tree. The proofs of PS222 (8)–(11) and the centered length calculation use only separation in this coordinate, all transverse positions in a fixed multiple of $R$, and bounded incidence shifts. They allow any face orientations. The magnetic sublist is unchanged, even if that coordinate is spatial. No permutation symmetry of the Gibbs law is needed. At smaller displacements use the single-face moment bound. Consequently $\sum_{\|x\|_\infty\le R}|C_B(x)|\le C$ by shell counting, since $R^{-4}\log(2R)$ is bounded.

For $\|y\|_\infty\le\eta t$, $y$ spatial and $t\to\infty$, one has
$$
         t^8 C_{{\rm G},B}(te_0+y)=a_B+O(\eta)+o(1).
$$
In the positive-time spatial pole integral of [PS221 §6](matching221.md) the extra phase differs from one by at most $C\eta |p'|$ after the change $p'=tk$, integrable against the stated bound $C|p'|e^{-c|p'|}$ for the rescaled free pair. Apply it before squaring the pairs. This also gives uniformity for the finitely many incident shifts.

Take $d=\lfloor c_0R\rfloor$ with $c_0$ sufficiently small that $5d\le R$. Let $v$ be uniform probability on a spatial cube of side $\lfloor\eta d\rfloor$ with small fixed $\eta>0$. Put $w=v*\check v$, where $\check v(j)=v(-j)$. On the two arms of [QL221 (6)](likelihood221.md) of width $2d$ use
$$
 X_i=h_{B,i}(0)-h_{B,i}(-d),\qquad
 Y_i=\sum_j w(j)d^{-1}\sum_{a=0}^{d-1}
       [h_{B,i+j}(u+a)-h_{B,i+j}(u+a+d)].
$$
The coefficients of the second reading have absolute sum at most two, supremum $O(R^{-4})$ and support diameter at most $R$. Thus (2) gives $E Y_i^2\le CR^{-4}$, by summing first against one coefficient array.

For $G=\sum_j v(j)h_{B,j}$ the cross expectation $S(u)=E X_iY_i$ equals
$$
   \int_{[0,1]} z^u(1-z^d)^2
       \left(d^{-1}\sum_{a=0}^{d-1} z^a\right)\,d\nu_G(z)
$$
by translation invariance and the single-row spectral measure of $G$. In particular this removes all invariant mass. At $u=d,2d$, the lower and upper bounds $S(u)\asymp d^{-8}$ follow from (2) and the off-axis free estimate. The leading coefficient after scaling by $d^8$ is the average of $a_B[r^{-8}-2(r+1)^{-8}+(r+2)^{-8}]$ at $r=(u+a)/d\in[1,3]$, with a strictly positive minimum by strict convexity. The uniform error is $O(\eta+c_0^4+c_0^8)+o(1)$, so choose $\eta,c_0$ sufficiently small before increasing $\beta$. Log convexity and monotonicity give $S(u)\ge c R^{-8}e^{-C u/R}$ for all positive integer $u$.

Use $N\asymp s^3$ interior sites with disjoint supports of $X_i$ on every row and a $2d$ margin at the spatial boundary. The lists underlying the $Y_i$ can overlap freely. For every fixed second arm, apply the compensated exponential test in [PS221c, quantitative consequence](matching221_gibbs.md) on the first arm. Its extra $d$ empty steps cost at most one in operator norm with the same unit $\sqrt p$ ends. The second arm has mass at most one. The entropy inequality gives for all real $\lambda$
$$
 \lambda N S(u)\le i_{s,u}+C_\beta(u+4d)s^2
                +C\lambda^2\beta^2 d N R^{-4}.
$$
Optimize and take $s\to\infty$ first at each fixed $\beta,u$ to obtain (1). This argument uses no infinite-row Markov property. It improves the prefactor and leaves the physical-rate question open. No separate numerical or independent check.

The two magnetic returns also give [DI222 (6)](decrease222.md) with $l=R=\lfloor\beta^{1/6}\rfloor$ throughout. That argument needs the two returns, positivity, and the unscaled row difference estimate, all in the same law. Its conclusion is
$$
   \min_\nu\delta_u(\nu)\ge c\beta^{-16}R^{-56}e^{-Cu/R}.
$$
This extension concerns the new one-step decrease. The four-power gain of (1) is for the full two-row information only.

A separate algebraic check of PS222 (6) uses $G$ Gaussian with covariance $P$. At first order in a formal variable $s$, weight by $1+s\sum_w G_w^4/24$ and use slots $G_i-sG_i^3/6$. In the expected Wick product of four slots all surviving contractions of the added quartic use the four external slots, giving the bulk term of (6). A differentiated slot uses the other three, giving its negative product. The $4!$ and $3!$ cancel the two denominators. Use a finite summation first, then absolute convergence. This is a check of the coefficient only. The Wilson justification is the pair of differential equations in PS222 §3.

The first draft of the finite contact diagnostic encoded one source with one too few powers of the integer projection denominator. The corrected code scales that source by its square. With the corrected code the two-cube tests gave zero errors, versus 2662 and 1331 on deleting the leg or bulk terms. The derivation did not depend on this script. No independent standing.
