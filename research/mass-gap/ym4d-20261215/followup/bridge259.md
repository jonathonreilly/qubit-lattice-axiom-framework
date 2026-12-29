# OB259. What the five-arc test forces at fixed endpoints

29 December 2026 UTC. Working argument using [DT257 §§1–2](direction257.md). [Finite diagnostics](bridge259.py). The open-boundary consequence concerns an auxiliary row update. Its violation in a large-coupling regime does not decide the physical edge.

## 1. A consequence without averaging the endpoints

Let the five-arc test DT257 (1), equivalently (4), hold at all pins for a strictly positive symmetric stride kernel with the conditional projections of that note. Use the same $0<q<1/2$ and $\sigma=5/4$. Take a longer bridge with **arbitrary** fixed endpoints, $N=2k+2$ free rows, $k\ge2$. On this law let $h_i$ be identity minus conditional averaging of free row $i$, $H=\sum_{i=1}^N h_i$. Put
$$
 d=\tfrac12-q-\frac{5}{4(k-1)}.
$$
Whenever $d>0$,
$$
                 \operatorname{Var}F\le (16/d^2)\langle F,HF\rangle .       \tag{1}
$$
The argument applies to finite strictly positive matrices and the compact continuous positive kernels here with the indicated products of reference measures.

Normalize $\langle F,HF\rangle=1$. Put $z_i=h_iF$, $A_i=\|z_i\|^2$, $\epsilon=\|HF\|$, $\delta_i=\langle z_i,HF\rangle$ for real $F$. For $|i-l|\ge2$ the commuting projections give $\langle z_i,z_l\rangle=B_{il}=\|h_i h_lF\|^2\ge0$. For the interior $2\le i\le N-1$ let $I=\sum A_i$ there. Let $B$ sum the distance-two terms with both ends interior once each and $D=B_{13}+B_{N-2,N}$. Write $e=\delta_1+\delta_N$. Pairing at the left endpoint and using $2\langle z_1,z_2\rangle\ge-A_1-A_2$ gives
$$
 A_1+2\sum_{l\ge3} B_{1l}\le A_2+2\delta_1 .
$$
The other endpoint gives the reverse-index inequality. Hence $I\ge1/2-e$ and $|e|\le\sqrt2\,\epsilon$.

At each interior site use the operators of DT257 §2 on its three rows conditionally on the exterior. Write $P_i=(1-h_{i-1})(1-h_{i+1})$, $V_i=h_{i-1}h_{i+1}$, $L_i$ for projection onto the closure of $h_i\operatorname{ran}P_i$ and $\mathcal B_i=L_i-h_iP_i h_i$. Set $C=\sum_{\rm int}\langle z_i,\mathcal B_i z_i\rangle$. These operators are identical for either orientation since both neighboring rows are resampled. As in DT257, $(1-L_i)z_i$ is orthogonal to $\operatorname{ran}P_i$ and to $\ker h_i$. Its pairing with $(1-P_i+V_i)F$ is at least $-\|V_iF\|^2/4$ by completing the square. For the remaining pairing use $\|(1-P_i)L_i z_i\|^2=\langle z_i,\mathcal B_i z_i\rangle$, with $1-P_i+V_i=h_{i-1}+h_{i+1}$. The interior sum of squared norms of $(h_{i-1}+h_{i+1})F$ is
$$
 2I+A_1+A_N-A_2-A_{N-1}+2(B+D)\le 2I+2B+2e .
$$
Thus summing the negative adjacent pairings and using $\sum_i\delta_i=\epsilon^2$ gives
$$
 I+2B+D-\epsilon^2+e
 \ \le\ -\sum_{\rm int}\langle z_i,z_{i-1}+z_{i+1}\rangle
 \ \le\ C+(I+B+e)/2+(B+D)/4.                                         \tag{2}
$$
Here $\sqrt{C(2I+2B+2e)}\le C+(I+B+e)/2$. No sign is assigned to $e$.

In each parity class the interior indices make a path of $k$ vertices. At position $a=1,\ldots,k$, take DT257 (4) pointing to the next vertex with weight $(k-a)/(k-1)$ and to the previous with weight $(a-1)/(k-1)$. Each nonzero direction uses five arcs inside the bridge, conditionally on its two pins and everything beyond. The reflected estimate holds by symmetry. Every undirected edge gets exactly $k/(k-1)$. This avoids spending twice on any one middle edge for $k>2$ or charging a boundary row. Thus
$$
 C\le q I+\tfrac54\frac{k}{k-1}B .
$$
Since $B\le I$, (2) gives $dI+3D/4\le\epsilon^2-e/2$. Therefore $d/2\le\epsilon^2+(1/2-d)\sqrt2\,\epsilon$, implying $\epsilon\ge d/4$. Undo normalization and use the spectral theorem for $H^2\ge(d^2/16)H$. The kernel consists only of constants by equivalence to the finite product law and invariance under every row replacement. This proves (1).

## 2. An obstruction with actual Wilson pins

