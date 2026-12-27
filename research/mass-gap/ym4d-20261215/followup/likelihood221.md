# QL221. A lower tail of the ordinary Wilson row likelihood

27 December 2026 UTC. Working arguments, pending independent review. Use the four-dimensional isotropic pure SU(2) action with cost $\beta(1-\operatorname{Tr}U_p/2)$, Haar probability, $0<\beta<\infty$. Take stationary time on the periodic spatial cube of side $s$, $V=s^3$. Let $K_s$ be the true transfer with both half weights, gauge projection and Perron division, $\Omega_s>0$ its unit Perron vector, $\mu_s=\Omega_s^2\,dx$, $P_s$ the stationary transition. Kernels of powers of $K_s$ are against Haar. Set
$$
 Q_{s,u}(dx,dy)=\mu_s(dx)P_s^u(x,dy),\qquad
 L_{s,u}=V^{-1}\log\frac{K_s^u(x,y)}{\Omega_s(x)\Omega_s(y)} .
$$
Every use of a pair law keeps both Perron factors. Here $u\ge1$ is a lattice time.

## 1. A rare low value suffices for a selected phase

Fix $g>0$ in lattice units. Suppose for some $u_j\to\infty$, $b_j\ge0$ with $b_j\le\exp(-2g u_j+o(u_j))$,
$$
   \limsup_{s\to\infty}V^{-1}\log Q_{s,u_j}\{L_{s,u_j}\le b_j\}=0
                     \quad\text{for each fixed }j .                 \tag{1}
$$
Then there exists a stationary Wilson Gibbs law whose full local reflected completion has no spectrum of the time contraction in $(e^{-g},1)$. Almost every joint translation-ergodic component has simple vacuum and centered norm at most $e^{-g}$. This is an existence test. Membership of this law in the support of the unconditioned spatial decomposition is not inferred. For positive limiting probability on one locally convergent sequence, §4 gives a choice in that support.

**Selection at zero entropy per spatial site.** Fix $u,b$ in (1) and take witnesses with event probability $\exp(-o(V))$. Condition the stationary *whole field* on this event. Take a local weak cluster $\nu$ as $s\to\infty$. It is gauge and spatially translation invariant. All fixed spatial-average exceptions of original probability at most $C e^{-cV}$ disappear.

For the finite conditional Gibbs rule (DLR), take a continuous cylinder $W$ and subtract its integral under the Wilson specification in a fixed finite set of links with exterior fixed. Sum the translated residuals over space. Color in a bounded number of classes so the translated sets in each class have disjoint enlarged supports including the words and all incident plaquettes. Given the complement of the union of the updated sets in a class, the residuals are independent, centered and bounded. This uses DLR in the original cylinder, obtained by cancellation on long ordinary time circles and passage to stationarity. The log moment of each centered variable of modulus $\le A$ is at most $t^2 A^2/2$ by the variance under tilt. Hölder over classes gives tails $C_\epsilon e^{-c_\epsilon V}$ outside any fixed tolerance for the spatial average. Thus $\nu$ satisfies DLR by spatial invariance, continuity and cylinder density.

For time stationarity use the **single-cut** version of [CU52 §§2–3](continuum52.md). For every continuous real gauge-invariant word $G$ of modulus at most one, odd about a temporal site or bond plane,
$$
 \log E\exp(t\sum_i G_i)\le V(\epsilon |t|+C_{G,\epsilon}t^2)
                  \quad (|t|\le c_{G,\epsilon}).                     \tag{2}
