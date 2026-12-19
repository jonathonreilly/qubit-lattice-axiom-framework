# DS82. Removing a growing neighborhood from every mixed response

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument using [TR82](triangle82.md) and [ST82](tilt82.md). Independent verification open.

## 1. A finite bound with arbitrary deletions

Take the three rows, heat times, force frames and $V=s^3$ of TR82. For each pair erase entries of $H_{ij}$ in a pattern with at most $m$ erased entries per matrix row **and** per column. The pattern can be a measurable function of all displays and durations. Use transposed patterns for the reverse matrices. Call the remaining matrices $J_{ij}$. On each take the singular part $A_{ij}$ with singular values above $K\ge1$. Put
$$
 L=K+36\beta^2 m,\qquad
 Z=\frac{12}{V}\left(2\operatorname{tr}(A_{12}A_{23}A_{31})
                         -\|D\|_F^2\right).
$$
Use the **same** third derivative $D$ of the original three-row log density. Then
$$
 3e^{-36L(T-a)}(G_{2B}/V-3b_T-C\beta^2a)_+
       \le 3\delta/V+C\beta^2a+
                     \int_{[a,T]^3}(E_p Z)_+\,dt.                  \tag{1}
$$
In particular the test does not need any response on a graph of fixed degree, even one chosen after seeing the displays.

To prove (1), the original row scores are the conditional expectations of the original incident Wilson forces, each component bounded by $6\beta$. For distinct rows the mixed log Hessian is the conditional covariance of these forces. Indeed shift the raw tested links with the displays in the heat integral and differentiate the Wilson weight. There is no shared plaquette when $d\ge2$. The assertion holds also at zero heat on one or more rows by the same change of variables or continuity. Thus $|(H_{ij})_{rs}|\le36\beta^2$. The erased matrix has operator norm at most $36\beta^2 m$ by the row and column sum bounds. Consequently
$$
       \|H_{ij}-A_{ij}\|_{\rm op}\le L,\qquad
       \|A_{ij}\|_F\le\|H_{ij}\|_F .
$$
Telescope the trace exactly as in TR82 (5), now with $L$ in place of $K$. This uses no derivative of the pattern, the truncated singular vectors or their singular values. The same weighted integration proves (1). The correction needed for a pattern specified by base distance $r$ in the spatial max norm is at most $m=9(2r+1)^3$ since each base carries nine tangent coordinates.

## 2. How frequently a positive residual would have to appear

At fixed $\beta>0$ suppose $s_*>0$ and fix $T$ large enough that $3b_T<s_*/4$ using the finite bound of TR82. For integer $n$ large there is an even dyadic period $B=2^l$ with $n\le l<2n$ such that, for all sufficiently large even spatial sides at that period, the following holds. Take
$$
 K=c_{\beta,T}\log n,\qquad
 r=\lfloor(c_{\beta,T}\log n)^{1/3}\rfloor,\qquad a=1/n .
$$
Erase every pair of bases of distance at most $r$ in all three matrices before the singular cutoff. With independent uniform durations on $[a,T]$ and an ordinary doubled sample followed by independent heat, one has
$$
 \boxed{\quad
    \Pr\{ Z\ge c_{\beta,T,s_*}\, n^{-1/2}\}
              \ge \frac{c'_{\beta,T,s_*}}{\sqrt n\,V^2}.\quad}      \tag{2}
$$
Here the probability concerns the signed statistic, with no absolute value around the trace. The lower bound need not be typical. It has subextensive negative log for sides chosen sufficiently large. All three residual matrices must have operator norm above $K$ at the very same display for (2)'s event to occur.

Indeed write $g_l=\lim_{s\to\infty}G_{2^l}/V$. These nonnegative numbers decrease to $s_*$. Since $\sum_{l=n}^{2n-1}(g_l-g_{l+1})\le g_1$, take a period for which $\delta/V\le (g_1+1)/n$ at all sufficiently large sides, also requiring $G_{2B}/V\ge 7s_*/8$. Choose the fixed positive $c_{\beta,T}$ small enough that $36LT\le(\log n)/2$ eventually. Then (1) bounds the integral of $(E_p Z)_+$ below by $c s_*/\sqrt n$ once the order $1/n$ errors are subtracted. The positive part **before** expectation has at least the same integral. Each matrix has Frobenius norm at most $C\beta^2 V$, hence $Z_+\le C\beta^6 V^2$ by the product bound. Split its expectation under the uniform times at half the lower mean to obtain (2). No moment estimate on the negative tail is needed for this inference.

For example take sufficiently large sides along this selection, also imposing $V\ge n$ and the pressure convergence of ST82 (1). Condition on (2)'s event. Even including the time flags the cost is at most $2\log V+\frac12\log n+O_{\beta,T,s_*}(1)$. The event is spatially invariant. Therefore ST82 applies to the raw laws so selected and HP82 (7) still holds with exponentially small failure for the **full** single-row heat paths, sampled before selection. The flags themselves need not remain uniform after selection.

The test removes the entire nearest spatial part including entries which could be large on their own. Truncating at fixed range and estimating only that part cannot bound the signed source in TR82. Conversely per-entry boundedness alone permits a rank-one matrix with entries of size one and singular value of order $V$. The Frobenius integral on a face in TR82 (3) bounds squares. It gives no volume-uniform cubic bound at events as infrequent as (2). We have neither ruled out these events in Wilson theory nor shown that their occurrence would suffice for a positive residual.
