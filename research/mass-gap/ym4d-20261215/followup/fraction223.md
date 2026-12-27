# FP223. A hard-pin fraction when time goes first

27 December 2026 UTC. Same-family working argument. Use the stationary cylinder, true unprocessed late row $Z$ and notation of [the pilot comparison](pilot223.md) and [OP223](obstruction223.md). For fixed side $R\ge8$, $d=3R^3$, $\beta\ge2$ and $0<s\le1$ there is a positive fraction
$$
                \inf_{u\ge2} R_s(u)/J(u)>0 .
$$
In the limit of late times first, for all such sides,
$$
       \liminf_{u\to\infty}R_s(u)/J(u)
            \ge c_{\beta,s}\exp\!\left(
                -C_{\beta,s}\frac{\log(2+d)}{\log\log(e^e+d)}\right).     \tag{1}
$$
The constants in (1) are independent of the spectral gap. The argument supplies no uniform threshold in $u$ or space-first bound.

## 1. The leading coefficient

On invariant $L^2(\pi)$ let $\lambda\in(0,1)$ be the largest centered eigenvalue of $P$. Existence, positivity and finite multiplicity follow from compactness, strict kernel positivity and injectivity as in [AX223 §2](axis223.md). Its real orthonormal eigenvectors $\phi_j$ are continuous. For a centered unit vector $\phi$ in their span write $B_i=(H_i,g_{s,i})$ and set
$$
 L(\phi)=\|E[\phi(W)\mid X,G]-E[\phi(W)\mid X]\|_2^2,\qquad
 C(\phi)=\sum_i E|\operatorname{Cov}(A_i,\phi(W)\mid B_i)|^2 .
$$
Since $Y,W$ are independent given $X,G$ by the cancellation in OP223 (4), conditioning the first prediction further down to $X,Y$ gives $\lambda\phi(Y)$. The start prediction is $\lambda^2\phi(X)$. Therefore
$$
          \lambda^2(1-\lambda^2)\le L(\phi)\le1-\lambda^4.              \tag{2}
$$
For the upper, keep the full $W$. The lower uses projection from the larger record $X,Y,G$.

With $\tau=\lambda^{u-1}$, the conditional density of the raw $Z$ given $W$ relative to $\pi$ is
$$
          1+\tau\sum_j\phi_j(W)\phi_j(Z)+o(\tau)
$$
uniformly at this fixed side. Keep one bounded projected transition kernel on each end and use the spectral theorem on the remaining powers. Terminal orientations carry only their invariant projection. For the two records $X,G$ and $X$ take conditional expectations of this density. Expanding the KL of the two conditional densities at one, the probability normalizations cancel the linear terms. For the pilot, the posterior change of the conditional mean is the conditional covariance with this density divided by its conditional expectation given $B_i$. The denominator tends uniformly to one. Orthonormality yields
$$
       dJ(u)=\tfrac12\tau^2\sum_j L(\phi_j)+o(\tau^2),\qquad
       dR_s(u)=\tau^2\sum_j C(\phi_j)+o(\tau^2).                        \tag{3}
$$

## 2. A relative bound for the leading eigenspace

Fix $\phi$. For each prefix let $\xi=\phi(W)-E[\phi(W)\mid H_i]$ and
$$
    h_t(g)=E[\xi\,e^{\sqrt t g\cdot A_i-t|A_i|^2/2}\mid H_i],
        \qquad p_t(g)=E[e^{\sqrt t g\cdot A_i-t|A_i|^2/2}\mid H_i] .
$$
Use standard four-dimensional Gaussian measure $\gamma$. Let $D_t=\int h_t^2\,d\gamma$ and $V_t=\int h_t^2/p_t\,d\gamma$ at that prefix. Then $\sum_i E V_\beta=L(\phi)$ by the martingale decomposition. Also
$$
        \sum_i E V_s\le c_s C(\phi).