$$
The sum is over spatial translates and the expectation is unconditioned. To specify the boundary issue in this application, represent the finite time slab between two copies of $\Omega_s$. In open temporal gauge the unprojected transfer has the same norm as the physical transfer, since its strictly positive top vector is gauge invariant by simplicity. Both norms are one after division. The uniform path corrections of CU52 §2 approximate the odd mark to $\epsilon$ by a cut insertion $A^*=-A$ of fixed norm. For a site cut this is the antisymmetrized product of the two moved half operators. For a bond cut it acts between the two feature factors of the positive convolution, including the outer half weights. In temporal gauge the link crossing a bond is the identity. Half words need no separate gauge invariance. Spatially separated corrected factors $1+t\widetilde G_i$ insert the product of $I+t A_i$ by the disjoint-support construction there. Its norm is at most $\exp(t^2\sum_i\|A_i\|^2/2)$. Every empty step and the two end vectors together cost at most one. There is no free-box boundary prefactor from CU52 (3). Use $e^{tG_i}\le(1+t\widetilde G_i)\exp(\epsilon|t|+4t^2)$ for $|t|\le1/4$, then ordinary Hölder for boundedly many colors of the enlarged supports. This proves (2). Choosing $\epsilon$ below any fixed tolerance and then $t$ small gives exponential tails. Hence $\nu$ is invariant under both temporal reflections. Gauge averaging extends this to all cylinders, and composing the reflections gives time stationarity.

**Reading the event.** Use any fixed exact real time-normal skew mark $J=H-UH^*$ of [SA219p (5)](skew219p.md) in a future slab. Let $X_i,Y_i$ denote its reflected and forward arrays separated by $u$ extra steps, $S=V^{-1}\sum_i X_iY_i$. Under the product $R$ of the marginals the tail is $R\{|S|>z\}\le2e^{-c_H Vz^2}$ by SA219p (6) conditional on the second array. Under the unconditioned joint law, the extensions beyond the boundary rows are conditionally independent and the density against $R$ on the extended experiment is $e^{V L_{s,u}}$. Thus
$$
 \Pr\{|S|>z,\ L_{s,u}\le b\}\le2\exp[V(b-c_Hz^2)].
$$
For every $z>\sqrt{b/c_H}$ this still vanishes after selection. By spatial invariance, boundedness and [CU52 §§1–3](continuum52.md) for reflection positivity in the stationary Gibbs limit,
$$
       0\le\langle[J],P_\nu^u[J]\rangle_\nu\le C_H\sqrt b .          \tag{3}
$$
Here $P_\nu$ is the time contraction on the reflected completion. There is no infinite-row Markov assumption. The **same** selected law at this $u$ works for every fixed mark.

**Let the lag grow.** Take a cluster of the resulting $\nu_j$ as $j\to\infty$. DLR and stationarity persist. The spectral measures of each fixed $[J]$ converge along this subsequence by fixed moments on $[0,1]$, given by local reflected pairings. For $0<E<g$ the mass in $[e^{-E},1]$ in $\nu_j$ is at most $C_H e^{u_j E}\sqrt{b_j}\to0$. Use the open interval relative to $[0,1]$ and let $E$ increase to $g$. Even and odd $H$ have multipliers $1-P$ and $1+P$ to $J$, so all the exact marks have the open positive-energy exclusion.

For density use the last-bond construction [NZ218 (2)](neutral218.md). Its relative kernel estimate applies under DLR as well. In the finite normal slab condition on all temporal links, the spatial sides and the endpoints. Integrate the interior spatial rows on a finite box with a margin beyond all enlarged supports. Temporal gauge makes every interior crossing the same product convolution. Side terms in the row multipliers are away from the supports, so they cancel in each local conjugation. The pointwise relative error bound is unchanged. Apply it on both disjoint reflected slabs with the shared boundary row fixed, to bound the squared reflected error by $\eta^2$. Thus polynomial words, then continuous words by uniform approximation, give the full open exclusion. Fixed extra shifts have nonzero multiplier at positive transfer ratios.

Disintegrate over joint ergodic components. By CU52 §3 these satisfy DLR, reflection positivity and time ergodicity almost surely. Use fixed moments and a countable dense collection of local words to transfer the open exclusion by positivity. Raw time averages converge to constants there, hence also in reflected norm by contraction, giving simplicity. No assertion about sectors with vanishing finite-volume weight or the number of phases in the unselected law follows.

