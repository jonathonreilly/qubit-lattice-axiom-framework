# FO137. All finite particle numbers from the same Wilson shell

21 December 2026 UTC. Working derivation, no independent check or empirical input. Use [EA137 §§1–4](match137.md) and [SS136 §§1–3](match136.md) on the same common volume-first refinement of four-dimensional pure isotropic Wilson SU(2) with probability Haar and exponent $\beta$ times plaquette half trace. Keep the row Markov, reflection, cone, simplicity, cluster and [MC55 (1)](mass55.md) spectral type inputs there. In finite notation take integrated time links, both magnetic halves and actual Perron division. Work in the bounded reflected completion after refinement.

## 1. Claim

Take one centered bounded buffered $F$ with the raw translation modulus of [DP135 §1](matching135.md). For its positive-energy mass-squared measure $\rho$ assume
$$
 \rho\{a^2\}>0,\qquad
 \int_{0<|\sigma-a^2|<1}(1+|\log|\sigma-a^2||)^q\,d\rho(\sigma)<\infty
          \qquad (a\ge0,\ q>1).
$$
Let $\mu$ denote the restriction of its joint measure to this shell in momentum coordinates. Then there is an isometric embedding intertwining translations
$$
    \bigoplus_{n\ge0} L^2_{\rm sym}((\mathbb R^3)^n,\mu^{\otimes n})
                        \longrightarrow \mathcal H_{\rm bounded}.     \tag{1}
$$
The $n=0$ vector maps to $\Omega$. The $n=1$ summand maps to the corresponding shell of the translation cyclic subspace of $[F]$. On each summand energies and momenta add, using $w(k)=\sqrt{a^2+|k|^2}$. Thus the range reduces translations. No projection onto a prescribed particle number in the original Wilson algebra, completeness, interaction or identification of physical spin follows. The shell hypothesis is open on the [MP112](match112.md) trajectory.

## 2. Estimates for any fixed word length

Use the fixed stretched-exponential smears of EA137 §2, $0<\alpha<1$, with $p_*=3/(2\alpha)$. Equation (3) there holds for **each fixed finite number of slots**. In fact the empty spatial gap in SS136 §2 is at least $c_n R$ for large $R$ by subdividing at the other $n-2$ positions. Both the number of exterior variables and the derivative order stay fixed. The choice of the constant in $R\ge C_n\log(2+S)$ absorbs the changed exponents. All constants below may depend on the list and length. There is no estimate uniform in particle number.

Let $V$ be a word of $k$ packets as in EA137 (4) or their adjoints, with *arbitrary* patches and real times in an interval of diameter $\le L$, $L\ge1$. Then
$$
               \|V\Omega\|\le C_k\log^{k p_*}(2+L).                   \tag{2}
$$
This also holds with each slot independently averaged against a measure of variation at most two. Prove it first for point times. For a raising packet $A$ at another time in the same interval and $v=V\Omega$ one has
$$
  \left|\,\|Av\|^2-\|A^*v\|^2\,\right|
                     \le C \log^{2p_*}(2+L)\|v\|^2+C .             \tag{3}
$$
Indeed this is the central commutator estimate in EA137 (5a). Below $R=A_0\log^{1/\alpha}(2+L)$ use the cap bound on $v$ and second norms of the two packet weights. The energy cap depends only on the list. Above $R$ the change of order costs $C e^{-cR^\alpha}$ at each placement. With $m=2k+2$ slots the integral of the absolute wave weights when the maximum nearest-neighbor distance is $\le U$, $U\ge1$, is bounded by $C U^{3(m-1)}$. Each tree component uses two second norms and the remaining supremum norms. If this maximum exceeds $C_0(1+L)$ the isolated factor also gives stretched exponential decay in that maximum in both orders by moving it to its vacuum-annihilating end. Sum the doubled shells as in EA137 §3, increasing $A_0$ to absorb the polynomial. This proves (3).

