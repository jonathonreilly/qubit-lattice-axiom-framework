# RL74. Relative recovery on the thin walls, even for rare events

19 December 2026 UTC. Input 242e8a33. OpenAI Codex, owner-specified lane ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [WT74](weight74.md) and [WS74](walls74.md). No independent or formal verification.

Use the actual Wilson law and the thinner, higher-precision walls of WT74 on a block tiling of the infinite lattice or a compatible torus. The exponents below use
$$
         q=k^{-8}e^{-2\theta k},\qquad k\ge32,\quad\theta\ge0 .
$$
Use all scheduled labels with **no holes**. Inside a finite region $\Lambda$ of blocks take any nonempty subset $S$ of blocks. Its distance to the complement in block sup distance is at least $R\ge1$. The record $Y$ keeps the wall labels in $\Lambda$ and in its one-block exterior collar. Given $Y$, compute $Q_Y$ by using the finite Wilson rule in $\Lambda$ restricted to those labels, with the outside links set to representatives of their cells where read and identity elsewhere. This requires no phase selection. Write $X_S$ for the full list of links based in the inner blocks.

For every exact exterior $z$ consistent with those labels, in the finite conditional rule,
$$
 \boxed{\quad e^{-\epsilon}\ \le\
     \frac{d\mathcal L(X_S\mid Y,z)}{d(Q_Y)_S}
                 \ \le\ e^\epsilon,\qquad
              \epsilon=2|S|q^R .\quad}                             \tag{1}
$$
This is an essential bound on the whole vector. Neither the probability of a tested event nor the size of the outer boundary enters. It compares at the **same** labels. The collar on the outside is needed because its representatives enter the large one-link terms of WT74.

## 1. A comparison from the interior to the boundary

Take two exact exteriors at common labels. By WT74 (3) only the crossing remainders linking inside and outside can affect a change of the interior law. Discard log terms independent of the interior. Interpolate the boundary remainders linearly from one choice to the other with parameter $t\in[0,1]$. All interior single-block influences are bounded by the very same matrix as in WT74 (4), since each remainder has magnitude at most $\eta$ along the interpolation. Use the symmetric matrix $C$ with entries $8\cdot1536 k^3\eta$ on distinct neighboring blocks and zero otherwise. Both row and column sums are at most $q$.

For $0\le f=f(X_S)\le1$ of positive mass under the restricted product reference, differentiate $\log E_t f$. Its derivative is the difference of expectations of the sum of the boundary remainder changes in the $f$-tilted and untilted laws. This uses the true tilted normalizer even for very small $E_t f$. Each change has magnitude at most $2\eta$.

Condition each of those laws on the entire $X_S$. The remaining Gibbs rules are identical for the same pin. For any two pins use the averaged coupling of WT74 §3 on the remaining blocks. Allow disagreement one on $S$ and zero outside $\Lambda$, since the interpolated boundary here is unchanged between the two laws. Iteration of the interior comparison gives the following simultaneous upper on the limiting block disagreement probabilities,
$$
             d\le\sum_{j\ge0} C^j\mathbf1_S .
$$
Indeed $d\le\mathbf1_S+Cd$ and the remainder vanishes by the row sum. One may first compare the expectations of the whole sum at two fixed pins by this bound, then average over their two pin laws. Thus no measurable choice of an optimizing coupling is required.

Write $\partial\Lambda$ for the inside blocks neighboring the exterior. Every boundary face meets the interior only there. Each such block meets at most $1536 k^3$ faces of this type. The change of expectations of a boundary remainder difference costs at most $4\eta$ times the sum of disagreements on its inside blocks. Since every path from $S$ to $\partial\Lambda$ needs at least $R-1$ steps, the **column** bound gives
$$
 \left|\frac{d}{dt}\log E_t f\right|
 \le4\eta\cdot1536k^3\sum_{i\in\partial\Lambda}d_i
 \le q\,|S|\sum_{j\ge R-1}q^j
 \le 2 |S|q^R .
$$
This also covers $R=1$ with possible pinned boundary blocks. Integrate and use the representative exterior as the second one. Null events are common by strict positivity on the restricted cells. Taking indicators proves (1).