At each sufficiently large inverse spacing $m$ and $\beta_m\asymp\log m$, take $g=M/m$ for a common $M>0$. Limits above are taken separately at each cutoff. On a nontrivial total match of the **actual selected components** with vacuum, centered norms, fixed positive-time pairings and strongly continuous limiting time, the centered norm over $\lceil mt\rceil$ steps is bounded by $e^{-Mt}$. This holds after every earlier wait, hence passes to the completion by density and excludes extra invariants. The exponential hypothesis, interacting identification and matching remain open.

## 2. A finite upper on every stationary Gibbs law

Let $\nu$ be any translation-invariant Wilson Gibbs law. Retain all positively oriented links by starting sites in an $R^3$ spatial cube, identified with torus coordinates for comparison only. Write $X,Y$ for the two raw spatial rows at $0,u$, $p$ for their common Haar density, $H_R=-E\log p(X)$, $i_{R,u}=I_\nu(X;Y)$, $G_R(l)=\log\operatorname{Tr} K_R^l$. The finite densities are positive and bounded by DLR at fixed sizes. For any fixed skew mark as above of slab length $w$, at every sufficiently large $R$ and all $u\ge1$,
$$
 |\langle[J],P_\nu^u[J]\rangle|^2
 \le C_{H,\beta}\left(\frac{i_{R,u}}{R^3}+\frac{u+2w}{R}\right),
 \qquad i_{R,u}\le G_R(u)+C_\beta uR^2 .                            \tag{4}
$$
The right-hand heat comparison and path price are [PL172i §2](plane172i.md). We detail them to keep track of the **actual** row marginal in the first bound.

The expected conditional divergence of a length-$a$ path including the temporal links, given its first row, to the periodic Perron evolution is at most $C_\beta aR^2$. Indeed for $N$ consecutive such blocks the divergence from the stationary comparison path costs $C_\beta(R^3+NaR^2)$ by conditioning on the exterior, counting changed plaquettes, bounding the two Perron logs by $C_\beta R^3$ by the positive kernel ratios and normalizing. Convexity removes the exterior. By the chain rule and stationarity this is at least $N$ times the asserted one-block divergence since the earlier blocks can only increase the average conditional cost. Send $N\to\infty$. In particular
$$
 d_u=D(\nu_{X,Y}\Vert p\,dx\,P_R^u)\le C_\beta uR^2,\qquad
 i_{R,u}=H_R+E\log K_R^u(X,Y)+d_u .                                \tag{5}
$$
The two log Perron terms cancel by stationarity. Kernel Cauchy and Jensen against $p$ give the second bound in (4).

For the two arms on $[-w,0]$ and $[u,u+w]$, with exterior endpoints $A,B$, project the full comparison path started from $p$ to the two arms. Denote the divergence of the actual two arms from this comparison by $d'$, at most $C_\beta (u+2w)R^2$. Use instead the product of two subprobabilities, each given by the Perron-divided Wilson path weight on one arm with **both** endpoints weighted by $\sqrt p$. Each has mass $\langle\sqrt p,K_R^w\sqrt p\rangle\le1$. The new divergence, defined by the integral of the log density ratio, is exactly
$$
 d'+ E\log
 \frac{p(A)\Omega_R(B) K_R^u(X,Y)}
 {\Omega_R(A)\sqrt{p(A)p(X)p(Y)p(B)}}=d'+i_{R,u}-d_u .                \tag{6}
$$
No replacement of $p$ by $\Omega_R^2$ was made. Even if $p$ on the wrapped coordinates lacks torus gauge invariance, external gauge projection in the marked arm integral is contractive. More explicitly, integrate temporal links by temporal gauge, leaving the terminal row rotated by an independent Haar gauge. All marks are gauge invariant, so this merely averages the terminal vector, of norm at most one.

Choose $N_R\asymp_H R^3$ interior centers with disjoint enlarged supports and use the score $\sum_i X_i'Y_i'$ of the two skew arrays there. Against the product subprobability the exponential integral is at most $\exp(C_H t^2 N_R)$ for all real $t$. Hold the second array fixed and apply the skew operator proof of SA219p (6) on the first arm between the unit ends, paying large coefficients directly by boundedness. The other arm has mass at most one. Entropy against the tilted finite measure gives
$$
 |t| N_R|\langle[J],P_\nu^u[J]\rangle|
 \le d'+i_{R,u}-d_u+C_H t^2 N_R
