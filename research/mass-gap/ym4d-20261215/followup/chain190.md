# CH190. A coherent edge defeats the finite box test through side small compared with inverse coupling

25 December 2026 UTC. Working proof extending [CL190](collar190.md) for the **worst** exterior in [KB190 (1)](critic190.md). Independent verification open. There are absolute constants $C,B$ such that
$$
                   g_L\le {C\over \beta L}
             \qquad(L\ge 8,\ \beta\ge B L).                       \tag{1}
$$
In particular $g_L/t_L\to0$ whenever $L=o(\beta)$ in this range, including $\sqrt\beta\ll L\ll\beta$. The obstruction uses an engineered distribution of boundary data to find a single admissible exterior. No typical-boundary assertion at this sharper rate follows.

## 1. Use a stationary law to select the two caps

Use axis 1 as time and the transverse cube with $L^3$ vertices, with all internal spatial and temporal links integrated. At each time let $v$ be its transverse corner $(0,0,0)$ and $w$ the adjacent vertex in direction 2. Write $a_i$ for the quaternion on $v\to w$ at time $i$. As in CL §1 each outward staple on a transverse wall can be set independently by its parallel mate, keeping the outward crossing links at identity. Cancel the pairs of transverse-wall staples on the three spatial links incident at $v$. On the temporal edge at $v$ use its three exterior staples to give total field $\kappa$ times identity, where
$$
                  \kappa\beta=K L,
$$
$K$ a large absolute constant and $B\ge K$. Take $1,\exp(\pm\theta X)$ with $1+2\cos\theta=\kappa$. Set every other transverse-wall mate to identity. In particular the temporal field strength at $w$ is two. These choices refer only to walls in directions 2, 3 and 4.

With $D$ the spatial half weight including those walls, the transfer is $T=D C G D$. Here $C$ is the product of crossing convolutions $k_\beta(q)=\exp[\beta(\operatorname{Re}q-1)]$ on spatial links. $G$ integrates site gauge rotations with independent temporal weights $k_{t_y}$, where $t_v=\kappa\beta$, $t_w=2\beta$ and the other $t_y$ are nonnegative. Scalar constants are immaterial. This follows by integrating temporal transports in the temporal faces. $G$ commutes with $C$ and with each separate crossing convolution, since every kernel is central. All factors are positive operators. For the gauge integrals this follows by applying the unitary representation to a positive-type kernel. Explicitly, integrate the inner products of two translates of a vector against $k_t(g^{-1}h)$ in the two Haar variables, and use positivity by the tensor expansion of the quaternion dot product. The reversed gauge convention gives the same operator. The kernel of $T$ is continuous and strictly positive on the compact row, so take its positive unit Perron vector $\psi$ and value $\lambda$.

The stationary path law with end factors $\psi$ and steps $T/\lambda$ on times $0,\ldots,L-1$ is a mixture of actual conditional box laws for the indicated walls and variable axis-1 caps. Indeed $\psi(x)/D(x)=\lambda^{-1}(C G D\psi)(x)$ is a positive mixture of products $\prod_e k_\beta(x_e y_e^{-1})$ over auxiliary rows $y$, incorporating the gauge rotations into $y$. Each product can be supplied by the parallel cap mates with outward links identity. At each endpoint the existing half weight and $\psi$ then supply a full spatial weight and the cap mixture. Normalize each conditional law and reweight the mixture by its partition function. This argument leaves all internal temporal links in the path law.

## 2. Coherence on the selected mixture

In the stationary law,
$$
 E|a_0-a_i|^2\le C i/(K L).                                       \tag{2}
$$
First, for a temporal link of weight $k_t$ at $v$ or $w$, or a crossing plaquette of weight $k_t$ with $t=\beta$, the corresponding quaternion $q$ has $E(1-\operatorname{Re}q)\le C/t$. Here are details avoiding uniformity assumptions on the spatial side.

