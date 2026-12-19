# ST67. What must already be in the strictly earlier cells

19 December 2026 UTC. Input 850299cea. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent check open.

This tests the possible residual of log heat. The starting point is the interleaved entropy identity in [PR 10132, (1206)–(1209)](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/164ef273bc564e7137b3da24c88102faf946f0fd/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md#interleaved). The argument below is on **finite ordinary tori**, without using any infinite-volume Gibbs uniqueness or exchange of tails. A positive residual would have to be visible in a single opposite row restricted to the strict spatial past. The cell at the same position in that row is excluded.

## 1. A finite estimate

Take time period $2t$ with $t\ge4$, $X=X_0$, $Z=X_t$, $U=(X_{t-1},X_{t+1})$. Partition the spatial links into arbitrary cells of at most $b$ links in a common order on both rows. Subscripts index the cells. Define
$$
   A=\sum_i I(X_i;Z_{<i}\mid X_{<i}),\quad I=I(X;Z),\quad
   D=I(X;U\mid Z),\quad c=\exp(-12\beta b).
$$
Then
$$
 \boxed{\qquad
      cG_{2t}\le c I\le(1+c)A+(1-c)D,\qquad 2A\le I .\qquad}       \tag{1}
$$
Both charges on the right use actual pin probabilities. In particular
$$
    D\le\min\{2(G_{t-2}-G_{2t}),\,2 I(X_{t-1};X\mid Z)\}.            \tag{2}
$$
The first bound is [HD66 (2)](drop66.md) centered at $Z$ with unit half-width and just the middle read retained on the other triple. For the second, conditional on $X,Z$ the two neighbours are independent. The chain rule therefore subtracts their information given $Z$ from the sum of the two single-neighbour informations. At large even sizes and coupling, [BT67 §2](bootstrap67.md) applied to the opposite-row prediction as in [KL67 (1)](kernel67.md) bounds $D/N$ by $C\min(s,t,m_\beta)^{-4}$. The **first** bound in (2) instead shows that $D/s^3$ goes to zero at each fixed coupling as spatial volume and then $t$ tend to infinity, regardless of a constant term in the heat density.

For the proof, ordering the joint entropy one position at a time, with $Z_i$ first at each tie, gives
$$
                  I=A+\sum_i I(X_i;Z_{\le i}\mid X_{<i}).
$$
Use the exchange symmetry of the two rows. The second sum dominates $A$. The conditional channel to $Z_i$ given $U,Z_{<i}$ is independent of $X$ by the row Markov rule on the circle. Its density is at least $c$ relative to product Haar. Indeed varying $b$ links costs at most $12\beta b$ in log weight at fixed remaining links, and the lower survives averaging. Decompose this channel as an independent Haar draw of probability $c$ and a residual channel of probability $1-c$. Given $X_{<i},Z_{<i}$ the coin can still be taken independent of $X_i,U$. Reveal it and use data processing to obtain
$$
 I(X_i;Z_i\mid X_{<i},Z_{<i})
    \le (1-c) I(X_i;U\mid X_{<i},Z_{<i})
    =(1-c)\{I(X_i;U\mid X_{<i})-I(X_i;Z_{<i}\mid X_{<i})\}.
$$
The equality uses the same conditional independence for the earlier list. Sum and use $I(X;U)=I+D$. This proves (1) with the affinity bound of HT67.

The neighbour term cannot just be deleted from this argument. For example take independent pairs of fair bits at the spatial positions, with the second bit flipped from the first at probability $1/4$ independently. Then $A=0$ and $I$ is positive and extensive despite positive conditional probabilities. This is a channel check, outside Wilson theory.

## 2. Fixed coupling and spatial limits

Let $a_\infty=\lim_{t\to\infty}a(2t)$ with $a$ as in [HT67](heat67.md). This limit exists by positivity and monotonicity. In the same order of limits,
$$
 \frac{I}{s^3}\longrightarrow a_\infty,\qquad
 \frac{c}{1+c}a_\infty\le
       \liminf_t\liminf_s A/s^3
       \le\limsup_t\limsup_s A/s^3\le \tfrac12 a_\infty .            \tag{3}
$$
For the first expression use upper and lower spatial limits if necessary. Indeed $G_{2t}\le I\le2G_t-G_{2t}$ by the same affinity lower and by bounding each $T^t$ kernel in the joint density by the geometric mean of its diagonals. The resulting product reference uses the diagonals of $T^t$ normalized by its trace. Now use (1)–(2). The assertion holds uniformly over orders at fixed $b,\beta$. Also $a_\infty\le C\beta^{-1/3}\log^{5/3}(2\beta)$ by BT67 (1).

This still leaves $A$ itself. Approximating the earlier lists by a fixed local patch before taking the large-time limit would change the question. In particular a full infinite plane conditioned on earlier readings can retain information that no fixed finite list resolves. Taking entire transverse columns for cells makes $c$ degenerate as their size grows. Neither a strict order nor a zero residual alone gives the needed positive rate of heat decrease. The argument supplies no exchange of a remote tail with an infinite spatial past.
