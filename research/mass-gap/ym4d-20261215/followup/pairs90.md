# PT90. Removing close pairs before a second reveal

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument using [EH90](erase90.md) a62b00021, [LP90](limit90.md) 5938f8571 and the entropy comparison of [IM75](mask75.md). Independent check open.

Use a single plane of a Wilson limit in LP90, with the same fixed coupling, triples $X_i$, boxes $B_l$ and independent missing sites of probabilities $p_i$ as in IM75. Set $w(p)=\log(\mathrm e+1/p)^{-\alpha/2}$ for $p>0$ with the IT89 exponent, $w(0)=0$. For the actual random missing set $D$ put $\mathcal O_D=\sigma(X_i:i\notin D)$ at fixed mask. Then
$$
 \boxed{\quad \sum_{i\in\mathbb Z^3} p_i^2 w(p_i)<\infty
    \quad\Longrightarrow\quad
    \bigcap_l(\mathcal O_D\vee X_{B_l^c})=\mathcal O_D
    \quad\text{for almost every mask}.\quad}                       \tag{1}
$$
The relative time field reduces to the observation as well by [two-slab (1070)][two]. No monotonicity in the distance from the origin or choice of widely separated annuli is assumed. For instance
$$
      p_i=(2+|i|_\infty)^{-3/2}\log(\mathrm e+|i|_\infty)^{-1/2}
$$
works at every fixed coupling. The sum of the squares diverges by comparison to $\sum_{r\ge2}1/(r\log r)$, while (1) adds a positive power to the logarithm. Even restricting to disjoint neighboring pairs along the first axis with even first coordinate for the starting site, the sum of probabilities of double omissions diverges by the same comparison. Infinitely many occur almost surely by independence.

## 1. A random partition of the initial holes

First suppose $p_i\le1/2$ and set $q_i=2p_i$. Form the initial set $D'$ independently at probabilities $q_i$, with $\mathcal O=\mathcal O_{D'}$. Order all sites of positive probability by nonincreasing $q_i$, breaking ties in a fixed order. This is possible under (1). Process initially missing entries in that order. Skip assigned sites. At a new site $i$ form a group $K$ containing it and the first later unassigned missing site $j$ within
$$
                       R_i=\lfloor q_i^{-1/24}\rfloor
$$
if there is one. Every group has at most two sites. The rule reads only the mask.

For a group beginning at $i$, let $D_i$ be the union of the strictly later groups. With earlier groups given, charge
$$
              L_K=I(X_K;X_{D_i}\mid X_{(K\cup D_i)^c}).