For clarity, (3) alone controls a difference. Write $v_j=(A^*)^jv$, $x_j=\|v_j\|$, $K=\log^{p_*}(2+L)$. Since $A^*$ lowers energy by at least a fixed positive amount, $x_J=0$ for some fixed $J$. By adjunction and (3) applied to the finitely many longer words,
$$
                 x_{j+1}^2\le x_j\|A v_{j+1}\|
                   \le x_j (x_{j+2}^2+C K^2 x_{j+1}^2+C)^{1/2}.
$$
Descending from $x_J=0$ gives $x_{j+1}\le C_j(1+K x_j)$. Indeed the preceding bound on $x_{j+2}$ gives $x_{j+1}^2\le C' x_j(1+K x_{j+1})$. If $x_{j+1}\ge1$ divide by it, and otherwise the conclusion already holds. This proves the one-slot bound for $A^*$ and then for $A$ by (3). Induct on word length starting at the vacuum. Integrating at bounded variation proves (2).

## 3. Separated velocities

Take a finite list of raising packets in patches with strictly increasing, disjoint first velocity intervals $k_1/w(k)$. All times lie in a common interval of diameter $\le L$ within $[T-\epsilon T,T+\epsilon T]$, $1\le L\le2\epsilon T$, with $\epsilon>0$ sufficiently small for this list. Each slot may also be averaged as above. If $C_s$ is one packet and $V$ a word of the others, then for every $N$
$$
      \|C_s V\Omega\|\le
          C_N(1+\log\log(2+L))^{p_*}\|V\Omega\|
                                      + C_N\log^{-N}(2+L).            \tag{4}
$$
Repeat the second split in EA137 §3. Below radius $R_0=A_N(1+\log\log(2+L))^{1/\alpha}$ retain $V\Omega$ intact. Above it move the whole final $V$ through the two central slots, preserving the order within $V$. Every such exchange has distance at least $cT$ after retaining velocity neighborhoods. All fixed-length first-norm costs are polynomial in $T$ and the tails and exchange errors are rapid. Upon restoring the tails the vector against the two-slot vacuum commutator is $V^* V\Omega$, bounded by $C\log^{2k p_*}(2+L)$ by (2). Increase $A_N$ to absorb this power into the stretched exponential tail. The same proof allows averaging $C_s$. Interchanging neighboring packets in a separated word on $\Omega$ costs $O_M(T^{-M})$ in norm for every $M$, by the exchange in the doubled word and expansion of the squared norm.

With the smooth averaging law of EA137 §4, use common center $T$ and width $\delta T$ for a sufficiently small fixed fraction. Telescope changes of parameters one slot at a time and commute the changed slot to the vacuum. In applying (4) remove the unchanged outer packets successively. Their number is fixed. The vacuum difference is bounded by $C d_m$ of EA137 (6)–(7) at width comparable to $2^m$ and center change at most a constant times that width. Thus the bound replacing EA137 (8) is
$$
       C_n\left(\log^{(n-1)p_*}(2+m)d_m+(1+m)^{-2}\right),            \tag{5}
$$
by taking $N$ sufficiently large in (4). The unchanged outer packets and the difference all lie in a common window of diameter bounded by a fixed multiple of the width. The sum converges for every fixed $n$, since $\sum_m(1+m)^{-q}\log^{2(n-1)p_*}(2+m)<\infty$. Both telescopes of EA137 §4 therefore apply. Each sorted product has a limit independent of the sufficiently small fraction, and can be compared in norm with the fixed-width product in the order of limits of EA137 (9).

## 4. One ordering for all the inner products

Compare any two lists at fixed width, using the **same time center**. Their velocity dividers may differ. Restrict positions to their velocity neighborhoods. Within each list, successive first coordinates increase by at least $\eta T$ for some common $\eta>0$, with positions bounded by $C T$. These properties concern the packet labels before taking the reversed adjoint on the bra. If a list has at most one slot its separation requirement is empty.