$$
Indeed $h_s/p_s$ has mean zero under $p_s\,d\gamma$ and gradient $\sqrt s$ times the conditional covariance. For a Gaussian mixture with shifts of norm at most $2\sqrt s$ the Poincaré constant is at most $1+8s e^{2s}$. Apply the Gaussian inequality within each component. For half the squared mean difference between two shifts integrate the gradient on their segment and use Cauchy. The intermediate density is at most $e^{2s}$ times the interpolated arithmetic mean of the endpoint densities by completing squares. This proves the stated mixture bound.

For fixed $t>0$,
$$
        D_{t/2}\le c_t V_t,\qquad V_t\le c_t D_{2t}.
$$
Indeed $h_{t/2}=\mathcal T_{1/\sqrt2} h_t$ for the Gaussian noise operator. Its kernel $K(g,z)$ against $\gamma$ satisfies $\int K(g,z)^2 d\gamma(g)=(1-1/4)^{-2}\exp(|z|^2/3)$ by squaring the Gaussian transition. Both $p_t$ and its reciprocal are bounded by $e^{2\sqrt t |g|+2t}$. Hence the squared kernel integrates against either of these weights in either variable, with a bound depending only on $t$. Apply Cauchy in the kernel.

Expanding the two Gaussian exponentials after integration gives
$$
 D_t=\sum_{l\ge1}\frac{t^l}{l!}
          \left|E[\xi A_i^{\otimes l}\mid H_i]\right|^2.
$$
Thus for any $K\ge1$,
$$
 L(\phi)\le C_{\beta,s}(4\beta/s)^K C(\phi)
       +C_\beta d(1-\lambda^4)\sum_{l>K}\frac{(8\beta)^l}{l!}.            \tag{4}
$$
For the tail use $|A_i|\le2$ and $E\xi^2\le E|\phi(W)-E[\phi(W)\mid X]|^2=1-\lambda^4$ for each index **after averaging the prefix**. This retains the small one-step variance even as $\lambda$ approaches one.

In fact $\lambda\ge c_\beta>0$ uniformly in side. Use the centered half trace $f$ of a single spatial plaquette. In (3) of AX223 take the four edges of this plaquette as a block $A$, with complement $B$, and denote the two local degree eigenvalues by $\lambda_0(\beta),\lambda_1(\beta)$ in the notation there. Then $K_A\ge c_\beta f\otimes f$ in operator order, since the uncentered half trace is of degree one on each edge, the other term is constant, and $\|f\|_\infty\le2$. At any fixed complement $b$, the values of $D(a,b)$ are within a factor $e^{C\beta}$ of each other by $D=cW_{\rm sp}KD$ and the bounded number of affected spatial and kinetic factors. Thus $\int D(a,b) f(a)^2\,da\ge e^{-C\beta}\int D(a,b)\,da/4$ since the uncentered Haar variance is $1/4$. In the stationary identity
$$
      \langle f,P f\rangle_\pi=
        \langle D f,K D f\rangle_{\rm Haar}/\langle D,KD\rangle_{\rm Haar}
$$
tensor the operator bound with positive $K_B$, use the preceding pointwise estimate and positivity of the kernel of $K_B$, and upper bound the denominator by replacing the four-edge kernel by $e^{4\beta}$. This gives the asserted lower by the Rayleigh quotient.

By (2) choose $K\le C_\beta(1+\log(2+d)/\log\log(e^e+d))$ large enough to absorb the second term of (4), using $l!\ge(l/e)^l$. Equation (3) now proves (1). For every finite $u$ the conditional covariance with $\phi(Z)$ is exactly $\lambda^{u-1}$ times that with $\phi(W)$. Cauchy on conditioning further on $Z$ gives $dR_s(u)\ge \tau^2 C(\phi)/\|\phi\|_\infty^2>0$. Similarly $J(u)>0$ by the nonzero prediction difference for $\phi(Z)$ in (2). This covers the finitely many earlier lags.

## 3. Why the coupling matters

