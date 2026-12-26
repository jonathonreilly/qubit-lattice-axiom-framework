# MS196. Scalar loss in an arbitrary number of Wilson sweeps

26 December 2026 UTC. Use the ordinary finite periodic isotropic SU(2) Wilson law of [HR195](refresh195.md), inverse coupling parameter $\beta\ge1$, probability Haar, unit round metrics and all four sides at least four. Let $A=\nabla^*\nabla$ in this law, $P_i$ the conditional average over link $i$, $Q_i=I-P_i$, and $H=\sum_i Q_i$. Write $H(f)=\langle f,Hf\rangle$. For every $K\ge1$ let $T_K=S_K\cdots S_1$, where **each** $S_j$ uses every conditional projection once. Orders can be different in every sweep and are fixed independently of the field. No reversibility of the ordered product is required.

## 1. Comparison on every vector

With absolute constants and positive operator order,
$$
 \boxed{\quad c\,\frac{KA}{\beta+KA}\ \le\
    I-T_K^*T_K\ \le\ C\,\frac{KA}{\beta+KA}.\quad}                 \tag{1}
$$
All three operators act on the full scalar space, and restrict to the invariant space. In particular no loss of an extra power of $\beta$ occurs in the lower comparison in [round 195](sources195.md), even for one arbitrary order. This is an integrated estimate. The [neighboring score bound](crit196.md) separately controls the actual unsmoothed gradient of an output.

First,
$$
          \frac{A}{A+18\beta}\le H,\qquad
          H(f)\le (C_0/\beta)\|\nabla f\|^2 .                  \tag{2}
$$
For the first inequality take $A_i=\nabla_i^*\nabla_i$. For smooth $u$,
$$
     \sum_i\|A_i u\|^2\le\|Au\|^2+18\beta\|\nabla u\|^2.
$$
In fact, in the cross terms $\langle A_i u,A_j u\rangle$ with $i\ne j$, integration by parts in the two factors gives the squared mixed derivative plus the pairing of the two gradients with $\beta(\operatorname{Hess}V)_{ij}$. Here $V$ is the unscaled sum of one minus half the plaquette trace. The product metric has commuting derivatives on different factors. Only one common face is possible and its mixed block is a restriction of an orthogonal pairing of quaternions, up to sign. The mixed block row and column sums are at most 18 in norm. Use $u=(A+18\beta)^{-1}f$ to get
$$
 \langle f,Au\rangle=\sum_i\langle Q_i f,A_i u\rangle
    \le H(f)^{1/2}\langle f,Au\rangle^{1/2}.
$$
Take real parts for complex data. Conditional integration gives $P_i A_i u=0$. Smooth data suffice by ellipticity on the compact product and boundedness of both sides of the first comparison. The other direction is [HR195 (1)](refresh195.md) on the full law, including arbitrarily small staples. In particular the first centered invariant infima satisfy
$\rho/(\rho+18\beta)\le\sigma\le C_0\rho/\beta$, with $\rho$ for $A$ and $\sigma$ for $H$.

