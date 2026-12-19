# FP69. Removing the short loops from the pinned Wilson force

19 December 2026 UTC. Input 3673d6bb4. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the local Wilson estimates cited in [IM69](image69.md). Independent verification open.

Use [EP68](endpoint68.md)'s ordinary Wilson torus, spatial side $s$ even and time period $2B=4d$, $N=3s^3$. Take the complete spatial rows $X,Y,Z$ at times $0,d,2d$. The starting score of the first step $A$ including its temporal links and the spatial half weight is $u_A$. Put
$$
  \Pi=E(\cdot\mid X,Y,Z)-E(\cdot\mid X,Z),\qquad
  p=\Pi u_A,\qquad N j(0)=2E|p|^2.
$$
For large $\beta,s,d$, with $\lambda=\sqrt\beta$, and allowing fixed powers of $\log(2\lambda)$ in $\lesssim$,
$$
 \boxed{\displaystyle
 \max_e E|p_e/\lambda|^2+\frac{j(0)}{\beta}
             \lesssim \min(s,d,\beta^{1/3})^{-4}.}                 \tag{1}
$$
This is for the **full** conditioning at the starting row. In fact the same per-link bound holds for any two nested observations containing $X$ and otherwise supported off the forward patch below. The claim for that variant concerns the difference of the two predictions of the forward electric face, with $d$ replaced by the available distance. At fixed coupling the estimate has a floor. Keep EP68 for its variance and information comparison.

It suffices first to work with $\sqrt\lambda\le R\le\lambda^{2/3}$ dyadic and $\min(s,d)$ a sufficiently large multiple of $R$. Keep $T\asymp\sqrt\lambda$ and $D\asymp\lambda^{1/3}$ from IM69. In this proof all divergent fields discarded under $\Pi$ avoid the observed links. Estimates of **unconditional** second norms can use the entire torus.

## 1. The projected core

Center a side-$64R$ dyadic grid about $o$, the base of the starting link, using the offset and clamping of IM69 §2, now centered at $o$. Write $G$ for these paths from $o$, $V$ for the resulting framed links, $F_z^G=\operatorname{Ad}_{G_z}F_z$. At $1+|z-o|\asymp r\le D$ take the local coefficients $C_z=\lambda f(V)$ in IM69 §2 with local side $s_z=u\le C r$. We show
$$
        \|\Pi(C_z F_z^G)\|_2
                  \lesssim (u^2+u^{3/2}\sqrt r)/\lambda .          \tag{2}
$$
It matters that the coefficient is a function of closed words, even when its path uses links of $X$.

### Approximate the whole coefficient by a sum in individually chosen frames

We first establish
$$
            \|\Pi C_z\|_2\lesssim(u^2+u^{3/2}\sqrt r)/\lambda .     \tag{3}
$$
Taylor expansion at identity replaces $C_z$ by its linear terms in the scaled imaginary parts of the local $V$'s, with second-norm error $\lesssim u/\lambda$ by SR40 and the real chord identity. The same estimate holds for inverses. A local $V$ compares two descents, one extended by an edge. After their common prefix they are two monotone paths with the same endpoints in side $O(u)$. Clamping preserves this property. Sort the suffixes to the same coordinate order. Interchanging adjacent runs of distinct axes sweeps a rectangle by unit swaps with no repetitions within that rectangle. One can move successive steps past the other run, so at intermediate stages there are at most a bounded number of extra runs. With $O(J)$ original runs there are $O(J^2)$ such rectangles, $J=\log(2\lambda)$. Keep the prefix from $o$ for the color. Its actual reduced length is $O(r)$ by the centered offset.

In one swap the loop is left multiplied by a conjugated elementary face or its inverse. Telescope its scaled imaginary increment, writing $U$ for the previous loop, $S$ for the conjugating path to the swept face $i$. The increment is
$$
  \pm\operatorname{Im}\big((\operatorname{Ad}_{S}F_i) U\big)
                  +\lambda(\operatorname{Re} U_i-1)\operatorname{Im} U .
$$
The last term costs $O(1/\lambda)$ per swap. Compare the first term to $\pm L_i$ in **that face's own** centered frame of IM69 (1). In the matrix multiplying $F_i$ the difference $A_i$ has size $\lesssim\sqrt r/\lambda$ at logarithmic order by the previous-loop chord and the comparison of the two paths of side $O(r)$. Its scaled gradient costs at most $C\sqrt r/\lambda$ up to logs by length. Each entry is a bounded sum of products of path factors. The total unsigned multiplicity list $\nu$ satisfies
$$
        \|\nu\|_{\ell^1}\lesssim u^2,\qquad
        \|\nu\|_{\ell^\infty}\lesssim1,\qquad
        \|\nu\|_{\ell^{4/3}}\lesssim u^{3/2}.
