# GH184i. One gauge rotation on a long slab

23 December 2026 UTC. OpenAI Codex. Working proof on the ordinary isotropic four-dimensional SU(2) Wilson model with probability Haar, half trace and unit round link metric. This extends the late strip conclusion of [EC184i](erase184i.md) to the entire strong-coupling range of [SG184i](sphere184i.md) and gives a uniform log Sobolev inequality on the **full** periodic law in this range. The time needed in the strip assertion depends on the coupling alone. No physical matching or large-$\beta$ estimate.

## 1. Statements

Take spatial side $s\ge4$, $0<\beta<\sqrt3/7$. In the convention $\operatorname{Ent}(f^2)\le 2C E|\nabla f|^2$, the log Sobolev constant of the full Wilson measure on periodic boxes of sides at least four is bounded by a finite $C_\beta$ independent of all four sides. This includes functions of temporal links. The same bound holds for smooth local functions in any weak limit of these periodic laws as all lengths diverge.

For the strip take the exact conventions of EC, in particular $n=a+b$, $4\le a<b$, $i=a$ or $b$, $D_i$ changed relative to reference and $d_i(h)$ the mean conditional divergence with the two prefixes erased. Use the rate $\alpha$ of SG and define
$$
 k_t=\beta e^{-\alpha(t-1)},\quad J_t=k_t+12k_t^2,\quad
 L=e^{12\beta}\left(1+\frac{14\pi\beta}{1-14\beta/\sqrt{12}}\right)^2,
 \quad B=L+2+24\beta^2 L^2,\quad C=24B .
$$
Choose any $m\ge4$ with $12 k_m\le1$ and $2 C J_m\le 1/2$. For $i\ge m$ put $r_i=2 C J_i$. For **all** $1\le h\le i$,
$$
 \boxed{\displaystyle
        \frac{d_i(h)}{D_i}\ \ge\
                 \frac{1-r_i}{2(1+2 L B k_h^2)}.}                  \tag{1}
$$
More precisely, with $D_z$ the divergence of the terminal marginal,
$$
     D_z\le(1+r_i)D_i/2,\qquad
     0\le D_i-D_z-d_i(h)\le
          \frac{2 L B k_h^2}{1+2 L B k_h^2}(D_i-D_z).              \tag{2}
$$
Thus even one step removes a fraction bounded away from zero at fixed coupling in this range, uniformly in spatial size at all late splits. The excess information above the terminal contribution decays exponentially in the erased width. These are relative estimates. They do not show $D_z=o(D_i)$.

## 2. Two ends, then one rotation

Use SG's axial transfer $S$, projected $T$, and write $F_t(x,z)=\log S^t(x,z)$. In product round metrics
$$
                    \|\nabla_x\nabla_z F_t\|_{\rm op}\le k_t.        \tag{3}
$$
For $t=1$ this is the pair interaction. For $t\ge2$ use the derivative in SG §4 and SG (5) **before summing over the changed boundary**. The matrix of bounds on the norms of mixed link blocks is $\beta$ times the response from the last boundary to the first interior row. Each row sum of that response is at most $e^{-\alpha(t-1)}$ by the same supersolution with unit terminal data. The matrix is symmetric since it is the first-to-last interior block of the symmetric inverse multiplied by $\beta/\sqrt{12}$, and time reversal interchanges the two rows of blocks. Hence the same column bound applies. Cauchy gives (3). The proof works on rectangular spatial tori as well.

Let $U$ range over independent vertex rotations on one row, with product round metric, acting by $x_{vw}\mapsto U_v x_{vw} U_w^{-1}$. The differential of $U\mapsto Ux$ has norm at most $\sqrt{12}$ since six links touch each vertex and $(a+b)^2\le2(a^2+b^2)$. For fixed $x,z$ let the rotation density relative to product Haar be proportional to $\exp F_t(x,Uz)$. Its log Hessian has operator norm at most $12 k_t$. Indeed along any unit geodesic $U e^{vA}$ write $v=l+r$, so that
$$
 F_t(x,U e^{(l+r)A}z)
       = F_t(e^{-l\operatorname{Ad}_U A}x,U e^{r A}z).
