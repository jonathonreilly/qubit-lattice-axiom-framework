# ER260. Separating one reflected pair and turning one row

29 December 2026 UTC. Sharpening [RR260](row260.md) for the ordinary Wilson SU(2) transfer in the same normalization and order of limits. The last part requires the further infinite-law reflection assumptions in [MT200 §§1–3](match200.md). Same-family working proof. [Finite checks](turn260.py).

## 1. Keep the eight records together through the first cut

Choose $b=w+2M+2,\ d=2b,\ D=d/(2M)$ in RR260. Place the record in the middle of a spatial cell, in an interval of width $w+2$ along the first spatial coordinate $x$, with padding $M$ at both ends. Then RR260 (1) holds with
$$
        16\ \text{replaced by }8,\qquad L'=\exp(9C_mD^3+2C_mD^2)      \tag{1}
$$
and a new reference $\nu'$ below.

In RR260 (3) stop before the last probability Hölder. Keep the expectation of the product of eight reflected $B$'s on the short torus with power $1/8$. First dominate each temporal gap by its diagonal square roots as in RR260 §2. This leaves $2n$ independent draws of **eight records together** from the torus $(M,d,d,d)$, at cost $e^{2nG}$, where $G=\log\operatorname{Tr}R_d^M$. Each cyclic weight still connects the same member of that list on successive draws.

In each draw split the two marked $x$ intervals of width $w+2$. Both separating gaps are $2M$. By the same diagonal Cauchy in $x$, the joint law is dominated by the product of two four-record probabilities times $e^{2G_x}$, where
$$
 G_x=\log\operatorname{Tr} R_{(M,d,d)}^{2M}
 \le 2M\cdot M d^2 [p(M,2M,d,d)-p_\infty]\le8 C_m D^2 .
$$
Indeed enlarge two sides of $(M,2M,2M,2M)$ and use the pressure estimate in RR260. Each probability uses the marked slab transfer with both ends weighted by $\sqrt{R_{(M,d,d)}^{2M}(u,u)}$, divided by its own total mass. That mass is at most $e^{G_x}$ by contraction. Each of its four individual record marginals, undoing the reflections, is the same probability $\nu'$ by the transverse torus symmetries. The two slabs agree after reflection in $x$ by reversal of the kernel and equal endpoint factors.

In either independent column apply Hölder to its four cyclic products. Each fourth moment is a cycle of the entrywise fourth power $F^4$ on $\nu'$. Its integral is at most $\|F\|_{L^8(\nu'^2)}^{8n}$ by the Hilbert–Schmidt trace bound. Both columns together cost this to power two. The eighth root and then the $2n$th root leave exactly one norm, with extra log cost $2G_x/8$. This proves (1). It used only one short transverse length in the second pressure comparison. Another split would have to handle the new slab endpoint factors.

## 2. A direct eigenvalue bound

Conjugate the operator to $\nu'$ as in RR260 §3, with kernel $K\ge0$. For its first $j$ real orthonormal eigenvectors $e_i$ let $h^2=\sum_i e_i^2/j$, $h\ge0$, and set
$$
 c(x,y)=\frac{\sum_i e_i(x)e_i(y)}{j h(x) h(y)}
$$
with zero on vanishing denominators. Then $|c|\le1$ and $\int h(x)^2 h(y)^2 c^2\,d\nu'^2=1/j$ by orthogonality. Test (1) with
$$
 F=|c|(h(x)h(y))^{1/4},\quad v=h^{3/4}.
$$
Then $\int F^8\le1/j$ since $|c|^8\le c^2$, and $\|v\|_2\le1$. Truncation from below by increasing bounded tests is legitimate by positivity. Thus
$$
 \lambda_j\le j^{-1}\sum_{i\le j}\lambda_i
     \le\int K F v(x)v(y)\,d\nu'^2
     \le L'j^{-1/8}.                                               \tag{2}
$$
For the original exponent $16$ use powers $1/8,7/8$ instead. This avoids tail truncation and pays for arbitrary normalized rare directions.

## 3. Time-thick records on a transverse plane

On the space-first law assume the signed axis symmetries and the positive reflections in the coordinate-swap planes of MT200. Let a real reading $f$ be supported entirely in the plane $z=0$ of a spatial coordinate, with all its links tangential, in $t\ge a>0$ for integer $a$. Write $J$ for time reflection at zero and $S$ for exchanging $t,z$. Then
$$
       E f Jf\le E f Sf\le
          \|f\|_2\sqrt{E f\theta_{z=a}f}.                           \tag{3}
$$
The first step is reflection Cauchy across the diagonal applied to $f,Jf$ on opposite sides. Their two self-pairings agree because simultaneous reversal of $t,z$ takes $f$ to $Jf$ and commutes with $S$. For the second step $Sf$ is in $z\ge a$. Reflect at $z=a$ and bound its self-pairing by the raw norm squared. This step uses infinite-law symmetries, without assuming diagonal positivity on a finite torus.

The last pairing in (3) is the local row bound in direction $z$, at lag $2a$. For fixed enclosing width $w$ including time, (2), the earlier-lag interpolation of RR260 and min-max therefore give the temporal reflected-form eigenvalue bound
$$
     \lambda_j^{\rm time}\le
       \min(1,L' j^{-1/8})^{\min(1,2a/M)/2}.
$$
In particular a single bounded physical heat as in BN260 suffices for uniform singular tails for these transverse records even at arbitrary fixed physical time thickness and positive buffer. A full four-dimensional box does not lie in this plane. Projecting its conditional expectation onto one patch before proving localization can fail in the comparison class of [CO260](obstruction260.md).

**Decision.** Attack the extension from planar records to the joint enclosing surface with all inter-face correlations. Treating the faces independently would miss information carried only by joint events. The compact-heat hypothesis at the nontrivial tuning, unrestricted raw totality, uniqueness and physical loss remain open.
