# GL210b. Gauge rotations, complete color updates and a slow physical test

26 December 2026 UTC. Take $s\ge8$. Same Wilson cylinder and notation as [CO210b](colors210b.md). The scalar pairwise bound fails on rapidly oscillating tests. Here we prove a lower bound on an entire sector of the artificial dynamics, and an upper on a different, physically visible sector. We use [TM138 (1)](tails138.md) for fourth moments and the [PH138 (2)](path138.md) Gaussian shift for arbitrary equal end weights.

## 1. A sharp cost for removing noninvariant modes

Take a partition into $k$ spatial colors as in CO210b. One can use $k\le13$ by greedy coloring, since each spatial link belongs to four spatial plaquettes, each with three other links. Write $P_i$ for holding everything outside color $i$ through all time and averaging over that color in its true conditional law. Let $P_0$ refresh all temporal links conditional on the entire spatial history, $Q_i=I-P_i$. Write $\mathcal R$ for Haar averaging over the product of all vertex gauge groups. For $\beta\ge1$ and every square integrable path test,
$$
         \|(1-\mathcal R)f\|^2
             \le C\beta\sum_{i=0}^k\|Q_i f\|^2 .                   \tag{1}
$$
All the conditional projections commute with $\mathcal R$, since gauge transformations act coordinatewise and preserve the law. No commutation between $P_0$ and $P_i$ is needed.

**Single star.** At a vertex condition off its eight incident links. Let $R_x$ average the gauge rotation there and $P_e$ denote the single-link conditional expectation. Write a given rotation as $\exp(a)$, $|a|\le\pi$, and use $N=\lceil\pi\sqrt\beta\rceil$ equal increments. At each exact new starting configuration the law is unchanged. In one increment multiply outgoing links on the left by $\exp(a/N)$ and incoming links on the right by its inverse, one at a time. Order the eight changes by increasing first derivative of the action at the start of this increment, in these directions including the $1/N$ scaling. Break ties deterministically. Their sum is zero by gauge invariance, so every prefix sum is nonpositive. For any partial move Taylor's theorem on the bounded number of incident faces thus gives
$$
                 H(\text{partial})-H(\text{start})
                         \le C\beta |a|^2/N^2\le C .
$$
Here $H$ denotes only the action on those faces. For each fixed order the partial motion is a product Haar isometry. On the set selecting that order its pushed law has density at most $e^C$ relative to the original conditional law. Sum over at most $8!$ orders. For one changed link the two endpoint readings of $P_e f$ coincide since their exteriors agree. Bounding the squared change of $f$ by twice the two squared residuals and summing over the eight changes costs at most $C\sum_{e\ni x}\|(1-P_e)f\|^2$ in this conditional law. Cauchy on the $8N$ changes and integration over the Haar rotation give
$$
           \|(1-R_x)f\|^2\le C N^2\sum_{e\ni x}\|(1-P_e)f\|^2 .
$$
The ordering avoids paying $O(\beta^2)$ from elementary moves of size $\beta^{-1}$.

**Parallel stars.** Color vertices sharing a plaquette differently, using at most 33 colors by the eight axis neighbors and 24 face diagonals. Given the exterior of finitely many stars of one vertex color, the stars are independent. On each star $K_x=\frac18\sum_{e\ni x}P_e$ is positive, commutes with $R_x$, and has norm at most $1-c/\beta$ off $\operatorname{ran}R_x$. The tensor product has that same bound off the range of $\prod_x R_x$, by decomposing into the invariant and orthogonal factors. Expand it as the average over choices of one link per star. The selected links share no plaquette. The simultaneous refresh equals the product of the commuting refreshes of their subsets grouped by original spatial color and temporal type. Its loss form is at most the sum of those subset losses, each at most the corresponding full $Q_i$ form by monotonicity of conditional variance. Integrate over the exterior. Exhaust the stars and sum over the finitely many vertex colors, using commutation of vertex gauge averages and convergence on cylinder functions, then density. This proves (1).

The power of $\beta$ cannot be improved uniformly. For a single spatial quaternion link $U_e$ the function $2\operatorname{Re}U_e$ is a centered unit killed by $\mathcal R$. Only its own color can change it. Use an oriented three-link spatial staple $V$ as predictor, which is held during this update. Independent endpoint gauges imply $E|2\operatorname{Re}(U_e-V)|^2=E|U_e-V|^2=2Eh_p\le4/\beta$ by TM138. This example has no physical gauge-invariant component.

