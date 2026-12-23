# FL181i. Fractional loss on the full force after taking space first

23 December 2026 UTC. OpenAI Codex. Working proof on [FS181i](score181i.md) and the specified pressure inputs. This addresses the question in [180i §3](sources180i.md) for the original Wilson law. The result is adverse on a range of tunings. It does not decide the rate at an interacting continuum scale.

## 1. Bounds on actual long waits

Take the pure isotropic four-dimensional Wilson SU(2) integral with probability Haar and half trace. At fixed coupling put $A_n=a_\beta(n)$ of [SH170i (2)](heat170i.md) and
$$
 D_n=2A_n-A_{2n},\qquad F_n=3\alpha n\limsup_{s\to\infty}J_{s,n},
 \qquad F^\circ_n=12\alpha n\limsup_{s\to\infty}J^\circ_{s,n}
$$
for even periods and even spatial sides, $\alpha>0$ fixed. These are per spatial **site**. The means in [FR62 (7)](force62.md) and [CI62 §2](circle62.md) use a uniform noise time in $[0,\alpha n]$ and their respective normalized laws at that time. Either spatial liminf can replace the limsup independently. Constants below can depend on $\alpha,\xi$. Choose $1/2<\xi<10/19$, large $\beta$, $J$ the dyadic floor of $\beta^\xi$ and $X=D,F$ or $F^\circ$. For all even $n\ge64J$ and even $l\ge2$,
$$
 \boxed{\quad
 X_n-X_{n+l}\ \ge\ c J^{-3}\min(l/J,1)\,e^{-Cn/J}.
 \quad}                                                             \tag{1}
$$
In particular all three are positive and strictly decreasing there. Despite this pointwise lower on the loss, for even $N\ge64J$ and even $L\ge2$ we have
$$
 \boxed{\quad
 \frac{2}{N}\sum_{\substack{N\le n<2N\\n\ {\rm even}}}
      \max_{2\le l\le L,\ l\ {\rm even}} \log(X_n/X_{n+l})
 \le C\frac{L}{J}\left(1+\frac{J\log\beta}{N}\right).
 \quad}                                                             \tag{2}
$$
This holds also for the unscaled FR and CI means $F_n/(3\alpha n),F^\circ_n/(12\alpha n)$. In particular at any $L=O(\beta^t)$, $t<10/19$, choose $\xi>\max(t,1/2)$. The largest fraction $1-X_{n+l}/X_n$ tends to zero in mean uniformly over **every** such dyadic interval of starts. For each $\zeta>0$ the proportion of starts losing even $\zeta$ is bounded by the right side of (2) divided by $\zeta$. Thus a uniform positive fractional loss over one such physical block fails, even allowing an arbitrary wait threshold depending on coupling. No pointwise upper at all large starts is asserted.

### Proof

Let $d_n=A_n-A_{n+2}$, $\kappa_n=d_{n-2}-d_n$. These are nonnegative by the positive transfer and convexity. With increments of two in sums,
$$
 D_n-D_{n+2}
  =2(d_n-d_{2n})+\kappa_{2n+2}
  =2\sum_{i=n+2}^{2n}\kappa_i+\kappa_{2n+2}.                             \tag{3}
$$
This keeps both doubled-period slopes. By FS (1) the first $J$ terms give at least $c J^{-4} e^{-Cn/J}$. The calculation also holds before the spatial limit for the full difference per site when $s\ge64J$. The FR and CI tails give $0\le D_n-X_n\le C_\alpha e^{-24\alpha n}$ after the spatial limit by [SC170i (4)](signed170i.md)'s proof. At large $\beta$ this is less than half the obtained adjacent lower uniformly for $n\ge64J$. Sum the first $\min(l/2,J)$ changes to prove (1). In particular $X_n\ge cJ^{-3} e^{-Cn/J}$.

By monotonicity the maximum in (2) is at $L$. Count each adjacent log change at most $L/2$ times. Since $X_N\le2 A_N\le C\log(2+\beta)$ by SH, for $L\le N$ the resulting bound is
$$
 \frac{L}{N}\log(X_N/X_{2N+L})
       \le C\frac{L}{N}\{\log\beta+N/J\}.
