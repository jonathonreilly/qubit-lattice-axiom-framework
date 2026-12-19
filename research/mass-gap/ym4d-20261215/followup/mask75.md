# IM75. Independent holes with square-summable probabilities

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the supplied Wilson action. No framework axiom, empirical input, independent check or standing claim.

Use [PR75](predict75.md) on the original stationary Wilson plane, writing $X_i$ for the three spatial links at base $i$. Let $D$ be a subset of $\mathbb Z^3$ and $\mathcal O_D=\sigma(X_i:i\notin D)$. Fields in the conclusions are taken **at a fixed mask** and completed. There is no conditioning on the occurrence of an infinite prescribed random mask. For a fixed set define
$$
 L_i(D)=I(X_i;X_{D\setminus\{i\}}\mid\mathcal O_D),\qquad i\in D .
$$
If sites are independently missing with probabilities $p_i\le1/2$, then
$$
       \boxed{\mathbb E_D\sum_{i\in D} L_i(D)
                              \le 4 C_\beta\sum_i p_i^2.}         \tag{1}
$$
Here $C_\beta$ is the constant of PR75 (2). In particular for **any** independent probabilities in $[0,1]$ with $\sum_i p_i^2<\infty$, for almost every mask
$$
 \boxed{\bigcap_l(\mathcal O_D\vee X_{B_l^c})
            = \mathcal C_{\mathcal O_D}
            = \mathcal C^t_{\mathcal O_D}
            = \mathcal O_D .}                                    \tag{2}
$$
Use [two-slab][two] (1070) for the relative exterior and time fields. The spatial intersection assertion uses only the plane prediction estimate. In particular $p_i=(2+|i|)^{-a}$ in three dimensions works for every $a>3/2$. For $3/2<a<3$ the expected number of missing sites to radius $R$ has order $R^{3-a}$ by summing on shells. These masks have infinitely many holes almost surely, by independence and divergence of the sum of the probabilities.

## 1. A finite entropy comparison

For a finite set $J$ of entries and side data $\mathcal O$ disjoint from them, put
$$
 \mathcal D(J\mid\mathcal O)
    =H(X_J\mid\mathcal O)
           -\sum_{i\in J}H(X_i\mid\mathcal O,X_{J\setminus\{i\}}).
$$
This is dual total correlation. It is the sum, in **any** order, of the information each entry has about the later ones conditional on the earlier ones and $\mathcal O$. Use entropy relative to probability Haar. The conditional single-entry entropy lies in a fixed bounded interval at this coupling by the Gibbs rule. All finite identities below follow from the entropy chain rule, also for infinite exterior data by conditional density convergence.

Reveal independently a fraction $a$ in probability of $J$, calling the revealed set $E$. Write $F(a)=\mathbb E_E H(X_E\mid\mathcal O)$. Differentiating the finite polynomial in the individual probabilities along their common diagonal gives
$$
 F'(a)=\sum_{i\in J}\mathbb E_{E\subset J\setminus\{i\}}
                   H(X_i\mid\mathcal O,X_E).
$$
Each term decreases with $a$ by the nested coupling and conditioning. Thus for $0<a<1$,
$$
 \begin{split}
 a\,[F'(a)-F'(1)]&\le F(1)-F'(1)=\mathcal D(J\mid\mathcal O),\\
 \mathbb E_E\sum_{i\in J\setminus E}
 I(X_i;X_{J\setminus(E\cup\{i\})}\mid\mathcal O,X_E)
      &=(1-a)[F'(a)-F'(1)] .
 \end{split}                                                       \tag{3}
$$
The second identity conditions on the indicated $i$ remaining missing. At $a=1/2$ the second expression is at most $\mathcal D$. One cannot drop the extra reveal just by comparing the two notions of total correlation.

## 2. Order the first mask before thinning it