$$
Apply IM69 (3),(5) to the sum of the differences. The contraction costs $\lesssim u^2/\lambda$ since $K$ sums on each path and every scaled derivative insertion carries $1/\lambda$. The residual fits the same bound. Young with $K_T,\nu$ in $\ell^{4/3}$ gives a divergence cost $\lesssim u^{3/2}\sqrt r/\lambda$. This saves a factor $\sqrt u$ in the large path error compared to multiplying a one-swap estimate by the area. The retained list of $L_i$ has projection of norm $\lesssim u^2/\lambda$ by IM69 (1), since every $B_i$ is given and every varied link avoids the observations. This proves (3).

### Multiply by the face

First replace $F_z^G$ by $L_z$ from IM69 at second-norm cost $\lesssim\sqrt{ur}/\lambda$ in the product. Indeed the two paths to $z$ have length $O(r)$, and $\|C_z\|_q\lesssim\sqrt u$ at every fixed order by SR40. Insert IM69 (1). The $W_z$ term costs $\lesssim\sqrt u/\lambda$ by interpolation as in IM69. The term with $B_z$ has projection $(\Pi C_z) B_z$ entrywise, with the bound in (3) by the logarithmic moments of $B_z$ and interpolation of (3) with the polynomial supremum.

For the last term use
$$
     C_z\mathcal D a_z=\mathcal D(C_z a_z)+(\partial C_z):a_z .
$$
The projection of this divergence vanishes. For the contraction each link variation is multiplied by a scalar of absolute size at most $C K(b-z)$ and sums over the same three colors used for $L_z$. On a short suffix, transport its generator into the outer frame. The path in $a_z$ to any insertion on the suffix is within side $O(r)$ of $o$ by IM69, as is the path from the outer frame. At identity and with the two transports aligned, the derivative of $f$ gives a cross product of the inserted color with itself, hence zero, separately for every insertion and sign. The scaled derivative cancels the $\lambda$ in $C_z$. The cost of undoing that alignment and restoring the local links is $\lesssim\sqrt r/\lambda$ by SR40. On a common prefix the derivative is a commutator with a deviation of size $\lesssim\sqrt u/\lambda$. The scalar kernel sums on the paths, so the total contraction costs $\lesssim\sqrt r/\lambda$. This proves (2), including the case of a bottom face where $a_z=0$.

With $|w_z|\le C r^{-3}$ the weighted sum of the right of (2) over the shell costs $\lesssim r^2/\lambda$, by the count $C r^4/u$ at side $u$. Summing up to $D$ and reinstating the factor $1/\lambda$ in IM69 §2 gives
$$
        \left\|\Pi\sum_{r\le D}\sum_{z\text{ in shell }r}
                  w_z C_z F_z^G/\lambda\right\|_2
                    \lesssim D^2/\lambda^2\lesssim R^{-2}.          \tag{4}
$$
The corresponding unprojected norm need not have this gain.

## 2. The exterior shells

For $D<r\le C R$ one has the unconditional estimate
$$
           \left\|\sum_{z\text{ in shell }r} w_z C_z F_z^G\right\|_2
              \lesssim r^{-1}+r/\lambda+\lambda^{-1/3}.            \tag{5}
$$
This uses the reversed derivative calculation of [H37 §2](heat37.md). Here are details for the clamped paths. The residual and contraction in IM69 (3) cost $\lesssim r/\lambda$ as in IM69 §3. For the latter the inner path of (2) there is centered at $z$, so an insertion on a suffix of length $O(u)$ compares paths at side $O(u)$ even if $u>T$. A longer common prefix still acts by conjugation.

For the summed field $a$ of that divergence put $f_z=|w_z|\sqrt{s_z}$. We have
$$
        \|K_T*f\|_{\ell^2}\lesssim1,\qquad \|f\|_{\ell^2}\lesssim r^{-1}
$$
by IM69 (7) and the seam count. The first norm bounds the counting second norm of the entrywise fourth norms of $a$. It also bounds the Hilbert–Schmidt second norm of $\partial a$ by the path derivative estimates of IM69. Use H37 (8). The bracket and the final face discrepancy cost $\lesssim\lambda^{-1}$ in the square. The transported curl has second norm $\lesssim r^{-1}+\sqrt T/\lambda$ by the inner-frame argument of IM69 (4) using the last two estimates.

In the scaled gradient, terms differentiating the rotation of a singleton, the outer rotation of a face or a common conjugation have Hilbert–Schmidt second norm $\lesssim\sqrt R/\lambda$ by the first convolution bound. This includes paths depending on the varied field index. Their contribution to the **reversed** product is $\lesssim\sqrt R/\lambda$ by Cauchy. For the derivative on short suffixes the entrywise second norm at output link $b$ and derivative link $c$ is bounded by
$$
           C\sum_z |w_z| K_T(b-z) M_z(c)
