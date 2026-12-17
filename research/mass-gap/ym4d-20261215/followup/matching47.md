# MW47. A strip estimate using a reflected row of Wilson packets

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, matching47. Same-family working argument on the inputs of [MW46](matching46.md) and the higher moments in [MC46 §1](mwcritic46.md) at [57925d18](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/57925d18f5440fff1637650734928eddab477dcb). No empirical premise or independent verification. The sensitive steps are (3), (7) and the sum against the distant terms in (9).

## 1. Proposed implication

Use ordinary isotropic pure SU(2) in four dimensions with probability Haar and action $\lambda^2\sum_f(1-\operatorname{Re}U_f)$ in half trace, $\lambda=\sqrt\beta\to\infty$. Take even tori of shortest period $n$ or infinite time first at each even spatial side $n$. For dyadic $r\to\infty$ take
$$
       n/r^2\to\infty,\qquad r\le\lambda^{4/3-\delta},
       \qquad 0<\delta<1/100 .                                      \tag{1}
$$
The larger period margin here is intentional. A supporting calculation uses a longer row collar. On the named inputs I get [MW45 (2)](matching45.md) and [CR45 (1)](critic45.md) on (1). In particular for fixed finite lists of signed corner-tree packets $Z$, the comparison is
$$
 \limsup \mathbb E\|\mathcal L(Z\mid\mathcal E_D)-N(0,V)\|_{\rm TV}
                    \le C D^{-2},\qquad V_{ij}=\langle w_i,dd^*\Delta^{-1}w_j\rangle .
$$
Use CR45 §1's deterministic weights $O(r^{-2})$, actual common-root paths with logarithmically many straight runs in a fixed multiple of the lift, and oriented and shifted positive bases in $w$. Use its fixed dimension and $V\ge cI$ for variation, with $\mathcal E_D$ beyond $C_*Dr$ and large dyadic $D$ fixed first. The characteristic comparison and the first moment do not require that rank hypothesis.

At the stationary [MC35 §4](matching35.md) calibration with its original spacing $1/m$, dyadic $m$, $n/m^2\to\infty$, $b_m\to\infty$, $b_m=o(m)$, fixed mark and filters, and **every** crossing $q_m(\beta_m)=q\in(0,q_*)$, the consequence with [RH41](rh41.md) is
$$
             \liminf \beta_m/m>0,\qquad
             \beta_m=o(m^{3/2+\epsilon})\quad(\epsilon>0).              \tag{2}
$$
The Gaussian comparison excludes a range at the high end. It supplies no Gaussian law at the positive crossing.

It suffices to treat $r\ge\lambda^{31/25}$ by MW46. Take $0<\eta<\delta/100$, dyadic $M\asymp\lambda^{1-\eta}$, $N=r/M$, dyadic $I\asymp\lambda^{1/6}$ and $T\asymp M^{2/3}$ dyadic. Here $I\le N$. Use $\lesssim$ for fixed logarithmic losses and fixed geometric constants, including the exterior parameter where relevant. Probability norms are outer norms. Counting norms on lattice indices are marked explicitly. All local charts have side a sufficiently large fixed multiple of $M$. Take the small fixed power in [CS43 §3](seed43.md) from [AT43](thin43.md) to be $\eta$. Even the longest boxes below have sides $O_D(N^{3/2}M)=o(\beta)$ and fit with diverging margins. Choose any required polynomial failure exponent before the union over rectangles.

## 2. Local inputs and two changes of frame

Use [MW46 §§2–4](matching46.md) with the fixed-moment version of [MC46 §1](mwcritic46.md). The required version has $\|E(\widetilde W)\|_p\lesssim_p1$ for every fixed finite $p$ in each central comparison to the symmetric reference. Here $E$ is the open one-form energy norm and $\widetilde W$ cuts off the discrepancy. To spell out the moment dependency, apply MW46 (2)–(5) with the suprema of deterministic tests in $L^p$. The reference uses the iteration of [BC43 §2](cross43.md). Use Minkowski in the damped integral before taking the time bound on the two stationary marginals. In harmonic averaging use $L^p$ on a fixed deterministic row before taking the common absolute majorant on the second average. For the last absorption the two reflected copies $X,X'$ have a common conditional mean $u$ given the tangent cuts, with $2\|u\|_p\le\|X+X'\|_p$ and $\|X+u\|_p\le\|X+X'\|_p$ by conditioning again on the first half. This changes just the fixed enlargement for absorption. One can use a chart at the dyadic ceiling of $\lambda^{3/4}$ times that enlargement for all smaller sides as in MC46. Restriction and restoration errors use higher fixed polynomial moments. In particular these are estimates averaged over the true boundary data. No conditional supremum over that boundary occurs.

