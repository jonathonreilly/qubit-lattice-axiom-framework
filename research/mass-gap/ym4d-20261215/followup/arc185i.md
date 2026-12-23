# CA185i. Moving a period change away from a retained row

23 December 2026 UTC. OpenAI Codex. Working arguments, independent checks requested. Use [EC184i](erase184i.md)'s ordinary four-dimensional isotropic Wilson SU(2) law with probability Haar, plaquette half trace, all temporal links integrated in the transfer $K_t=T^t$, all links present in the path law and product unit round metrics. Write $s$ for spatial side, $N=3s^3$. Sides at least four. For $n=i+c$ with $i,c\ge4$, compare the two pin laws
$$
 Q(x,z)=K_i(z,x)K_c(x,z)/Z_n,\qquad
 P(x,z)=K_i(z,x)^2/Z_{2i}
$$
with kernels multiplied pointwise and $Z_j=\operatorname{Tr}T^j$. Write $D_i=D(Q\Vert P)$ and $D_z=D(Q_z\Vert P_z)$. Give both laws two conditionally independent length-$i$ bridges between the pins. As in [SL183i §1](loss183i.md), $d_i(h)$ is the mean divergence lost erasing distance $h$ down both arms from $x$, including $x$ and the internal temporal links, retaining both tips and $z$. All expectations of conditional divergences use the changed exterior.

## 1. Reversal gives a vanishing share

For $0<\beta<2/7$, take the constants of [GH184i](twist184i.md) with the chord replacement of [IC184i §1](sharp184i.md). In particular $\alpha=\operatorname{arcosh}(2/\beta-6)$, $k_i=\beta e^{-\alpha(i-1)}$, $J_i=k_i+12 k_i^2$, and for $i\ge m(\beta)$ the mixed log derivative has norm at most $J_i$, the reference given $z$ has log Sobolev constant at most $C$ and its $z$ marginal has constant at most $C/(1-r_i^2)$, $r_i=2CJ_i\le1/2$. The log Sobolev convention is $\operatorname{Ent}(f^2)\le 2C E|\nabla f|^2$. Then
$$
 \boxed{\quad D_z\le r_i^2 D_i,\qquad
 0\le D_i-d_i(h)\le
 \left[r_i^2+(1-r_i^2)\frac{2LB k_h^2}{1+2LB k_h^2}\right]D_i .\quad}       \tag{1}
$$
Here $1\le h\le i$, and $L,B$ are GH's constants. Both the terminal share and the entire retained share are $O_\beta(e^{-2\alpha(h-1)})$, using $h=i$ for the former. In particular this answers [184i §1](sources184i.md)'s terminal question uniformly over sides and the other arm. The share is defined for $i\ne c$ by EC §3. The undivided bounds include equality of periods.

Indeed for $A_i(z,x)=\nabla_z\log K_i(z,x)$, at **every** positive coupling,
$$
  \nabla\log(Q_z/P_z)
       =2(E_{Q(\cdot\mid z)} A_i-E_{P(\cdot\mid z)} A_i).               \tag{2}
$$
Differentiate $K_{i+c}(z,z)$ in its first slot only. By composition this differentiates just the first arm. The other slot has the identical derivative on the diagonal by symmetry of the composed kernel, even when $i\ne c$. Repeat for $2i$. This is equality after averaging at fixed $z$. It does not identify the two scores at fixed $(x,z)$.

In any unit direction the reference conditional score reading $A_i$ is $J_i$-Lipschitz in $x$. By the exponential moment argument of EC (4), the squared norm on the left in (2) is at most $8CJ_i^2 D(Q(\cdot\mid z)\Vert P(\cdot\mid z))$, taking the maximizing direction separately at each $z$. Apply the marginal log Sobolev inequality to the square root of the likelihood. This gives
$D_z\le r_i^2(D_i-D_z)/(1-r_i^2)$, proving the first claim. Use GH (2) for the excess above $D_z$ to get the second. There is no division by a lower estimate for the exponentially small full cost.

## 2. A local update bound without any mixed kernel estimate

Let $\mu$ be the ordinary finite Wilson measure, possibly with an arbitrary set of links fixed. Suppose its log Sobolev constant on free links is at most $A$. Put
$$
                 q(A)=81\beta^2 A/(1+81\beta^2 A).