$$
For $L>N$ bound each log directly by $C(\log\beta+L/J)$. Dividing the signal by $n$ adds at most $L/N$. Finally $1-x\le-\log x$ at $0<x\le1$.

There is also a genuine pointwise fraction lower in this calculation. At $n\ge64J$ divide (1) by the upper $2A_n$ and use the last estimate of SH, with $p$ its heat power, $a=1-p$. Since $n\ge\sqrt\beta$, this gives for every $\delta>0$
$$
       1-X_{n+l}/X_n
        \ \ge\ c_\delta J^{-3} n^p\beta^{3a/2-\delta}
                     \min(l/J,1)e^{-Cn/J}.                            \tag{4}
$$
The lower degenerates at late starts. Replacing the true $D_n$ by a single slow level prior to the spatial limit is nowhere used.

## 2. What local energy could be invisible in (3)?

Fix $\beta>0$ and any even sequence $n\to\infty$. Choose even spatial sides $s_n\ge n$ tending to infinity so that the finite curvature at $n+2$ per site is within $e^{-n^2}$ of $\kappa_{n+2}$. This uses the spatial limit at three **fixed** periods for each $n$. On a subsequence with ordinary period-$(n+2)$ local weak limit $\mu$, if its positive reflected spectrum has weight in $(0,E]$, then
$$
            \liminf (D_n-D_{n+2})^{1/n}\ \ge\ e^{-E}                  \tag{5}
$$
along that subsequence. Use [TE181i (1)](ends181i.md) with $2a=n$, $2b=n+4$ and (3). The spatial approximation error has vanishing $n$-th root. This also holds for any larger block increment and for the integrated forces if $24\alpha>E$ and the stated tail holds. At smaller coupling use the CI tail with $6\alpha$ in SC when needed. The same implication applies to any cluster obtained along the chosen approximating sides. It does not transfer spectral information from a different choice of phase. An atom at zero is not a positive band.

## 3. The fraction at short tunings, down to a single step

On [SQ160i §5](pressure160i.md) take $n\to\infty$, $\beta\ge n^{2+\epsilon}$ for fixed $\epsilon>0$, space first. Uniformly for any fixed $C_0$ and all even $2\le l\le C_0 n$,
$$
 \boxed{\begin{aligned}
 X_n&\sim (\pi^2/8)n^{-3},\\
 1-X_{n+l}/X_n&=(1+o(1))\{1-(1+l/n)^{-3}\}.
 \end{aligned}}                                                      \tag{6}
$$
For the unscaled means the power in braces is $-4$. Indeed use the individual Perron log heat $g_s(n)$ estimated in the proof of SQ (7) for $s\ge\lceil n(\log\beta)^3\rceil$. This gives $A_n\sim c_0 n^{-3}$, $c_0=\pi^2/15$, also at every fixed comparable length with a smaller fixed power margin. The factor $2-2^{-3}$ gives the first constant. Do not difference two errors of order $o(n^{-3})$. Convexity squeezes $d_k/2$ between the secant losses per step on $[k,k+\eta k]$ and $[k-\eta k,k]$, rounded out to even periods. First pass to the limit, then $\eta\downarrow0$. This gives $d_k\sim6 c_0 k^{-4}$ uniformly for $n\le k\le(2+2C_0)n+2$, by applying the squeeze to any offending subsequence. Thus
$$
          2d_k-d_{2k}-d_{2k+2}\sim 6(\pi^2/8) k^{-4}.
$$
The exponentially small tails preserve this equivalent. Summing and comparing the decreasing power on each two-step interval with its integral gives (6), even for $l=2$. For the unscaled means use the exact additional factor $n/(n+l)$ in the ratio.

At such a tuning the fractional losses for fixed physical block and large multiples of that block as starting times are those of a massless power. Part 1 also reaches periods arbitrarily far beyond the short expansion at fixed cutoff. It gives no high-density obstruction at inverse spacings growing faster than the range stated there. The sign of the physical gap on a nontrivial total matching remains unresolved.