Let $x_0=f,\ x_j=S_j x_{j-1}$ and $D_j=\|x_{j-1}\|^2-\|x_j\|^2$. Each is the sum of squared projection changes within that sweep. Write $D=\sum D_j$. By the argument of [Anshu, Arad and Vidick, Lemma 2 and proof, pp. 3–4](https://arxiv.org/pdf/1602.01210#page=3),
$$
         H(x_j)\le18^2 D_j,\qquad
  |\langle u,f-x_j\rangle|\le\sqrt{j H(u) D}.                  \tag{3}
$$
For the first, the $Q_i$ residual starts at zero after its projection, cannot increase under a commuting projection and increases by at most the step length otherwise. Nonneighbors commute by conditional independence. Square and count at most 18 interactions in both directions. For the second, pair each difference at $i$ with $Q_i u$ before summing and use Cauchy.

Choose one $j$ with $D_j\le D/K$. With $u=x_j$ in (3),
$$
       \|f-x_j\|^2\le 37D,\qquad K H(x_j)\le324D.               \tag{4}
$$
Use $\|f-x_j\|^2=\|f\|^2-\|x_j\|^2-2\operatorname{Re}\langle x_j,f-x_j\rangle$. For a nonnegative self-adjoint $B$ the infimum of $\|f-u\|^2+\|B^{1/2}u\|^2$ is $\langle f,B(I+B)^{-1}f\rangle$ by completing the square. With $B=KA/(A+18\beta)$, (2) and (4) bound this by $361D$. The scalar multiplier $KA/((K+1)A+18\beta)$ is at least $1/18$ times the multiplier in (1).

Conversely $D\le\|f\|^2$ and $D\le4K H(f)$ by (3) with $u=f,j=K$ and $D\le2\operatorname{Re}\langle f,f-x_K\rangle$. Apply the two bounds to $f-u$ and $u$ using the triangle inequality for the square root of the loss form. Taking the infimum with $B=KA/\beta$ gives the upper of (1). These estimates use a common input for all orders and a common intermediate state for all coordinates in (4). Minimizing the individual coordinate losses at different steps would not give (4).

## 2. What this buys for the slowest signal

Use the actual stationary transfer $P$ of [GD119 (7)](singular119.md), including the Perron factors, time-link integral and both spatial halves, on the invariant row space. At fixed spatial side, cutoff and $\beta$, choose any centered unit $f$, including $P^w g/\|P^w g\|$ for any prior wait $w\ge0$ and nonzero denominator with $g$ centered. At $b\ge1$, set $q=\|P^b f\|^2$. On ordinary periods $N$ tending to infinity use the centered average $U_N$ of its $b$ smoothed bond predictions in [IR195 §2](isolate195.md). Then
$$
 \liminf_N \|U_N\|^2\ge q,\qquad
 \limsup_N D(T_{b^2},U_N)\le16 C_0(1-q).                         \tag{5}
$$
The first bound and $\limsup_N\|\nabla U_N\|^2\le4\beta(1-q)/b^2$ follow by convergence on this fixed interval. Use (2) and the upper $4K H$ just proved. Here $D(T,u)=\|u\|^2-\|Tu\|^2$. Even if a signal was initially negligible it is tested after normalization. For any fixed $h>0$, take $b=\lceil mh\rceil$ with inverse spacing $m$. A uniform positive fraction of loss on these inputs along arbitrarily long ordinary periods would force $q\le16C_0/(16C_0+c')<1$ if the fraction is $c'>0$. The required uniformity is along the same sequence $m,\beta,s/m\to\infty$ with spatial side $s$. No uniformity of the first $N$ limit in the witness is needed.

One can choose the sweep orders to test this, since (1) compares the loss forms for **all** such orders and also for mixtures independent of the field when averaging their losses. There is no factor growing with $K$, volume, number of independent copies, or $\beta$ in that comparison. The estimates do not bound the loss from below on a near-kernel of $A$. On a Gaussian chain of diagonal precision $2\beta\cosh a$ with neighboring entries $-\beta$, the constant spatial-frequency linear mode has $A$-eigenvalue $2\beta(\cosh a-1)$ and $H$-eigenvalue $1-1/\cosh a$. The same proof works with those two neighbors and the conditional Gaussian Poincaré inequality. At $K=b^2$ the loss stays positive for $ma\to A_0>0$ and vanishes for $ma\to0$. A static independent bit untouched by all projections has zero loss. Independent product fields use sums of generators, separate Haar integrals and product Perron values. A repeated reading of one trajectory is not independent replication.

**Decision.** The power of $\beta$ in the scalar comparison is settled within this argument. Use the freedom to order updates to seek a real lower on the common near-kernel. In particular test how much of the derivative can be regenerated by the first conditional moments on the same slow state. A proof must exclude small nonzero energies and static labels, retain a total matched family and show nontriviality. None follows from (1). [Finite diagnostics](multi196.py) test (3)–(5) and the controls. Same-lineage working proofs only.