## 2. A cost that is independent of rarity

For any nonnegative function $f$ on the inner list let $D_f=Q_Y f$. Disintegrating over $Y$ at a fixed exterior gives
$$
   e^{-\epsilon}E_\mu[f\mid z]\le E_\mu[D_f\mid z]
                                      \le e^\epsilon E_\mu[f\mid z].
                                                                    \tag{2}
$$
This extends by truncation and holds after any further conditioning down on exterior data. Thus for complex integrable $f$, linearity and the signed density estimate give
$$
 |E_\mu[f-D_f\mid z]|\le (e^\epsilon-1) E_\mu[|f|\mid z].
$$
In particular this is relative to the absolute word under the reflection norm projection when the zero plane is outside. No comparison to a vanishing signed expectation is implied.

Also uniformly in the labels,
$$
         I(X_S;\text{exterior}\mid Y=y)
                 \le \min(\epsilon,(e^\epsilon-1)^2).              \tag{3}
$$
Use $(Q_y)_S$ as reference, with the true exterior law at $y$. Its mean divergence dominates the information by the chain rule. Each divergence is bounded both by the maximum log ratio and by the chi-square divergence. This proves (3). In particular two separated inner lists $A,B$ with disjoint padded regions including their collars satisfy
$$
      I(A;B)\le I(Y_A;Y_B)
             +\sum_{i=A,B}\min(\epsilon_i,(e^{\epsilon_i}-1)^2).
$$
Enlarge by the two label records, then expand first in those records. Use (3) on the two remaining terms, with the other region in the exterior. It is possible for the information of the records to exceed that of the chosen lists.

## 3. Spectral and scaling checks

On the regular tiling of side $k$, use the positive stationary transfer and the closed positive-time span $\mathcal V$ of the WT74 label words as in WS74 §1. Exactly as in WS74 §3 it reduces $P$. Start the box there at time block **two**, so that even the outer collar is separated from the zero plane. For a bounded local row word translated by $jk$, take $R=j-1$ for large $j$. By (2) the projection error is at most $(\exp(2|S|q^{j-1})-1)\|f\|_\infty$. Thus
$$
          \mathbf1_{[0,\,2\theta+8(\log k)/k)}(-\log P)
                                      L^2(X_0)\subseteq\mathcal V. \tag{4}
$$
In particular for any fixed finite lattice energy ceiling one may keep that band at arbitrarily small scheduled density, by increasing $\theta$ to cover the ceiling and then taking $k$ large. The precision requirement then grows exponentially in $k$. It would be incorrect to describe this as arbitrarily small **bit** density.

For an example with $\theta=0$, let $m$ denote steps per physical unit as in WS74 §4. One can put a whole bounded word at strictly positive physical time inside a fixed number of blocks by taking $k=\lfloor c m\rfloor$ with $c>0$ sufficiently small depending on its physical time clearance. Take the region to be its covering blocks, so $R=1$. The exterior collar still fits in the positive half. This gives $O_c(m^3)$ link reports and error $O_c(m^{-8})$ in reflection norm. A fixed extra number of layers improves the power by choosing $c$ small enough first. WS74 §4 gives a common grid with shrinking physical margins when these are required instead.

In particular on [GX71 §3](gibbs71.md)'s hypotheses at $m\to\infty$ with $m\le C\beta^{17/36}/\log^A(2\sqrt\beta)$, apply this to the bounded centered magnetic word there at fixed positive time. Center the recovered table by its own mean, at most doubling the error. It has the same limiting return at every time displacement by the contraction argument of WS74 §4. This exhibits an actual sequence of wall tables with positive limiting centered return asymptotic to a positive constant times $T^{-8}$ at large physical time $T$, taking the cutoff limit first. Gauge projection of the table preserves the approximation to the gauge-invariant input by contraction. A strictly positive physical edge on the visible centered vectors at **these** calibrations is therefore excluded on the GX71 inputs. This does not place the intended continuum calibration in this range or establish the desired rate on longer scales.
