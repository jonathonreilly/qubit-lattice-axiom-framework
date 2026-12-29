# LS268. A bounded score for every remaining Wilson prediction

29 December 2026 UTC. Working argument on [HL268](hell268.md), [CM267](common267.md) and the indicated earlier estimates. [Finite controls](score268.py). Same family, no empirical input.

## 1. Selected and unselected rows

Use HL268's ordinary isotropic four-dimensional SU(2) Wilson transfer. The ordinary marginal case of HL268 (1) and its entropy consequence already occur in [L30 (2)](lift30.md) and [PE56 §1](period56.md). Keep $s=2M$, $8\mid M$, $M/m\to A_0>0$, $\beta\asymp\log m$ and allow **any** thermal period $t\ge M$ divisible by eight. Put $R=T/\|T\|$, $K=R^{t/2}$ and $Z(t)=\operatorname{Tr}R^t$. On the opposite raw rows use $p^0=K(x,y)^2/Z(t)$ and $p=f(x)^2p^0/\alpha$, $\alpha=E_{p^0} f^2$. Use $f=1$ or a single multiplication filter $0\le f\le1$ on $k$ separated radius-$j$ cubes of CM267 with reference success $a\gg k(j/B)^2$, $B=\lfloor\beta^{1/29}\rfloor$. Thus $\alpha/a\to1$ by CM267 (3).

Reveal the filter support $S$ as one block, empty if $f=1$. Its charge is $o(1)$ even at vanishing success. Indeed by [DP266 (3)](patch266.md) on the circle as in [CQ266](overlap266.md), and the common product argument in [PF267 (3)](purity267.md) and CM267, the joint law of $X_S,Y$ before selection differs in square-root norm by $O(\sqrt k(j/B)^2)$ from $g_S\otimes p^0_Y$. Here $g_S$ uses the infinite centered references on the small cubes restricted to the support. Condition on the common exterior of the disjoint four-boxes, including $Y$. The interiors factor and squared conditional errors add as an upper bound by multiplication of affinities. Discard excess pins. Multiplication of square roots by $f$ contracts the difference. Normalizing both costs a factor at most $2/\sqrt\alpha$ by reverse triangle. The normalized comparison is a product. Replacing its marginals by the actual selected ones costs at most twice this error by contraction and triangle. With predictor $p_{X_S}$ the initial HL268 charge is therefore $O(k(j/B)^4/\alpha)=o(1)$.

Next reveal links attaching one fresh vertex at a time to the vertices of $S$, starting with a single root if empty. Each is exactly Haar even given $Y$ and every preceding reveal, by gauge change at the fresh vertex. This uses the integrated temporal links, as in the forest independence of DP266 §2. There are $s^3-O(1+kj^3)$ free links. The remaining list still has order $s^3$ links. On it give each predictor the true marginal conditional on the earlier reveals $H_i$. Since the filter is known, both laws
$$
             p_i=p^0(X_i\mid H_i,Y),\qquad q_i=p^0(X_i\mid H_i)
$$
are unchanged by selection at these histories. Histories are averaged under $p$.

## 2. Exactly one local insertion

Keep time links in the ordinary circle. Let $S_i$ be the sum of the six oriented staples as unit quaternions, choosing orientations to make the varying exponent $\beta x\cdot S_i$ for current link $x\in S^3$. This is the local force of [ND54 §1](new54.md) and [PF54 (2)](prefix54.md) before integrating neighboring links. No stationary limit or conditional Poincaré inequality is needed.

Fix a unit quaternion $e$. For $D=(H_i,Y)$ or $H_i$ define
$$
       m_D(w)=E_0[\exp\{\beta(w-e)\cdot S_i\}\mid D,X_i=e].
$$
Use ordinary pinned Wilson integrals. This is exactly the conditional link density at $w$ divided by its value at $e$. The six affected faces are all charged once. All other factors are common before integration of all missing links. With $u,v$ sampled independently from $p_i,q_i$ at common $H_i,Y$ put
$$
 \Delta=\log\frac{m_{H_i,Y}(v)m_{H_i}(u)}{m_{H_i,Y}(u)m_{H_i}(v)},
 \qquad C_i=E[1-\operatorname{sech}(\Delta/2)\mid H_i,Y].
$$
Then exactly
$$
 C_i=1-\operatorname{Aff}(p_i,q_i)^2,\qquad
 B_i=E_p[1_{\rm live}(1-\sqrt{1-C_i})].                             \tag{1}
$$
Indeed $\Delta$ is the log ratio of the swapped and actual joint densities of $u,v$. Symmetrize against the swap, leaving the even integrand unchanged. Multiplying this average by $\operatorname{sech}(\Delta/2)$ gives the geometric mean, which integrates to the squared affinity. Compare the related two-assignment calculation for a different score in [SS57](sharp57.md). Here $0\le1-\operatorname{sech}(\Delta/2)\le\min(1,\Delta^2/8)$ by integrating $\operatorname{sech}(z)\tanh z\le z$ for $z\ge0$.

A finite version works even at exceptional pins. Replace each exponential by
$$
       e^{-12\beta}\sum_{r=0}^d
       \frac{(12\beta+\beta(w-e)\cdot S_i)^r}{r!},
       \qquad d=\lceil24\beta(\exp(1)-1)+12\log s\rceil .