$$
by choosing the sign. Optimization proves (4). Thus §1's selection of a gapped component also works given **any** stationary Gibbs laws $\nu_j$ and radii $R_j$ with
$$
        R_j^{-3} i_{R_j,u_j}(\nu_j)+u_j/R_j\le e^{-2g u_j+o(u_j)} .
$$
The boundary cost allows $R_j=\lceil e^{2g u_j}\rceil$. The heat power of [SH170i (2)](heat170i.md) alone only gives polynomial decay in $u$.

## 3. Information per site and a finite-cut way to minimize it

For fixed $u$ define $q_u(\nu)=\lim_{R\to\infty} R^{-3} i_{R,u}(\nu)$. This limit exists uniformly on all stationary Gibbs laws, is continuous and affine there, and can be used in (4) with zero boundary term. For the uniform conclusions here and in §4 we take the vanishing thermodynamic heat density in [SH170i (2)](heat170i.md) as a working input, including its dependencies. Sections 1–2 did not require it.

Set $A_{R,n}=H_R+E\log K_R^{2n}(X,X)$, $n\ge2$. By (5), positivity of information, kernel Cauchy and Jensen,
$$
 -C_\beta nR^2\le A_{R,n}\le G_R(2n).
$$
Thus with
$$
 F_{R,u,n}(x,y)=R^{-3}\log
   \frac{K_R^u(x,y)}{\sqrt{K_R^{2n}(x,x)K_R^{2n}(y,y)}}
$$
we have
$$
 R^{-3}i_{R,u}-E_\nu F_{R,u,n}
     =R^{-3}(d_u+A_{R,n}),\qquad
 |\text{difference}|\le R^{-3}G_R(2n)+C_\beta(u+n)/R .              \tag{7}
$$

For fixed $n,u$, $F_{R,u,n}$ is uniformly a spatial average of a fixed continuous local word to arbitrary accuracy at sufficiently large $R$. Here and below, use the periodic extension of the supplied rows for translates meeting the seam. To see this, tile by cubes of side $r$ with a remainder, replacing each of the raw, unnormalized pinned path integrals by its product of periodic $r$-cube integrals. Drop all interactions meeting remainder bases, integrating unused variables by probability Haar. Only $O((n+u)R^3(1/r+r/R))$ bounded face factors change. This includes all joins and works with identical pins on the two boundaries. The comparison is pointwise before integration, retaining the temporal links. For the Perron log use exactly the same comparison on a closed time circle of length $k$, divide by $k$ and let $k\to\infty$ at the fixed spatial sizes. The $k$-th root of the trace tends to the top eigenvalue by positivity and trace class. Average the tiling over offsets on the large torus, restoring the negligible missing fraction by the uniform $O_\beta(u+n)$ bound on $F_{r,u,n}$. The resulting approximation is the spatial average of $F_{r,u,n}$ at cost $C_\beta(u+n)(1/r+r/R)$. Under $\nu$ the wrapping origins cost another $O_\beta((u+n)r/R)$. Gauge averaging the local word is harmless in expectations of invariant laws. For actual empirical averages omit the crossing wrap faces of the small cubes to obtain an invariant cylinder at the same $O_\beta((u+n)/r)$ cost.

It follows that $E_\nu F_{R,u,n}$ has a uniform limit $f_{u,n}(\nu)$, continuous and affine. Put $a(l)=\limsup_R R^{-3}G_R(l)$, so $a(2n)\to0$. Equation (7) proves the assertion on $q_u$, with
$$
       \sup_\nu |q_u(\nu)-f_{u,n}(\nu)|\le a(2n),\qquad
       0\le q_u(\nu)\le a(u) .                                     \tag{8}
$$
In particular $\min_\nu q_u(\nu)$ is attained, and an ergodic minimizer exists by disintegration. Affineness here follows from the uniform approximation by expectations, also for integrals of laws.

