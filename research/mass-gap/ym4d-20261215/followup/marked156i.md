# MK156i. A signed seam with fields on both arcs

22 December 2026 UTC. OpenAI Codex. Working argument. Use [OD155i](odd155i.md) and the [tilted transfer of 145, §1](rect145.md). The two-cluster estimates for renormalized fields use exactly the separated returns and reflection rules in [MP142 §§1–2](match142.md). Bounded marks have a separate unconditional version.

## 1. The difference to keep

Take the isotropic Wilson SU(2) integral, probability Haar, raw face weights $\exp[-\beta(1-\operatorname{ReTr}U_p/2)]$. Let $s=2h$, $4\mid h$, $t=h/2$, with spectator periods $s,s$. Write $P(y,x)$ for the ordinary integral with remaining periods $y,x$, and $P=P(s,s)$. Let $D$ advance by $(1,1)$ with tangential period $(s,-s)$ and $V$ be translation by $(h,-h)$. Set
$$
 \begin{aligned}
 Z_1&=\operatorname{Tr}D^t,\quad Z_3=\operatorname{Tr}D^t V,\quad
 \delta=Z_1-Z_3,\quad Q=P(3s,s),\\
 W&=\sqrt{P Q},\qquad \rho=(\delta^2 W/P^3)^{1/3}.
 \end{aligned}
$$
Here $\delta\ge0$ is the **difference** of the two axial readings at width $2s$, length $t$ and shifts $t,3t$, including the same normalization on every face. Also $P=\operatorname{Tr}D^h V$, $P_d=\operatorname{Tr}D^h$ and $\operatorname{Tr}D^{2h}\le P(2s,s)\le W$. See [SH155i (1)](shear155i.md) and use axial log convexity for the last inequality. In particular $0\le P_d/P-1\le\rho$ by OD.

Let $M,N$ be kernels of two slabs, each of width $b=o(h)$ in steps of $D$, containing separated compact products with margins as in 145 §2. Each may have two spectator tags as there. Take $a=h/2$. The following estimate applies with the seam in **either** gap, even if neither mark commutes with $V$:
$$
 \boxed{\quad
 \left|\operatorname{Tr}(1-V)D^{a-b} M D^{h-a-b}N\right|
                  \le C_{M,N} P\rho .\quad}                         \tag{1}
$$
Allow a complex change in $a$ with $|\operatorname{Re}(a-h/2)|\le h/16$. The other placement is obtained by exchanging the kernels and replacing $a$ by $h-a$. This is a difference with fixed mark coordinates in the chosen lift. Moving a seam through a mark also translates that mark in the twisted reading. For arbitrary signs of the insertions one cannot deduce positivity. For $N=M^*$ and real gaps both expressions are nonnegative, by summing squared matrix entries with nonnegative weights. The first puts $1-v_i$ on the first spectral index, the second puts $1-v_j$ on the other. They need not agree for unequal gaps. The same bound applies to a single insertion with one remaining arc.

For bounded slab readings of modulus at most one no separated-return premise is needed. In (1) one can use $W=P(2s,s)$ and absolute constants. This includes observables whose number of links grows with the cutoff. The width restriction remains.

## 2. Proof with the longer tilted power

First price a compact cluster on $\operatorname{Tr}D^{2h}$. Its axial reading has time length $s$, width $2s$ and spatial shift $s$. Cut the two equal time arcs with the cluster near one end inside the first, putting the shift on the empty one. Hilbert–Schmidt Cauchy removes that shift. The resulting ordinary $(s,2s)$ readings are empty or contain the cluster and its adjacent reflected copy. Read $x$ as time with ordinary raw transfer $T_s$. For marked width $u$ and kernel $K$ use
$$
 |\operatorname{Tr}T_s^{2s-u}K|
 \le (\operatorname{Tr}T_s^{s-2u} K^*K)^{1/2} Q^{1/2}
 \le C_K W.                                                        \tag{2}
