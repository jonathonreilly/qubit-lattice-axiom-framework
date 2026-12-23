# FD180i. A two-step change of the actual force

23 December 2026 UTC. OpenAI Codex. Working argument in the setting of [SV180i](variation180i.md). Let $J_n$ be the spatial limsup of [FR62 (7)](force62.md) at period $n$ and window $[0,\alpha n]$, $\alpha>0$, using its own normalized noisy tilt at each time. Define $Y_n=3\alpha n^{1+p}J_n$ as in SV, $I_j=[2^j,2^{j+1}]$, and
$$
    V_n=n|Y_{n+2}-Y_n|,\qquad b_*=\log(2+\beta).
$$
Then at every fixed $\beta>0$, with constants independent of it,
$$
 \boxed{\quad
 \sum_{\substack{n\ge8\\ n\ {\rm even}}} \frac{V_n^2}{n}
       \le C_\alpha b_*^2,\qquad
 \sum_{j\ge3}\left(\max_{n\in I_j,\ n\ {\rm even}}V_n\right)^3
       \le C_\alpha b_*^3 .\quad}                                      \tag{1}
$$
Either spatial limsup or liminf can be taken separately at each period. In particular
$$
 \lim_{n\to\infty}\frac{3\alpha}2 n^{2+p}(J_n-J_{n+2})
           =(1+p)(2-2^{-p})2^p\Gamma_1 .                              \tag{2}
$$
A moment or derivative of an assumed asymptotic was not used as an input.

## 1. A variable translation

We first show a bound for the continuous interpolation $g$ of SV §3, at fixed spectators or after their limit. For $t_0=\log4$, $b=\log(1+\beta)$, we have $|g'|\le Cb$, $g''\ge-Cb$ in distributions and
$$
             \int_{t_0}^\infty |g-M|\le Cb
$$
with $0\le M\le Cb$ decreasing, by SV §§2–3. We claim
$$
                 \int_{t_0}^\infty |g'|^2\le C b^2 .                   \tag{3}
$$
Take $K=C_0 b$ sufficiently large that $g''\ge-K/2$ and $|g'|\le K$. At $t\ge t_0+1$ put $\phi(t)=t+g'_+(t)/K$ with the right derivative. Then $|\phi(t)-t|\le1$ and $\phi(t)-\phi(s)\ge(t-s)/2$ for $t>s$, by convexity of $g(t)+Kt^2/4$. Thus the image of length measure under $\phi$ is bounded by twice length measure, first on intervals and then on Borel sets. This does not require surjectivity at jumps of the derivative. At almost every $t$ the same convexity gives
$$
 \frac{3|g'(t)|^2}{4K}\le g(\phi(t))-g(t)
 \le |g-M|(\phi(t))+|g-M|(t)+M(t-1)-M(t+1).
$$
Integrate, using the image measure bound on the first term and total drop on the last. The initial unit costs at most $Cb^2$. This proves (3).

## 2. Return to individual periods

Put $X_n=n^p A_1(n)=2^p g(\log(n/2))$. For step $k=2$ or $4$, Cauchy on each log interval from $n$ to $n+k$ and bounded overlap give
$$
               \sum_{n\ge8} n|X_{n+k}-X_n|^2\le Cb^2 .
$$
The interval maxima of $n|X_{n+k}-X_n|$ have summable cubes with sum at most $Cb^3$. Indeed they are at most a constant times the largest essential supremum of $|g'|$ on the corresponding log interval and the next one. In the notation of SV §3 each such supremum is bounded by $C\sqrt{b D_i}$ after the initial interval. There $\sum_i D_i^{3/2}\le Cb^{3/2}$ by the three-interval bound. This proves both statements for $X$.

After space first, use $Y_n=2X_n-2^{-p}X_{2n}+O(n^p e^{-24\alpha n})$ at large periods by FR. Even after multiplying by $n$, the two absolute tail errors give both sums with constants depending only on $\alpha$. For bounded earlier periods use $0\le Y_n\le2X_n$ as in SV. This proves (1). Hence $V_n\to0$. Expand the prefactor in
$$
 \frac n2\left[Y_n-(1+2/n)^{-1-p}Y_{n+2}\right]
$$
and use [SC170i (4)](signed170i.md) to obtain (2). At a positive coefficient the relative two-step loss satisfies $n(1-J_{n+2}/J_n)\to2(1+p)$. At zero coefficient this division is unavailable. In particular the massless profile $A_1(n)=n^{-3}$ passes (1) and (2) for its full difference. The exponential in FR and the continuum contract remain open.