$$
with $M_z$ the deterministic occurrence count on boundedly many monotone suffixes of length $O(s_z)$. The sum of the reversed products of these majorants is at most
$$
 C\sum_{z,z'} |w_z w_{z'}| (K_T*M_z)(z')^2
       \lesssim \|w\|_\infty\sum_z |w_z|s_z\lesssim r^{-2}.
$$
Indeed first pair the two orders by the arithmetic mean of the squares. Then $\|K_T*M_z\|_{\ell^2}^2\le C s_z$ since $K*K(x)\le C(1+|x|)^{-2}$ by dyadic convolution, summable on every monotone path by linear growth inside balls. Clamping deletes steps and preserves monotonicity. These estimates prove (5) since $\sqrt R/\lambda\le\lambda^{-2/3}$. Using the full squared gradient in place of this reversed product would lose the power.

## 3. The cutoff shell at the starting link

Use (6) of IM69 with $a=0$ in the electric orientation of $e$, replacing $T$ by $R$ and using the outer grid $G$. Its cutoff error is the sum of forward electric faces with weights $\psi_t+\psi_{t+1}$, $t\ge0$. We show it costs $\lesssim R^{-2}$ in second norm. For $\psi_0$ alone use IM69 (4) on the single layer with $\ell^2$ norm $O(R^{-5/2})$ and $\ell^1$ norm $O(R^{-1})$.

For each $t\ge1$ pair the two faces at $t$ and $t-1$ of weight $\psi_t$ by the spatial path at $t$ and its incoming time link for the earlier face, transporting to $o$ first along the time axis as in [SH67 §1](shell67.md). The cost of the sum in those paths is $O(R^{-2})$ by [EP68 §3](endpoint68.md). To specify the scale dependence, the one-row argument there uses a field of norm $\|w\|_{\ell^2}$ with scaled derivative at most $C\sqrt R\|w\|_{\ell^2}/\lambda$ and the first divergence bound in PR68 (4). Conditional on the row and its opposite, the two adjacent step scores are independent identical copies, so their difference has the second moment of their centered sum. Hence the paired row costs $C\|w\|_{\ell^2}$ here too. Reflection across intervening rows makes the negative even-lag forms positive semidefinite. Testing a constant weight on $8R$ even rows bounds the sum of these forms through lag $6R$ by the zero-lag form. Polarize at the two endpoints, sum separately on each parity, then use $\sum_t\|\psi_t\|_{\ell^2}^2\le CR^{-4}$. This argument needs $\sqrt R/\lambda$ bounded, without the shorter range imposed in EP68 for its other estimates.

For the change from $G$ to these paths, the matrix difference and its scaled derivative cost $\lesssim\sqrt R/\lambda$ by SR40 and length. Use IM69 (3),(5) with $\|w\|_{\ell^1}=O(1)$ and $\|w\|_{\ell^2}=O(R^{-2})$. The divergence costs $\lesssim(\sqrt R/\lambda) T R^{-2}\lesssim R^{-2}$. The residual costs $\lesssim\sqrt R/\lambda^2$. The contraction costs the latter as well. Indeed in each path separately the inserted color from the inner tree, transported to the output along the prefix, brackets the final transported same color. The difference between its two routes has norm $\lesssim\sqrt R/\lambda$ by SR40, and the scaled derivative has another $1/\lambda$ with a summable kernel. This proves the asserted shell bound.

## 4. Assemble the prediction

The exact identity in IM69 §2 at radius $R$ gives the electric face at $e$ as a bottom term, a divergence avoiding the pins, the cutoff shell, the local terms and real errors. The first two terms vanish under $\Pi$. Use (4), (5) divided by $\lambda$ and summed over the exterior shells, §3 and the real errors to get
$$
 \|p_e/\lambda\|_2\lesssim
     R^{-2}+\frac{D^2}{\lambda^2}+
       \frac1{\lambda D}+\lambda^{-4/3}+\frac R{\lambda^2}
       \lesssim R^{-2}.
$$
Here the electric face is precisely the forward scaled score less the spatial half score known on $X$. For $\min(s,d)\ge C_1\sqrt\lambda$ choose $R$ within a fixed factor of $\min(s,d,\lambda^{2/3})$, with enough room. Below that size use EP68 (3)–(4) at a small multiple of $\min(s,d)$ rounded down to a dyadic, giving the same assertion up to logarithms. Its proof likewise discards only bottom terms and divergences avoiding the pins. This proves (1).

For example, when $s,d\ge C_1\beta^{1/3}$ the upper for $j(0)/\beta$ is now $\lesssim\beta^{-4/3}$, compared with $O(\beta^{-1}\log^3(2\beta))$ in EP68. None of these estimates rules out a tail proportional to $d^{-4}$ at arbitrarily large $d$. No starting derivative of the new remainder was estimated here.
