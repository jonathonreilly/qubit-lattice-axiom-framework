# CM267. One coherent filter across an unrestricted number of Wilson cells

29 December 2026 UTC. Working result on [RP267 §1](extra267.md), [RS267](extra267b.md) and their stated inputs. Same family. [Finite checks](common267.py). No empirical premise.

## 1. A simultaneous comparison with interference

Use the ordinary isotropic four-dimensional SU(2) Wilson transfer and the parameters of RS267. In particular $R=T/\|T\|$, $D=R^M$, $M/m\ge c_*>0$, $\beta\asymp\log m$, $B=\lfloor\beta^{1/29}\rfloor$ and $1\le j=o(B)$. On the spatial torus take **any** finite number of radius-$j$ row cubes with mutual center distances at least $20B$ in maximum norm. At each cube make the same fixed choices as RP267 for the larger record $W$ and its reference. Take the tensor product $w$ of the positive unit square roots of those reference densities. No assertion of a good approximation to the entire joint law is needed.

Take any finite sum
$$
 F=\sum_h c_h F_h,\qquad \sum_h|c_h|\le1,
$$
where each contraction $F_h$ acts on at most $k$ of the small cubes. The supports may depend on $h$ and overlap one another, and the operator within each support can be entangled. Define
$$
 a=\|Fw\|^2,\qquad t=\sum_h |c_h|\,\|F_hw\|,\qquad
 e=\sqrt{k}\,j/B,\qquad r=(et+e^2)/a.
$$
Assume $k\ge1$ and $r=o(1)$. Let $Z=\operatorname{Tr}D$, $D'=FDF^*$, $Z'=\operatorname{Tr}D'/\|D'\|$, $p_i,q_i$ the ordered eigenvalues with multiplicities of $D/Z,D'/\operatorname{Tr}D'$ respectively, padded by zeros. Then
$$
 |\log Z'-\log Z|+\sup_i|Z'q_i-Zp_i|\le C r,\qquad
 \left|\sum q_i^2-\sum p_i^2\right|\le Cr/Z.                         \tag{1}
$$
In addition,
$$
                \sum q_i^2\ \ge (1-Cr)\sum p_i^2.                    \tag{2}
$$
The first comparison includes the slowest surviving level. For one joint contraction $r=o(1)$ just requires $a\gg k(j/B)^2$. Thus at a purity bounded below, (1) improves the success range of RP267 even for a single cube. For arbitrary interference $a\gg e$ suffices since $t\le1$. There is no hidden factor for the number of terms or the diameter of the union.

**Proof.** Test a unit purification $v$ of either ordinary thermal law at $M,2M$ or a unit vector in the widened band of RS267. For any union $U$ of at most $2k$ cells apply the auxiliary projections of RP267 just on $U$. Since these projections commute, their squared norm losses add as upper bounds. The error in norm is $O(e)$, including the stationary contribution since $(B/\lfloor\sqrt m\rfloor)^{1/4}=o(j/B)$. For the diagonal square roots on the corresponding larger records use RP267's disjoint four-box conditioning. Conditional affinities multiply, so the squared distances to the fixed product reference cost the sum of the individual **averaged** squared errors. Each is $O((j/B)^2)$ by the comparison at radius $\lfloor\sqrt{jB}\rfloor$. For the band first move the tilt once to the earlier row as in [PF267 (3)](purity267.md), before conditioning on the common exterior. The one-box bounds apply with this same shifted law. The norm cost of returning from the shifted marginal is bounded by the global square root of the first-norm cost. This argument uses no independence of that exterior.

For clarity, at fixed collars the projected vector has the product of prescribed unit interior vectors times a vector on the omitted registers. Replacing that last vector by its norm preserves **all inner products** after operators on the small cubes. Equivalently use complex polarization of RP267's norm identity on the projected vector. The resulting common diagonal square root differs in norm from the corresponding restriction of $w$ by $O(e)$, including the projection cost by reverse triangle. In particular on the union of the supports of $h,l$, replacing each output by its projected output and then by the comparison output gives
$$
 |\langle F_h v,F_l v\rangle-\langle F_hw,F_lw\rangle|
 \le C e(\|F_hw\|+\|F_lw\|+e).
$$
Indeed each replacement costs $O(e)$ per vector in the space of that comparison, and the intermediate norms are bounded by the final ones plus $O(e)$. The **same** $w$ works on every pair by restriction. Summing with absolute coefficient products yields
$$
             |\|Fv\|^2-a|\le C ar.                                   \tag{3}
$$
No signed cross term was deleted in calculating $a$.