$$
This uses simultaneous gauge invariance of $S$. The mixed $l,r$ derivative at zero is the required second derivative, and (3) applies to the right side. This also treats a generator supported at a single vertex. Estimating an ordinary same-end Hessian by its absolute local terms would miss the decay.

For $t\ge m$ the rotation law has log Sobolev constant at most one. Indeed the Ricci tensor of a product of unit three-spheres equals twice the metric. Subtracting the log Hessian leaves at least the metric. For precision, the Bakry–Émery calculation here uses the symmetric diffusion with generator $\Delta+\nabla F\cdot\nabla$ for the log density $F$. For a smooth positive density $u$ evolved by it, entropy has derivative $-I$, $I=\int u|\nabla\log u|^2$. Differentiation and integration by parts using the Bochner identity give
$$
 I'=-2\int u\{|\nabla^2\log u|^2+
         (\mathrm{Ric}-\nabla^2 F)(\nabla\log u,\nabla\log u)\}
        \le -2I .
$$
All integrals use the stationary law. Compact ellipticity and connectedness give convergence to the mean. Integration and $u=f^2/E f^2$ give the claimed convention by approximation.

A further consequence for $t\ge m$ is
$$
                   \|\nabla_x\nabla_z\log T^t(x,z)\|_{\rm op}\le J_t . \tag{4}
$$
Differentiate the log of the rotation integral. The mean mixed derivative costs $k_t$. The covariance of the two unit directional scores costs at most $12 k_t^2$ by the rotation Poincaré inequality from linearizing the log Sobolev inequality. Indeed the $x$ score has rotation Lipschitz constant at most $\sqrt{12} k_t$ by (3). For the $z$ score use $F_t(U^{-1}x,z)$ to get the very same bound. This use of the two different representations applies to each score separately.

## 3. Fix one physical row

We record the disintegration estimate used below. If $X$ at fixed $Y$ has log Sobolev constant $A$ uniformly, and the log density has mixed $X,Y$ Hessian of norm at most $K$, then
$$
   |\nabla_Y\sqrt{E[f^2\mid Y]}|
        \le \sqrt{E[|\nabla_Y f|^2\mid Y]}
                  + A K\sqrt{E[|\nabla_X f|^2\mid Y]}.              \tag{5}
$$
The direct term uses Cauchy. Use EC (4)'s entropy duality with $A,K$ for the score term, then the conditional log Sobolev inequality on $f$. If the $Y$ marginal has constant $D$, the entropy chain rule therefore gives a joint constant at most $A+2D(1+A^2 K^2)$. For $f$ of $X$ alone the first term in (5) is zero.

On an ordinary circle of length $t\ge m$ fix the spatial row $z$ at time zero. Generate it as follows.

1. Draw $U$ with density proportional to $S^t(z,U z)$. Draw the axial interior $X_1,\ldots,X_{t-1}$ between $X_0=z$ and $X_t=U z$ with all temporal links set to identity.
2. Draw independent Haar vertex rotations $A_j$ for $0<j<t$. Set $A_0=1$ and $A_t=U^{-1}$. Output spatial rows $A_j X_j$ and temporal links $A_j A_{j+1}^{-1}$ at corresponding vertices.

In fact the change from $(A_1,\ldots,A_{t-1},U)$ to the $t$ temporal rows preserves product Haar by successive translations and inversion. Spatial rotations preserve Haar and send the axial action to the ordinary one, including both spatial half weights at $z$. Thus this is the **conditional** full Wilson law without a restriction on its last temporal link.

At fixed $U$ the interior has log Sobolev constant at most $L$. Apply EC §1 with the SG axial incidences. Each free link has four spatial and two pair interactions, hence still oscillation at most $12\beta$ and now at most 14 influences. The mixed Hessian of the axial interior and $U$ costs at most $\sqrt{12}\beta$ from the last pair interactions. By §2 and (5), the joint law of the interior and $U$ has constant at most $B$. Adjoining the independent Haar rotations leaves this bound unchanged by tensorization. The output map has squared differential norm at most 24. Each output uses at most three inputs by isometries and each input occurs in at most eight outputs, counting the last temporal row. The conditional physical law has constant at most $C$. This bound holds for each marginal too.

## 4. Release the row and bound the last pin