For a control replace the row by one stationary fair sign, transition proportional to $e^{\beta xy}$. Then $\lambda=\tanh\beta$ and $\phi(w)=w$. Use the same sum display $A=Y+W$. Formulas (2)–(3) apply with the one-dimensional Gaussian. At the weak pilot put $q=\Pr(W\ne X\mid X)=(1-\lambda^2)/2$ and $Q=\Pr(W\ne X\mid X,g_s)$. The conditional covariance has absolute value at most $8Q$ by subtracting $X$ from $W$. The pilot density given $X$ dominates a fixed positive multiple of the component at $2\sqrt s X$ from the two no-flip steps. Conditional on $W\ne X$ it is a mixture of shifts within $4\sqrt s$ of that component. Squaring the likelihood against the component costs at most $e^{16s}$ by Gaussian integration. Hence $E Q^2\le C_s q^2$, and (2)–(3) give $\lim_{u\to\infty}R_s/J\le C_s e^{-2\beta}$. At $\beta=(\log m)/2$ the physical energy $-m\log\lambda$ tends to two. At $\beta=a\log m$ with $a>1/2$ it tends to zero, producing a static limiting sign. This tests uniformity in the coupling only, outside Wilson SU(2). Neither control supplies an interacting continuum construction.

[Finite sign checks](fraction223.py) use conditional Gaussian integration to test both coefficients in (3), the split at full strength and the loss at the smaller strength. These diagnostics are outside the Wilson family.

## 4. A finite alternative before taking late times

A version retaining the preceding lag holds already on a single ordinary time circle for $u\ge3$, with $1+u<N$, or on the cylinder. For integer $K\ge1$ write $T_K=\sum_{l>K}(8\beta)^l/l!$. Then
$$
 J(u)\le C_{\beta,s}(4\beta/s)^K R_s(u)
              +C_\beta d T_K\,[J(u-1)+J(u)] .                       \tag{5}
$$
In the pilot proof compare the square density differences at $2\beta$ and $s/2$ as in §2. The same weighted Gaussian kernel bounds apply to two density differences, since for shift densities $p,q$ at strength $t$ one has
$$
 D_{\rm KL}(p\Vert q)\le\int(p-q)^2/q\,d\gamma,\qquad
 \int(\sqrt p-\sqrt q)^2\,d\gamma
       \ge \tfrac14\int(p-q)^2e^{-2\sqrt t |g|}\,d\gamma .
$$
The first comparison is used at $\beta$ and the second at $s$. The square root of the likelihood in the Poincaré estimate has variance at least half the squared Hellinger distance and derivative energy $s/4$ times the posterior mean-change square integrated against the pinned density. This gives the first term of (5) after keeping degrees through $K$.

For the tail at every index, the norm of the degree $l$ conditional moment difference is at most $2^{l+1}$ times the total variation of the two conditional laws of $A_i$. Pinsker bounds its mean square by $2\cdot4^l I(A_i;Z\mid H_i)$. By the chain rule and the independent prefix noises this information is at most $I(Y,W;Z\mid X)=Q_{2,u-1}$. On the circle, [CT222 (5)](cycle222.md) gives
$$
 Q_{2,u-1}=d_{u-1}+d_u-d_{N-2}-d_{N-1}
             \le Q_{1,u-1}+Q_{1,u}\le d[J(u-1)+J(u)] .
$$
Use the full-strength Gaussian separation at each lag in the last inequality. This proves (5), also on the cylinder by its Markov chain rule.

Consequently for any fixed $0<\theta<1$ one can take $K=O_{\beta,\theta}(1+\log(2+d)/\log\log(e^e+d))$ to obtain
$$
              J(u)\le C_{\beta,s,\theta}(4\beta/s)^K R_s(u)
                                          +\theta J(u-1).
$$
There is a subpower loss in the side even before any thermodynamic limit. The repeated contribution from the same hidden information to multiple prefix tests is precisely where the factor $d$ entered.
