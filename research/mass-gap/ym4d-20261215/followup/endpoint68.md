# EP68. A larger range for the full pinned Wilson force

19 December 2026 UTC. Input 4d6b345d7. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Independent verification open.

Use [IN68](interior68.md)'s Wilson tori and notation. With even spatial side $s$, time period $2B=4d$, $N=3s^3$, read the complete rows $X,Y,Z$ at $0,d,2d$. As in [VA67](variance67.md), $u_A$ is the unscaled starting score of the first step $A$ including temporal links, with the half spatial weight, $u_C$ the reverse one. Put
$$
 p=E(u_A\mid X,Y,Z)-E(u_A\mid X,Z),\quad
 \Sigma=\operatorname{Cov}(u_A\mid X,Z),\quad
 N j(0)=2E|p|^2,\qquad \delta=I(A;Y\mid X,Z)/N .
$$
For all sufficiently large $\beta,s,d$, put $M=\min(s,d,\beta^{1/4}\log^{-3/4}(2\beta))$. Then
$$
 \boxed{\displaystyle
   \frac{j(0)}{\beta}+\frac{E[p^t\Sigma p]}{\beta^2 N}\le C M^{-4},
       \qquad \frac{j(0)}{\beta}\le C M^{-2}\sqrt\delta .}           \tag{1}
$$
These are upper bounds at finite sizes. The second bound retains the full coefficient also for arbitrarily small $\delta$. At fixed coupling neither bound gives exponential decay.

## 1. The forward identity

Let $R$ be dyadic, $L=\log(2R)$, $\lambda=\sqrt\beta\ge R^2$ and all periods at least $4096R$. For this step an arbitrary even time period suffices. For any fixed spatial edge $e=(o,i)$ use the grid and clamped paths $G_z$ of [WA67 §2](ward67.md) in the nonnegative half of the box about $o$. Write $F^G$ for the scaled imaginary faces rotated by these paths. All paths to vertices in the starting plane use only $X$. The input in the following formula is **the original unconditioned Wilson law**.

Use [SH67 (3)](shell67.md) at radius $R$ with the $0i$ two-form $H(t,x)=g(t,x)+g(t+1,x)$ and put $h=d_{\rm c}^* H$, $l=d_{\rm c}H$. Use only temporal links and cubes at $t\ge0$ and spatial links at $t>0$ in
$$
   \langle h,d_{\rm c}^* F^G\rangle +\langle l,d_{\rm c} F^G\rangle . \tag{2}
$$
In the first pairing subtract, componentwise, $\mathcal D$ of the field equal on each such link $b$ to $h_b\operatorname{Ad}_{G_{\mathrm{base}(b)}^{-1}}\xi$ for output basis color $\xi$, zero elsewhere. Call the resulting vector $J$. Define
$$
        v_e=\mathbb E_{\rm grid}\left[J+
            \sum_{t\ge0,x}(\psi_t+\psi_{t+1})(x) F^G_{0i}(t,x)\right].
$$
The exact identity for the forward face $E_0(o)$ is
$$
   E_0(o)= v_e - T_e(X)+\mathcal D a,\qquad
   T_e(X)=\mathbb E_{\rm grid}
            \langle C_s H(0),F^G_{\rm spatial}(0)\rangle ,           \tag{3}
$$
where $a$ is the averaged subtracted field and $C_s$ the forward spatial curl. Indeed on positive faces the counting coefficient of (2) is $\Delta H$ since $h$ vanishes on the spatial links at zero. On bottom spatial faces only the cube term survives, with $l_{0ij}=-(C_s H)_{ij}$ and a negative incidence. This is the boundary calculation of [KL67 §1](kernel67.md), retaining the grid transports. In particular $\mathcal D a$ has zero conditional mean given $X$ and any rows outside the support of the **varied links**, by integration in those links. All variables in $v$ lie on the forward arc including $X$ for the four-row application.

We prove
$$
                \|v_e\|_2+\|\partial_X v_e\|_2
                       \le C(R^{-2}+L^{3/2}/\lambda).                \tag{4}
$$
The derivatives hold other raw links fixed and include the factor $1/\lambda$.

## 2. The interior terms

In a link incidence in $J$ the action derivative gives the signed face rotated by a path through the link base and the short face prefix, including the inverse step for a reverse occurrence. Its difference from the counting incidence has the first form of [PR68 (1)](product68.md), with relative rotation a bounded word in grid neighbor transports. The weights are bounded by $C(1+|y|)^{-3}$, at total absolute sum $O(R)$. Thus PR68 §4 and (3) there give cost $C L^{3/2}/\lambda$ for the averaged difference, including derivatives.

In the divergence of the link direction itself, an occurrence of $b$ in the path to its base contributes, up to sign and $2/\lambda$, a sum of
$$
 e_\alpha\cdot
  \big((\operatorname{Ad}_{G_z^{-1}S}e_\alpha)
                       \times\operatorname{Ad}_{G_z^{-1}}\xi\big)