## 2. The remaining projection

On $\operatorname{ran}(P_0\mathcal R)$ the operator
$$
                  K=k^{-1}\sum_{i=1}^k P_0P_iP_0
$$
is a positive contraction, with loss form $k^{-1}\sum_{i=1}^k\|Q_i f\|^2$. These are functions of spatial histories invariant under independently chosen vertex gauges on every row. If the form is at least $\kappa\|f\|^2$ on its centered space, then on the centered invariant space
$$
     \|f\|^2\le(1+2/\kappa)\|Q_0 f\|^2+
                            \frac{2}{k\kappa}\sum_{i=1}^k\|Q_i f\|^2 .
$$
Apply the assumption to $P_0 f$ and use the triangle inequality. Equation (1) separately prices all noninvariant directions. In particular this latter price is small on the physical budget at logarithmic running. It cannot itself give any positive physical decay, since physical row tests already lie in the invariant space.

For [SD209b (1)](schedules209b.md), $b=\lceil hm\rceil$ with $m$ inverse spacing, a lower $\kappa\ge c\log^2(2+\beta)/b^2$ would suffice at $\beta(m)\asymp\log m$. Take order $b^2/\log^2(2+\beta)$ independent choices of the color in the sandwich, refreshing temporal links at every boundary. The expected return on any centered invariant row unit is at most $(1-\kappa)^{\#\text{choices}}$. Each color costs $O(\log^2(2+\beta))$, each temporal refresh zero in SD209b. These are successive conditional draws on one path, not independent Wilson samples. The actual lower on $K$ is open. A bound on all histories is stronger than a return bound only on the indicated starting vectors.

## 3. Gauge-invariant tests obstruct a constant artificial loss

There exist absolute $c,C>0$ such that at sufficiently large $\beta$, $r=\lfloor\beta^{1/6}\rfloor$, $s\ge 10r$, a subspace of dimension at least $c(s/r)^3$ of centered, gauge-invariant **one-row** readings satisfies simultaneously
$$
     \sum_{i=0}^k\|Q_i f\|^2\le(C/r)\|f\|^2,\qquad
     \langle f,(I-P)f\rangle\le(C/r)\|f\|^2 ,                    \tag{2}
$$
where $P$ is the actual Perron-normalized, ground-state conjugated one-step physical transfer. The spatial estimate is uniform over the partitions. The power is subphysical at logarithmic running.

**One box and its variance.** First work on ordinary time tori of length at least $10r$. In $[0,3r]^3\times[-2r,2r]$ take paths from the origin first in time at spatial zero and then along directions $1,2,3$ in order. Denote tree-frame links by $W_e$. Every nearest-neighbor fundamental loop fills with $O(r)$ faces: commute the extra unit step through the later runs by width-one strips. Thus $\|W_e-1\|_4\le Cr/\sqrt\beta$ by the triangle inequality and TM138, which gives $\|U_p-1\|_4\le C/\sqrt\beta$ for every face. On time zero choose real smooth $\phi$ compactly supported in $(1,2)^3$ with $\partial_2\phi$ nonzero. Define
$$
 w_x=r^{-3/2}\phi(x/r),\quad
 Z=\sum_x w_x\operatorname{Im} W_{12}(x,0),\qquad F=|Z|.
$$
All imaginary parts have a common root rotation, so $F$ is invariant. Write $W_{12}$ for the oriented plaquette. We claim that conditional on the exterior of this box the **mean conditional variance** is at least $c/(\beta r)$.

Choose $\chi$ smooth supported in $(-1,1)$, $\chi(0)=1$, and $a_1(x,t)=r^{-3/2}\partial_2\phi(x/r)\chi(t/r)$ with other components zero. Write $v=\sqrt{r/\beta}$. For each of three orthogonal imaginary unit axes $j$ use both shifts $W_e\mapsto\exp(\pm v a_e j)W_e$. No affected link lies on the tree, so these preserve product Haar by conditioning on the tree. Riemann sums give
$$
 \sum a_e^2\le Cr,\qquad\sum (da)_p^2\le C/r,\qquad
 c_r=\sum_x w_x(a_1(x,0)-a_1(x+\hat2,0))\sim r^{-1}\int|\partial_2\phi|^2 .
$$
Here $d$ is the oriented curl of CO210b. For either shift the relative entropy of its image of the Wilson law against that law is the expected action increase. Adding opposite signs cancels the first derivative. The second derivative per face of the cost without $\beta$ at the identity is $(da)_p^2$. Its expected change along the shifts is bounded by $C\sum_{e\in p}a_e^2(r/\sqrt\beta+v r^{-3/2})$ by smoothness. Hence each entropy is bounded by
$$
          C\beta v^2[r^{-1}+r(r/\sqrt\beta+v r^{-3/2})]\le C .
$$
The first derivative of the imaginary part similarly gives
$$
        E|Z(\text{shift})-Z\mp v c_r j|
            \le C v(r/\sqrt\beta+v r^{-3/2})=o(v c_r),
$$
since $\sum_x|w_x|\sum_{e\in p_x}|a_e|=O(1)$. For any vector one of the six choices would increase its norm by at least $v c_r/\sqrt3$ under the ideal translation. With probability tending to one some shift therefore increases $F$ by $v c_r/3$. If its mean conditional variance were $o((v c_r)^2)$ on a subsequence, $F$ would be concentrated within $v c_r/10$ of its exterior predictor with probability tending to one. The same would hold under all six shifts by the binary entropy bound $\nu(E)\log(1/\mu(E))\le D(\nu\Vert\mu)+\log2$. They leave that exterior predictor unchanged. This contradiction gives the claim uniformly.

**One color.** In the stationary law the selected columns are conditionally independent given their exterior. Indeed on every finite time interval their conditional bridge factors separate, and each column has strictly positive bounded nearest-neighbor kernels at fixed $\beta$. Normalizing against any right continuation gives a common minorizing probability up to a factor $e^{-C\beta}$ by comparing the two incoming link factors. Thus both end pins can be removed by geometric contraction at fixed side and coupling. Tensorization of conditional variance bounds a color loss by half the sum of squared changes on independently replacing each selected column alone. Only its time-zero link enters $F$. Its chord change $\delta_e$ has fourth norm at most $C/\sqrt\beta$ by using the same held spatial staple in both marginal laws.

First keep the old root transports fixed and change the affected plaquettes. In the old tree frame the signed linear change of the imaginary parts is plus or minus the imaginary part of the link difference, since inversion on unit quaternions is conjugation. The error per face is bounded by $C\delta_e$ times the sum of distances of its other framed links from identity. The two signed weights sum to a difference bounded by $Cr^{-5/2}$. Thus the direct change has second norm at most
$$
                C[r^{-5/2}/\sqrt\beta+r^{-3/2}r/\beta].
$$
Next change the transports. A path through $e$ costs at most $2\delta_e|\operatorname{Im}U'_p|$ in its conjugation of the new plaquette. Put $m_e=\sum_{x:\,e\text{ on path to }x}|w_x|$. This part costs $C m_e/\beta$ in second norm, and $\sum_e m_e^2\le\|w\|_1\sum_x |w_x|\,|\text{path}_x|\le Cr^4$. Squaring and summing over $O(r^3)$ links, using the Lipschitz bound for the norm of $Z$, gives
$$
            \sum_i\|Q_iF\|^2\le C[1/(\beta r^2)+r^4/\beta^2]
                        \le C/(\beta r^2).                         \tag{3}
$$

## 4. One physical crossing on those same tests

Gauge the temporal crossing to identity. Its actual stationary pair $X,Y$ has law proportional to $\exp(-\beta|X-Y|^2/2)\nu(dX)\nu(dY)$ where $\nu$ includes the spatial half and ground state. Put $\Delta=Y-X$, $M=(X+Y)/2$, and $H=M+N/\sqrt{2\beta}$ with independent standard Gaussian noise in all ambient real coordinates. Given $H$, completing the square leaves an equal-ends pair at coupling $\beta/2$, with each end measure tilted by a common linear function. Thus [PH138 (2)](path138.md) gives a conditional subgaussian parameter $2/\beta$ for $\Delta$ tested in any direction fixed by $H$. Unconditionally every individual chord $\Delta_e$ has fixed-order norms $O_p(\beta^{-1/2})$ by the same argument.

Extend $Z$ as an ambient polynomial using quaternion conjugation for each inverse. A summand has the form $P_x\operatorname{Im}(U_p)\overline{P_x}$ with $P_x$ the path to the face base. That path does not use the four edges of this face, by the coordinate order and $x_3>0$. The polynomial is harmonic in each link. Plaquette entries are linear. Each repeated path entry has the form $q y\bar q$ or $\bar q y q$ between fixed factors with $y$ imaginary, whose real-coordinate Laplacian vanishes since $\sum_{a=0}^3 e_a y\bar e_a=0$ in the quaternion basis. Its derivatives are harmonic too. Gaussian averaging of any harmonic polynomial preserves it, by the finite heat expansion. Thus $E[D Z(H)\mid X,Y]=D Z(M)$ and Jensen gives
$$
         E|D Z(M)[\Delta]|^2\le(2/\beta)E\|D Z(H)\|_{\rm HS}^2.   \tag{4}
$$
This use of a **common** noisy point avoids a volume factor or treating the increments as independent.

Here $E\|D Z(H)\|_{\rm HS}^2\le C(r^{-2}+r^4/\beta)$. For completeness, on a direct plaquette derivative at $X$ the same oriented cancellation as in §3 gives second norm $C(r^{-5/2}+r^{-3/2}r/\sqrt\beta)$ per link. A unit ambient increment is carried by the original two endpoint frames in either plaquette, with inverse increment given by conjugation. Moving that derivative to $H$ changes each unweighted summand by $O(r/\sqrt\beta)$ in second norm by telescoping $O(r)$ factors. Each $\|H_e-X_e\|_p\le C_p/\sqrt\beta$. Products of all other factors have uniformly bounded fixed moments: conditional on $X,Y$ the noises are independent, $|M_e|\le1$, each link occurs at most twice, and $E(|H_e|^{2p}\mid X,Y)\le1+C_p/\beta$ for fixed positive integer $p$ by expansion. Cauchy handles a repeated occurrence. The derivative on a path factor costs $C m_e/\sqrt\beta$ in second norm since $\|\operatorname{Im}U_p(H)\|_4\le C/\sqrt\beta$ by comparison with $X$ on four links and TM138. Sum the squared bounds as in (3).

The quadratic term cancels in the symmetric Taylor difference about $M$. Along the segment all link norms are at most one. A third derivative in direction $\Delta$ of any summand is bounded by a sum of $O(r^3)$ products of three individual chord changes. Each has second norm $O(\beta^{-3/2})$ by Hölder, including repetitions. Thus the second norm of the remainder after summing is at most $Cr^{9/2}\beta^{-3/2}\le C/(r\sqrt\beta)$ since $r^{11}\le\beta^2$. With (4) this proves
$$
                 \langle F,(I-P)F\rangle\le C/(\beta r^2).        \tag{5}
$$

**Packing and limits.** Place $d\ge c(s/r)^3$ separated boxes at the same time with their spatial projections separated by more than one plaquette. On finite time tori condition off their union. Independence of interiors and the mean conditional variance estimate of §3 give the centered Gram lower $G\ge c I/(\beta r)$. The Gram estimate passes to stationary time at fixed $s,\beta$. The color bound (3) holds for every linear combination with the right side multiplied by the sum of squared coefficients, since one column meets at most one test. For physical loss let $B$ be the positive semidefinite Gram with $I-P$ inserted. By (5), $\operatorname{Tr}(G^{-1/2} B G^{-1/2})\le Cd/r$. At least half the generalized directions have ratio at most $2C/r$. This proves (2) without assuming that physical losses in disjoint boxes add.

For a centered unit there, $1-\langle f,P^b f\rangle\le Cb/r$ for all $b\ge1$. Normalizing $P^j f$ after **any** wait can only decrease this physical loss by nonnegative covariance of $\lambda^{2j}$ and $\lambda^b$ on the positive spectrum. Along a distinct power trajectory $m=o(\beta^{1/6})$ this defeats a fixed physical deficit at $b=\lceil hm\rceil$ uniformly through large sides, and hence by SD209b defeats every bounded relative-cost schedule there, given its inputs. This statement needs no match, and does not identify which of these tests survive a continuum limit. At logarithmic running $b/r$ diverges. The example contradicts constant one-step estimates on the signed physical compression even after deleting boundedly many directions. It does not contradict the much smaller sufficient lower in §2.

**Decision.** Gauge-dependent directions and uniformly fast mixing of all gauge-invariant histories can both be set aside for different reasons. Seek a lower at the physical budget on the time-averaged invariant survivors. Keep the small-ratio power trajectory as an adverse test. [Finite checks](gauge210b.py) concern the signs, harmonic identity and correlated Gram calculation. This is a working proof, independent checks open.
