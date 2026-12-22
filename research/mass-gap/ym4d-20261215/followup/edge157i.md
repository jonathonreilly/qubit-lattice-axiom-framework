# UE157i. Spectral weight at the lower edge of the short-distance limit

22 December 2026 UTC. OpenAI Codex. Working consequence and separate energy-domain calculation for [UL157i (1), (4)–(5)](law157i.md). Same scaling, volume-first law, times and support. This supplies a quantitative check on the order of limits. It does not depend on the existence of a continuum field reconstruction.

For any centered gauge-invariant readings supported as in UL with raw second norms at most one, let $\mu_{\beta,m}$ be the reflected spectral measure in $E=-m\log R$, including $+\infty$ for the null space of the transfer. Then for $0<u<u_A$,
$$
 \limsup_{\beta,m}\sup_f \mu_{\beta,m}([0,u])\le C_A u^8 .          \tag{1}
$$
Use UL at $D=1/u$, since the integrand $\exp(-\lfloor Dm\rfloor E/m)$ is at least $e^{-1}$ on that interval. For the particular $F_m-EF_m$ of UL the finite-energy part of the limiting measure has density
$$
 \rho_F(s)\ \sim\ \frac{3(\int\phi)^4}{2(1+v)^5\pi^4}\,
                               \frac{s^7}{7!}\quad(s\downarrow0).   \tag{2}
$$
In particular the limiting mass through $u$ is asymptotic to the coefficient of $D^{-8}$ in UL (5) times $u^8/8!$. The same leading coefficient holds for the mass of $(0,u]$ as for $[0,u]$. Here the sequence limit is first at each fixed $u$. The small-energy statement is neither uniform in $u$ before that limit nor an identification of the energy units on an interacting run.

## 1. Resolve the time variable first

Write $a_0=\int\phi$, and put
$$
 H(s,\omega)=\int\phi(x)
       e^{i s\omega\cdot x_{\rm sp}-s x_4}\,dx,\qquad
 g(s)=\frac{s^3}{2(2\pi)^3}\int_{S^2}
                         (\omega_1^2+\omega_2^2)|H(s,\omega)|^2\,d\omega .
$$
Then the covariance before the radial reading in UL (4) satisfies
$$
 c(D)=\int_0^\infty e^{-Ds}g(s)\,ds,\qquad
              g(s)=\frac{a_0^2}{6\pi^2}s^3+O(s^4).
$$
Indeed the time inverse transform of $(k_4^2+s^2)^{-1}$ is $e^{-s|t|}/(2s)$, as verified by the derivative jump at zero. The time separation is $D+x_4+y_4$ and the transverse symbol is $s^2(\omega_1^2+\omega_2^2)$. The angular integral of the last factor in parentheses is $8\pi/3$. The profile stays strictly in positive time so $g$ is integrable with exponential decay. Reflection Cauchy, or the Fourier covariance with identical marginal variances, gives $\int g\le v$ also at $D=0$. This computes the asymptotic coefficient without differentiating the position kernel.

## 2. The observed spectral law

With $*$ denoting half-line convolution,
$$
 \rho_F(s)=\sum_{j\ge1}\frac{(3/2)_j}{j!(1+v)^{3+2j}}\,g^{*2j}(s),
 \qquad (3/2)_j=\prod_{i=0}^{j-1}(3/2+i).
$$
The total mass is finite by $\int g/(1+v)<1$. The Laplace transform of this positive series is the centered pairing of UL (5) by the binomial series. For small $s$ use $g(t)\le C t^3$ through $s$, bounding the $k$-fold convolution by $(6C)^k s^{4k-1}/(4k-1)!$ by repeated beta integrals. Thus $j=1$ gives the leading density, with $\int_0^1 r^3(1-r)^3\,dr=1/140$. This proves (2).

To justify identifying the measures, take any subsequential weak limit on $[0,\infty]$, possible by the raw unit bound and compactification. For every sufficiently large integer $D$ its Laplace value is the indicated limit, with no floor error. Multiply the measure by $e^{-D_0 E}$ for one such integer $D_0$ and push to $y=e^{-E}\in[0,1]$. All nonnegative integer moments agree with the same transformation of the proposed density. Polynomial density on $[0,1]$ identifies the weighted laws, hence the restrictions to finite energy. There is no atom at any finite endpoint, proving convergence through every fixed $u>0$. This argument need not identify any mass escaping to infinite energy.

For a fixed positive integer increment $t$, the ratio of the two limiting pairings at waits $D+t$ and $D$ tends to one as $D\to\infty$. Every fixed positive energy interval sufficiently near zero has positive weight. This excludes a uniform all-wait contraction for this bounded reading in this scaling, even though its raw second moment is bounded and the whole artificial upper band satisfies AR (5). Replacing $m$ by a much larger inverse spacing in the spectral variable rescales these energies. No near-zero lower bound in those new units follows.