$$
where $z$ is that base and $S$ the prefix to it at the occurrence. Replace the first rotation by identity to obtain zero. The comparing loop costs $C R/\lambda$ in second norm by W10.6 and the segment bound. The scaled derivative of the displayed expression costs $C\sqrt R/\lambda$ pointwise. Thus the total cost of this part is at most $C R^2/\lambda^2$ by bounded multiplicity and the stencil sum.

For each cube in (2), telescope the two orders of adjacent swaps in IN68 §2. Write each of the three ratios as $1+D_j$, where $D_j$ is a transported oriented face minus identity. The linear imaginary terms of the product difference after scaling give the counting incidence up to sign and neighbor rotations, treated as above. In quadratic products
$$
 \operatorname{Im}(D_jD_k)=
    \operatorname{Im}D_j\times\operatorname{Im}D_k+
    \operatorname{Re}D_j\,\operatorname{Im}D_k+
    \operatorname{Re}D_k\,\operatorname{Im}D_j .
$$
The scaled cross product has exactly the second form of PR68 (1), including possible orientation signs. The real defects are minus half the squared chords. The other products, including the cubic, therefore cost $C/\lambda^2$ per cube after scaling, also for the derivative. Indeed each chord and its scaled derivative have all fixed norms $O(1/\lambda)$ by H17.3 and the path product rule. PR68 now bounds the averaged cube terms by $C L^{3/2}/\lambda$. This treatment keeps the terms linear in a transported face inside the sum until the second variation has been taken.

## 3. The forward shell

Change the paths for the paired weights $\psi_t$, $t\ge1$, to the row paths and incoming edge of SH67 §1, and use spatial coordinate paths for the remaining $\psi_0 E_0$. The change costs $C L^{3/2}/\lambda$ by PR68, since each coefficient in the path comparison costs $CR/\lambda$ in its size test and the shell weights are $O(R^{-4})$.

We improve the one-row estimate for the paired observable $O_t(w)$ of SH67 to $\|O_t(w)\|_2\le C\|w\|_{\ell^2}$. On the middle row use the vector field $V$ whose active components are $w(x)\operatorname{Ad}_{P_{t,x}^{-1}}\xi$ in the spatial paths of that row. The derivative through the paths obeys $|\partial V|^2\le C R\|w\|_{\ell^2}^2/\lambda^2$. Apply PR68 (4) on this row. Given the middle and opposite rows, the two step scores are conditionally independent copies. The centered part of $\mathcal D V$ is minus their centered sum against $V/\lambda$, since its ordinary derivative part is known on the row. The centered sum and the difference have the same conditional second moment. The latter gives the claimed estimate. This argument uses the actual paths even if they contain active links.

Now apply the even-lag sign and summation argument of SH67 §1. In detail the negative cross forms at lag $2l$ are positive semidefinite by reflection about the intervening row with opposite row held as well. The time paths cancel on common portions and the two readings have opposite reflection sign. The variance of a constant-weight sum on $8R$ equally spaced even rows bounds the sum of the negative diagonal forms up to $3R$ by the zero-lag variance. Polarize by the arithmetic mean of the two diagonal bounds and sum first at each endpoint, separately on each parity. Thus the squared norm costs at most $C\sum_t\|\psi_t\|_{\ell^2}^2\le C R^{-4}$.

For the leftover $\psi_0 E_0$, add and subtract the spatial half score $b_0$. SH67 (2) bounds the sum by $C(R^{-5/2}+1/\lambda)$ in second norm. In the weighted $b_0$ replace the transports to each incident face by its coordinate path. This costs $C R/\lambda$ per face by $O(R)$ unit swaps and fourth moments, against total weight $O(1/R)$. The remaining incidence differences $\psi_0$ once, at total absolute cost $C R^{-2}$. For the scaled starting derivative of the changed shell only faces at $t=0$ have a direct derivative, with norm $O(R^{-5/2})$ by bounded incidence. Only the remaining row-zero paths use $X$, costing $C\sqrt R/(R\lambda)$ by the product rule. This proves (4).

## 4. The two projections

Choose $R$ comparable up to a sufficiently small factor to $M$, so $\lambda\ge R^2 L^{3/2}$. Subtracting the two pin predictions in (3) eliminates $T_e$ and the divergence and gives $\Pi v=p/\lambda$, using $\Pi=E(\cdot\mid X,Y,Z)-E(\cdot\mid X,Z)$. The half spatial score is known. Thus $E|p|^2/\beta\le C N R^{-4}$. By PR68 (4) on the starting row, $E|\mathcal D_X v|^2\le C N R^{-4}$. Project this scalar first on $X,Y,Z,C$ less its projection on $X,Y,Z$, then center in $Y$ given $X,Z,C$. By independence of the arcs given $X,Z$, this gives
$$
            -p\cdot (u_C-E(u_C\mid X,Z))/\beta
$$
as in [WA67 §1](ward67.md). Its squared norm is the actual weighted variance divided by $\beta^2$. This proves the first bound in (1).

## 5. Retain the coefficient at all information levels