Suppose first that the right side of (1) is finite. Make an initial independent missing set $D'$ at probabilities $q_i=2p_i$. Enumerate the sites of positive probability in nonincreasing order of $q_i$, breaking ties deterministically. This is possible since every positive threshold leaves only finitely many sites. Let $J_n$ be the missing sites in the first $n$ positions. For finite support just take the whole list at the end. Set $\mathcal O=\mathcal O_{D'}$. Then
$$
             \mathbb E_{D'}\mathcal D(J_n\mid\mathcal O)
                          \le C_\beta\sum_i q_i^2 .               \tag{4}
$$
Indeed, in the ordered expansion of $\mathcal D$, each $i$ contributes only when initially missing, with probability $q_i$. Conditional on this, the earlier sites are all known, either from $\mathcal O$ or from the earlier entries. Enlarge the second argument of its information to **all** still missing later sites, also outside the prefix. The resulting quantity is the excess entropy of $X_i$ given the currently known sites over its entropy given the full remainder. It can only increase when fewer of the other sites are known. The remaining holes are independent with probabilities at most $q_i$. Couple them inside iid holes with probability $q_i$ at every other site. The mean excess for that larger mask is at most $C_\beta q_i$ by stationarity and PR75 (2). This proves (4). Using the original unordered one-site costs here would leave uncontrolled holes of larger probability.

Independently reveal each missing entry of $D'$ with probability $1/2$, leaving $D$. Its law has exactly the requested probabilities. At finite $n$ use (3) on $J_n$ given the original observed sites, revealing only in this prefix. For a fixed remaining hole $i$, its summand is a difference of conditional entropies. The conditioning in the first grows to $\mathcal O_D$ and in the second to the complete plane off $i$. Conditional densities converge in mean by the bounded Gibbs densities and increasing projections. Hence this term tends to $L_i(D)$. All terms are nonnegative. Fatou over sites and masks, (3) and (4) prove (1). Mask measurability follows by finite-coordinate approximation of the same conditional entropies. An infinite right side in (1) imposes no estimate.

## 3. The tail and finite changes of the mask

For a deterministic mask with $\sum_{i\in D}L_i(D)<\infty$, let $D_n=D\cap B_n$. The conditional total correlation
$$
    T_n=\sum_{i\in D_n}H(X_i\mid\mathcal O_D)-H(X_{D_n}\mid\mathcal O_D)
$$
is increasing and bounded by that sum, by the forward chain rule. For $m>n$,
$$
         I(X_{D_n};X_{D_m\setminus D_n}\mid\mathcal O_D)
                                         \le T_m-T_n .
$$
The difference also contains the nonnegative total correlation on the added entries. Pass to $m\to\infty$ by increasing conditional projections. Any event in the intersection in (2) has information with $X_{D_n}$ given the observations at most $T_\infty-T_n$. Increasing $n$ makes this zero even for all the missing entries together, while the event itself is plane-measurable. This proves the spatial assertion for almost every mask of (1).

Square summability allows only finitely many $p_i>1/2$. Whether those sites are included does not affect triviality of the relative tail. Indeed the joint plane law is equivalent to the product of independent Haar on any such finite list and the unchanged law of the remainder by the Gibbs bounds. Under this equivalent probability, take the intersection from radii beyond that finite list. Adjoining any of its observed entries commutes with the decreasing intersection by evaluating the conditional projections on products and using density. The joined field equals the observed field exactly when the corresponding equality holds on the remainder, by independence. Equivalence preserves the completed-field equalities. Apply (1) off the finite list and use (1070). This proves (2).

A deterministic variant follows without randomization. If $d_i$ is the distance in maximum norm to the nearest other missing site, then $\sum_{i\in D} d_i^{-1/2}<\infty$ suffices. For large $d_i$ use [SM75 (1)](sparse75.md) at radius $\lfloor d_i/2\rfloor$ about $i$. Conditioning also on the farther observed sites can only lower the excess above full conditioning. Bounded distances use the finite Gibbs bound. A lone missing site has zero cost. This gives the summable costs used above.

## 4. What the estimate misses

With a homogeneous missing probability $p>0$, (4) can cost order $p^2$ **per site**. Even when the relative tail is trivial, disjoint pairs of correlated sites can make that order necessary. For a finite set of independent pairs with common mutual information $a>0$, each doubly missing pair contributes exactly $2a$ to the sum in (1), all others zero. Its expected cost is $2ap^2$ per pair. An infinite product of such pairs has a trivial relative spatial tail by independence between pairs. Thus the expense of local missing pairs has to be separated from the information shared over arbitrarily long distances before any homogeneous conclusion. In particular (2) leaves the integral (1073) undetermined.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/cac8fc6829e6a8bf0dc9929aea9c0e37255af07a/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