A normalized raw side-$M$ packet with arbitrary omissions has bounded $L^p$ up to logs, including signed traversals. One may use its own local chart, removing its incoming path in the vector norm. In a central chart its error from the signed linear curl is $O_{\log}(\sqrt M/\lambda)$ in **second** norm. This follows by [WB43 (10)](bccheck43.md) with the fourth moment above, or by the forest calculation below at $T=M$. The same second-norm estimate holds for the translated average of [MW45 §2](matching45.md) including its reverse trunk by Minkowski. The sharper $O_{\log}(1/\lambda)$ **first** error for that average uses [MP45 §§2–4](mwcheck45.md) as in MW46 §6. One may truncate any normalized raw packet norm at $\lambda^\eta$ with any prescribed polynomial tail cost by taking a sufficiently high fixed $p$. These truncations in estimates never enter a differentiated formula.

Use the smooth axial edges $U$ of MW46 §5, their product $X_p$ from a common root via a lower grid corner to $p$ in fixed coordinate order, and
$\widehat F_x=X_p K_{px}\lambda\operatorname{Im}U_x$ on the positive base in grid cell $p$, where $K_{px}$ is the translated average above. The last axis in the order will index rows. For a coarse grid of diameter $K$ steps use the following two bounds.

* The defect $\|X_i U_{i p}-X_p\|_2\lesssim\sqrt K/\lambda$ holds for bounded offsets by MW46 (7), with $U_{i p}$ a bounded rectilinear product.
* Comparing the frame of $X_i$ with a prescribed thin path to the same point in this lift costs $\lesssim\lambda^\eta\sqrt{KM}/\lambda$ in second norm. First compare one axial chain of $k$ steps with the straight path on that axis, as in MC46 §4. For clarity, use the exactly unit fallback on bad edges, take both rails on the same axis and identity connectors. Their relative products transported to a midpoint are conditionally independent reflected copies given both tangent cuts, by the slab support and reversal rule. Their expected squared difference is at most twice the expected squared difference of one from identity. Unitarity identifies the former with the doubled chord. At one step the squared cost is $\lesssim M/\lambda^2$ by the chart estimate for a straight segment and MW46's one-edge estimate. Doubling and binary concatenation give $\lesssim\sqrt{kM}/\lambda$ in second norm. Combine the boundedly many axes, then use CS43 §3 to sort the remaining signed thin runs. A short connector within a central chart costs $\lesssim\sqrt M/\lambda$ by [WB43 §4](bccheck43.md). For both estimates the unit and smooth choices agree except on events of arbitrarily small polynomial cost by MW46 §5. Only smooth edges are differentiated.

## 3. A second moment on a cube and on a row

The two estimates needed are
$$
 \begin{array}{ll}
 \|\sum w_x F^T_x\|_2\lesssim1
     &\text{on one actual side-}IM\text{ cube},\quad |w|\le(IM)^{-2},\\
 \|\sum_{t=0}^{J-1} U(0,t)Y_t\|_2\lesssim\sqrt J
     &\text{on a row of }1\le J\le C_D N\text{ consecutive grid cells}.
 \end{array}                                                       \tag{3}
$$
Here $Y_t$ is one cell's translated-average packet in its own frame with arbitrary deterministic scalar weights $|w|\le M^{-2}$ and a positive face orientation, and $U(0,t)$ follows the axial rail from its first cell. All cells have the same row axis. The cube allows signed corner trees and signed faces. Orientations and colors can be split into a fixed sum. The proof below uses no larger-scale packet estimate on the right.

First use **true** trees. For a row take positive $M$-cell trees with straight incoming paths along the row, scale all weights by $J^{-1/2}$ and start at the first corner. For a cube split its actual tree at $M$. Reflect the vector packet in a site plane perpendicular to a face axis, through its common corner or one link farther outward so even an outward face lies in the closed half. In the latter case prepend the one link from the cut to the corner, preserving the vector norm. The row also fits since it and its trees are monotone from the first corner. Add the reflected packet. As in MW46 (6), its second moment dominates twice the original one. Each scalar component $S$ of the sum uses a deterministic signed linear array $w$ of **exact zero total**, since reflection reverses the face sign and shifts the base. Keep the actual reflected word throughout.

Write $c_z$ for the maximum absolute coefficient on each actual $M$-cell times $M^2$, using separate labels at overlaps, and $B$ for the bound on $\sum c_z$ in the table. The multiplicity in any $O(M)$ neighborhood is bounded and $\sum c_z^2=O(1)$. Use the infinite Hodge potentials $d^*\Delta^{-1}w,d\Delta^{-1}w$, cut by the same function at radius comparable with $KM$, obtaining $h,l$ and $b=dh+d^*l$. Use $D_0$ large fixed for the cube and a sufficiently large geometric constant $C_0$ for the row. In $M$-grid hats $\chi_i$ let $d_i$ dominate $M$ times the maximum of $|h|+|l|$ and $M^2$ times the maximum of their first differences on the enlarged patch. Thus $\chi_i(h,l)/d_i$ is a unit patch in MW46 §6, omitting zeros.
$$
\begin{array}{c|c|c|c|c}
 & B & K & \sum d_i & \max d_i\\ \hline
 \text{cube} & C I^2 & D_0 I & \lesssim BK & \lesssim I^{-1}\\
 \text{row} & C\sqrt J & C_0 J^{3/2} & \lesssim BK & \lesssim J^{-1/2}