Use the ordinary four-dimensional isotropic SU(2) action $\beta(1-\operatorname{Tr}U_p/2)$, probability Haar, periodic spatial cube of side $s\ge4$, integrated temporal links and both half weights. Use stride $j\ge1$ of the transfer divided by its ordinary Perron root. Powers of the divisor cancel at fixed endpoints, as do endpoint factors of the stationary conjugation. For any sequence with $\beta\to\infty$ and
$$
              s^2 j^2+s^4=o(\beta) ,                         \tag{3}
$$
**no fixed** $0<q<1/2$ passes DT257 (1) at all pins along an infinite subsequence. This includes fixed $s,j$. The range does not reach logarithmic running at physical stride.

Fix such a $q$ and then $k$ with $d>0$. Put $T=(N+1)j$, $L=sT$, $\theta=1/4$, and take a fixed unit imaginary quaternion $u$. Pin the initial row to the constant link $\exp(u\theta/s)$ in direction 1 and identity elsewhere. Pin the last row the same way in direction 2 only. The interior fine rows are integrated. Read their subsequence at multiples of $j$. Let $S$ be the full action without $\beta$.

In temporal gauge keep the initial row fixed and transform the final row by vertex gauges $G_z$. Under the reference law these gauges are independent Haar, as are all intermediate spatial links, by successive multiplication along time and bi-invariance. Auxiliary gauge variables integrate to one. On each straight periodic line in each spatial direction, start at a base, take its based holonomy and follow it while updating the $s$ links to their next-time values one by one in path order, at every step. Denote these partial holonomies by $g_0,\ldots,g_L\in S^3$. Their cost
$$
             \tfrac12\sum_{l=1}^L|g_l-g_{l-1}|^2
$$
is precisely the temporal face sum of the line. The endpoints have spherical distance $\phi=\theta$ in directions 1 and 2, zero in direction 3. Write $g^*$ for the minimizing constant-speed great arc between them sampled at the same indices, constant if $\phi=0$. For $\delta=g-g^*$ the cost in excess of $L(1-\cos(\phi/L))$ equals
$$
 e_{\rm line}=\tfrac12\sum_{l=1}^L|\delta_l-\delta_{l-1}|^2
 -(1-\cos(\phi/L))\sum_{l=1}^{L-1}|\delta_l|^2
 \ \ge\ \tfrac{1-\theta^2}{2}\sum_{l=1}^L|\delta_l-\delta_{l-1}|^2 .    \tag{4}
$$
Indeed the end errors vanish. Sum the cross term by parts using $2g_l^*-g_{l-1}^*-g_{l+1}^*=2(1-\cos(\phi/L))g_l^*$ and $2g_l^*\cdot\delta_l=-|\delta_l|^2$. Cauchy on prefixes proves the lower. In particular $e_{\rm line}$ is independent of base even though the partial products depend on it.

Thus $S_{\min}=2s^2 L(1-\cos(\theta/L))$. This is attained by spatially constant fields interpolating the first link angle linearly down to zero and the second linearly up to $\pm\theta/s$ along $u$. For the negative choice take a constant terminal conjugation reversing $u$. Spatial faces cost zero.

Write $E=S-S_{\min}$. For spatial origin $z$ let $e_a(z)$ be the temporal excess on its direction-$a$ line. Let $P(z)$ be the sum of the spatial 12-face costs in its 12-plane over fine times in $[T/3,2T/3]$. The spatial mean of
$$
        J(z)=L[e_1(z)+e_2(z)]+s^2 P(z)/T
$$
is at most $(T/s+s/T)E$. Each line has $s$ possible bases and each plane has $s^2$.

If $J(0)\to0$, (4) bounds each based holonomy error by $C\sqrt{L e_a(0)}=o(1)$. Hence at every fine time $t$ the two holonomies at the origin satisfy
$$
 H_1(t)=\exp((1-t/T)\theta u)+o(1),\qquad
 H_2(t)=\exp((t/T)\theta w)+o(1),
$$
with the **same** terminal axis $w=G_0 u G_0^{-1}$ throughout. At some middle fine time the spatial plane costs at most $4P(0)/T$ by averaging. At that time the chord of the commutator from identity is at most $s\sqrt{8P(0)/T}$. Tile the lifted spatial $s$ by $s$ square, cancelling internal edges with conjugations. The triangle inequality bounds the chord by the sum of face chords, and the sum of their squares is at most $8P(0)/T$. The commutator of the periodic loops is the boundary word. Thus $|u\times w|\to0$ by quaternion multiplication, since both sine factors are bounded below. The two readings
$$
        F_t=\operatorname{sign}\big(\operatorname{Im}H_1(t)
                                     \cdot\operatorname{Im}H_2(t)\big),
 \qquad t=(k+1)j,(k+2)j
$$
are gauge invariant, nonzero and equal for sufficiently small $J(0)$, uniformly by the sequential argument. Set the sign of zero to zero. Reflection in direction 2 through the origin negates both signs and preserves the law. The final pin is restored by a constant conjugation there, leaving the initial row unchanged. This uses the temporal integrations.

## 3. Normalization of the pinned integral