### A variational formula with specified endpoints

The following **separate open-interval experiment** realizes the minimum over all stationary Wilson Gibbs laws. It does not identify those laws with the phase support of any one stationary cylinder sequence. Choose $n=n_R\to\infty$, $n_R=o(R)$, for example $\lfloor\sqrt R\rfloor$. Use the actual Perron-divided Wilson path weights on $[-n,u+n]$ at spatial side $R$, with nonnegative unit endpoints
$$
 h_R(x)=\left(e^{-G_R(2n)} K_R^{2n}(x,x)\right)^{1/2}
$$
at the two outer rows. Denote this subprobability by $M_R$. Its mass is at most one. Then
$$
 \boxed{\quad \min_\nu q_u(\nu)=\inf\{b\ge0:
    \limsup_R R^{-3}\log M_R\{F_{R,u,n_R}(X,Y)\le b\}=0\} .\quad}     \tag{9}
$$
The inner pins are at $0,u$. The limit in $R$ is always at fixed $u$.

For the lower bound on this infimum, any witnessing conditioning has a stationary Gibbs cluster by the proof of §1. DLR tests are interior for large $R$, the endpoint weights are gauge and spatially invariant, and the two unit ends again suffice in (2) for any fixed time cut. The estimates are directly for the subprobability before conditioning. For fixed $l\le n_R$, one has $F_{R,u,l}\le F_{R,u,n_R}$ by monotonicity of the diagonal of $K_R^{2n}$, the squared row norm of $K_R^n$. The tiling just proved transfers its conditional expectation to $f_{u,l}(\nu)$ in the limit. Hence $f_{u,l}(\nu)\le b$ for every fixed $l$, giving $q_u(\nu)\le b$.

For the reverse bound take an ergodic minimizer $\nu$. The divergence of its entire finite restricted path from $M_R$ is at most
$$
 C_\beta(u+2n)R^2 + G_R(2n)-A_{R,n}
       \le C_\beta(u+4n)R^2+G_R(2n)=o(R^3).                         \tag{10}
$$
Indeed start the comparison path with its true restricted marginal $p$, apply the path bound in §2, and expand the log change to $h_R$ at both ends. The log Perron terms cancel. Monotonicity followed by the fixed-period heat limit suffices for the last equality. For fixed $l$, $F_{R,u,l}$ converges in $\nu$-probability to $f_{u,l}(\nu)$ by tiling and spatial ergodicity from CU52. In passing to the growing $n_R$ the nonnegative difference has expectation $(A_{R,l}-A_{R,n_R})/R^3\le G_R(2l)/R^3+C_\beta n_R/R$. Send $R\to\infty$ then $l\to\infty$ to get convergence in probability to $q_u(\nu)$. For any $b>q_u(\nu)$ the event in (9) thus has $\nu$-probability tending to one. Binary entropy gives $\nu(B)\log(1/M_R(B))\le D(\nu\Vert M_R)+\log2$ on these restricted paths, proving (9). This also shows that the mass of $M_R$ itself is $\exp(-o(R^3))$, so normalizing it has no effect on (9).

Consequently it suffices to bound the left side of (9) by $e^{-2gu_j+o(u_j)}$ along unbounded lags, using minimizers at each lag, (4) in the spatial limit and the cluster argument of §1. This gives a concrete experiment without an unknown choice of phase or an arbitrary end vector.

### A pressure from the same weights

For either $(N_R,D_R)=(M_R,F_{R,u,n_R})$ or $(Q_{R,u},L_{R,u})$, fix $u$ and let $b_*$ be the infimum on the right of (9) with those weights and reading. Then
$$
 b_*=-\lim_{\theta\downarrow0}\frac1\theta
  \limsup_R R^{-3}\log\int e^{-\theta R^3 D_R}\,dN_R .              \tag{9a}