Match across lists at Euclidean distance $<\eta T/4$. Each vertex has degree at most one. A perfect matching requires equal lengths and preserves the order of the labels by first coordinate, so it must be the identity. Without a perfect matching an unmatched vertex is isolated by at least $\eta T/4$. Its vacuum move bounds the integrand rapidly in $T$, paying all first norms. This also covers unequal particle numbers including the vacuum. For equal lengths the corresponding product of disconnected identity pairings has the same rapid bound on this bad region since an unmatched label is far from its partner.

On a perfect matching let $r$ be the largest paired distance. Move its bra annihilator all the way right. It passes its partner at distance $r$ and all other crossed slots at distance at least $\eta T/4$. With the fixed time offsets this bounds the expression by $C_M(1+r)^{-M}$ for every $M$, using the cap bounds for small $r$. The same estimate holds for the product of identity pairings. Integrate at fixed displacements by Cauchy per pair. Taking $M>3n$ gives an integrable majorant in those displacements.

For fixed displacements the full expression minus that product tends to zero uniformly over the retained matched positions at each choice of fixed time offsets. Move the two slots of each pair together preserving internal order by the exchange estimate. Remove the common time. The $2n-1$ internal energies are bounded on the smooth multiplier by walking in from the vacuum ends. As in [SS136 §3](match136.md), use SS136 (3) after extracting fixed positive delays to approximate by polynomials in the interval transfers. For each fixed polynomial term the pairs are bounded Euclidean groups at diverging first-coordinate gaps. Separate the first pair from all others by the axial transfer. On the centered first pair [MA63 (2)](match63.md) gives norm tending to zero after the gap. The other group needs only a bounded raw second norm, regardless of its diameter. Repeat on the remaining groups. Replacing the intervals between pairs by vacuum sets their energies to zero, with the same polynomial error bound. Remove the tolerance after the separation limit. Dominated convergence in displacements and offset averages now proves factorization. Send the fixed width to infinity as in EA137 (9). The result is the product of the $n$ shell inner products, in order.

Consequently for each $n$ there is a single isometry from the ordered region $k_{1,1}/w(k_1)<\cdots<k_{n,1}/w(k_n)$ with measure $\mu^{\otimes n}$, first on finite sums of separated smooth tensors, then by density. Overlapping choices of patches or plateaus agree by the mixed inner product just proved. There is no assumed identification of separately constructed ranges. Velocity ties are null by MC55 (1) and Fubini, including $a=0$ since each fixed angular latitude is null. Restricting a symmetric function to this region and multiplying by $\sqrt{n!}$ is unitary onto the ordered space, by partition into permutations. The vacuum and one-packet cases follow directly from EA137 (4). Spatial translations multiply the tests by their spatial phases. A fixed real-time translation shifts the common center and adds the individual shell phases, with (5) absorbing the center shift. This proves (1).

## 5. Controls and comparisons

The gapped and hidden massless controls of EA137 §5 retain exactly this copy through every wait. Tensoring by a spectator vacuum preserves every displayed inner product even though the orthogonal sector may have normalized returns tending to one after long waits. The result gives no estimate on that complement. At coincident velocities the matching argument can fail. A common strict divider across two lists was never required.

Compared EA137, SS136, DP135, MA63 and MC55. Default-branch and open PR queries for symmetric Fock Wilson and Haag Ruelle particle number returned no pertinent argument among inspected results. Maximilian Duell, [Theorem 21, (38) and proof pp. 22–23](https://arxiv.org/pdf/1603.07512#page=22), uses clustering of creation operators and sums permutations with equal particle counts under a strengthened local approximation input. Here a single axis orders almost all tuples. The mixed-list comparison and (2)–(5) supply the needed estimates on the stated Euclidean construction. [Finite tests](extra137.py) examine the order argument with unequal lists and different dividers, a velocity-tie defect, small filtered matrix words and the permutation normalization. These are self-tests only.