\end{array}                                                        \tag{4}
$$
Indeed each cell contributes at most $C_{\log}c_z(1+\operatorname{dist}(i,z)/M)^{-3}$ to $d_i$ by the kernel and its difference in [SHL44 (4)](shell44.md), summing out the cell first. Sum over the $O(K)$ radii in grid units, or along a row for the maximum. Commutators with the cutoff are included. Also $\|w\|_{\ell^2}=O(1)$, and $b-w$ is supported on the outer shell with bound
$$
 |b-w|\le C M^{-2}
 \begin{cases}
    D_0^{-5} I^{-2} &\text{cube},\\
    J^{3/2}K^{-5} &\text{row}.
 \end{cases}
$$
This is the dipole estimate from the absolute first moment $\le C M^3 B I$ or $\le C M^3 B J$. The row shell tested on $\widehat F$ therefore costs $\lesssim J^{3/2}/K\lesssim1$ in second norm by summing the individual grid cells. A collar just proportional to the row length would leave $\sqrt J$.

Here are details of the test on $S$. Use the same raw $\widehat F$ for all hats in this lift. In [MW44 (2)](matching44.md) and [CR45 §§3,7](critic45.md) use a smooth truncation $g(S)$ equal to $S$ through $\lambda^\eta B$, $|g|\le C\lambda^\eta B$, $|g'|\le1$, $|g(S)|\le |S|$. By the individual moment bounds $\|S\|_p\lesssim_p B$. Replacing $g(S)$ by $S$ and $g'(S)$ by one after the calculation costs arbitrarily small inverse powers on polynomially bounded terms. The normalized test is bounded, and all first derivatives cost at most polynomials. With $s=\|S\|_2$ I obtain
$$
 \big|\mathbb E S\langle b,\widehat F\rangle-\langle w,dh\rangle\big|
 \lesssim \frac{\lambda^{2\eta}}{\lambda}
 \left[B^2 K+BK^{3/2}s+B(\max d_i)\sqrt{KM}\right]+o(1).             \tag{5}
$$

* On a unit patch first change neighboring frames by the first estimate in §2, paying $\lesssim \lambda^\eta s\sqrt K/\lambda$ by Cauchy after truncating the raw packet norm in the estimate. Pay $\lesssim\lambda^\eta B/\lambda$ for the final short smooth connector and averaged local value error by MP45. The coexact term then vanishes exactly against the common chart differential. All differentiated hats are added with their signs as in MW45 (12).
* Pay the same latter cost for the local drift error of MW44 (2) and the normal and chart derivatives of $X_i g_i^{-1}$, with $g_i$ here denoting the vertex adjoint. These are the unit estimates of MW46 §6, with $M/\lambda$ having power slack and $\lambda/M^2=o(1)$. At fixed vertex parameters a true thin prefix costs $\lesssim1/\lambda$ in second norm per patch for the directional derivative by its logarithmically many runs, each with $O(M)$ occurrences there. Sum against the packet norms $\lesssim c_z$, paying $\lesssim B/\lambda$ per patch. Multiplication by $\sum d_i$ gives the first two terms of (5).
* For the listed cells meeting the local variation use CR45 (3) and the correction estimate there, with $c_z$ in place of $\tau^2$. Their nonlinear derivative cost is $\lesssim c_z\sqrt M/\lambda$. The deterministic coefficient pairing is bounded by $C c_z$ before its frame comparison, which uses the second estimate in §2. A cell is listed in boundedly many patches. This gives the last term. After replacing the frame, the principal term is exactly $\langle w,dh\rangle$ since the signed derivative is at the oriented positive base. Its modulus is at most $\|w\|_{\ell^2}^2$ since the cutoff leaves $dh=dd^*\Delta^{-1}w$ on the support.

Also
$$
 \|\langle w,\widehat F\rangle-S\|_2
        \lesssim \lambda^{2\eta} B\sqrt{KM}/\lambda .                   \tag{6}
$$
Use boundedly many intersections per cell after the base shift. Change frames as in §2 against the true packet truncated in the bound at $c_z\lambda^\eta$, then use the individual second-norm linearizations of §2 in the same chart. This proof also applies to an unreflected packet. The three respective costs $B^2 K,BK^{3/2},B\sqrt{KM}$ in (5)–(6) before the common factor are at most fixed multiples of $I^5,I^{7/2},I^{5/2}\sqrt M$ on the cube and $J^{5/2},J^{11/4},J^{5/4}\sqrt M$ on the row. All have power slack.

For the row, (5)–(6) and the shell give $s^2\le C+C_{\log}s+o(1)(1+s)$. This proves the normalized true version. To get the row of (3), apply the unreflected (6) using the first corner as lower grid point and the row rail as axial product. For the cube let $A$ be the finite supremum of vector second norms in (3) at that cutoff, including placements, signs and omissions. Partition its shell into $O(D_0^4)$ cubes of side $IM$ and use (6) on each at unit amplitude with a common-root incoming path in the lift. The shell costs $\le(C/D_0)A+o_{D_0}(1)$, with an absolute leading constant. Thus $s^2\le C+(C A/D_0+o_{D_0}(1))s+o_{D_0}(1)$. Sum the fixed colors and use the reflected inequality. Choose $D_0$ fixed large and absorb to prove (3). The order is essential. A union over all coefficient choices was never used.