$$
For a smooth positive density $g$ relative to $\mu$, visit every link of its initial support once, in any deterministic order, updating from the exact one-link conditional given all other links. Let $g'$ be the resulting density. Then
$$
              \operatorname{Ent}_\mu(g')\le q(A)\operatorname{Ent}_\mu(g).
                                                                    \tag{3}
$$
One may visit a superset of the initial support, each link once. With the original support as the visit list, the new support is contained in its closed one-step neighborhood in the graph joining links sharing a face. All links outside the list keep their joint marginal during the sweep.

To prove this, write $I_e(g)=E_\mu g|\nabla_e\log g|^2$. At link $j$, put $v=P_j g$ for the conditional mean given the rest. This is the forward density update by reversibility. Put $\delta_j=\operatorname{Ent}(g)-\operatorname{Ent}(v)$ for this step. Then $I_j(v)=0$ and for $e\ne j$
$$
        \sqrt{I_e(v)}\le\sqrt{I_e(g)}+
                 \beta m_{ej}\sqrt{\delta_j/2},                       \tag{4}
$$
where $m_{ej}$ counts shared faces, diagonal zero. In the log derivative of the conditional integral the direct term is the conditional mean of $\nabla_e\log g$ tilted by $g/v$. Jensen gives its bound in (4). The other term is a difference of expectations of the directional log-weight derivative, tilted versus unaltered. At fixed remaining links and in a unit direction of $e$ this is a linear reading of the quaternion at $j$ with coefficient norm at most $\beta m_{ej}$, up to a constant. Its centered log moment generating function is at most $t^2\beta^2m_{ej}^2/8$ for every $t$, since every further linear tilt has covariance norm at most $1/4$ by [SG184i (2)](sphere184i.md). Entropy duality gives a squared bound $(\beta m_{ej})^2 D_j/2$ for the difference, where $D_j$ is the conditional divergence. Choose the unit direction attaining the norm given the remaining links. Integrating with weight $v$ sends $D_j$ to $\delta_j$. This proves (4).

For each visited link start adding costs only after its own update. For any unvisited link start at zero by the support condition. The nonnegative matrix $m$ has both row and column sums at most 18. Thus the final total Fisher information is at most $162\beta^2\sum_j\delta_j$. Apply the inequality to $\sqrt{g'}$ and telescope the losses to obtain (3). The support claim follows at each update since all neighbors introduced are adjacent to a member of the **original** visit list. In particular the proof has no speed factor depending on the number of links in a row.

## 3. Marginals of the actual circle and the duplicate

Let $A$ now be a bound for the ordinary $2i$ circle. Write $D(l)$ for the divergence of any length-$l$ path segment on the $n$ circle against the corresponding segment on the $2i$ circle, including the two ends. Put $D(0)=D_z$. For $0\le l\le i$,
$$
     D(l)\le q(A)^{\lfloor(i-l)/2\rfloor}D_i,\qquad
     2d_i(1)\ge(1-q(A))D_i.                                         \tag{5}
$$
The first comparison uses **one** common arm. The changed density on the entire reference is $Q/P$ at its ends. The marginal on this arm is the ordinary $n$ path marginal. Place the shorter segment centrally on the arm and run (3) repeatedly starting at the two ends. One adjacency moves a link midpoint in time by at most one. Through the indicated number of sweeps no visited link belongs to the shorter segment, even for odd differences and including the last sweep. Use data processing.

For the second comparison, sweep just the spatial links of the two pins. The entropy drop cannot exceed that of forgetting them both. Given the other links the two reference pins are independent by the face action. For a product reference the joint divergence is at most the sum of the two mean full conditional divergences, by the chain rule and convexity under forgetting the conditioning variable. Each of these two losses is at most $d_i(1)$ by symmetry and by erasing the incident temporal steps too. This proves (5) without assuming a log Sobolev inequality with pins.

If there is additionally a uniform constant $A_*$ given one fixed spatial row at time zero on that reference, then
$$
          D_i-d_i(h)\le D_z+q(A_*)^h (D_i-D_z),\qquad 1\le h\le i.     \tag{6}
$$
Fix $z$. The conditional likelihood is supported on $x$ alone. Run $h$ support sweeps. The retained exterior including both tips has distance at least $h$ in the free graph, so it has exactly its initial changed marginal. Apply data processing and average at the changed $z$. This proof requires no concentration inequality on either law given two pins.

## 4. The pressure

For an ordinary even circle of period $p=2t\ge4$ with log Sobolev constant bounded by $A_p$ take $Y=X_t$, and $I=I(X_0;Y)$ in nats. On this **one** circle,
$$
    0\le G_p\le 2G_p-G_{2p}\le 2I
      \le 24\beta N q(A_p)^{t-1},\qquad G_p=\log\operatorname{Tr}(T/\|T\|)^p .
                                                                    \tag{7}
$$
In fact start conditional on $X_0=x$. Redraw that whole row given everything else. The new density relative to the ordinary circle is the conditional density at $x$ given the exterior divided by its marginal density there. It is smooth, supported within distance one, and its mean entropy averaged over $x$ is the mutual information of the row with its exterior. This is at most $12\beta N$, by comparison to probability Haar and the oscillation of the incident action. Now $t-1$ support sweeps preserve $Y$, proving the information bound. No singular conditional density is used in (3).

Finally the operator with kernel the square root of the joint density of these opposite rows equals $K_t/\sqrt{Z_p}$. Testing on square roots of their marginal densities gives affinity with their product, at least $\exp(-I/2)$ by Jensen in the joint law. Its largest singular value is $e^{-G_p/2}$. Thus even $G_p\le I$, giving (7) by positivity. Use [FR62 (7)](force62.md) to pass to the noise integral. Only a bound uniform in side and over arbitrarily late periods gives a lattice exponential via this argument. Whether the rate so obtained can have the required physical scale needs a separate test.

[Search and tests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round185i.md). These arguments do not establish a continuum match or a physical edge.
