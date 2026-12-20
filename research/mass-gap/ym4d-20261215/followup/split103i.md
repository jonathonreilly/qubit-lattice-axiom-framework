# SP103i. Repeated splitting, rejoining and unrestricted steps in one signed subtraction

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof, independent checks open. Use [PS103i](parallel103i.md) 207a653c9, [RU103i](runs103i.md) 4121120d6, [MB103i](motion103i.md) 3360056de. No framework premises.

## 1. Joint statement

Keep the pure Wilson SU(2) torus and notation of PS103i. At each crossing take all single squares and any catalogue of vertex-disjoint pairs as in PS103i (1), at most two partners per label. The disjointness is **within each pair**. Use time-dependent lists for the next letter, i.e. the next singleton or pair, with at most $D$ predecessors and $D$ successors per letter, where
$$
                    1\le D\le c\beta^{1/5}\log^{-4/5}(2\beta)
$$
for small absolute $c>0$. The lists act on complete letters before any deletion. They need not preserve the number of squares. A match at a time means that the temporal faces in $A$ are **exactly** the walls of a letter there. The spatial faces of $A$ are free throughout.

* $\mathcal R_k$ requires at least $k$ consecutive matches anywhere on the circle with all $k-1$ transitions allowed.
* $\mathcal E_h$ starts with a match at time zero. At times $1,\ldots,B-1$ use the current transition list on the last accepted letter. On a miss leave the saved letter unchanged, and allow at most $h$ misses. To specify the rule unambiguously, also prescribe lists on saved letters absent from the preceding catalogue, of size at most $D$ in the current catalogue. They are used only after a miss. For a jump from any one earlier catalogue to the current one by these rules require at most $D$ predecessors per current letter in that earlier catalogue as well. There is no test at the end.
* $\mathcal M$ is the stationary and moving union MB103i (2) at radius $R\ge1$. Use $L=R+1$, $J=\log(2L)$, $Q=L^5 J^2$, $\gamma=e^{-C Q}$, $m=\lfloor\delta_R B\rfloor$, $\delta_R=e^{-C' Q}$ with $C'$ increased as needed.

Take even $s\ge\max(8(L+m),4\lceil(\beta\log(2\beta))^{1/5}\rceil)$, $V=s^3$. For sufficiently large $\beta$ and sufficiently large even $B$ at fixed $R$ or along $Q=o(\log B)$, let
$$
              B/2<k\le B,\qquad 0\le h\le
                {\epsilon B\over Q+\log(2+D)} .
$$
For absolute $\epsilon,c_0>0$ one has
$$
  {1\over V}\left|\sum_{A\in(\mathcal R_k\cup\mathcal E_h)
                           \setminus\mathcal M} d(A)\right|
                 \le e^{-c_0 B}.                                   \tag{1}
$$
This also holds for either of the two events separately outside $\mathcal M$ and for the same three sums without excluding $\mathcal M$. No containment at all is required in the remaining arc of a run. With fixed $R,D$ the exception test permits a positive fraction of arbitrary steps **in addition** to changing between one and two loops as often as desired. The lists can for example allow every step either to keep a base square, to move it one step or to include or drop a translate of it three steps away. Such a choice has bounded degrees in both directions.

Consequently the signed contribution of the whole union $\mathcal M\cup\mathcal R_k\cup\mathcal E_h$ is at most $e^{-\gamma B/3}+e^{-c_0B}$ in absolute value per spatial volume. In MB103i (3) one may take the complement of this whole union with the extra error $e^{-c_0 B}$. In particular both spatial limits there (upper and lower) of $B^3$ times the remaining signed density still tend to $\pi^2/8$ on the stated joint window. This is a positive leading coefficient in that window and leaves the late fixed-coupling upper open.

## 2. A regular transition and an interrupted string

Use the PS103i indices $(L_t,I_t)$ for a letter and a nonempty subset. There are now at most $12V$ indices at a time. Each individual square occurs at most **three** times as a surviving singleton (including its own singleton letter), and twice in the surviving pairs. Thus in PS103i (10) replace the numerator $2i$ by $3i$ for $j=1$ only. The Gaussian weighted row and column bound becomes
$$
               3g_1/\sigma^2+4g_2/\lambda_2
                       \longrightarrow .9695 .
$$
The mixed term proof of PS103i §4 still uses at most $3D$ allowed indices at either end. Decrease $c$ so that the operator norm of each allowed matrix of $W$ is at most $q=.99$ for large $\beta$. Also each entry, even without the allowed test, is at most $.097$ by (7) there.

Here is a bound for a monomial. At selected times require specific exact letters. At the other times permit the full temporal graph or the internal edges of one box of side at most $R$ in each direction. Keep every spatial plaquette in the maximum masks. If a box requirement also applies at a specified letter, check containment of the **whole** letter before inversion. A failure makes the event empty. Expand each exact letter by PS103i (3). The same argument works in the presence of the other maximum restrictions, since toggling an edge of a partial separate circuit always cancels. Drop terms with any forest crossing.

Mark as regular any subset of the transitions between adjacent specified times. Suppose at least two regular transitions, and $b\ge1$ nonregular intervals between consecutive specified times in cyclic order, counting an unmarked adjacency as one nonregular interval. Treat those intervals as independent open chains before weighting by the specified square kernels. Each consists of full open slabs joined by the intervening box kernels, and may be a single spatial row. Normalize each such chain separately. Its scalar partition factor cancels between the single circle and its two lifts. The operator for that interval is the expectation of the two endpoint tensor features, of trace norm at most one. Regular transitions still have exactly the isolated row law.

For the single integral after these normalizations,
$$
                  Z\ge e^{-C b Q}\,(a_\beta^*)^{\sum |I_t|},       \tag{2}
$$
with the notation of PS103i (5) and the sum over specified times. Indeed remove from the Gaussian comparison just the crossings incident to the nonregular intervals, at most $2b$. At a nonregular interval require all at most four participating endpoint radii squared to be $\le C Q$. RU103i (5) and a union bound give probability at least $1/2$ there, jointly for the two ends. These restrictions are independent across such intervals before insertion of the specified kernels. For the retained Gaussian kernels apply the determinant and row marginal argument of PS103i §2 on the remaining isolated rows. It applies to an arbitrary subset of those kernels. For each omitted kernel use RU103i (6). Its expected negative log is $O(Q)$ under the restricted chains and the Gaussian tilt, since any incident isolated row has bounded second moments under that tilt. Jensen over the retained ratios and omitted kernels gives (2) with the same uniform vanishing error per retained square as in PS103i, enlarged if necessary.

It follows by the exterior-square calculation, now with only regular factors estimated by PS103i (4), that
$$
            |1-Z'/Z^2|\le e^{C b Q}
                 \prod_{\rm regular} W_{I_t I_{t+1}}.              \tag{3}
$$
In dividing by (2) each missing adjacency costs at most a fixed extra factor in $a_\beta^*$, already included. If the right hand side is at most $1/2$, the absolute log costs at most twice this expression. We check smallness below separately from summing the masks.

## 3. Count the two tests together

For $\mathcal R_k$ alone, expand the indicator in RU103i §1 using the transition tests on whole letters. Each monomial requires a single word of length at least $k$, possibly with a closing test. Use the regular transitions of that word in linear order and take its closing interval nonregular. Thus $b=1$. Before summation the bound (3) is at most $e^{CQ}q^{k-1}$, eventually small. Summing the products over all word and deletion choices costs at most $12V q^{k-1}$ by the two all-ones vectors, with any closing test dropped in the upper. There are at most $2B+1$ terms in the run expansion.

For $\mathcal E_h$ fix the $j$ misses, $j\le h$. Use the accepted letters and expand each miss as one minus the sum of matches on its list. As in RU103i, negative insertions never update the saved state. For $\mathcal E_h\cap\mathcal R_k$ also use a term of the preceding run expansion. Every such run contains at least one original acceptance since $j<k$. Given the accepted letters, the run fixes letters at any remaining places in it with **at most $D^j$ choices**. Starting from an accepted place, extend in both directions within the run, testing already fixed letters. This uses both degree bounds. The same count works with a closing condition. Two different requirements at one time give zero. This is a count of positive match requirements after expanding the run indicator. It does not replace the miss indicator by an unrestricted crossing without its subtractions.

There are at most $(1+D)^j$ choices in the miss expansion and at most $3^j$ deletion choices at newly specified places. Mark as regular just the original consecutive acceptances with no intervening miss in linear order. Their number is at least $B-1-2j$. The number of nonregular intervals is at most $2j+1$. The individual (3) is therefore at most
$e^{C(2j+1)Q}q^{B-1-2j}$,
below $1/2$ eventually for small enough $\epsilon$.

To sum the regular products, one cannot use an operator norm separately on each string at the cost of one spatial volume each. Instead join successive strings by the transition at the next acceptance from the saved letter. In the sum over deletion indices its zero-one matrix has row sums at most $3D$. Its column sums are at most $3D$ by the saved-letter degree assumption applied to the one catalogue from the last acceptance. This matters even if that catalogue has since changed. Thus its operator norm is at most $3D$. There are at most $j$ such joins.

With the two outer all-ones vectors as before and all compatibility tests dropped after counting, the cost divided by $V$ is therefore bounded by
$$
 C(B+1)\sum_{j=0}^h\binom{B-1}{j}
       [9D^2(1+D)]^j e^{C(2j+1)Q}q^{B-1-2j}.                       \tag{4}
$$
The exponent in the sum apart from $B\log q$ is at most
$O(Q+\log(2B))+B[H_2(\epsilon)+C'\epsilon]$,
by the range of $h$, for an absolute $C'$ here and binary entropy in nats. This proves the desired exponential margin for the exception and intersection sums.

## 4. Exclude the earlier families

For a term of either run or exception expansion there are strictly more than $B/2$ times already assigned letters. A qualifying stationary cube has to contain a label of one of these letters at some time. Its possible anchor origins number at most $C B L^3$. For the moving event a feasible path has its first origin within $m+O(L)$ of a base of the first assigned letter, giving at most $C(m+L)^3$ choices per word. These bounds hold also before expanding the temporal box tests. Check compatibility of the event intersection on **actual supports** before using the polynomial of each retained collection or path. After expansion the intersection with a letter is checked as in §2. At the remaining times the box intersections are single boxes or empty on the torus of the stated side.

Thus RU103i §4 gives an extra log cost bounded uniformly in the word and the masks by
$$
 O((2R+1)^3\log(2B))+
 B\left[(2R+1)^3(H_2(\delta_R)+\delta_R\log2)
          +\delta_R\log(4e(3+\delta_R)/\delta_R)\right].
$$
Here the open chain costs are already included in (3)–(4). Increase the constant in the choice of $\delta_R$ to make the bracket less than $|\log q|/10$. The first term is $o(B)$. This price preserves the strict exponential margins for both the run and (4) with sufficiently small $\epsilon$. Inclusion-exclusion now gives (1).

**What still escapes.** The proof uses disjoint circuits within an accepted pair. A graph sharing an edge can keep a new cycle when pieces of both squares are deleted. Even disjoint partners with unrestricted multiplicity would invalidate the count in §2. For instance, in the bound by absolute values following PS103i (3), a fixed surviving singleton is counted once for every possible deleted partner. An unconstrained sum cannot use this argument. No decay statement outside the displayed unions follows at fixed coupling.