## 4. The strip after summing the hats

In the main calculation return to the $O_D(N)$ grid. For each fixed offset from a grid cell $p$ to a patch $i$, write $C_p$ for an axial connector from $i$ to $p$ of bounded length, and put $W_p=X_p-X_i C_p$. In the frame part of the score conversion the error, before the $1/N$ factor of MW45 (12), is a sum of $W_p Y_p$ with unit-cell packets as in (3). This follows by splitting output components and face types, using the **deterministic** differentiated hat weights on the cell. The same bounded multiplier occurs on the whole score. Choose the connectors by translating one fixed pattern for each offset. After this comparison the chart at $i$ handles $C_p$ and $K_{px}$ at first cost $\lesssim1/\lambda$ per patch as in (5).

On a line of fixed transverse coordinates write $W_t$ at the last coordinate $t$. Write $U(s,t)$ for transport from $s$ to $t$ on that line. Then
$$
  \|W_t-W_s U(s,t)\|_2\lesssim\sqrt{t-s}/\lambda,\qquad s<t .
$$
In fact $X_{p(t)}=X_{p(s)}U(s,t)$ by the **last** axis choice, and likewise for the displaced line. What remains commutes $C$ past a parallel segment of length $t-s$. Split the bounded offset into single axes, using MW46 §5 on each unit-width strip, with collinear moves canceling. Use the unit version first and then the simultaneous good event. At a starting point $\|W_s\|_2\lesssim_D\sqrt N/\lambda$.

Take a covering dyadic length $O_D(N)$, padding with zero weights. On a dyadic interval $[a,b)$ with midpoint $c$, pass from the approximation $W_a U(a,t)$ to $W_c U(c,t)$ on the right half. The exact increment there factors as
$$
       [W_c-W_a U(a,c)]\, U(c,t).
$$
Cauchy and (3) bound its contribution summed over that half in first norm by $\lesssim(b-a)/\lambda$. The initial approximation costs $\lesssim_D N/\lambda$ on the entire line. Sum the levels, the $O_D(N^3)$ lines and the bounded offsets, then multiply by $1/N$. This gives **$\lesssim_D N^3/\lambda$** for the frame error in place of MW46 (9). No independence of the two rails, the row and the tested mark was used.

## 5. A localized expectation of a path error

For a cell at grid point $p$, intersect with one actual $M$-cell of a signed tree at matching linear bases. Work at normalization $|w|\le C M^{-2}$ on this intersection. Let $c$ be the corner of the actual $IM$-ancestor, $p_c$ a grid point within $O(M)$ of it and $H_c$ a short rectilinear connector to $c$. Take a rectilinear coarse product $U_{c p}$ from $p_c$ to $p$ of $O(I)$ steps. Define $e_i$ for this intersection as the difference of the two raw vector packets
$$
 \begin{split}
 &X_p U_{c p}^{\,t} H_c \ \text{followed by the actual suffix from }c
                     \text{ to the leaves and the actual signed faces},\\
 &X_p \ \text{followed by the translated average and the positive faces
                           with the prescribed signs}.
 \end{split}
$$
The superscript $t$ is transpose. Here $i$ labels intersections only. There are boundedly many per grid point for each tree. The proposed local estimates are
$$
 \begin{split}
 \|e_i\|_2&\lesssim B_*=\lambda^{2\eta}\sqrt{IM}/\lambda ,\\
 |\mathbb E\, e_i\cdot F|&\lesssim
       b_*\|F\|_2+O(\lambda^{-\infty}),\qquad
 b_*=\lambda^{-1}\left(\sqrt T+M/T+I^2\right).                       \tag{7}
 \end{split}
$$
In the second estimate $F$ is a polynomially bounded smooth raw test supported outside a sufficiently enlarged $O(IM)$ box centered at $p$. Polynomial derivative bounds suffice and the negligible term is uniform at fixed polynomial orders. The test can use links on the remote part of the incoming route. For the first estimate cancel $X_p$ as a common contraction. Use the second comparison of §2 on the local side $O(IM)$, charging the true packet at the truncated threshold, and use the two local linearizations, just as in (6).

### Integration in one chart

For a central oriented positive link $y$ and color $\alpha$ let $h_\alpha$ be the componentwise scalar inverse at $y$ cut smoothly at a small fixed multiple of $M$ as in MW44 §1, with input color $e_\alpha$ in that link direction. Write $k_j(z)=(1+|z|)^{-j}$. The bounds are $|h_\alpha|\le Ck_2$, $|\nabla h_\alpha|\le Ck_3$ relative to $y$, and the Laplacian error is $O(M^{-4})$ on an annulus. Use chart differentiation fixing the actual vertex parameters as in [SH40 (10)](shield40.md). In the restricted chart marginal one has
$$
 \mathbb E[A_y^\alpha G]=\mathbb E D_{h_\alpha}G
                    +\mathbb E[\rho_\alpha G]+O(\lambda^{-\infty}),
                 \qquad \|\rho_\alpha\|_4\lesssim M^{-1}.              \tag{8}