$$
For the stationary choice the integral is $\int\ell_{R,u}^{1-\theta}\,d\mu_R^2$ with $\ell_{R,u}=e^{R^3 L_{R,u}}$. The readings are uniformly bounded at fixed $u$ by the positive one-step kernel bounds and the Perron ratio bound. In particular the diagonal in $F$ lies between $\Omega_R^2$ and the two-step diagonal. The total masses have zero log cost per site. For the open reading negative thresholds have strictly negative limsup log probability per site by (9)'s lower-bound argument and $q_u\ge0$. For the stationary reading this follows by integrating the likelihood on that event. Every threshold above $b_*$ gives the lower bound $-\theta b$ for the inner limsup. For every $b<b_*$ the contribution below that threshold costs at most $\exp[(-c_b+C_u\theta)R^3]$ eventually, and the remainder is at most $\exp(-\theta b R^3)$. Send $\theta\downarrow0$ first at each such $b$. This proves (9a). It gives no upper on the derivative from one fixed fractional power.

## 4. Distribution on the original cylinder

For fixed $u$ any subexponentially probable conditioning as in (1) has $q_u(\nu)\le b$ on its Gibbs clusters. Indeed $F_{s,u,n}\le L_{s,u}$ by retaining the Perron contribution on both diagonals. Apply the fixed-$n$ tiling and then (8). The reverse implication in (9) was for its own open experiment.

On a fixed unconditioned sequence with local limit and ergodic decomposition $\rho$ as in [VL220x §3](lag220x.md), one has, jointly with all fixed spatial means of continuous gauge-invariant words,
$$
          L_{s,u}\ \Longrightarrow\ q_u(\xi),\quad \xi\sim\rho .
                                                                    \tag{11}
$$
For each word the spatial mean can be replaced in second norm, in the iterated limit, by a mean on a fixed then growing cube. Indeed the squared difference is the difference of the second moments by spatial stationarity, and [VC220x (1)](critic220x.md) and the mean ergodic theorem identify the same limit. Thus any finite collection of the means converges in law to the conditional expectations in $\xi$. Apply the tiling to $F_{s,u,n}$ at fixed $n$. Finally $L_{s,u}-F_{s,u,n}$ is the half sum over both pins of
$$
      V^{-1}\log\frac{K_s^{2n}(x,x)}{\Omega_s(x)^2}\ \ge0.
$$
The exponential of $V$ times this quantity has mean $\operatorname{Tr} K_s^{2n}$ at either pin, so its excess over $G_s(2n)/V+\epsilon$ has probability at most $e^{-\epsilon V}$. Use (8), sending $n\to\infty$ last. This proves (11) without assuming any convergence rate for empirical phase labels.

If at each fixed $u_j$ in §1 the probability of $L_{s,u_j}\le b_j$ has strictly positive limsup on this same sequence, then (11) places a law with $q_{u_j}\le b_j$ in the compact support of $\rho$. The probabilities may depend arbitrarily on $j$. Apply (4) in the spatial limit and take a cluster in that support, using VL220x §3 for simplicity there. The stronger premise that the probabilities tend to one at each $j$ gives the inequality at **every** point of that support by continuity. Merely requiring a subexponential probability in (1) does not justify transferring it by weak convergence alone.

## 5. Discrimination and scope

