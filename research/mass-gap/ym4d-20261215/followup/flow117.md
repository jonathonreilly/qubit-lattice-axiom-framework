# FL117. A spatial flow doubles the exponent of the time grouping

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working argument with the hypotheses, tree, and two stages of pins of [SF117 §§1–4](seam117.md). Independent and formal verification open.

In SF117 take
$$
       N=R,\qquad H=\beta/R,\qquad
       w=2+R\lceil J R b\rceil .
$$
Keep $R$, the two singleton ends and the arithmetic means. Then SF117 (1)–(2) hold with
$$
           D=6(V/R^3)(2+\lceil J R b\rceil)\le C_B V b/R^2 .
$$
Here is the replacement of the temporal comparison in SF117 (3).

## 1. Flow from the root to a face

Consider one cube and its face $F$ with coordinate $i$ equal to $0$ or $R-1$. Use a fixed signed flow $L_F$ taking unit mass from the origin to the uniform measure on $F$. Denote by $L_F a$ its pairing with an oriented spatial cochain $a$. We require
$$
 \sum_e L_F(e)^2\le C,\qquad
 |L_F a|^2\le C R^2\sum_{p\subset{\rm cube}} |(d a)_p|^2
                   \quad\text{if $a$ vanishes on the tree}.       \tag{1}
$$
Here $d$ is the linear spatial curl, with ordinary signs in each real component.

Choose uniformly and independently the two transverse endpoint coordinates $j,k$ in $\{0,\ldots,R-1\}$. March along $i$ to $R-1$. At each new height $d_0=1,\ldots,R-1$ first take the normal step, then bring the transverse coordinates in order to $\lfloor d_0 j/(R-1)\rfloor,\lfloor d_0 k/(R-1)\rfloor$, at most one step each. For the face at zero append the straight negative $i$ run to zero. Take the mean signed edge counts. At stage $d_0$ any specified outgoing-path edge has probability at most $C/d_0^2$, by the two independent floor preimage counts at heights $d_0-1$ or $d_0$ (use the trivial bound at one). Total expected visits at that stage are at most three and different stages use disjoint outgoing edge sets. The return run adds squared norm at most $1/R$. This proves the first bound.

Compare the monotone outgoing path to the tree path to the desired endpoint, extended in the zero-face case by the positive normal run. Both are monotone with the same endpoint. Sort one word to the other by adjacent interchanges, preserving the order of equal-direction letters and swapping each inverted pair once. Each pair determines its two axis step indices, so no unit square repeats. At most $3R^2$ squares occur. The appended return cancels the extension and the tree contributes zero. Telescoping, Cauchy and averaging prove the second bound.

## 2. Recover the temporal difference before estimating

Consider a seam group without a first-stage pin and call its common center $n$. Both adjacent cube columns have identity core centers by the column flag rule. Every tree variation is zero. A later ordinary pin still has its original center and zero variation. Thus the following linear identities at the centers include these pins unchanged. A fully fixed seam contributes zero to the desired bound, whatever its centers.

For left and right cubes $j=\ell,r$ write $a_t^j$ for spatial variations, $c_t^j$ for temporal variations starting at $t$ and $B_t^j$ for the internal mixed plaquette derivatives with temporal link first. Then
$$
 B_t^j=\Delta_t a_t^j-\nabla_{\rm space} c_t^j,\qquad
 \overline{c_t^j}^{\,F_j}=\Delta_t L_j a_t^j-L_j B_t^j,              \tag{2}
$$
where $\Delta_t$ is the forward difference, $L_j=L_{F_j}$, and the bar is uniform on the interface face. The second identity uses $c_t^j(0)=0$ from the origin temporal tree. Use (2) only for neighboring layers within the same group. For the spatial mean $s_t$ of the crossing variations and the mean mixed derivative $P_t$ on those crossings, differentiating the product with temporal link first gives
$$
 P_t n=\overline{c_t^\ell}^{\,F_\ell} n+\Delta_t s_t
                                   -n\overline{c_t^r}^{\,F_r}.
$$
Thus, with $b_t=(L_\ell a_t^\ell)n-n(L_r a_t^r)$,
$$
             \Delta_t(s_t+b_t)=P_t n+(L_\ell B_t^\ell)n-n(L_r B_t^r).
                                                                    \tag{3}
$$
Left and right multiplication by $n$ are isometries. The first bound of (1) and Jensen bound the sum of squares of (3) by $C$ times the sum of squared mixed derivatives internal to the two cubes and on the seam over the group. The second bound of (1) bounds $\sum_t|b_t|^2$ by $C R^2$ times the sum of squared internal spatial derivatives there. Subtract the group mean and use the length-$N$ path inequality **only on $s+b$**. With $\bar s$ the group average this gives
$$
 R^2\sum_t |s_t-\bar s|^2
    \le C(R^2N^2+R^4)\sum_{p\ {\rm local}} |P_p v|^2 .              \tag{4}
$$
The singletons have zero fluctuation. Each cube and layer is used in boundedly many groups. The spatial comparison and core estimate of SF117 now give (3) there with the same power $R^4$ at $N=R$. Applying the temporal path inequality to the separate uncorrected chords would lose a power of $R$.

For the actual cap events the old $O(R)$ temporal path per step still costs only $O(R^2)$ faces over $N=R$ steps. The noise size is $\sqrt{b/H}=\sqrt{Rb/\beta}$. The number of flags per local test remains polynomial in $e^b$. In every interior mean $M_i=R^3$ and $H/M_i=\beta/R^4$. For the weight $\gamma=c_1/R^2$, $\gamma N=c_1/R$ keeps the added symmetrization cost absorbable. The end layers remain singleton groups with no free variables in the interior inverse. All other comparisons of SF117 apply with the new $H,w,D$. In particular these are clocks on a mean, with no extra $M_i$ multiplying the observation precision.

**Length check.** The length restriction in (4) is sharp in order for this tree inequality if one insists on the $R^4$ coefficient with only one mean per seam group. At flat centers use one group of length $N\ge3$ in the interior, a real scalar in one color, and give each spatial cube column a sign $\sigma$ alternating across one lattice axis (an even number of cubes). On all vertices in a cube use the potential $\sigma f_t$, $f_t=\sin(2\pi t/(N+1))$ for group indices $1,\ldots,N$, zero elsewhere. Take its gradient, then set the temporal links at the cube origins to zero. Spatial tree links vanish, the seam means are zero, and the end data are fixed. The crossing variations have total squared norm at least $cR^2 N$ per cube. The discarded temporal variations have squared norm at most $C/N$ per cube including the steps into and out of the group. By zero initial curl and bounded face incidence the remaining total squared curl is at most $C/N$ per cube. Thus (3) of SF117 with a uniform $R^4$ coefficient forces $N=O(R)$ in this class. This rules out a longer grouping by that same inequality alone. The physical signed upper remains open.
