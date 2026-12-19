# PC96. The leading probe integral above and below a supercritical endpoint

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument, independent verification open.

Take the actual ordinary SU(2) torus of [DT96](detours96.md) in its joint weak-coupling window. Thus $V=s^3$, $S=V/d^3$, period $4d$, $\beta,d\to\infty$, $d^4\beta^{-1/3}\log^{2/3}(2\beta)\to0$, and even side $s\ge C\beta^{4/3}\log^5(2\beta)$ or space first. Use $X=X_0$, $A$ the incident step, $R=(X_d,X_{-d})$, $U_h=\sqrt h X+N$ and independent forward reveals $M_q$ of the transported links $y_e$ from [RP95](sparse95.md). Let
$$
  F(t)=\frac3{2\pi^2}\int_0^\infty x^2\log
             \frac{\coth(2x)+4tx}{\tanh x+4tx}\,dx,\qquad
  c_*=F(0)=9\pi^2/1024,\quad F(\infty)=0 .
$$
Fix **any** $q_0>p_c^{\rm bond}(\mathbb Z^3)$, at most one. Uniformly for $q_0\le q\le1$ and $0\le h\le\infty$, with the endpoints interpreted by limits,
$$
 \boxed{\begin{aligned}
 I(R;M_q)/S &=c_*+o(1),\\
 \frac1S\int_0^q \sum_e I(R;y_e\mid U_h,M_v^{(-e)})\,dv
                          &= c_*-F(\beta/(2hd))+o(1),\\
 \frac1S\int_q^1 \sum_e I(R;y_e\mid U_h,M_v^{(-e)})\,dv
                          &=o(1).
 \end{aligned}}                                                    \tag{1}
$$
In the integrands $M_v^{(-e)}$ has no reading at $e$. Thus for any fixed $h>0$ the missing interval of RP95 (4) has a **strictly positive leading coefficient** on this window. Already the portion up to any fixed supercritical probability carries the whole leading term. This rules out a uniform $o(V/d^3)$ there and also a uniform upper of order the SP95 budget, which is $O(V/d^4)$ there. It does not determine the distribution of that mass **within** the lower interval. There is no assertion of a transition at $p_c$. Neither this result nor its lower bound pertains to arbitrarily long periods at a single fixed coupling.

## 1. A noisy test for the part retained by the mask

The joint law of $(M_q,R)$ equals that of the same mask on the **raw** $X_1$ and $R$. Indeed at fixed transported row and $R$ a gauge change at row one changes the intervening temporal links by arbitrary independent right multiplications, so those links are independent product Haar. Undoing the transport applies an independent vertex gauge. The transported row is itself vertex-gauge invariant jointly with $R$ by changes at time zero. This argument is only needed with $U_h$ absent.

Use $B,E,K,\Pi_E,a^j$ of DT96 and retain the large-tile root temporal links $H$ temporarily as in [SI94 §2](signed94.md). Write $O_0$ for the tilewise adjoint rotations on the first step in [TP65 (4)](pressure65.md). For independent standard normal $Z$ on $E$ and fixed $\xi>0$ use the auxiliary test
$$
             W=\Pi_E a^0/\sqrt d+\sqrt\xi\, Z .
$$
The estimator $O_0 T(M,J_1)$ of DT96 for the raw sample at $q_0$ also estimates the **clean mean** of this test with squared cost at most $C_{B_0} S/K^2+o(S)$. Indeed $\Pi_E(a^0-O_0 a^1)$ is a projection of the linear mixed faces since the temporal gradient cancels and the projections commute with $O_0$. By the face covariance bound and entropy comparison in DT96 §4 its squared cost after division by $\sqrt d$ is $O(\dim B/d)+o(S)/d$. Use the squared triangle inequality.

By conditioning on $H$ and using the chain rule,
$$
 \begin{split}
 I(R;M) \ge I(R;W\mid H)
   -I(R;W\mid H,M,J_1)-\log|\operatorname{range}J_1|-I(H;R,M).
 \end{split}                                                       \tag{2}
$$
The second term is at most the estimation cost divided by $2\xi$, by comparison with a Gaussian of the estimated mean and covariance $\xi I$ given $(H,M,J_1)$. In detail, include all clean variables and the mask in the first information argument and drop the divergence of the output marginal from the comparison distribution. The last term is at most $I(H;\text{all clean spatial rows})=o(S)$ by [AC66 (3)](arc66.md) as used in SI94. The independent mask does not increase this charge. The joint law in (2) uses the raw masked row throughout. In particular no independence of $H$ and the intervening transport conditional on a noisy observation is invoked.

## 2. Information in the compressed test

Under the CB66 Gaussian comparison given $H$, the marginal and $R$-conditional covariance matrices on $B$ of $a^0/\sqrt d$ are the transverse matrices with eigenvalues $c_\phi/d,v/d$ of SI94 §1 in their common basis:
$$
 c_\phi=\frac{1}{2\sinh\omega}
        \frac{1-e^{-8d\omega}}{|1-e^{-4d\omega+i\phi}|^2},\qquad
 v=\frac{\tanh(d\omega)}{2\sinh\omega}.