We need two deterministic derivative bounds, using the raw formula for $v$, before any second variation. They concern operators from the entire starting tangent array to the entire output:
$$
 \|\partial_X v\|_{\rm op}\le C R^2,\qquad
 \|\partial_X\widetilde v\|_{\rm op}\le C,\qquad
 \|v_e-\widetilde v_e\|_2+
        \|\partial_X(v_e-\widetilde v_e)\|_2\le C R^{-20}.           \tag{5}
$$
Here is the construction. Use the expansion in §2 into differences of rotations times scaled faces, products of chords and the link direction divergence. In each rotation difference write the relative rotation as a product of the bounded list of grid neighbor rotations, and telescope against identity. For example each summand then contains one factor $\operatorname{Ad}_{V_b}-I$, where $V_b$ is the grid link or inverse, and other unit factors. In the original shell keep the grid paths.

A scaled face or scaled chord is bounded by $C\lambda$, with sum of absolute scaled first derivatives $O(R)$, since paths have length $O(R)$. The unscaled path factors have corresponding derivative sum $O(R/\lambda)$. The divided divergence of a link direction costs $O(R/\lambda^2)$ in this last derivative sum. With the stencil sums this gives $CR^2$ as an absolute row sum upper. These bounds use deterministic majorants by counting occurrences for each input separately. Translate the same paths relative to every output, including the same distribution of offsets. The majorants then have the same column bound up to a constant for the finite orientations and colors. The row and column sum test proves the first estimate.

For $\widetilde v$ use smooth radial truncation, equal to identity through the indicated radius and bounded by twice that radius, with bounded differential. Clip every scaled face chord $\lambda(U-1)$ at $K\sqrt L$ in its original frame, then rotate. Clip the distinguished rotation difference for a seam of size $a$ at $C_1 a^2 K\sqrt L/\lambda$ in matrix norm. The latter truncation is inactive if every elementary scaled chord in the patch is at most $K\sqrt L$, by sorting the two tails with at most $C a^2$ elementary swaps, taking $C_1$ sufficiently large. Leave the link direction divergence as is. The values and first derivatives agree with the originals except on an event of probability at most $C R^4 e^{-cK^2 L}$ per output by H17.3. Both formulas have fourth norms at most $C R$ for the values by H17.3, bounded unscaled factors and the stencil sums. Both derivative row norms are at most $C R^2$ pointwise. This proves the error in (5) by Hölder with fixed sufficiently large $K$.

For the clipped operator, derivatives on paths including the clipped difference now cost at most $C_K R\sqrt L/\lambda$ per term in absolute row sum, hence $C_K R^2\sqrt L/\lambda$ overall. For direct face derivatives only the faces touching $X$ contribute, with total absolute stencil weight $O(L)$ by summation on a bounded number of three-dimensional layers. In a rotation error the remaining distinguished factor has grid mean at most $C_K R\sqrt L/\lambda$ by summing $a^2$ against the seam probabilities. In chord products at least one other chord supplies $C_K\sqrt L/\lambda$. Direct shell terms cost $C/R$. All the bounds again use translation invariant majorants after averaging. This proves the middle estimate of (5).

Finally use the duplicate step argument of [LT67](long67.md). Under $Q$ keep the entire forward arc and draw $C$ with its true law given $X,Z$. Under $P$ replace that draw by an independent forward step given $X,Y,Z$. The entropy is $N\delta$. For $w=v$ or $\widetilde v$ use the simultaneous starting translation $\exp(t w_e/\lambda) X_e$ at fixed other variables. If $t\|\partial_X w\|_{\rm op}\le1/2$ uniformly, the differential after the orthogonal part is identity plus $t$ times a block contraction times $\partial_X w$. The map is a diffeomorphism by local invertibility and degree one. Its log Haar Jacobian is bounded below by $t\operatorname{tr}\partial_X w-Ct^2(|w|^2+|\partial_X w|^2)$ by the log series as in LT67. The starting log weight changes by $t w\cdot(u_A+u_C)/\lambda$ up to $C t^2 |w|^2$ by the fixed-speed Hessian bound. The combined change has exponential mean one under $Q$. Only the $u_C$ term in the first variation changes mean under $P$, by $t E(w\cdot p/\lambda)$. Apply entropy duality and (4)–(5) to get, with $x=j(0)/\beta$,
$$
       \delta\ge t(x/2-C\epsilon\sqrt x)-C t^2 R^{-4},
       \qquad
       \epsilon=0\ \text{for }v,\quad R^{-20}\ \text{for }\widetilde v .
$$
For $0<\delta\le R^{-8}$ use $v$ with $t=c R^2\sqrt\delta\le c R^{-2}$. For $R^{-8}<\delta\le R^{-4}$ use the same $t$ with $\widetilde v$ and absorb $C\epsilon\sqrt x\le x/4+C'\epsilon^2$. Here $\epsilon^2\le R^{-2}\sqrt\delta$. For larger $\delta$ use the first bound of (1), and at zero use conditional independence. This proves (1) throughout. The cutoff is used only on the intermediate interval so that its small error cannot conceal a signal at arbitrarily late times.
