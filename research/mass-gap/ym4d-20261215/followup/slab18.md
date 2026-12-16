# Mesoscopic time slabs also have a slow normalized Gibbs refresh

15 December 2026, r18 follow-up to [flow18](flow18.md). Same-lineage corollary, pure isotropic four-dimensional Wilson SU(2), normalized finite periodic law, no seed. All notation and inputs of flow18 apply, including the fixed thin equal-time magnetic packet with genuinely spatial-only, gauge-invariant, flat-neutral marks $g_t=\operatorname{sinc}(|Y_t|)$. This neither concerns the Euclidean transfer spectral edge nor proves the continuum construction. It tests a larger conditional-update block.

Fix $0<\alpha<1/3$ and assume $m\le\lambda^\alpha$ with $m$ sufficiently large dyadic and the even periodic cube of side $L$ as in (F18.1). Uniformly for integers $1\le\tau\le m$, there exists an absolute fixed log power $C_0$ from the singleton and elementary-moment bounds such that
$$
 \mathbb E|g_\tau-g_0|^2\le C\left[rac{\tau}{m}
 +\frac{\tau^2m^2}{\lambda}\log^{C_0}(2\lambda)
 +\frac{\tau^2m^4}{\lambda^2}\log^{C_0}(2\lambda)
 +\frac{\tau m^5}{\lambda^2}\log(2\lambda)\right].        \tag{SL18.1}
$$
The constants may depend on the profile, and the variance remains bounded below by (F18.9). In particular for any fixed $\gamma>0$ with $\gamma<\min(1,1/\alpha-3)$, for $\tau\le m^\gamma$ the right side is at most $C_{\alpha,\gamma}\tau/m$. The strict inequality on exponents absorbs the log losses, uniformly over the allowed couplings. For a refresh of **all links with starting time $0,\ldots,\tau-1$** (including temporal links), let $A$ be expectation given that block, $B$ expectation given the complement, and $K=ABA$ on $\operatorname{ran} A$. Then for centered $u=g_0-\mathbb E g_0$ the same variance-minimizing comparison gives
$$
 \frac{\langle u,(I-K)u\rangle}{\|u\|_2^2}\le C_{\alpha,\gamma}\tau/m .  \tag{SL18.2}
$$
Both $g_0$ and $g_\tau$ are supported in the intended sigma fields, respectively (they contain spatial links only). This is a lower bound of order $m/\tau$ on the necessary comparison loss, even for these mesoscopic thick slabs. It extends to any refreshed block containing the support of $g_0$ and not touching that of $g_\tau$. It asserts nothing about blocks at physical scale or widths on the order of $m$.

## 1. Common-frame time interval, not a triangle bound on adjacent marks

Choose the same $4m$ aligned cell with time lower face 0, and the $R_W\asymp\sqrt\lambda$ singleton Ward patch used in flow18. Sum the exact cube identity (F18.10) over $t=0,\ldots,\tau-1$ before estimating; the two time-boundary magnetic packets telescope. Spatial summation by parts gives a scalar electric test $X_q$ (for each fixed unit color) whose coefficients are the same first spatial differences of $f$ on each of these $\tau$ distinct time layers, on orientations 01 and 02. All faces lie within the $4m$ cell. Thus
$$
 \|q\|_\infty\le C m^{-2},\quad \|q\|_1\le C\tau m,\quad
 \|q\|_2^2\le C\tau/m .                                  \tag{SL18.3}
$$
Apply the exact singleton Ward identity with multiplier $X_q$ as in F18.12 (not a separate Ward estimate for each layer followed by a triangle bound). The $A_q$ loss is $C\tau m\lambda^{-1/2}\log^C(2\lambda)$ by N17.5. For the kernel in N17.6 note that on any one fixed time layer, for any face position $i$, $\sum_{j \rm\ layer}|q_j|(1+|z_i-z_j|)^{-3}\le C m^{-2}\log(2m)$: the maximum of the radial decreasing sum over $O(m^3)$ spatial sites is bounded by that over a centered ball of radius $Cm$. Summing the $\tau$ layers and using the common-cell side at most $4m$ yields
$$
 \|B_q\|_1\le \frac{C}{\lambda}[\tau^2\log(2m)+\tau^2m^2].
$$
Since $P$ is an orthogonal projection, $\langle Pq,q\rangle\le C\tau/m$. Young's inequality in the Ward identity proves
$$
 \|X_q\|_2^2\le C\left[\tau/m+\tau^2m^2\lambda^{-1}\log^C(2\lambda)\right].       \tag{SL18.4}
$$
This includes the genuine $\tau/m$ Gaussian variance cost, not $\tau^2/m$ from triangle estimates.

