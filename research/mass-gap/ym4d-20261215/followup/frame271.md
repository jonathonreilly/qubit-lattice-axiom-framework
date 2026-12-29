# RF271. Recovering the Wilson exchange through one joint singlet

29 December 2026 UTC. Working derivation, same family. [Exact finite tests](frame271.py). The action estimate uses [RC270 §§2–3](roots270.md) and [EX270 §§1–2](swap270.md). No empirical or arithmetic input.

## 1. The two different singlets

Use the ordinary isotropic four-dimensional pure Wilson SU(2) transfer $R=T/\|T\|$ with probability Haar, integrated time links, both spatial half actions and cost $\beta|1-U_p|^2/2$ per face. Let $V=s^3$, $8\mid s,M$, both sufficiently large, $\beta$ sufficiently large and $\log\beta\le V$. Write
$$
 Z_t=\operatorname{Tr} R^t,\qquad \sigma=R^M/Z_M,\qquad
 P=\operatorname{Tr}\sigma^2=Z_{2M}/Z_M^2.
$$
After tree fixing there is a residual conjugation $U(g)$, acting on every coordinate. We keep the full product Hilbert space. $U(g)\sigma=\sigma U(g)=\sigma$. The intermediate states of [EX270 (6)](swap270.md#4-the-obstruction-to-using-partial-swaps-for-the-physical-heat) need not be invariant. We change the tensor coordinates as specified below. The full swap $J$ is unchanged.

Write $U_A(g)$ for conjugation in the masked slots, $S_A$ for their exchange between two copies, $\tau=\sigma\otimes\sigma$. Use independent masks with the law of §2. For $g=\cos\theta+\mathbf n\sin\theta$, $0\le\theta\le\pi$, define
$$
 F(g)=\mathbb E_A\frac{\operatorname{Tr}\sigma U_A(g)\sigma U_A(g)^*}{P},
 \qquad W(g)=\mathbb E_A|\operatorname{Tr}\sigma U_A(g)|^2.
$$
Both are nonnegative, at most one. The estimates below have absolute constants, possibly changing between uses.
$$
 \boxed{\quad 1-CV\sin^2\theta\ \le\ F(g),W(g)\
                 \le\ \exp(-cV\sin^2\theta).\quad}                    \tag{1}
$$

Indeed $B_A(g)=S_A(U(g)\otimes I)S_A=U_{A^c}(g)\otimes U_A(g)$. Taking the trace against $\tau$ gives the integrand of $W$. Inserting $J$ gives that of $PF$, since $U_{A^c}(g)\sigma=U_A(g)^*\sigma$. For spin $j$, let $\Pi_j$ be the isotypic projection for $U$ and $d_j=2j+1$. Character orthogonality gives
$$
 p_j=\mathbb E_A\frac{\operatorname{Tr}\tau S_A(\Pi_j\otimes I) S_{A^c}}{P}
     =d_j\int\overline{\chi_j(g)}F(g)\,dg\ \ge0,\qquad \sum_jp_j=1 .
$$
In fact these are the mean squared isotypic norms of $\sigma/\sqrt P$ in Hilbert–Schmidt space under $X\mapsto U_A X U_A^*$. The mask law is independent of $g$. All spins are integers since the center acts trivially. The radial Haar density is $2\sin^2\theta/\pi$. Consequently
$$
 p_0\asymp V^{-3/2},\qquad
 \sum_{j\le L}p_j\le C(1+L)^3 V^{-3/2},\qquad
 \sum_{j>L}p_j\le CV/[L(L+1)]\quad(L>0).                             \tag{2}
$$
For the upper tail, $F$ is central by global invariance. Use $F=\sum p_j\chi_j/d_j$ and Fatou on $(1-\chi_j/d_j)/\theta^2$ at zero, with limit $2j(j+1)/3$. Thus the signed exchange is positive spin by spin, and for any desired fixed relative accuracy the mean is carried by spins between a small and a large constant times $\sqrt V$. **Every positive spin here is in the transfer null space.** This is a statement about the chosen coordinates and mask average, not a physical energy for $j$.

There is a way to use a singlet nonetheless. Take $k$ auxiliary thermal pairs and the tested pair, with independent masks. Average $B_{A_0}(g)\otimes\cdots\otimes B_{A_k}(g)$ over **one** Haar $g$. For each realized mask array this is a projection (an average over masks then gives a positive contraction), conjugate by the partial swaps to the single diagonal singlet on the first members. The auxiliary-only success and the signed trace with $J$ inserted on pair zero are
$$
 D_k=\int W^k\,dg,\qquad T_k=P\int W^k F\,dg .
$$
For every integer $k\ge1$,
$$
 \boxed{\ D_k\asymp(kV)^{-3/2},\quad
   0\le P-T_k/D_k\le CP/k,\quad
   0\le 1-D_{k+1}/D_k\le C/k.\ }                                    \tag{3}
$$
Integrate (1) on $\min(\theta,\pi-\theta)\le c'/\sqrt{kV}$ for the lower bound. For both errors integrate $CV\sin^2\theta$ against the Gaussian upper to get $O((kV)^{-3/2}/k)$ before division. Separate projections instead give $D_1^k$ for the auxiliary success. The polynomial cost is for **one joint constraint**, which allows the spins to cancel. It would be false to replace this by separate physical constraints or to insert powers of $R$ in the middle.

## 2. Coordinates and a large rotation test

Start with the tree and coordinates in [TR270 §1](spin270.md). In direction-one columns at even-even horizontal bases, divide the vertical steps $1,\ldots,s-1$ into full successive blocks of $2K$ and a remainder. $K$ is an even absolute constant fixed below. Write $X_i$ for the tree-fixed horizontal link in a column. Retain the increments $Y_i=X_i X_{i-1}^{-1}$ except that **at the very last step of each full block** retain $X_i$ itself instead. This is a triangular Haar-preserving change commuting with conjugation. The three winding seeds remain. In the first $K$ steps of each full block select each even step independently with probability $1/2$. Include no other slots. This makes each chosen conjugation affect at most $2K$ raw horizontal links.

Let $E=\{S\le HV\}$ for the spatial action and $H$ a large fixed constant. By EX270 (3), for every $t\ge1$ the probability $p_t(E^c)$ under the row density $R^t(x,x)/Z_t$ and $\|\mathbf1_{E^c}R^{1/2}\|^2$ are at most $e^{-cV}$.

Now conjugate the eligible even slots by arbitrary **fixed**, possibly different, $h_i$. Call the transformation $L$. Suppose at least half the full blocks across all selected columns have at least $K/32$ such slots with $|\operatorname{Im}h_i|\ge1/4$. Then
$$
      p_t(L^{-1}E)\le e^{-cV}\quad(8\mid t),\qquad
      \|\mathbf1_{L^{-1}E} R^{1/2}\|^2\le e^{-cV}.                     \tag{4}
$$
For the norm, as in EX270 impose the event only on the even rows of a long ordinary thermal circle before taking trace roots at fixed cutoff.

Here are details of the test. Restore raw links and freeze all except the direction-one links at odd slots immediately preceding the indicated rotations in the good blocks, in each tested even row. They miss the tree and no two share a face, including over the seams. Thus they are conditionally independent. Each tree-fixed $X=X_i$ has density proportional to $\exp(a\cdot X)$ against Haar with $|a|\le6\beta$, since the gauge transports are fixed. The two consecutive multipliers on recombination have product
$$
 h X_{i+1} X^{-1} h^{-1} X X_{i-1}^{-1}.
$$
The random part $X^{-1}h^{-1}X$ is diffuse in the sense of TR270 §2, with a fixed sufficiently small chord constant $\delta$. In fact after translating the pole of $a$ to $1$ and rotating the axes, the unit imaginary direction undergoing conjugation may be taken to be $\mathbf i$. Its preimage of any angular cap is a union of circles in $S^3$. In complex coordinates $X=(z_1,z_2)$ adapted to this circle action, $|z_2|^2$ is uniform on $[0,1]$ under Haar, and the projected imaginary direction is uniform on $S^2$. Conditional on that direction, Haar is uniform on a circle and the average of $\exp(|a|\operatorname{Re}z_1)$ is at most $C e^{|a|}/\sqrt{1+|a|}$, by integrating $\exp(|a|\cos u)$ on the circle (the circular average increases with its nonnegative amplitude by its even series). The whole normalizer is at least $c e^{|a|}/(1+|a|)^{3/2}$ by the pole ball. Thus the projected density is at most $C(1+|a|)$ and each chord ball of radius $\delta/\sqrt\beta$ in the conjugacy class has probability at most $C'\delta^2$, using $|\operatorname{Im}h|\ge1/4$. Choose this below $1/4$.

For each full block test the direction-$12$ face at a common offset $z=K,\ldots,2K-1$ from its start. Its other links are fixed. The reset at $2K$ ensures the next block's starting link is fixed. For any fixed offset the faces in good blocks are independent given the pins. With $\alpha=1/192$, choose $L_0$ so large that $\alpha L_0^2/64>H$, then choose even $K$ with $\lfloor K/32\rfloor\ge2048 L_0^2/\delta^2$. TR270 §2 applied to just the diffuse multipliers gives miss probability at least $2\alpha$ for a target chord $L_0/\sqrt\beta$ when $\beta$ is sufficiently large. There are at least $V/(32K)$ good blocks for $s$ large. If **every** offset had more than an $\alpha$ fraction of misses, their distinct faces would exceed $HV$. Pay the union over $K$ offsets per tested row. The lower binomial tail costs $e^{-c_K V}$ per row, independently conditional on the frozen links. This proves (4), including the norm by the indicated repetition. Testing only one terminal per block without the offset argument would lose a factor $K$ in the action test.

## 3. Amplify the masks on a common spectral measure

For a fixed $g$, the rotations in different slots commute. On a unit vector or a trace-one density let $\Phi$ be the mask average of their matrix coefficient. In the joint spectral measure write $z_i$ for their eigenphases and $b(z)=\prod_i[(1+z_i)/2]$. For every positive integer $h$,
$$
 |\Phi|^{2h}=\left|\int b\,d\mu\right|^{2h}
 \le\int |b|^{2h}\,d\mu
 =\mathbb E_d\int\prod_i z_i^{d_i}\,d\mu .                            \tag{5}
$$
Here $d_i$ is the difference of two independent $\operatorname{Bin}(h,1/2)$ variables, independently at each slot. Apply this to the adjoint action on the Hilbert–Schmidt unit $\sigma/\sqrt P$ for $F$, and to $U_i(g)\otimes U_i(g)^*$ on the density $\tau$ for $W$. The latter is a commuting family at fixed $g$. For $u=\sin^2\theta>0$ take $h=\lceil1/u\rceil$. Then
$$
 \mathbb E|\operatorname{Im}(g^{d_i})|^2
        =[1-(1-u)^h]/2\ge (1-e^{-1})/2.
$$
Thus the probability of exceeding $1/4$ in norm is at least $1/4$. A binomial tail within each block, then across blocks, gives the hypothesis of (4) except with probability $e^{-cV}$, increasing $K$ once if needed.

The coefficient at these powers is exponentially small on good arrays. In the Hilbert–Schmidt realization of $F$ the two variables of the normalized kernel have marginal $p_{2M}$. Its transform rotates both variables. Compare the two unit vectors by splitting the first variable over $E,E^c$ and use Cauchy with (4) and EX270 (3), also valid with inverse rotations. In $W$ use the purification $\sigma^{1/2}$ for each trace, with marginal $p_M$. Bad arrays cost at most one. Taking the $2h$th root proves the upper in (1). This argument repeats the mask on a **single spectral point** before integration, with the root cost intact. Raising a measured expectation to a power is a different operation.

## 4. The other side of the estimate

The analogous lower uses actual Wilson scores. For the arc kernel $K_l=R^l/\sqrt{Z_{2l}}$ let $X$ differentiate the mask action along a unit quaternion axis at one end or both simultaneously. The two joined arcs give the ordinary circle of period $2l$. Conditional on both ends the logarithmic derivative of $K_l$ is minus the conditional mean derivative of one arc action. Reflection gives the same conditional mean on the other arc, including the half weights. Thus with $\mathcal S$ the full action,
$$
 \|XK_l\|_2^2\le \tfrac14\mathbb E_{2l}(X\mathcal S)^2
                 =\tfrac14\mathbb E_{2l} X^2\mathcal S .
$$
The derivative on the right acts on the two cut rows as specified, with raw transported temporal pins fixed. The flow preserves Haar by the triangular change, so the equality follows by integration by parts. One can fix both spatial trees before sampling the arcs, since the time transports are integrated with Haar.

For either derivative, $|X^2\mathcal S|$ is bounded by $C_K$ times the sum of the costs of the touched faces and the vertical faces defining the moved increments. Indeed a conjugated $Y$ has first and second derivatives bounded by $C|1-Y|$. Each affected raw link is a product with at most $2K$ such factors and each increment occurs in at most $C_K$ touched faces. Differentiate the squared chord twice and use $2ab\le a^2+b^2$. A row and its adjacent temporal layers have expected cost $O(V)$ uniformly at periods $M,2M$. To see this, write $N=2lV$, fix the four-dimensional tree, and integrate the triangular faces as in RC270 §2 in four directions. There are $3N+1$ nontree links and four seeds, giving the upper $e^{CN}\beta^{-3(3N-3)/2}$ at coupling $\beta/2$. The identity balls on all nontree links give the lower $e^{-CN}\beta^{-3(3N+1)/2}$ at $\beta$. Jensen applied to the ratio bounds $\mathbb E_{2l}\mathcal S$ by $CN+12\log\beta$. Use time translation and $\log\beta\le V$.

Consequently $\|XK_l\|_2^2\le CV$. The squared distance to its rotation is at most $CV\min(\theta,\pi-\theta)^2$ by unitarity. Use $l=M$ with both ends for $F$ and $l=M/2$ with one end for the trace in $W$. Taking the real inner product, and squaring for $W$, proves the lower in (1).

## 5. A test of the entire heat

The projection in (3) need not commute with $J$. A bounded experiment is available without assuming commutation. Apply the swap sign measurement first, then test the joint projection. Since $\tau$ commutes with $J$, the expected sign times success is $T_k$ and success has mean $D_{k+1}$. Independent trials estimating $T_k/D_k$ to fixed additive accuracy $\epsilon$ at failure probability $\zeta$ take $O((kV)^{3/2}/(\zeta\epsilon^2))$ trials by Chebyshev for the numerator and a separate auxiliary denominator. Each numerator trial uses $2(k+1)$ independently prepared copies of $\sigma$ and one common group constraint. This counts ideal measurements only. Neither preparation nor evaluation of a classical contraction is supplied.

On [UV235](outside235.md) take $s=2M$, $8\mid M$, $M/m\to A_0>0$. A lower bound on $T_k/D_k$ by $41/50$ with fixed slack suffices even at fixed $k$ by (3). Indeed $P\le p^2+(1-p)^2$ and $P\le p$, where $p=1/Z_M$. Hence $p>9/10$ and [OR263 (1)](orbit263.md) applies on its inputs to the ordinary complement at every subsequent wait on all larger cubes. If $P$ has fixed slack, a sufficiently large fixed $k$ suffices too. This answers the intermediate projection problem for one shared singlet only. A single physical projection on the unassisted pair loses all but order $V^{-3/2}$ in the mean.

Adjoin an unrotated two-state transfer with eigenvalues $1,r$, leaving its coordinate in $A^c$. $F,W$ and all of (1)–(2) are unchanged. The tested ratio is multiplied by $(1+r^{2M})/(1+r^M)^2$. This tends to $1/2$ for $r=e^{-1/m^2}$ regardless of vanishing stationary weight, equals $1/2$ for a static bit and tends to one on increasing $A_0$ after the limit for $r=e^{-b/m}$, $b>0$. The six lowest oscillators of [CR266 §1](crit266.md) multiply it by at most $\tanh(\pi/2)^6+o(1)<41/50$. Thus neither the angular estimates nor the normalization alone can decide the heat.

**Decision.** Retire low intermediate spin truncation for these masks. Keep the common projection only with its absolute signed numerator. The next test is to bound its negative-swap success by less than $9D_k/100-(D_k-D_{k+1})/2$ with uniform slack in units of $D_k$, since $T_k=D_{k+1}-2\Pr(-,\mathrm{success})$. The multiplicative loss in (3) is controlled. A bound on that negative probability, the nontrivial total interacting match, unselected simplicity and a physical edge remain open. [Sources and comparison](sources271.md).