Apply (3) on the whole band and on the $M$ circle separately as in RS267. Its omitted norm $\exp(-M/\lfloor\sqrt m\rfloor)$ is $o(e^2)$. This proves the first inequality in (1) and $\operatorname{Tr}D'=aZ(1+O(r))$. Hence $\sup_i|q_i-p_i|\le Cr/Z$. Multiply by $p_i+q_i$ and sum to obtain the second inequality. Finally use Hilbert–Schmidt Cauchy on $D$ and $D^{1/2}F^*F D^{1/2}$ to obtain
$$
 \operatorname{Tr}(D')^2\ \ge \frac{(\operatorname{Tr}D^2F^*F)^2}{\operatorname{Tr}D^2}
 \ \ge\ a^2(1-O(r))\operatorname{Tr}D^2,
$$
using the **one-cut** comparison on the longer circle. This proves (2). The tail example in RS267 prevents inferring a two-sided relative comparison from just the two traces and band control, since its half-tail split also preserves the one-cut mean at the longer period.

## 2. Falsification and the next estimate

As an example take $N$ mutually separated cubes, a unitary sign on each centered under its own reference (split the continuous marginal in half), and average these unitaries. Here $k=1$, $t=1$, $a=1/N$. The comparison works for $N=o(B/j)$, even spread over the full spatial diameter. Taking two identical terms with opposite coefficients gives zero success, despite perfect individual successes. Even with distinct cells there is a difference between one common sign and independent signs. No gain proportional to a formal multiplicity can be credited without computing the norm.

For $d$ independently prepared whole copies, successes multiply and the log heat error is $O(dr)$. One joint success on all copies costs a probability $[a(1+O(r))]^d$. At probability $p$, independent exact Bernoulli trials numbering $\lceil1/(p\delta^2\zeta)\rceil$ suffice by the variance bound for relative precision $\delta$ and failure probability $\zeta$. Reusing a configuration or conditioning copies on one common exterior does not supply these trials. No sampling algorithm is assumed.

At $s=2M$, $M/m\to A_0>0$, the strict limiting upper below $10/9$ on $Z'$ or lower above $41/50$ on selected purity transfers to [OR263](orbit263.md) on its stated running. This remains a **missing absolute estimate**. For ordered levels, an added two-state spectator with gap $m^{-2}$ multiplies both heats by $1+e^{-M/m^2}\to2$ and survives any filter here acting trivially on it. A zero-energy bit does so exactly. A fixed physical two-state gap $g>0$ instead contributes $1+e^{-A_0g}$ and passes the absolute tests alone for sufficiently large $A_0$. The even massless comparison of OR263 §5 already has excess heat above $1/9$ on the specified aspect. Its largest probability is below $9/10$, which forces purity below $41/50$ by concentrating the remaining mass when the largest probability exceeds half, or by bounding purity by that probability otherwise. These are tests of the proposed inference, not alternative Wilson spectra.

The band estimate holds for every normalized survivor there after arbitrary waits. No accumulation bound over infinitely many repeated insertions follows. An additive error cannot resolve a deficit smaller than itself. Continue with an **absolute** upper on the selected trace divided by its largest eigenvalue, including the omitted trace, or find a matching low-energy obstruction. Retire the idea that sparse coherent selection itself removes a hidden state. The nontrivial interacting match, unselected uniqueness and physical edge remain open.

## 3. Two separate source transfers

Followed up [the saved reading and pinned links in §2](sources266.md#2-what-transferred-from-the-two-source-lines). Rechecked the following build passages of OpenAI math at d8a83e95f2784780115951f4e26343f0de305676 against the primary text.

* Euclidean intro.tex 51–108 compares a shared binary triangle label at half the perimeter to independent indices at the full perimeter. Arithmetic main.tex 2030–2148 uses the modular spectral flat premise in the two-error statement. The repeated tests at each fixed pair force inverse repetition error from bounded total deficit, with the extra wires still paid for before the pointed limit. Here the independent reference cells are used once per distinct cell, while even a repeated label costs its coefficient in the double sum.
* Adelic main.tex 383–459 subtracts the weighted nonnegative product term for a nonzero number-field tensor from the weighted norm total, with the extra half parameter at infinity in the direct sum. Simultaneous main.tex 943–1040 balances opposite off-diagonal improvements on enlarged tensors, iterates the halving after taking the power limit and then passes to first order with a fixed integral tensor and common scale. Dedekind main.tex 6120–6224 uses a common characteristic-zero sector, matched dummy cancellation and the product estimate before differentiation. The maximum of $k\log(eD/k)-Rk$ gives $D e^{-R}$ in the pressure increment and retains the previous sensors. The Wilson calculation uses one compatible system of Gram entries before any summation. The common reference is essential for (3). Neither a global height inequality nor a bounded total error for arbitrarily many repeated wires has been established here.
* Separately, Levent Alpöge's [original outline](https://alpo.ge/remark.pdf#page=4), pp. 1 and 4, items 8–10, 12, 14–16, charges level, norm and divisibility against multiplicity from iterated definite unitary theta lifts at square-root depth. The seesaw supplies a common character-independent Bessel period before integral averaging. Here the norm of the averaged operator must be computed on one common state, and can vanish. There is no corresponding divisibility lower.
* Checked the distinct December Alpöge–Anonymous–Claude MIT inventory and project-zeros report linked in the saved record. The module readings are via the unofficial Deicyde mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, without upstream archive comparison or Lean replay. In Arithmetic/project-zeros/src/P, M40988 lines 1–32 defines the fourth-power taper. M29208 lines 15–75 uses nonnegative Frobenius shares of total at most one on finite subsets and a displaced formulation. M56340 lines 18–95 assumes a Galois field and five inputs for the square-scale bound, with logarithmic power $2c+8$ over the root variable. M62381 lines 107–183 uses the ceiling square root and strictly positive slack $1/2-\delta$. M98999 lines 78–146 enlarges a positive sum and charges the displacement separately. In (3) the coefficient shares can only be enlarged **after** subtracting the common Gram and taking absolute values. The residual cost $e^2$ still matters for rare outcomes. No arithmetic claim is used as a physics estimate.