$$
Throughout the fixed band these are bounded above and away from zero uniformly in twists. Use the exact clean comparison coordinates of $R$ as in SI94. For $W$ compress both matrices to $E$ and add $\xi I$. The information at fixed $H$ is half the difference of the two log determinants. For $0<\xi\le1$ this loses at most
$$
             C_{b,B_0}(\xi\dim B+\dim B-\dim E)
$$
from the clean full band. Adding noise costs at most a constant times $\xi$ per mode by the spectral bounds. For compression, the determinant ratio for each matrix separately is the determinant of its Schur complement on the orthogonal complement of $E$ in $B$. The same spectral bounds apply by inversion and compression. No invariance of $E$ under frequency multipliers is required.

This comparison computes the true conditional information to $o(S)$ in the following sense. Attach $W$ by the same map of the clean coordinates and independent noise, so the full divergence stays $o(S)$. For the comparison log ratio of the joint to the product given $H$, the centered log moment at $|z|\le1/2$ is at most $C z^2\dim B$, uniformly in $H$. Whiten the two groups and diagonalize the cross covariance by singular values. Each correlated real pair of correlation $\rho$ contributes $-\tfrac12\log(1-z^2\rho^2)$ as in [FP94 §3](profiles94.md). Unused independent coordinates cancel. The entropy inequality at both signs and then $z\downarrow0$ therefore replace the true expectation by the comparison conditional mean averaged over **true** $H$, up to $o(S)$. The difference from true information is bounded by the sum of joint and marginal conditional divergences, also $o(S)$. The expected loss in the full band from replacing identity twists by actual twists is $o(S)$ by SI94 (3) and CB66 (2).

At identity the clean full band Riemann sum divided by $S$ tends to the integral defining $F(0)$ restricted to $[b,B_0]$ by SI94 §3. Thus (2) and (1) of DT96 give the lower $c_*$ in (1) by first taking the joint limit, then $K\to\infty$, $\xi\downarrow0$ and finally exhausting the positive frequency axis. For the upper and uniformity use
$$
 I(R;M_{q_0})\le I(R;U_h,M_q)\le I(R;X,A)
          = I(R;X)+q_d=c_*S+o(S) .                                \tag{3}
$$
Here $q_d=I(X_1;X_d\mid X)$ is $O(S/d)$ by [IC94 (1)](incident94.md) and the CB66 pressure bound as in SI94. The same upper applies without $U_h$. Independent thinning gives the lower for every $q\ge q_0$.

## 3. Ambient Gaussian versus sphere heat

For the same window, uniformly in $h$,
$$
                I(R;U_h)/S=F(\beta/(2hd))+o(1).                   \tag{4}
$$
Here are details since a per-link approximation must be small on the **volume divided by $d^3$** scale. It suffices to take $h=\beta/(2td)$ for each fixed $0<t<\infty$ and use monotonicity by Gaussian degradation, continuity of $F$ and the two endpoints by SI94.

Write a single ambient reading as its direction and its norm. Adjoin a norm with the same law independently to the heat display of time $1/(2h)$, generator $\Delta$. The two augmented channel laws from any unit input have total variation at most $C h^{-1/2}$ at large $h$, independent of the input by rotations. Indeed given the norm the angular density is $e^{l x\cdot u}/m(l)$ at $l=\sqrt h |U_h|$. We have $E|l-h|\le C\sqrt h$ by the reverse triangle inequality. On $[h/2,2h]$ the first norm of the density derivative in $l$ is at most $2E_l(1-x\cdot u)\le C/h$ by the Haar radial integral. Outside use Markov's inequality.

For concentration exactly $h$, in the principal logarithm chart the density is proportional to $e^{-h(1-\cos r)}(\sin r/r)^2$ on the radius-$\pi$ ball in three dimensions. It differs in first norm after normalization from the centered covariance-$I/h$ normal by $O(1/h)$. On $r\le1$ bound the exponential difference by $C h r^4 e^{-c h r^2}$ and the Jacobian difference by $C r^2$, and bound both tails exponentially. The heat channel has the same first-norm approximation by [CH94 (2)](chart94.md). In that chart its density is bounded above by the Gaussian density times $e^{1/(2h)}\sin r/r$, so integrating the positive excess suffices.

Replace one coordinate at a time with all the others as side data. Split the channels into their common part and their residuals by the lesser density. The residual flag has probability $\delta\le C/\sqrt h$ **independent of the input**. Appending and removing it costs at most its binary entropy on each side. The common branch is identical. On either residual branch the information with $R$ given the side data is at most $I(R;x_e\mid\text{side data})\le C\log(2\beta)$. Indeed the flag leaves the input law unchanged, and even given $R$ the conditional law of $x_e$ is a mixture of the six-staple tilts bounded above by $C(1+\beta)^{3/2}$ relative to Haar, by the integral for $m$ in MX96. Compare with Haar and drop the marginal divergence. The total difference divided by $S$ is at most $C d^3\log(2\beta)/\sqrt h=o(1)$ on the stated scale. Now apply SI94 (1). This proves (4) without a product total variation limit.

Subtract (4) from (3) and differentiate the finite mask polynomial as in RP95 §3 to obtain (1). For fixed $h$ the threshold $1-e^{-4\beta^2/h}$ tends to one, so even this moving endpoint is covered. A bound starting only at much longer periods for each fixed cutoff is untouched. No continuum field or rate is inferred.