$$
This is the fourth-moment form of MC46 (A) on the same polynomial test convention. Here are the bounds justifying it.

* The quadratic action and divergence give $A_y^\alpha$ up to the annular term of fourth norm $\lesssim1/M$ by MW46 (2) at order four. The centered quadratic $D_{h_\alpha}P_3$ has energy Hilbert–Schmidt coefficient norm $\lesssim1$ by the $k_2^2$ row sum of [MW44 §3](matching44.md) and $\|h_\alpha\|_{\ell^2}\lesssim1$. Its reference mean vanishes by color symmetry, its mean gradient by centering. Poincaré twice and the fixed-moment iteration give this same bound in fourth norm, with the gradient in eighth norm. Transfer the exact quadratic expansion with $\|E(\widetilde W)\|_8\lesssim1$ and divide by $\lambda$. The higher action terms cost $\lesssim M/\lambda^2$ by centering in the reference, the local counting gradient bound $\lesssim1/\lambda^2$ for their directional derivative, and change along the same segment using $\|\widetilde W\|_{\ell^2}\lesssim M E(\widetilde W)$. Smooth extensions and the negligible tails are as in BC43.
* Keep both Jacobians. In [MW44 §4](matching44.md) the two-variable absolute row bound for $J'''$ at a central first entry and $\|h_\alpha\|_{\ell^1}\le C M^2$ give $\lesssim M^2/\lambda^3$ for the remainder on the polylogarithmic maximum event. For $\lambda^{-2}\langle Lh_\alpha,A\rangle$ the central counting coefficient norm before scaling is $\lesssim1$ by SH40 (11) and the diagonal Haar term. Pairing centrally costs $\lesssim M$ by energy duality and the coupling. Outside a central set extending past the support by order $M$, the row mass of $L$ is $O(M^{-2})$ by MW44 §4's rooted estimate, since the anchor $q$ contributes a bound $CM^{-3}(M^{-3}+k_3(q-z))$ there. Thus this part costs $\lesssim1/\lambda^2$. These estimates in fourth norm are $\lesssim1/M$ since $M<\lambda$.
* Insert the chart cutoff before integration by parts. Its derivative, the restriction change on raw tests and the discarded tails have arbitrarily small polynomial cost by MW46 §2 with the prescribed fixed moments. Only internal links in the central region vary. In particular the true exterior plaquette density stays in the measure.

### Removing the coarse path occurrences

First change the continuation after $X_p$ to a short connector from $p$ to the actual $M$-cell corner. The price of this change is treated below. For the two resulting local trees use a single central chart and the same left factor $X_p g_p^{-1}$. Work for each shift of the translated tree separately, retaining its reverse trunk. Delete coarse occurrences in order from the root to the leaves down to the forest inside side-$T$ cells, treating the extra trunks as coarse. At an occurrence of parent size $t\ge T$ the change is $(R_y-I)S_y$ with all the following suffixes retained, $R_y$ the signed link adjoint. The remaining descendant packet $S_y$ has $\|S_y\|_4\lesssim a_t=(t/M)^2$ by §2 and the moment bound at side comparable with $t$. A partial run before the subtree is a common rotation. For extra trunks take $t\asymp M$.

Expand $R_y-I$ in the chart. The linear term acting on $S_y$ is $\pm(2/\lambda)\sum_\alpha A_y^\alpha e_\alpha\times S_y$ in quaternion coordinates, the remainder costs $\lesssim a_t/\lambda^2$ in second norm. In (8) the logarithmic derivative error costs $\lesssim a_t\|F\|_2/M$ by Hölder with indices $4,4,2$. The derivative of $X_p$ costs $\lesssim1/\lambda$ by summing $k_2$ along its runs and the boundedly many smooth edges meeting the variation. The derivative of $F$ is zero. For the derivative of the suffix itself the important bound is
$$
       \left\|\sum_\alpha e_\alpha\times
                      D_{h_\alpha} S_y\right\|_2\lesssim a_t/\lambda .
$$

Indeed the leading signed face differential is the same signed scalar times $e_\alpha$ at the actual shifted base. Its cross product vanishes **before** any absolute values. The subsequent rotation differs from identity by $\lesssim t/\lambda$ by the maximum event and the length of the suffix. This costs $\lesssim (t/\lambda) M^{-2}\sum_{x\ {\rm in\ child}}k_3(x-y)\lesssim a_t/\lambda$. The nonlinear local derivative costs $\lesssim M^{-2}\lambda^{-1}\sum_x k_2(x-y)\lesssim a_t/\lambda$. For a differentiated suffix path at descendant side $d$, the sum of $k_2$ over occurrences there is $\lesssim 1+t^2/d^3$. Nearby parents use line summation. At distance $s\gtrsim d$ a dyadic shell uses at most $C(s/d)^4$ parents of length $O(d)$ each, at cost $O(s^{-2})$ per occurrence for distant parents. Multiply by $(d/M)^2/\lambda$ using the actual descendant second norm. Summing dyadic $d\le Ct$ costs $\lesssim a_t/\lambda$. Extra runs use line summation. All these derivatives use the chart containing both local trees. This cancellation improves the uncontracted $a_t/t$ of MC46 (B).

Thus each deletion costs $\lesssim a_t\|F\|_2/(M\lambda)$ in expectation. There are $O((M/t)^4 t)$ occurrences at side $t$, for total $\lesssim M\|F\|_2/(T\lambda)$. The extra trunks obey the same count.

### Forest left below $T$

In one chart the entire retained forest differs from its signed linear curl by $\lesssim\sqrt T/\lambda$ in second norm. To see this use BC43 §2 on the disjoint trees of side $T$ with the original weights $\le C M^{-2}$. Their occurrence quadratic form in BC43 (4) is still $\lesssim M^2$ by the same parent counts at every retained side. Each prefix now costs $\lesssim\sqrt T$ in energy dual before scaling. The descendants satisfy BC43 (5) individually, including the logarithmic-order simultaneous bounds. In BC43 (6) the mean gradient and the ordered double path derivative therefore cost $\lesssim M\sqrt T/\lambda^2$, the mixed derivative $\lesssim\sqrt T/\lambda$ and the local second derivative $\lesssim1/\lambda$. For the mixed derivative use the operator bound on $DY$ over the whole forest, with bounded face multiplicity. Center and apply Poincaré at fourth order to the gradient and the packet. In the transfer of WB43 (10), a path changes by at most $\lesssim\sqrt T E(\widetilde W)/\lambda$. Consequently the ordered remainder costs $\lesssim M\sqrt T E(\widetilde W)^2/\lambda^2$, the face and mixed remainders $\lesssim(1+\sqrt T)E(\widetilde W)^2/\lambda$. These give the stated second norm. This proof at $T=M$ includes a bounded list of full trunks by the same row sum. The linear terms of the two forests cancel because the positive bases and signs match. No pairing by unshifted reflected coordinates is permissible.

### Prefix comparison including seams

It remains to test the original continuation after $X_p$ against the short connector, multiplying the **whole** true cell packet. This part needs only MC46 (B) at $t=M$. In a chart centered at any link of the route, the derivative of the packet with respect to the internal $h_\alpha$ costs $\lesssim1/M$ in second norm even if the packet crosses the chart edge. For faces touched by the variation all four edges are in the chart, since the support of $h_\alpha$ is central. The chart vertex matrices are fixed. Sum the signed shifted $k_3$ stencil and the nonlinear $k_2/\lambda$ absolutely at weights $M^{-2}$. For path variations use the preceding descendant count with $t=M$, bounding each packet in its own marginal after dropping common rotations. This argument uses no chart identification across a seam.

For each of the $O(I)$ smooth edges in the continuation compare with the straight segment. In a chart at that edge its own smooth matrix costs $\lesssim1/\lambda$ from identity in fourth norm by MW46 §5's averaged derivative, reference moment iteration and §2. Use Hölder against the cell packet and $F$. Telescope the straight segment in this chart into single adjoint differences. Each costs $\lesssim\|F\|_2/(M\lambda)$ by (8), the uncontracted derivative just proved and the other path derivatives $\lesssim1/\lambda$. Only boundedly many smooth edges near the variation and logarithmically many merged straight runs occur. Gauge matrices at the two ends of the comparison are fixed.

Finally sort the two remaining thin paths with the same endpoints inside the $O(IM)$ box by adjacent axis swaps. Split runs into length at most $M$ while exchanging each pair of original runs, so there are $\lesssim I^2$ rectangles. Complete one exchange before starting the next. Moving successive chunks across the other run leaves only boundedly many partially split runs at each exchange. Each rectangle has a chart in which both routes telescope against identity as just proved, with the same whole packet. Surrounding words multiply on their actual sides and their derivatives cost $\lesssim1/\lambda$ by line summation. Thus this comparison costs $\lesssim I^2\|F\|_2/\lambda$. All charts used in this paragraph are inside the support exclusion in (7). This proves (7).

## 6. Sum before estimating the distant terms

Set $E_0=N^{-2}\sum_i e_i$ and $x=\|E_0\|_2$. Let $\mathcal N_i$ consist of the indices whose full raw support meets the excluded box of (7), including $i$. For each **fixed $j$** the number of $i$ with $j\in\mathcal N_i$ is $\lesssim_D N I^3$. Indeed the support of $e_j$ lies on the incoming runs, along the axial route within width $O(M)$ and in an $O(IM)$ terminal box. Cover it by $\lesssim_D 1+N/I$ boxes of side $O(IM)$, with $O_D(I^4)$ possible intersection centers apiece. The chart variables used to estimate $e_j$ are absent from its definition.

Put $R_i=N^{-2}\sum_{j\in\mathcal N_i}e_j$ and apply (7) once to $F=E_0-R_i$ at each $i$. This is a smooth raw test even when all routes share their starting point. Summing the column counts gives $\sum_i\|R_i\|_2\lesssim_D N^2(N I^3) B_*$. Hence
$$
  x^2\lesssim_D N I^3 B_*^2 + N^2 b_* x
                        + N I^3 b_* B_* + O(\lambda^{-\infty}).       \tag{9}
$$
In particular one need not bound the number of paths through a prescribed box. That number can be of order $N^4$. Pairing every distant $e_j$ separately instead would pay $N^4 b_* B_*$, which grows at the limiting powers.

To reduce the full return to (9), replace the actual prefix to each side-$IM$ corner $c$ by $X_{p_c}H_c$. The first estimate in (3) and the second comparison of §2 with $K=O_D(N)$ give the total first cost
$$
    \lesssim_D \lambda^\eta (N/I)^2\sqrt r/\lambda .
$$
On every intersection change $X_{p_c}$ to $X_p U_{c p}^{\,t}$ using MW46 (7) along $O(I)$ steps and the actual $M$-cell second norm. The total price is $\lesssim_D N^{5/2} I/\lambda$. The remaining error is exactly $E_0$ with the weights of (7) obtained by multiplying the target weights by $N^2$. This proves the return for arbitrary unit arrays, with the signed bases matched as in §5.

For transparency the following are the powers of $\lambda$ at $M=\lambda,\ r=\lambda^{4/3}$ ignoring logs and the small explicit losses. These values are only to test slack.

| Price | Power |
|---|---:|
| $N I^3 B_*^2$ | $0$ |
| $N I^3 b_* B_*$ | $-1/4$ |
| $N^2 b_*$ for each of the three summands | $0$ |
| $(N/I)^2\sqrt r/\lambda$ | $0$ |
| $N^{5/2}I/\lambda$ | $0$ |
| $N^3/\lambda$ | $0$ |
| $N\sqrt r/\lambda$ | $0$ |

With (1), $M\asymp\lambda^{1-\eta}$ and $\eta<\delta/100$, all powers including losses are strictly negative. Thus (9) gives $x=o(1)$. Both second-norm bounds in (3) used in this argument are already available before the return.

## 7. Matching and its limits

Use the original raw mark as multiplier in the integration of [MW46 §6](matching46.md). Use §4 on the entire signed sum against that common bounded multiplier, and §6 once on the combined compact score, as in [MW45 (10)–(12)](matching45.md). The remaining unit-patch errors of $O_{\log}(1/\lambda)$ cost $\lesssim_D N^3/\lambda$. For the velocity of [CR45 (6)–(7)](critic45.md), the listed-cell comparison between the actual rotation and $X_i g_i^{-1}$ costs $\lesssim_D\lambda^\eta\sqrt r/\lambda$ by §2, with deterministic pairing $O_D(N^{-2})$ and $O_D(N^3)$ hat units. Its total cost is therefore $\lesssim_D\lambda^\eta N\sqrt r/\lambda$. This also dominates the actual suffix derivative price $N\sqrt M/\lambda$. The raw prefix derivatives cost $\lesssim_D N^2/\lambda$ by the patch count in CR45 §7. All estimates use power slack, including for the logarithmic first derivative of the Stein test.

Consequently [SHL44 §§2–4](shell44.md) apply at the new $r$. The potentials obey the unit bounds since $M\log r=o(r)$. For the zero-total test first use the compact score on itself with $g(z)=z/\sqrt{1+z^2}$, then absorb the $D^{-5}r^{-2}$ shell with the reflected even-base test *at this same side*. For the general array use this first moment at side $Dr$ with slack $\delta/2$, for all fixed $D$ first. This gives the $CD^{-2}$ shell and MW45 (2). The rank and determinant cutoff in CR45 §§3–4 use the actual raw velocities with polynomial cost. They give its averaged conditional variation bound, uniform over a finite selection by the stated **exterior**. All comparisons with the reference took place in individual chart marginals. At fixed cutoff the finite time calculations pass to stationary windows by Perron convergence, then exterior approximation as in MW46. There is no transfer of a uniform bound to prescribed rare exterior data.

At any subsequence of crossings with $m\le\lambda^{4/3-\delta}$, take $r=m$. Transport the facing packets and time-reflected copies using the original incoming paths and bridge. Their common-root characteristic comparison includes singular linear combinations. As in [MW45 §6](matching45.md) and [MC35 §4, (9)–(11)](matching35.md), the finite lists converge along convergent scaled shifts with the Gaussian covariance of [DC44 §3](driftcheck44.md). Integrate the bounded sine tests and shifts to get $q_m\to q_*$, contradicting $q<q_*$. Together with RH41 and the choice $2/(4/3-\delta)<3/2+\epsilon$ this proves the conditional (2). No slope, monotonicity or redefinition of the crossing enters.

### Two tests on the actual calibrated law

In the new band $\lambda^{31/25}\le r\le\lambda^{4/3-\delta}$, allow
$$
                       V\ge c\lambda^{-2a}\operatorname{Id},
                              \qquad 0\le a<\delta/2 .
$$
This extension of the variation conclusion uses [NC45 §§2–3](crcheck45.md) on the **whole** finite stack. Whiten the list, put $A=\lambda^a$ and use the compact correction in NC45 (3)–(6). In detail, each whitened row has bounded projected norm. Therefore the exact potential has far bound $C r^2 |x|^{-3}$ by testing its current on the Green difference with a cutoff at the source. For the dual one-form of the coexact potential the outward primitives of NC45 (4) differ on intersecting slabs by $O(r^2|x|^{-2})$ by integrating their curl errors back from infinity. Subtracting the backward gradient of their partitioned primitive preserves the coexact differential and gives the same amplitude-independent far size in the cutoff annulus. The resulting shell has size $C D^{-4}r^{-2}$ independent of $A$. Price it with the ordinary first moment at side $Dr$. Merely multiplying the uncorrected shell by $A$ would fail.

After dividing the corrected rows by $A$, §§4–6 apply at unit size. Restoring the scale costs $A$ for the score and the return, at most $A^2$ for velocities by the chain rule on the unchanged whitened multiplier. The truncations of §3 are internal estimates on unit arrays. Specifically the worst power for $x$ from (9) is at most $-\delta/2+2\eta$ from the square root of the first term. The two other return costs have powers at most $-5\delta/2+3\eta$, and the velocity costs at most $-3\delta/2+2\eta$. Take also $\eta<(\delta/2-a)/10$. All restored prices have power slack. The raw determinant cutoff still has polynomial cost and variation is unchanged under deterministic invertible whitening. This gives no statement for $V$ singular.

By (2), all $r\le\lambda^{4/3-\delta}$ satisfy $r/m\to0$ at the actual crossing, using a sufficiently small positive $\epsilon$ in (2). Thus these comparisons apply there at shrinking physical lengths. On the additional inputs of [EH44 §§3–4](exterior44.md) the sinc reading supported at nonnegative times has EH44 (2)'s unit limiting return ratio after $k/r\to\infty$ for increments $j/r\to t>0$ on (1). Also $\log\operatorname{Tr}\Pi_0 R_n^{2u}\ge c_\delta(n/u)^3$ for $1\le u\le\lambda^{4/3-\delta}$ at the crossing, eventually, with the ordinary Perron root. Indeed repeat EH44 (4)–(7) with (1) above. The row collar is used only to prove a marginal second moment, so the exterior test still needs just $O_D(r)$ separation. In EH44's final contradiction require $n/r^2\ge K_0$ instead of $n/r\ge K_0$, then use a dyadic ceiling of $u$ with a fixed lower cutoff and slack $\delta/2$. This margin holds uniformly by $n/m^2\to\infty$. None of these waits, increments or trace bounds identifies the contraction at fixed positive time in units of $m$.

The Gaussian comparison itself admits arbitrarily small positive energies by the two-field measure in MC35 §4. A separate invisible constant sign tensored with any law leaves all the displayed packet tests unchanged and doubles the time-invariant space. Exact null stacks permit discontinuous hidden selections as in CR45 §6. None is asserted to be an extra Wilson state. At $m\asymp\lambda^{4/3}$, even $N^3/\lambda$ reaches order one in the limiting power count. The next estimate would have to control the sum of the local drift and frame errors in the common score before bounding each patch separately, together with the coincident endpoint costs in §6. The physical matching at $q$, a total surviving class there, vacuum simplicity and the physical gap remain open.

## Sources and finite controls

Used the [round digest](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round47.md), [previous handoff](sources46.md) and the linked local arguments. Main code and open PR searches for “Wilson chart fourth moment” gave no hits. The targeted literature search on recent weak-coupling SU(2) curvature and axial gauges included Deep Bhattacharjee, Ushashi Bhattacharya and James Montgomery Lockwood, [Theorem 3, p. 2 and proof p. 11](https://hexagonmath.org/pdf/2610.00341v4#page=11). Their ten-partner influence sum $40|\beta|K$ is evaluated for $\beta_W\le0.345$ in that statement, outside this scaling. See also [§IX, pp. 19–20](https://hexagonmath.org/pdf/2610.00341v4#page=19). Sourav Chatterjee's [Lemmas 12.2–12.3, pp. 32–33](https://arxiv.org/pdf/2006.16229#page=32) condition a straight side for a perimeter upper with coupling-dependent constants. The axial row here includes overlapping paths and fluctuating plaquettes. Neither external result was used as an estimate.

[Finite controls](matching47.py) and [output](MATCHING47.txt) test the signed stencil, color contraction, noncommuting strip identity, asymmetric support count, adverse spectral examples and exact powers. These are finite algebraic tests only. No Wilson simulation or verification of the asymptotic inputs.