For the cube remainder, count all actual cube edges in the stack of $\tau$ layers, with bounded incidence multiplicities. For spatial edges at each fixed time up to $\tau$ and dyadic common side $a\le4m$, there are $O(m^3/a)$ of them; the summed weighted count is $O(\tau m^3\log(2m))$. For temporal edges from $t$ to $t+1$, the common side in the aligned cell is exactly $2^{1+v_2(t+1)}\le2\tau$, since the spatial coordinates do not change. In $0\le t<\tau$ the number with dyadic side $a$ is at most $2\tau/a$ (they require $a/2$ to divide $t+1$). Each time has $O(m^3)$ such edges in the support; hence their weighted count is $O(\tau m^3\log(2\tau))$. The per-cube estimate in F18.10 and $\|f\|_\infty\le C/m$ now sum by Minkowski to $C\tau m^2\lambda^{-1}\log^C(2\lambda)$ in $L^2$. Thus (SL18.4) and its square combined give the first three terms of SL18.1 for the common-frame vector difference.

## 2. Exact time-strip sorting into the genuine slice-$\tau$ frame

Cancel the common prefix to the side-$4m$ cell lower corner. The monotone four-dimensional dyadic path to $(\tau,\mathbf x)$ consists of positive axis segments of lengths equal to the selected dyadic bits in the coordinate displacements. Each generation has at most one segment per axis. The positive temporal segment lengths $b_s$ have sum $\tau$, and each distinct length occurs at most once. Consequently $\sum_s\sqrt{b_s}\le C\sqrt\tau$ (geometric series dominated by the square root of the largest bit). The spatial segment lengths $a_r$ analogously satisfy $\sum_r\sqrt{a_r}\le C\sqrt m$ (three axes, each displacement at most $4m-1$).

Stably sort the path so all temporal segments precede all spatial segments, preserving the relative order among spatial segments; each temporal/spatial pair crosses at most once. A crossing with lengths $a_r,b_s$ changes the path product by a conjugated elementary rectangle holonomy of these side lengths (up to inverse). All path vertices remain inside the fixed cell because all steps are positive and the total coordinate displacements are unchanged. After sorting and concatenating the temporal segments, the path is the straight temporal root line to $(\tau,\mathbf x_{\rm low})$ followed by **exactly** the spatial-only dyadic path in time $\tau$; the latter has the same spatial digits and within-generation order. Thus the two rooted transports differ by a product of conjugated rectangles, and W10.6 and Minkowski give the per-face relative unitary defect in $L^2$ at most
$$
 \frac C\lambda\sum_{r,s}\sqrt{a_rb_s}\le C\sqrt{m\tau}/\lambda .       \tag{SL18.5}
$$
This estimate is uniform in the face origin. Even when the sorted reference path uses a temporal root line of length $\tau$, the transported color vector is conjugated by that common line only; its radial mark really uses no temporal links. Converting the *scaled* magnetic face into the sorted frame costs at most twice the relative defect times $a_p=\lambda|1-Q_p|$. Interpolation between $L^2$ and the deterministic bound 2 with exponent $2/(1-1/\log(2\lambda))$, followed by the $2\log(2\lambda)$ elementary moment, gives $L^2$ cost $C\sqrt{m\tau\log(2\lambda)}/\lambda$. Sum absolute packet coefficients $O(m^2)$ and square to obtain $C\tau m^5\log(2\lambda)/\lambda^2$, the last term in SL18.1. Lipschitzness of sinc and equality of the time-zero radial mark in both frames finish the proof. No assumption on correlations of the rectangle defects is used.

## 3. Cost and control

The same conditional independent draws sharing the exterior (not independent Wilson fields) yield square-difference cost twice the conditional variance in SL18.2. Reflection products $W=(2A-I)(2B-I)$ have $\|(W-I)u\|/\|u\|\le C\sqrt{\tau/m}$, hence by unitary telescoping convex averages of words of length $N=o(\sqrt{m/\tau})$ cannot erase the mark. All costs are per copy under the actual normalized measure; product overlaps on independent fields have summed deficits and no factorization is presumed on a common field. The independent full-field square-difference cost remains $2\operatorname{Var}(g_0)\ge2c$.

For the massless Gaussian exact-form control, the two-time magnetic variance difference for lag $\tau$ has multiplier $(a_1+a_2)|e^{i\tau p_0}-1|^2/(a_0+D)$. Since $a_0=|e^{ip_0}-1|^2$, this is bounded by $(a_1+a_2)|\sum_{j=0}^{\tau-1}e^{ijp_0}|^2$; the integral of the second factor over time momentum with normalized counting-lattice Fourier measure is exactly $\tau$. Thus $\mathbb E|Y_\tau-Y_0|^2\le C\tau/m$ at every lag, with the same nondegenerate equal-time variance. The auxiliary criterion still passes this gapless model. [slab18.py](slab18.py) checks the geometric shift sorting and slab seam counts by enumeration, the exact Gaussian kernel integral control using rational trigonometric coefficient counts, and strict exponent margins. These are not proofs of the Wilson moment inputs.

The concrete remaining obstacle is a comparison that both prices these slow directions and is specific to the actual transfer prediction rows in (R6) of [response](response.md), or a distinct method for their physical-scale pressure. Enlarging conditional slices to mesoscopic slabs alone has not repaired the loss. The OpenAI tensor/simultaneous and Alpöge common-period source distinctions and reading limitations remain those in flow18, with no new source claim in this corollary.
