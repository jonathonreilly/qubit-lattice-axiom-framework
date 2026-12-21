# WT132i. Four holonomies in the ordinary finite Wilson heat

21 December 2026 UTC. OpenAI Codex, working proof. Consider the isotropic pure four-dimensional SU(2) Wilson action, $\beta h(U_p)$ with $h(U)=1-\operatorname{ReTr}U/2$, and probability Haar. Denote by $Z_{N,u}$ the partition function at spatial side $N$ and time period $u$, by $V=N^3$, and by $G_{n,N}=\log Z_{N,n}-n\log\|T_N\|$ the full normalized log heat. Take even $N,n\ge4$. At **all** $\beta\ge N^{12}$ and $n\le N$,
$$
 \boxed{\left|G_{n,N}-\tfrac32\log\beta-\log\log(2+\beta)\right|
       \le C\left(V n^{-3}+n N^2\log(2N)\right).}                    \tag{1}
$$
The constant is absolute. This keeps a term invisible in a spatial-volume-first estimate. In particular for any fixed $d>0$ take $\beta=e^{dV}$ and $n$ even of order $\sqrt N$. Then $G_{n,N}/V\to3d/2$. Thus a coupling-uniform finite-cube version of [UP132i (1)](uniform132i.md) is **false**. This example changes the coupling with the volume. It violates no assertion at fixed coupling or after taking spatial volume first.

## 1. An open spatial box and the wrapping links

Use the axial tree and quadratic integral of [TP65 §§1–2,4](pressure65.md) in **one** open cube of side $N$. Keep every wrapping spatial edge as a separate variable. The tree starts at the origin, increasing coordinates in order $1,2,3$. After fixing that tree in each row, use a constant gauge on each row to make the time links at the origin identity except at the last step, where the link is $g_4$. Equivalently include the first $u-1$ such links in the gauge tree. Conditional on the tree links all remaining Haar variables stay independent by left and right invariance. At the last step the other time links are written as deviations followed by $g_4$. Write $Q_O,J_O$ for TP65 (4) and its Gaussian integral, with last rotation $\operatorname{Ad}(g_4)$, all others identity. There are $3Eu$ scalar Gaussian coordinates where $E=3(N-1)N^2$. Haar in the scaled exponential chart has density at most $c_\beta=(2\pi^2\beta^{3/2})^{-1}$ per three-vector. Use the stereographic chart of TP65 §4 in the lower estimate.

For each spatial direction $i$ there are $N^2 u$ wrapping edges. They have as indices two transverse spatial coordinates and time. Call the one at all three indices zero $g_i$. The four $g_i$ are the axis holonomies based at the spacetime origin, since all other links of the four straight loops are tree links. In each of the three index grids choose a spanning tree **using only nonwrapping index steps**, rooted at zero. With every step associate the plaquette containing the two wrapping edges and the two intervening internal links. These trees use $M=3(N^2u-1)$ distinct faces. Each has just two wrapping edges of a single direction. Call the sum of their actions $H_{\rm tree}$. At fixed internal variables and fixed $g_1,\ldots,g_4$, integrating the exponential of $-a H_{\rm tree}$ over the remaining wrapping variables from leaves to root gives exactly
$$
                     \kappa(a\beta)^M,\qquad
       \kappa(t)=\int e^{-t h(U)}\,dU\asymp t^{-3/2}\quad(t\ge1).
$$
This uses only translations and inversion of probability Haar. The other crossing faces will be discarded for an upper, after reserving a fraction of the whole action.

## 2. The four remaining integrals

Write $\Delta=\sum_{i<j}|g_i g_j-g_j g_i|^2$ in quaternion chord norm. For $\lambda\ge2$,
$$
 c\lambda^{-3}\log(2+\lambda)
 \le \Pr_{\rm Haar}(\Delta\le1/\lambda)
 \le e\int e^{-\lambda\Delta}\,dg
 \le C\lambda^{-3}\log(2+\lambda).                                   \tag{2}
$$
Indeed $|g_i g_j-g_j g_i|=2|v_i\times v_j|$ with $v_i$ their imaginary parts. The radii have density proportional to $s^2/\sqrt{1-s^2}$ and the independent directions are uniform on the two-sphere. Fix a largest radius $s$ and its direction. Each other angular integral at radius $r\le s$ costs at most $C\min(1,1/(\lambda s^2 r^2))$ by integrating in the cosine of the angle. Including its radius the bound is $C\min(s^3,1/(\lambda s))$ since $\arcsin s\le\pi s/2$. Cube this and integrate in the largest radius, splitting at $\lambda^{-1/4}$. This gives the logarithm from the integral of $1/(s\sqrt{1-s^2})$. For the lower take the first radius $s\in[\lambda^{-1/4},1/2]$, the others in $[s/2,s]$ with directions within $c_0/(\sqrt\lambda s^2)$ of the first for sufficiently small $c_0$. All six commutators meet the joint bound. The radial and angular probabilities give at least $c\lambda^{-3}ds/s$. This proves the assertion for large $\lambda$, and fixed smaller values follow by putting the four radii in a small interval near zero.

When $u\le N$, in the original Wilson action $H$,
$$
                             \Delta\le C N^2 H/\beta .               \tag{3}
$$
Each commutator is the boundary word of the two-period rectangle in the lifted coordinate plane through the origin. Its distance from identity is at most the sum of the plaquette chords there, by multiplying translated face words with conjugations, or successively commuting the two paths. Each rectangle uses at most $N^2$ faces, distinct on the torus. Square by Cauchy and sum, using $|U-1|^2=2h(U)$.

## 3. Upper comparison

