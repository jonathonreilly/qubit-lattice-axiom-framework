# CE79. One random endpoint term for all separations

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof for the infinite Wilson law of [EL79](likelihood79.md). Uses (708), (721)–(724), (747)–(748) of the [two-slab draft][two] and [TP79 (3)](typical79.md) on [MA63](match63.md). No framework premise or independent verification.

Use one jointly translation-ergodic state, one finite spatial cube $D$ of side $L\ge4$, $V=L^3$, and the **same** terminal record $Y=X_{0,D}$ throughout. Let $X_t$ here denote the starting record at time $-t$ in $D$. Take $1\le t\le T\le L$ integral. Denote by $i_t,d_t$ the two log ratios of EL79 at $(X_t,Y)$, and by $b_{t,r}$ its $b$ at length $t$ with prefix length $t-r$, $1\le r<t$. In particular the prefix ends at $X_r$. All are on the same actual strip. Set
$$
 h=h_3(Y_{\rm all}),\quad
 B_D(Y)=-V^{-1}\log\pi_D(Y)-h,\qquad
 e_L=E B_D(Y)=V^{-1}H(Y)-h .
$$

The deviations of the two log ratios have the **same random term with opposite signs**. With an absolute constant,
$$
 \begin{split}
 E\max_{1\le t\le T}\left|i_t/V-J(t)-B_D(Y)\right|
 &+ E\max_{2\le t\le T}\left|d_t/V-a(2t)+J(t)+B_D(Y)\right|\\
 &+ E\max_{1\le r<t\le T}
         \left|b_{t,r}/V-J(r)+J(t)\right|
      \ \le\ C(1+\beta)(T/L)^{1/4}.                                \tag{1}
 \end{split}
$$
Empty maxima are zero. With the maxima each restricted to **one** deterministic choice the power improves to $1/2$. In particular the entire family of prefix log ratios is approximated to this accuracy without paying $e_L$ or a rate for $a(2T)-J(T)$. At the level of means one also has
$$
 0\le J(t)+e_L-E i_t/V\le C\beta t/L,\qquad
 |E b_{t,r}/V-J(r)+J(t)|\le C\beta t/L .                            \tag{2}
$$
The means in (2) require no ergodicity. The coefficient one on $e_L$ for the upper bound on $E i_t/V$ agrees with the whole-plane upper used in [TR78 §2](trace78.md).

## 1. The conditional entropy has only a boundary error

For any cube and any length $t\ge1$,
$$
 0\le H(Y\mid X_t)-V[h-J(t)]\le C\beta t L^2 .                     \tag{3}
$$
For the lower bound condition on the entire starting plane and use (723) and tiling. For the upper, the entropy excess of the joint endpoint list over its volume times spatial rate is at most the excess of the full strip. Indeed on tiling a larger cube this is data processing of the divergence from the product of individual tile laws, followed by the spatial limit. By (724), (748) the strip excess is at most $V e_L+C\beta t L^2$, using the seam count in EL79 (1). The starting plane alone already has excess $V e_L$. Subtract. This proves the first part of (2). The second follows by EL79 (5) since the error in mean there is a nonnegative conditional divergence with the stated seam cost.

Write $F_t=\log p(Y\mid X_t)$. Its absolute value is at most $C\beta V$ by the incident plaquettes. For a single $t$ tile the cube by subcubes of side $l$ leaving a remainder of at most $C l L^2$ sites. Use also single sites on the remainder. Let $F_t^a$ be the conditional log for each subcube with just its own two records. The difference $F_t-\sum_a F_t^a$ is a conditional log ratio to the product of those predictors. Its expectation is at most $C\beta V(t/l+l/L)$ by (3) on the full cube and complete tiles, with the single-site bound on the remainder. Its negative part has mean at most one.

For $t\le l\le L$ apply TP79 (3) to the complete tiles. The local conditional log is gauge invariant since independent endpoint vertex gauges preserve both finite densities. Include endpoints of outward links when specifying the support width $O(l+1)$. The array spacing is $l$, the second norm per tile volume at most $C\beta$. Thus the fluctuation divided by $V$ has first norm at most $C\beta l/L$. The remainder costs that much deterministically. The single-length estimate follows on taking $l=\lceil\sqrt{tL}\rceil$,
$$
                E|F_t/V+h-J(t)|\le C(1+\beta)\sqrt{t/L}.            \tag{4}