Remove the selected factor from $\langle\psi,T\psi\rangle$ and test that variable by an arbitrary continuous central function $b$. The answer is $\int b(q)H(q)\,dq$ where $H$ can be taken nonnegative and positive definite. Indeed the remaining central convolution or gauge factors commute and their product $R$ is positive. The tested factor before integration is a unitary group action $U(q)$, a gauge at one site or translation at one spatial link. The integrated central operator commutes with $R$. Thus take the conjugacy average of $\langle F,U(q)F\rangle$ with $F=R^{1/2}D\psi$. This continuous central function is nonnegative by the original integral for all nonnegative central tests. Inversion conventions give the same real central integral.

For such $H$, the integral over any translate of a ball of radius $r\le1$ is at most $C\int_{B_{2r}}H$. In fact the convolution of two radius-$r$ ball indicators is supported on $B_{2r}$, bounded by $C r^3$ and at least $c r^3$ on $B_r$ by the half-radius ball at the midpoint. Its integral against a translate of $H$ is maximal at identity by Cauchy applied to the ball-averaged representation vectors. Cover $B_{(l+1)r}$ by $C(l+1)^3$ radius-$r$ balls by packing. With $r=t^{-1/2}$ the denominator $\int k_t H$ dominates $c\int_{B_{2r}}H$. On annulus $lr\le d<(l+1)r$, $k_t\le e^{-c l^2}$ and the deficit is at most $C(l+1)^2/t$. Summation proves the estimate.

The temporal plaquette at $a_0$ and its two temporal edges now give (2) at $i=1$ by the triangle inequality. Sum the four real component spectral identities for multiplication by $a$ applied to $\psi$. Since $T/\lambda$ has spectrum in $[0,1]$, $1-x^i\le i(1-x)$ gives (2) for every $i$. In particular there is no accumulation of a squared distance factor $i^2$.

## 3. A twist that leaves the caps fixed

Let $b_i=\min(i,L-1-i)/L$ and gauge the internal links at each $v_i$ by $\exp(\epsilon b_i X)$ for a fixed unit imaginary $X$. This is a Haar-preserving map $S$ leaving endpoint rows fixed. Only the longitudinal field $\kappa$ at $v$ changes. For the conditional path law $\nu$ at fixed caps let $r$ be the density of $S_*\nu$ relative to $\nu$. The two directions of the change have nonnegative divergences whose sum is at most
$$
            C K L\epsilon^2\sum_i (b_{i+1}-b_i)^2
                \le C K\epsilon^2 .
$$
Indeed in the log weight of the changed temporal link use cyclicity of the real part to combine the two rotations. Adding the opposite changes cancels the sine term. Thus $\|S_*\nu-\nu\|_{\rm TV}\le C\sqrt K\epsilon$, uniformly in caps, by Pinsker.

Take $F=\sum_i a_i$ as a vector. In the stationary mixture,
$$
 E|F\circ S-F|^2\ge c\epsilon^2 L^2
$$
for $0<\epsilon\le1$ and $K$ sufficiently large. Replacing all $a_i$ by $a_0$ in the difference gives norm at least $c\epsilon L$ by the imaginary component of the sum of rotations minus identities before multiplying by $a_0$. The error in second norm is at most $C\epsilon L/\sqrt K$ by (2). Pointwise the difference is at most $\epsilon L$. At fixed caps discard the event $r(Sx)>2$ for $x\sim\nu$, of probability at most twice the total variation. Taking $\epsilon$ sufficiently small after fixing $K$, the retained squared difference still has mixture average at least $c'\epsilon^2 L^2$. On this event its integral at each cap is at most $6\operatorname{Var}_\nu F$ by subtracting the fixed-cap mean at both ends and changing variables in the transformed term. Hence some caps and some real component have variance at least $c''L^2$.

Each $a_i$ has both endpoints on the boundary, so this component sum is allowed in KB. Only its own $L$ links can contribute to its sum of conditional variances. By [KB §4](critic190.md) they cost at most $C L/\beta$ in total at every cap. This proves (1). For $L$ much larger than $\beta$ one cannot prescribe $K L$ with three unit staples. No extension of (2) to that range or consequence for the unpinned spectrum is asserted.

[Finite checks](checks190/chain.py) test the cap mixing normalization with a nonconstant Perron vector and the exact bounds for the tent profile. The mixture needs the individual partition factors. These checks do not prove Wilson coherence or a physical spectral estimate.