* On independent symmetric two-state sites with one-step ratio $e^{-M/m}$, write $r=e^{-uM/m}$. The per-site mean log likelihood is $\frac12[(1+r)\log(1+r)+(1-r)\log(1-r)]=r^2/2+O(r^4)$. At fixed $u$ it is the probability limit by independence. The test (1) works at $g=M/m$, which is the exact centered edge. For $g>M/m$ and large $u$ the bounded independent increments give an exponentially small lower tail in $V$, failing (1).
* For independent real stationary Gaussian oscillators on the frequency grid in $[-s/2,s/2)^3$ with zero mode removed, put $r_k=e^{-2\pi u|k|/s}$. In the pair law the log likelihood has mean $I=\sum_k-\frac12\log(1-r_k^2)$ and fluctuations $\sum_k r_k(Z_{k,+}^2-Z_{k,-}^2)/2$ with independent standard normals. For $u\ge1$ fixed and large $s$, the cube of nonzero modes with $|k|_\infty\le s/(20u)$ gives $I\ge c V/u^3$. At $0<t\le1/2$ the log moment of minus $t$ times the fluctuation is $-\frac12\sum_k\log(1-t^2r_k^2)\le t^2\sum_k r_k^2\le2t^2 I$. Taking $t=1/8$ bounds the probability of log likelihood $\le I/2$ by $e^{-I/32}$. Thus **even the subexponential lower-tail test fails** for every $g>0$. No zero oscillator was used.
* A separate global bit with fixed fair law and ratio $1-e^{-V}$ adds at most $\log2$ to the log likelihood and still produces an extra static direction in the unselected limit if observed. For a disappearing-sector check take two blocks of mass $1-e^{-\sqrt V},e^{-\sqrt V}$, each containing $V$ independent fair bits. Within the first use independent symmetric site transitions of rate $M_1$, within the second of rate $M_2>M_1>0$ in lattice units. At each step refresh the entire row, including the flag, from the stationary law with probability $e^{-V}$. This is positive and reversible with nonnegative spectrum, since the refresh projection commutes with the block kernel. Given the rare flag and no refresh in $u$ steps the likelihood is
$$
  1-(1-e^{-V})^u+(1-e^{-V})^u e^{\sqrt V}
                    \prod_{i=1}^V(1+e^{-M_2 u}x_i y_i).
$$
At fixed $u$ the log per site tends to the second-block information. This gives witnesses of mass $\exp(-o(V))$ for the faster rate, while the original local decomposition sees only the slower block. A prescribed finite-side eigenvector in a disappearing sector may likewise be invisible. This comparison concerns support and has no Wilson locality premise.
* The common refresh in [LI220x §3](sources220x.md) fails even the changed order of limits if Wilson structure is omitted. For $P=e^{-M}I+(1-e^{-M})E_{\rm all}$ on $V$ fair bits, distinct endpoints have likelihood $1-e^{-Mu}$ with probability tending to $1-e^{-Mu}$ at each fixed $u$. They would give (1) for every $g$. An odd temporal word comparing adjacent pair agreements at successive times has a spatial average of order one with positive probability, violating (2). The conditional event here can depend on the **pair**. Its time-stationary Gibbs limit is a substantive Wilson step.

### Sources and decision

[PL172i §2](plane172i.md) supplies the starting-site convention, path divergence estimate and heat upper in (4). [BX71 (1)–(2)](box71.md) treats entropy of closed boxes. In (6) the independent reference arms use the square roots of the actual row marginals, so the cost involves just two-row information and the path error. [MA198 (2), (8)](mask198.md) selects a first arm in the thermal experiment and uses a separate concentration premise for a positive fraction. [LI220x (1)](sources220x.md) uses individual row masks at simultaneous growing lag. Here (1) permits even vanishing pair probabilities at **fixed** lag before the volume limit, and changes the choice of limiting state. This does not justify pair deletion at $u\sim C\log s$.

A targeted search on likelihood, mutual information and Wilson slow modes in the default repository and open PR index gave no matching statement in returned results. The branch comparisons above are material overlaps. For a primary comparison see Raimundo Briceño, [Counting independent sets in amenable groups, Theorem 7.1 and proof](https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/counting-independent-sets-in-amenable-groups/D44748AA306E9B340538E9EB7E65FA0E). In the hard-core setting the proof enlarges $U_n$ by its boundary, compares the probability with the weight with vacant boundary, and uses an ergodic average. A pair of Wilson planes has an extensive normal boundary. Here (7) pays for its unknown row entropy by a *diagonal transfer* and only then tiles tangentially. No hard-core or discrete information theorem is applied to continuous link densities.

**Decision.** Seek a lower on the probability of the small likelihood in (1) or (9), or an upper on the actual two-row information in (4) with its boundary error. A polynomial in $u$ still permits the massless control. [Finite diagnostics](likelihood221.py) test the identities and adverse controls only. The physical exponential rate, total interacting match and independent verification remain open.