$$
The first factor squared is on the original cube. The copies remain compact in time and $x$ with the same at most two spectator tags. The margins keep all sites separated, and diverging spectator displacements are handled by reading the largest component as time in MP142 §2. This argument includes any fixed number of adjacent tilted copies obtained below, since those reflections only interchange and reverse the two active coordinates. The empty reading costs at most $W$. For the bounded version one bounds the full product directly under the positive untwisted long integral.

For each fixed dyadic $p\ge2$, nonnegative $u,v$ with $u+v+b=2h/p$,
$$
                   \|D^u M D^v\|_p\le C_{M,p} W^{1/p}.              \tag{3}
$$
For $p=2$ the endpoint is (2) applied after gluing the adjacent pair in the long tilted integral. For larger $p$ squaring an endpoint gives the $p/2$ estimate for $M^*M$ or $MM^*$ with equal pads. Interpolate the endpoints by moving real padding on the strip. Imaginary powers on the positive spectrum are contractions and zero pads may retain the full null space at the endpoints, as in MP142 (3). Each glued product in the bounded case has modulus at most one, so the constant there is one.

Take $h/3$ steps from the first gap. Exactly
$$
               \|(1-V)D^{h/3}\|_{3/2}=2^{1/3}\delta^{2/3}.
$$
The remaining duration including both marks is $2h/3$. Use (3) with $p=32$ on each, taking its pads from the opposite gap, and assign each remaining power of real length $l>0$ the exponent $2h/l$. Their norm bounds are $W^{l/(2h)}$. There is room even at the endpoints of the stated strip and the reciprocals sum to $1/3$ after the extracted factor. Imaginary powers cost one. Schatten Hölder proves (1). For one cluster use the same extraction and a single pad. In particular a bare cost for the two odd momentum classes separately has never been used.

## 3. Displaced products and a cutoff upper

On the shorter untwisted integral of length $h$, a single cluster as above now costs at most $C P(1+\rho)$ by adding back its **twisted** reading, which is an ordinary separated cube return. The dyadic argument with total length $h$ gives (3) at that length with $W$ replaced by $P(1+\rho)$. Thus in the polydisks of [145 §3](rect145.md), with the original seam kept, the normalized bound (3) there is $C(1+\rho)$. The available exterior gaps and the grouping of near pairs are exactly those in that section. It follows for its averaged rectangle and retained bin assignments that
$$
                       J\le C L^{-3k}(1+\rho).                      \tag{4}
$$
Indeed direct Cauchy gives each directional product of inverse distances to the powers of the corresponding differences for large separations. Combining both tilted signs and the three axes gives summable power $4/3$ in each coordinate as in 145 (5)–(7). The real-grid bound is unchanged. In the mesh-first order one also has $J\le C(M_*/L)^{3k}$ if $M_*$ dominates $1+\log(1+\rho)+\log L$ and has the sublinear growth of 145 §4, by the same polynomial interpolation. A bound for $G$ from above has not been used or obtained.

Here is a quantitative limit of the current upper estimate. At every coupling,
$$
  0\le\delta\le P(t,2s)\le P(t,s)^2,\qquad
  \rho^3\le {Z(t)^4 Z(3s)^{1/2}\over Z(s)^{5/2}}\le Z(t)^4,         \tag{5}
$$
where $Z$ is the ordinary trace on $s^3$ normalized by its Perron value as in [145](sources145.md). Drop the first shift, then take the squared trace bound in the other axis. The Perron powers cancel since $4t=s$. With the working inputs of [UF137 (7)](tensor137.md), for $\beta\le(3s)^{512}$ this gives $\log(1+\rho)\le C s^{103/36}$. For larger $\beta$ keep $P(t,2s)$ intact. In $P(t,2s)^2 W/P^3$ both the total four-volume and the number of components cancel. The bounded-aspect determinant estimate [FT147i (1),(11)](flat147i.md) gives $\rho=O(1)$ there. In that last regime the balanced time comparison already fails at growing aspect by FT. The first bound grows with the cutoff. It leaves the required physical upper for the signed difference open, even after the ordinary time ratio test is imposed. No match or positive physical edge follows here.