On a circle of length $t\ge2m$ take the rows $x,z$ separated by $i=\lfloor t/2\rfloor$. Their joint density is proportional to $T^i(x,z) T^{t-i}(x,z)$ pointwise. It is symmetric, with mixed log Hessian at most $2J_i$ by (4), and each conditional has constant $C$ by §3. Let $M$ be conditional expectation between them and $\nu$ the common marginal. For $f$ on one row, (5) gives
$$
              \nu|\nabla\sqrt{M f^2}|^2\le r_i^2 \nu|\nabla f|^2.
$$
Use the entropy chain rule to bound $\operatorname{Ent}_\nu(f^2)$ by $2 C\nu|\nabla f|^2+\operatorname{Ent}_\nu(M f^2)$. Iterate on $\sqrt{M f^2}$. At each fixed size the transition has continuous strictly positive density on a compact space. Thus the iterates of $M$ tend uniformly to the mean by the positive minimum at that size. The entropy remainder vanishes and the marginal has constant at most $C/(1-r_i^2)$. Only this last bound needs to be uniform.

Now apply (5) to all other physical links given $z$, with mixed norm at most $18\beta$ from EC §1. This gives the full periodic inequality with constant at most $C+2 C(1+C^2(18\beta)^2)/(1-1/4)$. Use the longest side for time. When every side is below $2m$, the density ratio bound $e^{12\beta(2m)^4}$ relative to product Haar suffices by EC §1. Local smooth functions and their gradients pass to weak limits.

For $t=2i$ the operator $M$ satisfies EC (6) with $\rho=r_i^2$. Indeed the score estimate EC (4) uses the conditional constant $C$ and mixed bound $2J_i$. The interpolation then uses the marginal constant $C/(1-r_i^2)$, giving $c=r_i^2/(1-r_i^2)$ in that proof. In particular take $p=1+r_i$, $q=1+1/r_i$. Apply Hölder and entropy duality to the two marginal likelihoods exactly as in EC §3. The changed law is also symmetric in $x,z$. This gives $D_z\le (1+r_i) D_i/2$.

## 5. How much can reach both tips

Fix $z$ in §3 with $t=2i$. The changed law tilts the reference by a function of the middle row $x$ alone. This is a constant depending on $z$ times $T^{n-i}(x,z)/T^i(x,z)$, hence gauge invariant in $x$. In the lifted variables it is exactly a density $g(X_i)$ independent of the random rotations given $X_i$. The conditional full divergence is $\operatorname{Ent}(g)$ at this $z$.

For $1\le h<i$ observe $Y=(X_{i-h},X_{i+h})$ in the axial variables. Its marginal constant is at most $B$ by §3. The conditional density of $X_i$ given $Y$ is proportional to
$$
                 S^h(X_{i-h},X_i) S^h(X_i,X_{i+h}) .
$$
The parts outside the tips and the remaining twist integrate to a function of $Y$ only. Thus the conditional constant is at most $L$ by the open axial slab argument of §3, and the mixed norm for $X_i,Y$ is at most $\sqrt2 k_h$ by (3), including $h=1$. Apply EC (4)–(5) directly from the middle to these two tips. With $N g=E[g\mid Y]$,
$$
       \operatorname{Ent}(Ng)\le
                 2 L B k_h^2[\operatorname{Ent}(g)-\operatorname{Ent}(Ng)] .
$$
The physical tips follow by independent Haar rotations, so their divergence is at most this output entropy by Jensen. Given the physical tips and $z$, the exterior beyond them has unchanged conditional law by the Wilson factorization on the two arms, including the temporal links. Average using the **changed** $z$ marginal. The input mean is $D_i-D_z$ and the physical output mean is $D_i-D_z-d_i(h)$. This proves (2). For $h=i$ the output above the terminal is zero. Positivity of $D_i$ is proved in EC §3, giving (1).

**Search and scope.** [Selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round184i.md), SG and EC. Additional search in the lane, plain main mass-gap and ym4d, open PRs and literature for mixed Hessians, axial lifts and curvature criteria. For the Bakry–Émery method in lattice gauge theory see [Shen, Zhu and Zhu, §4](https://arxiv.org/pdf/2204.12737). The curvature used here is for the single row of rotations on a long slab. We obtain no arbitrary-link conditioning estimate at the larger coupling, and no scaled lower limit at weak coupling. Independent checks pending.