$$
The base lies in $[0,24\beta]$. The relative error is at most $s^{-12}$ by the exponential Markov bound on a Poisson variable of that mean. Each log changes by at most $2s^{-12}$. Compute the score under the same sampling laws. Its conditional error is $O(s^{-12})$ by the bounded derivative. The final square root in (1) costs $O(s^{-6})$, giving $O(s^{-3})$ over the full row. Only $O(d^3)$ polynomial coefficients per conditioned table are needed since one quaternion coordinate squared equals one minus the other three squares. This bounds neither the number of histories nor the work to evaluate the tables.

## 3. How many charges can be omitted?

Without stopping, and also as an upper bound with stopping,
$$
 \sum B_i\le \tfrac12 I_p(X;Y)
 \le \log Z(t/2)-\tfrac12\log Z(t)-\tfrac12\log\alpha
 \le C\log(1+\beta)s^{3-p_*},\qquad p_*>0.21512 .                    \tag{2}
$$
Use the true marginal predictors, including the first block. Jensen gives twice the affinity deficit at most relative entropy, then use its chain rule. The positive operator $K$ is a kernel Gram by splitting the power, so $K(x,y)^2\le K(x,x)K(y,y)$. Bound mutual information by divergence to the product of two densities $K(x,x)/Z(t/2)$. The ratio to that product is at most $Z(t/2)^2/(\alpha Z(t))$. Finally use the even periodic cube bound at the end of [SH170i §4](heat170i.md), $p_*$ its exponent, and $\alpha\gg B^{-2}$ for a nonempty selection. No inverse success multiplies the entropy bound.

Thus in any remaining order a uniformly located cyclic interval of $o(s^{p_*}/\log(1+\beta))$ indices has total expected charge $o(1)$, uniformly in $t$. For each $t$ some deterministic such interval exists. Only $O(\log(1+\beta)s^{3-p_*}/\eta)$ positions can have charge above $\eta>0$. An omitted charge leaves the position in every subsequent history.

These facts do not permit discarding the many small terms. For $N$ independent bits take half-period kernel $\bigotimes_{i=1}^N(uu^*+N^{-1/2}vv^*)$ with $u=(1,1)/\sqrt2$, $v=(1,-1)/\sqrt2$, and take its positive $2/M$ power as one step. The heat at $M$ is $(1+1/N)^N\to\exp(1)$, whereas each charge is $1-(1+1/N)^{-1/2}$ in every order. Any $o(N)$ retained positions miss the limiting cost. The first excited physical energy is $(m/M)\log N\to\infty$. The discrepancy comes from the high trace. At all later periods the bit ratios only decrease. This control is not an isotropic Wilson model.

## 4. Small raw charges on a local massless field

Use both local scalar controls of [CR266 §1](crit266.md) at period $M$, now revealing **sites** in any order with their exact conditional marginal predictors. Write $L=\log m$. Every charge is $O(L^2/m^2)$ on the massless running and $O(m^{-2})$ on the massive running, uniformly over the order.

Write the joint opposite-row precision in blocks with diagonal $A$ and off-diagonal $-D$, and the single-row precision $C=A-DA^{-1}D$. Both $A,C$ are positive definite with nonpositive off-diagonal entries and $D$ is entrywise nonnegative. These signs follow by eliminating sites of the original massive discrete Laplacian one at a time by Schur complements. For such a matrix $P$ and a subset $U$ its principal inverse satisfies $0\le(P_{UU})^{-1}\le(P^{-1})_{UU}$ entrywise. Expand the inverse by a nonnegative geometric series in $I-P/b$ with $b>\|P\|$, restricting all intermediate indices to $U$ for the first inverse. Hence
$$
 0\le (C_{UU})^{-1}-(A_{UU})^{-1}
     =(C_{UU})^{-1}(DA^{-1}D)_{UU}(A_{UU})^{-1}
     \le (C^{-1}-A^{-1})_{UU}
$$
entrywise.

Take $U$ to be all unrevealed sites including $i$. The two diagonal entries on the left are precisely the variances given $H_i$ and given $H_i,Y$. Both are bounded below by a constant by conditioning even on all other lattice sites, with bounded bare diagonal. By the temporal image sum of HL268 §3, the full difference on the right has constant diagonal
$$
        s^{-3}\sum_j \frac{\coth(M\omega_j/2)}{2\alpha_j}
                              \operatorname{sech}^2(M\omega_j/2).
$$
Here $\alpha_j=\sinh\omega_j$ as in CR266. The single-row variance per mode is the zero-lag value of $\sum_{n\in\mathbb Z}e^{-\omega_j|t+nM|}/(2\alpha_j)$ and conditioning removes the squared correlation fraction. The zero mode costs $O(mL^2)$ before the volume divisor, or $O(m)$ for positive fixed physical mass. The other modes together cost $O(m)$ by $M\omega_j\ge c|j|$. Thus half the conditional information, one fourth the log of the variance ratio, gives the stated upper on each charge. Yet the six unit modes already fail the massless heat test by CR266, and HL268 (2) forces a nonvanishing total charge. At sufficiently large fixed massive aspect the total can be small by the sum of the per-mode information $-\tfrac12\log(1-\operatorname{sech}^2(M\omega_j/2))$ and the same domination.

**Decision.** Retain (1) on the whole nonforest list, including positions of vanishing individual charge. A strict upper on HL268's stopped cost at $t=M$ remains open, as do unselected simplicity, the nontrivial total match and the physical edge. Neither control disproves stronger spatial elimination on the isotropic Wilson law.
