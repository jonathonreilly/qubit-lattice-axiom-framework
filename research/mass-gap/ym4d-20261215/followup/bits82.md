# BT82. A late heat bound beyond the single plaquette cost

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof using [PO82](polynomial82.md), [CP75 (3)](period75.md) and [CI62](circle62.md). Compare [IN81](interval81.md), [CY78](loops78.md) and [Polyanskiy and Wu](https://arxiv.org/abs/1508.06025) on channel comparison. Independent verification open.

## 1. Bounds for actual Wilson laws

Use the ordinary four rows of CI62 at times $0,d,2d,3d$ on the period $2B=4d$ torus of spatial side $s$, $N=3s^3$. Write $U_t$ for their law after independent unit-sphere heat on **every** spatial link of those rows. Let $P_t$ be either short pairing as in IN81. There exist absolute $C,t_0$ such that for each fixed $\beta\ge1$, $t\ge t_0$,
$$
 \boxed{\quad
 \limsup_{B\to\infty}\limsup_{s\to\infty}
    \frac{D(U_t\Vert P_t)}N
 =\limsup_{B\to\infty}\limsup_{s\to\infty}
    \frac{E Q_{t,\infty}}N
 \le C\sqrt{1+t}\,e^{-28t} .\quad}                                  \tag{1}
$$
Use even periods and sides and the force of one pairing in IN81. This is the **mean integrated** late cost. IN81 (1) deals also with exponential moments, the reverse comparison and finite sizes, with exponent 24. The improvement here needs the long periods and spatial volume at each fixed heat duration. Neither the heat time $t$ nor the exponent 28 is a physical mass.

In an infinite stationary law let $X$ be the raw plane at zero and $Z_j$ any raw data outside the time strip $(-j,j)$, with link endpoints in the exterior, $j\ge2$. Write $D_L$ for a side-$L$ spatial cube of bases and $H_t$ for independent heat on its outgoing spatial links. Then
$$
 \boxed{\quad
 \limsup_{L\to\infty}\frac{I(H_t X_{D_L}; Z_j)}{L^3}
 \le C e^{-24t}\left[\sqrt{\frac{\log(ej)}{j}}+
                       e^{-4t}\sqrt{1+t}\right].\quad}                \tag{2}
$$
It suffices that $Z_j$ be exterior to the radius-$\lfloor j/2\rfloor$ four-box at **each** tested base. In particular one may keep a whole exact remote plane. The argument accommodates mixtures.

## 2. A channel with three choices

For any input quaternion $x$, independently choose one of the following. Disclose the choice, any auxiliary index and the bit when present.

* With probability $p=C_1e^{-6t}$ choose a uniform one of the four real components and output a sign with conditional mean $x_i/2$.
* With probability $q=C_2e^{-16t}$ choose a probability Haar point $z$ and output a sign with conditional mean $b_z(x)/2$.
* Otherwise output no reading.

Here $k_t(x,z)$ is the heat density against probability Haar and
$$
 k_t(x,z)=1+4e^{-3t}x\cdot z+C_0e^{-8t}b_z(x).
$$
By the spherical expansion in [FR62 §2](force62.md), $C_0$ can be chosen absolute so that $|b_z|\le1$ and $\int b_z(x)\,dx=0$ at all sufficiently large $t$. The factor four is the dimension of the linear harmonics. The degree-two eigenvalue is eight. Take $C_1,C_2$ sufficiently large and then $t_0$ so $k_t\ge1/2$ and $p+q\le1/2$.

For any two input laws $\mu,\nu$, the heat output divergence is at most
$$
 2\int |k_t(\mu-\nu)(z)|^2 dz
 \le C e^{-6t}|\Delta x|^2+
      C e^{-16t}\int|\Delta b_z|^2 dz ,
$$
where $\Delta$ denotes difference of input expectations. The first inequality uses the chi-squared bound. The bit output divergence is at least $p|\Delta x|^2/32+q\int|\Delta b_z|^2 dz/8$ by Pinsker on a sign. This proves domination. Integrate with the first input law conditional on a target and the second unconditional to compare mutual informations. The argument works conditionally on any other data when the channel coins are fresh. Replace one link at a time, conditioning on all other outputs in the chain rule. This proves domination for **arbitrary dependent inputs** and any common target. The revealed choices and indices themselves are independent of that target.

## 3. The random graph on one plane

Compare one heated row with any remote target on the doubled torus, including all three other raw rows, or use the cube in (2). Work conditional on all choices and indices. Put an edge wherever either sign is read. Occupation is independent with probability $\rho=p+q$. The raw law, also given the remote data here, allows all vertex gauges of this row. For (2) use $j$ sufficiently large for these gauges to miss the remote data, treating bounded $j$ by the crude cycle bound below.

Every tree component gives independent fair bits independent of the remaining readings and the target. Integrate a leaf gauge and proceed recursively. A component of at most four edges with a cycle is a unit plaquette for sides at least eight. Discard all components with at least five edges and all four-cycles containing a second-kind bit, paying at most their expected number of bits times $\log 2$. The price per spatial base is at most
$$
                    C(\rho^5+q\rho^3)\le C e^{-30t} .                \tag{3}
$$
Indeed each edge of a larger component belongs to a connected five-edge subset containing it, with boundedly many choices. For a four-cycle use the union bound over the four positions. This handles wrapping components as well. In particular even the crude cost of all nontrees per base is $O(e^{-24t})$.

The remaining objects are disjoint plaquettes with four first-kind bits. For fixed indices on one such plaquette the conditional law of its four signs has form
$$
      \pi_m(\sigma)=2^{-4}\big(1+a\,m\textstyle\prod_e\sigma_e\big),
        \qquad |a|\le 2^{-4},\quad m=E(L_p\mid\text{data}) .          \tag{4}
$$
Here the data in this identity must allow independent gauges at those four vertices. Expand the product of bit probabilities. Every nonempty proper subset is a forest. The gauge average of the full product of components is a constant times the half trace. To see this, gauge a spanning tree to the identity. The invariant average is linear in the last quaternion, with inversion also real linear if needed. Conjugation invariance leaves only its real part. Evaluating at identity bounds the constant by one before the four halves. In particular $D(\pi_m\Vert\pi_{m'})\le C|m-m'|^2$ for $|m|,|m'|\le1$.

## 4. Entropy bounds without a phase assumption

Let $h(m)$ denote the entropy of (4), retaining the chosen indices. Center a four-box at a designated corner of a retained plaquette. Write $D$ for the nearest max-norm distance to the designated corner of another retained plaquette in this row, taking infinity if absent. For an integer cap $K\ge4$ choose
$$
              R=\min(K,\max(2,\lfloor D/4\rfloor)).
$$
Use torus distances when applicable. Take $K\le\lfloor j/2\rfloor$ in (2), or take any fixed $K$ once the torus dimensions and $d$ are sufficiently large. If $D<12$, simply use the cost $4\log2$. Otherwise all other retained bits and the remote target are outside the box or obtained by fresh coins from that exterior. In the conditional entropy chain for the retained bits given the target, each plaquette thus contributes at least
$$
               E h(m_R),\qquad m_R=E(L_p\mid Y_R) .                 \tag{5}
$$
Indeed add this exterior to the conditioning. It separates the internal links from all the other data by the finite Gibbs rule. All corner gauges preserve the exterior. The conditional mean in (5) is a bounded continuous function of a **fixed finite shell** by the Wilson conditional integral.

For clarity about the unconditional entropy upper bound, first pass along any sequence of doubled tori with $s,d\to\infty$ to a subsequence having a local weak limit about the tested row. Compactness on finite link sets and a diagonal choice suffice. This is a stationary infinite Wilson Gibbs law, since each fixed box conditional identity against exterior cylinders passes by continuity. For fixed $K$, (5) averaged over flags is local, as component status for a four-cycle requires only its edges and their adjacent edges. The radius clipped at $K$ requires only bounded further flags. Consequently the per-volume lower bound passes to this law. In (2) we already have that law, with only a fixed boundary rim omitted at negligible cost. Dropping rim readings costs at most $\log 2$ per bit.

For the unconditional entropy use spatial tiles of any fixed side $H$. Subadditivity bounds it by the sum of the tile entropies with all flags and indices fixed. Tile membership is by designated corner. These expected entropies also pass to the local limit since the retained bits have finitely many choices of indices and a finite output alphabet on each tile. In this limit disclose, once per tile, the values of $E(L_p\mid\mathcal I)$ for the three orientations rounded to mesh $1/M$. Invariance makes the values common to all translates. This costs at most $3\log(2M+2)$ per tile. Given the rounded values a plaquette has law (4) with parameter within $1/M$ of $m_\infty=E(L_p\mid\mathcal I)$, by the tower property and gauge invariance in each component. Its entropy differs from $h(m_\infty)$ by at most $C/M$. Use subadditivity in the tile, then send $H\to\infty$ at fixed $M$, then $M\to\infty$. This gives an upper cost of $E h(m_\infty)$ per retained plaquette, averaged over placements and indices. No assumption about selection of phases on a finite torus was made.

Since $\mathcal I\subset Y_R$, the difference at a given good placement is
$$
 E[h(m_\infty)-h(m_R)]
    =E D(\pi_{m_R}\Vert\pi_{m_\infty})
    \le C E|m_R-m_\infty|^2
    \le C\,w(R),\qquad w(r)=\sqrt{\log(er)/r}.                     \tag{6}
$$
Use (2) of PO82. The flags are independent of the original lattice. For $D<12$ the same upper bound with enlarged constant follows from the crude cost. The tile argument charges an invariant random mean only once per orientation per tile. Using unconditional independence of distant plaquettes would not be valid.

## 5. The nearest other cycle and the change of period

A specified plaquette is retained with probability at most $p^4$. Joint retention with another within distance $u\ge1$ costs at most $C u^3 p^8$ after a union bound, since they must be edge disjoint. Put $r_*=p^{-4/3}$. For $D\ge r_*$ use $w(R)\le C(w(K)+w(r_*))$. For $D<r_*$ sum the dyadic shells $u\le D<2u$ using $C u^3 p^8 w(u)$ and charge the cap term separately. The sum is bounded by $C p^8 r_*^{5/2}\sqrt{\log(e r_*)}$. Thus the cost per base from (6) is at most
$$
  C p^4\left[w(K)+p^{2/3}\sqrt{\log(e/p)}\right].
$$
Together with (3) this proves (2), using $K=\lfloor j/2\rfloor$ and the crude cycle estimate for small $j$. For doubled tori send $K\to\infty$ after the local limit. The resulting uniform bound on every subsequential limit superior for a single row against the other three raw rows is $C e^{-28t}\sqrt{1+t}$ per base.

Finally let $m_t$ be the actual adjacent-pair marginal in $U_t$ and $p_t$ the short pair. For the chosen pairing write the two displayed pairs as $A,B'$. The chain rule gives the finite identity and bounds
$$
 \begin{split}
 D(U_t\Vert P_t)
   &=I_{U_t}(A;B')+2D(m_t\Vert p_t),\\
 D(m_t\Vert p_t)&\le G_B+G_{3B}-2G_{2B},\\
 I_{U_t}(A;B')&\le \sum_{i\in A} I(H_t X_i; (X_k)_{k\ne i}).
 \end{split}                                                         \tag{7}
$$
Here $i,k$ index rows and $X_i$ is raw. Use CP75 (3) and data processing for the second line. For the third expand in the two members of $A$, add the previous member to the other side and use processing. The middle line divided by $N$ goes to zero in the order of (1) by the decreasing finite pressure limits of CP75. The first and third lines and the heat entropy identity of CI62 give (1).

For moderate noise the channel comparison can require disclosure on nearly every link. Even at very late fixed $t$ the distance to the next cycle stays finite in the volume limit. The estimate on its contribution in (6) does not force zero. Neither replacing $t$ by a growing multiple of $B$ in (1) nor treating the mean bound as a path exponential moment is justified.
