# JH132i. A uniform finite-volume power up to the holonomy term

21 December 2026 UTC. OpenAI Codex, working proof. Let $G_{n,N}$ be the ordinary fully normalized Wilson log heat in [WT132i](wrap132i.md), $V=N^3$ and
$$
      w_\beta=\tfrac32\log(1+\beta)+\log(1+\log(1+\beta)).
$$
At all even $n,N\ge4$ and $\beta>0$,
$$
         0\le G_{n,N}/V\le w_\beta/V+C\min(n,N)^{-s}.                \tag{1}
$$
Here $s=1/11$ from [UP132i](uniform132i.md). With the additional mixed boundary estimate of [RK132](rank132.md) and [RP132](pinned132.md) from the parallel round, $s=1/10$ works. All versions use the short-period estimate [UC129i (3)](uniform129i.md). At $n\le N$ the following also holds with either exponent:
$$
        |G_{n,N}-w_\beta|/V\le C(n^{-s}+n\log(2N)/N).                 \tag{2}
$$
Thus if both periods diverge and $n\log(2N)/N\to0$, then $G_{n,N}/V\to0$ **if and only if** $\log(1+\beta)=o(V)$. The sufficient direction holds with no aspect restriction. A finite-size term of this order cannot in general be dropped. Fixed coupling followed by late time remains a different problem.

## 1. Initial periods with finite spectators

For $\beta\le N^{12}$ take both spectator lengths $N$. The finite-spectator cylinder excess $A(j)$ of [CT132i](corner132i.md) and the actual cubic heat satisfy at even $j\ge4$
$$
  A(j),\quad G_{j,N}/V\ \le\ a_\beta(j)+C j\log(2N)/N .              \tag{3}
$$
Increase the remaining finite spatial lengths one at a time to infinity in the ordinary pressure per spacetime site, as in UC129i (4). For each direction the normalized log trace density is bounded by its value at four, at most $C\log(1+\beta)$ by the identity ball test of UP132i §1. Its effect on pressure is divided by the extended length $N$. The subtracted infinite-time pressure with the original spectators is at least the all-infinite value by the same comparison. This proves (3), including when one spatial length has already gone to infinity. For every fixed $C_0$, (3) gives a bound $C' j^{-s}$ on both quantities for $j\le C_0\log^2(2N)$ by the respective spatial-limit power, since $(\log(2N))^{3+2s}/N$ is bounded.

Now prove $A(j)\le D j^{-s}$ at every even $j$ for these spectators. Use UP132i (3) with the induction of PW132i §3, or the strengthened first line of RP132 with the induction of RK132 §4. In the latter, replace the positive part by its argument to leave nonnegative coefficients on the two $P$ terms and $A(2r)$. In each case the coefficient on $D j^{-s}$ is bounded away from one for all sufficiently large $j$. All heat arguments on the right are even and strictly earlier. The additive cost after division is $O(\log(2N)/j)$, hence $O(j^{-1/2})$ beyond the initial range above. Increasing $D$ absorbs this cost and covers the start.

For $8\le n\le N$ use the four-tile comparison of UP132i §3,
$$
    G_{n,N}/V\le 2 P(N/2,n/2)/N\le C(n^{-s}+\log(2N)/N).
$$
The second inequality sums the preceding $A$ bound in UP132i (3). This proves (1) for $\beta\le N^{12}$ by monotonicity beyond $N$, using (3) for small sizes. Also $w_\beta/V\le C\log(2N)/V$ here.

## 2. The other range

For $\beta\ge N^{12}$ use WT132i (1). Replacing its two logarithms by $w_\beta$ costs at most an absolute constant. This proves (2) directly on that range. For (1) decrease the period to the largest even $k\le\min(n,\sqrt N)$ when $N\ge16$. Then $k^{-3}+k\log(2N)/N\le C\min(n,N)^{-s}$. The remaining bounded sizes use WT132i at four. The equivalence follows from (2) and $w_\beta\asymp\log(1+\beta)$.

By [FR62 (1)](force62.md) for the stipulated even sizes and $a_0>0$, $3a_0 n J_{N,n}\le 2G_{n,N}/V$. Thus (1) also controls the entire integrated noise interval with a single additive holonomy term. At $n$ proportional to $\log N$ it still only gives a power of $\log N$ as a saving at fixed coupling. The strict power of $N$ needed in [CR62 (2)](critic62.md) and the physical exponential in FR62 (7) remain open.