Let $D_0=3s^3(T-1)+s^3$ count the integrated group variables in temporal gauge. With expectation over their independent Haar references,
$$
 E_{\rm Haar} e^{-\beta E}\ge e^{-C Ts^3}\beta^{-3D_0/2},
 \qquad E_{\rm Haar} e^{-\beta E/2}\le C^{D_0}\beta^{-3(D_0-1)/2}.       \tag{5}
$$
For the lower integrate balls of radius $\beta^{-1/2}$ about one minimizer for $\beta\ge1$. Haar mass per ball is at least $c\beta^{-3/2}$ by polar integration. The first variation of the sum at this smooth minimum vanishes and along the simultaneous link geodesics every face has second derivative $O(1/\beta)$ by its bounded word length, including the terminal gauges.

For the upper retain terms from (4). Root a spatial spanning tree at the origin. Use direction 1 from the root for $s-1$ steps, then direction 2 from each $(x,0,0)$ for $s-1$ steps, then direction 3 from each $(x,y,0)$ for $s-1$ steps. Reveal the root gauge. Process each of these lines in tree order, with its base gauge already revealed. Process all other lines last. For each line do the following.

* The geodesic $g^*$ is known, since the terminal holonomy depends only on the base gauge. Reveal that line's intermediate links in time and path order. Each new $g_l$ is Haar given previous variables, being the new link multiplied on both sides by known factors. The retained increment in (4) is its squared chord to a known ambient point $g_{l-1}+g_l^*-g_{l-1}^*$.
* Only for a tree line, continue for the first $s-1$ links of its last time step. Each new partial holonomy is the base gauge times the fixed terminal prefix times the inverse **new** vertex gauge times the known old suffix. It too is conditionally Haar. Discard all remaining last-step terms.

Each of the $D_0-1$ new variables thus costs at most $C\beta^{-3/2}$ in the upper integral by integrating in reverse order. Indeed the Haar measure within radius $r$ of any ambient point is at most $C r^3$, by recentering at any point of the intersection with the sphere and doubling the radius. This proves (5). Freezing all terminal gauges without integrating their cost would lose a volume-dependent power.

The probability of $(T/s+s/T)E\ge\eta$ is thus at most
$$
               \exp[C' Ts^3+\tfrac32\log\beta-\beta\eta/(2(T/s+s/T))].
$$
By (3) this tends to zero at every fixed $\eta>0$, since $(T/s+s/T)Ts^3=s^2T^2+s^4$ and $T/s+s/T=O(\sqrt{s^2T^2+s^4})$. Spatial translations preserve both pins. On the complementary event the probability mass where $J(0)>\rho$ is at most $\eta/\rho$ for fixed $\rho>0$, by averaging over origins. Sending $\eta$ to zero gives $J(0)\to0$ in probability. The first sign has variance tending to one. Its update cost tends to zero because only its own row contributes and prediction by the second sign has vanishing squared error. This contradicts (1). The proof forces **some** bad five-arc pins. The particular long-bridge endpoints need not themselves fail that shorter test.

## 4. Is this a necessary physical test?

No, even for strictly positive transfer entries with positive spectrum. Here is a non-Wilson control at spacing $1/m$. Take a symmetric matrix on $0,+,-,p$, with $\epsilon=e^{-m}$, $a=e^{-1/m}$, diagonal $(1,a,a,8\epsilon^2)$, entries $\epsilon$ between $p$ and each sign, and all other off-diagonal entries $\epsilon^3$. For large $m$ it is positive definite by the Schur complement of the first three coordinates, whose least eigenvalue exceeds $1/2$. After Perron normalization the physical edge tends to one by the operator perturbation $O(\epsilon)$ of the diagonal. One may append an independent symmetric sign of physical energy one to have an ordinary bounded surviving observable.

Use stride $j=m$, fixed $N$ and both endpoints $p$. By sign symmetry the first two sampled sign readings are centered, assigning zero to other letters. At $T=(N+1)m$ the two paths with constant interior sign have total weight $2\epsilon^2 a^{T-2}$. All other paths together have weight $O_N(T^3\epsilon^3)$ or less. Indeed charge one power of $\epsilon$ for each transition between a sign and $p$, two for holding $p$, and three for any other change. Uncharged steps are deterministic holds. The only paths of total cost at most two are those displayed. Bounding the number and weight at total cost $r$ by $(C T\epsilon)^r$ follows by listing charged positions with repetitions and the new letters. Thus the two signs agree with probability tending to one and (1) fails. A genuine massless sign with physical energy tending to zero also fails the uniform DT257 test, already by its transfer implication. Independent copies retain any one bad input by projection. No inference of gaplessness from exceptional pins is valid.

**Decision.** The criterion enforces mixing even between incompatible prescribed ends. Avoid discarding endpoint probabilities when moving to the interacting schedule. Next test the integrated negative adjacent pairings in (2) on actual stationary paths or use the ordinary antipode comparison of [SW259](sweep259.md). Neither (3) nor the control tests that logarithmic trajectory directly. [Prior search](../../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round259.md). Same-family derivations of the endpoint accounting and the geometric obstruction only. No independent or formal verification.