$$
We claim
$$
             E_{D'}\sum_K L_K\le C_\beta\sum_i q_i^2 w(q_i).      \tag{2}
$$
For each fixed $K$ the corresponding cost is increasing in the unknown set off $K$. Indeed only the first conditional entropy changes in the difference with conditioning on the full complement. This allows us to dominate the random choice **before** averaging. In particular we will never assume that later holes are independent conditional on the grouping.

* For a singleton at $i$ all later holes still unassigned must be farther than $R_i$. Enlarge their list to all initially missing later sites beyond this radius. Drop the event selecting the singleton, retaining only $i\in D'$. The enlarged cost is nonnegative. Now the other missing probabilities are independent and at most $q_i$, and every other near site is known. By EH90 (6)–(7) and LP90 (1), the expected cost including the factor $q_i$ is at most $C_\beta q_i^2 w(q_i)$. For probabilities bounded away from zero use the one-site Gibbs bound.
* For a pair $i,j$ enlarge the future to all initially missing later sites other than $j$, including any other near ones. Retain only $i,j\in D'$. For this fixed pair the latter event costs $q_i q_j$ and the enlarged expected information costs at most $C_\beta q_i$ given the event. Indeed EH90 (7) charges two score errors, each at most $C_\beta q_i$ by EH90 (2),(5) without a protected ball. Again bounded probabilities use the Gibbs bound. Summing over the at most $C q_i^{-1/8}$ candidates gives $C_\beta q_i^{3-1/8}$, absorbed by the right side of (2).

Summation proves (2). In particular there is no repeated charge for the information **within** an isolated close pair. Taking the first $n$ groups and conditioning just on $\mathcal O$, their dual total correlation is at most $\sum_K L_K$ by the ordered expansion of IM75 §1. The companion of a root may lie beyond many other roots in the site order. It is already included in that root's group when using this expansion.

## 2. Preserve the independent final mask

Reveal each initial hole independently with probability $1/2$, leaving $D$. This gives the required law. For a pair mark its group when both members are revealed. For a singleton mark when revealed and a further independent fair coin succeeds. Conditional on $D'$ the marks are independent over groups of either size with the common probability $a=1/4$. First use only the marked groups. Write $\mathcal V$ for $\mathcal O$ joined with the entries of those groups. By IM75 (3) **on the groups**,
$$
 E \sum_{K\ {\rm unmarked}}
       I(X_K; X_{\bigcup_{K'\ne K,\ K'\ {\rm unmarked}} K'}
                      \mid\mathcal V)
          \le 3C_\beta\sum_i q_i^2 w(q_i).                        \tag{3}
$$
All information terms refer to fixed choices of masks and marks. To justify the passage to infinitely many groups apply the finite inequality to the first $n$ given $\mathcal O$. The entropy of each unmarked group given the marked entries in that prefix tends to the entropy given $\mathcal V$. The second entropy given all other prefix groups tends to the one given every other group. Use increasing projections and the bounded two-triple Gibbs densities, then Fatou and (2). For finite support stop at the end. The factor is $(1-a)/a$.

Now reveal **all** of the other selected individual entries as well. Within each remaining group put $K^-=K\cap D$, discarding empty sets. The corresponding terms
$$
                  I(X_{K^-};X_{D\setminus K^-}\mid\mathcal O_D)
$$
are bounded by the former unmarked terms one by one. Indeed the new observations consist of sublists of the two compared lists. Move each sublist into the conditioning by the chain rule, first from the first list and then from the second. For infinite lists one can take increasing finite sublists, using the same entropy bounds. Thus the sum of these last terms is almost surely finite. A second reveal of whole groups alone would give dependent final holes, which would not prove (1).

For completeness, order the surviving groups as before and write $T_n$ for the conditional total correlation of the first $n$ given $\mathcal O_D$. The forward chain rule bounds $T_n$ by the last summable list of informations. The information of the first $n$ with the next $m-n$ given $\mathcal O_D$ is at most $T_m-T_n$. Increase $m$ to infinity. Any event of the intersection in (1) is readable from $\mathcal O_D$ and the remaining groups for each $n$, since the first $n$ occupy a finite set. Its information with the first $n$ given $\mathcal O_D$ is at most $T_\infty-T_n$, tending to zero. The event itself is plane measurable, proving (1). Equivalently the conditional entropy of its indicator given $\mathcal O_D$ vanishes. These statements can be tested on a countable dense family of plane cylinders by decreasing conditional projections, so the almost-sure conclusion passes to the marginal mask law. Finally only finitely many probabilities may exceed $1/2$. Use finite Haar equivalence as in IM75 §3 to permit arbitrary changes there. Since $w(2p)\le C_\beta w(p)$ for $0<p\le1/2$, this completes the proof.

## 3. Test with a fixed density

Even after pairing, the series in (2) diverges for every fixed positive probability. One cannot generally pay a finite sum of the charges in (3) merely because all short **pairs** have been grouped. For example tile lines parallel to the first axis into disjoint triples, independent over tiles. On a tile take three unbiased signs with density $1+\epsilon s_1s_2s_3$ relative to fair product signs, $0<\epsilon<1$. Use the same grouping with a deterministic order on a finite box of whole tiles and independent constant initial probability $q>0$. Whenever all three sites of a tile survive the final thinning, each group meeting this tile splits it. The conditional information of the part in any such group with the remainder of that tile is
$$
          \tfrac12(1+\epsilon)\log(1+\epsilon)
             +\tfrac12(1-\epsilon)\log(1-\epsilon)>0 .
$$
Indeed proper marginals are products, and other observed tiles are independent at fixed masks. Conditional information adds over tiles for each split, even if a group straddles two tiles. Thus the final sum has expectation at least twice this number times $(q/2)^3$ per tile. Meanwhile the analogous infinite product has trivial relative tail for every mask by conditional independence across tiles. This tests the summation step only. It is not a Wilson counterexample. Equation (1) leaves (1073) at homogeneous positive density open.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