Write $H_{\rm in}$ for the action on internal faces, including mixed time faces on internal spatial edges. Uniformly over even $u\ge4$ the normalized Wilson law satisfies
$$
                       E|H_{\rm in}-Q_O|\le C u N^2.                 \tag{4}
$$
Use the single-cube argument of [UC129i §2](uniform129i.md). To detail its dependence, disseminating $\exp(\beta h_p/4)$ from a unit four-cube by axial reflections uses each face at most four times. The unnormalized integral is then at most one. The identity ball lower on $Z$ gives the per-face log exponential moment $O(\log(2\beta))$ and hence scaled chord fourth norm $O(\sqrt{\log(2\beta)})$. The axial tree paths for a spatial chord or a temporal deviation close using at most $3N$ faces, by sliding one edge along the three coordinate runs. The residual row gauges only conjugate the resulting deviations. Each scaled chart coordinate has fourth norm $O(N\sqrt{\log(2\beta)})$. Expanding four factors about the tree values and moving the common temporal rotation past the spatial edge gives the linear faces of $Q_O$. The scaled chord vector error has second norm at most $C N^2\log(2\beta)/\sqrt\beta$ by the quadratic Taylor remainder. The expected error per squared face is at most
$$
 C\left(N^2\log^{3/2}(2\beta)/\sqrt\beta+N^4\log^2(2\beta)/\beta\right)
 \le C/N
$$
in the stated range. This proves (4) without a restriction on the true temporal holonomy.

For $u\le N$ take $a=1-1/N$ and $\lambda=c\beta/N^3$ with $c$ small enough in (3). Compare $H$ to $H_0=a Q_O+a H_{\rm tree}+\lambda\Delta$. Then
$H_0-H\le a(Q_O-H_{\rm in})$ pointwise by (3). Jensen in the true law gives
$\log Z_{N,u}\le\log\int e^{-H_0}+E(H_0-H)$ with all reference densities retained. Integrate the trees and bound the internal integral by $a^{-3Eu/2}J_I$ using the exponential chart, extension to all Euclidean coordinates and $J_O\le J_I$ from TP65 (5). The determinant rescaling costs $O(uN^2)$ in log. The four remaining Haar variables give (2). With
$$
         R_u=\log J_I+3N^2 u\log\kappa(\beta),\qquad
         W_\beta=\tfrac32\log\beta+\log\log(2+\beta),
$$
we obtain
$$
                 \log Z_{N,u}\le R_u+W_\beta+C u N^2\log(2N).         \tag{5}
$$
Indeed $M$ misses three factors of $\kappa(\beta)$, gaining $(9/2)\log\beta+O(1)$. The four-holonomy integration pays $3\log\beta-\log\log(2+\beta)+O(\log(2N))$. Replacing $\kappa(\beta)$ by $\kappa(a\beta)$ costs at most $C$ per seam link. For $u>N$ omit the commutator term and take $a=1$. The same argument yields $R_u+(9/2)\log\beta+C u N^2$ as upper, enough for the infinite-duration subtraction.

## 4. Lower comparison

At all even $u\ge4$ restrict the four holonomies to $\Delta\le1/\beta$. For each of the $M$ other wrapping edges in direction $i$ take an independent Haar ball of radius $\beta^{-1/2}$ centered at $g_i$, of mass at least $c\kappa(\beta)$. Conditional on the four holonomies use the Gaussian with energy $Q_O$ plus the half-square penalty of TP65 (9) on each internal scalar coordinate touching a crossing face, counted once. Here the temporal rotation is retained. For any $O$ the linear internal face map is injective by the positive spatial transverse frequencies and the rooted gradient. Its unpenalized face covariance is an orthogonal projection. The axial strip identities for spatial coordinates, and the mixed tree faces for temporal deviations, express each coordinate as a sum of $O(N)$ components with squared coefficient sum $O(N)$. On tree edges both spatial coordinates in the mixed face vanish even on the rotated step. Thus each variance is $O(N)$, and every penalized variance is at most one by the augmented face map. Hadamard's determinant bound costs at most $C uN^2\log(2N)$ in log for this penalty.

In the stereographic chart the expected internal action error is $O(uN^2)$ by the same Taylor estimate with Gaussian fourth norms $O(\sqrt N)$ and linear face second norms bounded. The additional log Haar loss is at most $C N/\beta$ per coordinate by TP65 §4. In a crossing face replace internal spatial links by identity, time links by their roots and wrapping links by $g_i$. The resulting face is identity or a commutator up to conjugation or inversion, hence within $\beta^{-1/2}$ of identity. Restoring the four deviations costs bounded mean action by the penalized variances and the ball restrictions. There are $O(uN^2)$ such faces. Jensen under the trial law, dropping the favorable quadratic penalty in the exponent, now gives
$$
          \log Z_{N,u}\ge R_u+W_\beta-C(uN^2\log(2N)+V u^{-3}).       \tag{6}
$$
Here (2) accounts for the restricted four-variable volume. The last loss is uniform in $g_4$. Indeed the identity-winding determinant can exceed any rotated log determinant integral by at most $C\sum_{j\ne0}\log\coth(cu|j|/N)\le C V u^{-3}$ by TP65 §2. Expand the logarithms in exponential series and use $\sum_{j\ne0} e^{-t |j|}\le C t^{-3}$ by shells. There is no temporal root price paid anew on every row.

Subtract $\lim_{u\to\infty}u^{-1}\log Z_{N,u}=\log\|T_N\|$ times $n$ from (5)–(6) at $u=n$. The bounds for large $u$ give the top to $O(N^2\log(2N))$ around $\lim R_u/u$. By TP65 (5), $0\le R_n-n\lim R_u/u\le C V n^{-3}$ by the same shell sum. This proves (1). The commutator estimate was needed only on the shorter torus. The result does not control the gap from below at fixed coupling.