$$

## 2. Simultaneous control of losses from using a finite plane

Use the true strip law $p$ and its **one common** open reference $Q_T^*$ of EL79 over all $T$ steps. Write $Z=\log(p/Q_T^*)$ and $Z_S$ for the log ratio after projecting both to a sublist $S$. For any family of $m$ such sublists,
$$
                 E\max_S |Z_S|\le C\beta T L^2+C\log(2m).          \tag{5}
$$
Indeed each $Z_S$ has lower tail at most $e^{-u}$ at $-u$, and $E_p e^{Z_S-Z}=Q_T^*(e^{Z_S})=1$ by projection. Use a union bound, integrate both tails and use $E Z_+\le D(p\Vert Q_T^*)+1$. Positive densities on these finite products suffice. The same inequality can use a different total length when the common strip is shortened.

The reference screens across every complete finite row. Consequently
$$
         e_{t,r}=i_t+b_{t,r}-i_r
$$
is a conditional log ratio for $Y$ given the prefix including $X_t$, versus given just $X_r$. It is a signed sum of four projected $Z_S$ because the corresponding reference ratio is one. Use the two conditioning lists, each with and without $Y$. Hence $E\max_{r<t}|e_{t,r}|\le C\beta T L^2+C\log(2T)$. Each $b_{t,r}$ has lower tail at most $e^{-u}$ at $-u$. Since $F_t-F_r=i_t-i_r=e_{t,r}-b_{t,r}$,
$$
          E\max_{r<t}(F_t-F_r)_+
                      \le C\beta T L^2+C\log(2T).                  \tag{6}
$$
Thus a single draw need not be monotone, but even its largest upward error has a boundary estimate. This argument uses the common terminal row. Arbitrary choices of a new terminal row at every lag would change the comparison.

For the log $Z_t$ called $Z$ in EL79 (2) use its own length-$t$ reference. The deterministic upper from TS73 and a union bound on the lower tails give $E\max_t|Z_t|\le C\beta T L^2+C\log(2T)$. There is no factor $T$ multiplying a boundary error already containing the time length.

## 3. A mesh in entropy

The sequence $J(t)$ decreases by (708), (723), and takes values in $[0,C\beta]$. Divide that interval into $n$ equal bins. Retain the first and last time in each nonempty bin. At most $2n$ values in (4) now cost at most $C(1+\beta)n\sqrt{T/L}$ in mean for their maximum. At every other time use the two retained brackets, paying $C\beta/n$ in the deterministic target and (6) divided by $V$ for lack of monotonicity. Take $n=\lceil (L/T)^{1/4}\rceil$. This proves the first term in (1), since $i_t=F_t-\log\pi_D(Y)$.

Use EL79 (2) on the same pairs and the simultaneous estimate on $Z_t$ for the second. Subtract the approximations for $i_r$ and $i_t$ and use the estimate on $e_{t,r}$ for the last. With one choice each use (4) directly at the needed lags. This proves (1).

For example in a maximizing state, for any $2\le u\le l\le L$ one has
$$
 E|B_D(Y)|\le
       2[a(2u)-a_\infty]+C(1+\beta)(u/l+l/L).                      \tag{7}
$$
To see this replace the marginal log on $D$ by the sum of marginal logs on the tiles of side $l$ as in §1. This time the mean cost divided by $V$ is at most $e_l+C\beta l/L$, by the entropy rate lower bound on $D$, and the negative part of the log ratio has mean at most one. The tile mean differs from the rate by $e_l$, and the fluctuation costs at most $C\beta l/L$ by (3) of TP79. Finally $e_l\le a(2u)-J(u)+C\beta u/l$ by (747), and $J(u)\ge a_\infty$ in this state. The pressure difference still needs its own upper estimate. The cancellation in (1) works even when (7) is too large to see the prefix loss.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
