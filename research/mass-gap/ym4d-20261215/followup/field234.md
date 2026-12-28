# CF234. Many transverse plaquette pairs under every low Wilson one-form

28 December 2026 UTC. Keep [HW194 (1)](force194.md)'s isotropic pure SU(2) law and weighted Hodge operator $\mathcal H=\nabla^*\nabla+2+\beta B$, $B=\operatorname{Hess}V$, $V=\sum_p(1-\operatorname{Tr}U_p/2)$, unit link spheres, $\beta\ge1$. Use ordinary four-dimensional tori or free links of pinned cubes, with all incident faces retained. Bounds are independent of the pins, size and $\beta$. We strengthen [LS234 §3](strings234.md)'s qualitative passage to the resolvent and keep errors below the signed scale in [HH234](horizontal234.md).

For each anchor link $e$ prescribe $L$ pairs of plaquettes in the free region. Each pair has a common base and uses two disjoint coordinate planes. All $2L$ squares are link disjoint within this list. Different lists can overlap arbitrarily. Write $a,b$ for the imaginary parts of the two based holonomies. Call the pair good when
$$
                 \sigma_{\min}([a\ b])\ge \eta/\sqrt\beta ,
$$
using the smaller singular value of the real $3\times2$ matrix. Let $E_e$ be the event of fewer than $L/2$ good pairs. Allow also a different experiment with just $L$ disjoint free plaquettes at each anchor, good when their angle is at distance at least $\eta/\sqrt\beta$ from its prescribed value, one value per face fixed independently of the free field. For some absolute $\eta,c,C>0$, in either case every one-form $z$ in the entire band $\mathcal H\le\beta$ satisfies
$$
 E\sum_e 1_{E_e}\Big(|z_e|^2+\beta^{-1}|(\nabla z)_e|^2\Big)
                         \le C e^{-cL}\|z\|^2 .                     \tag{1}
$$
Sum over the anchors used, with $e$ the output component of the derivative. There is no factor for the number of anchors. For a single prescribed list one can assign it to every output link.

## 1. One conditional strip

For any scalar $u$ and a selected edge $j$ of a square, conditional on all other links, its face product is a Haar tilt with strength at most $6\beta$. The map from that link to the product is an isometry. Write $\theta$ for spherical distance from any fixed pole, allowed to depend on the conditioning. For an interval of length $h$,
$$
        E_j 1_{\theta\in I}|u|^2
        \le C h\big(\sqrt\beta E_j|u|^2+\beta^{-1/2}E_j|\nabla_j u|^2\big).
                                                                    \tag{2}
$$
Indeed set $w=u\sqrt\rho$ with $\rho$ the tilt density relative to Haar. Expansion and integration by parts give
$$
 E_j|\nabla_j u|^2=\int\left(|\nabla w|^2+
 [\tfrac14|\nabla\log\rho|^2+\tfrac12\Delta\log\rho]|w|^2\right)dU.
$$
Since $\Delta\log\rho\ge-18\beta$, the unweighted derivative costs at most the conditional derivative plus $9\beta E_j|u|^2$. In polar coordinates $v(\theta)=w(\theta)\sin\theta$ on each ray vanishes at both ends for smooth $w$, and
$\int |v'|^2=\int(|\partial_\theta w|^2+|w|^2)\sin^2\theta$ by integration by parts. Use $\sup|v|^2\le2\|v\|_2\|v'\|_2$, integrate over directions and apply Cauchy. This proves (2) by density, including $u=|y|$ for sections with $|\nabla_j |y||\le|\nabla_j y|$.

For each pair use a mask $b_\ell$ equal to one for singular value at most $\eta/\sqrt\beta$, decreasing linearly to zero at twice that. If the singular value is below twice the threshold, a unit two-vector realizing the minimum has one coordinate of absolute value at least $1/\sqrt2$. Thus at least one of $a,b$ is within $2\sqrt2\,\eta/\sqrt\beta$ of the other's span. At a link of the first square, fix any imaginary unit orthogonal to the second imaginary part. The event for the first is contained in an angular strip about $\pi/2$ relative to that pole. Use (2), then exchange the two. In the angle experiment use the same mask on absolute angle discrepancy and just one strip. Write $Z=\sum_\ell b_\ell$. Disjoint links and the Lipschitz bound of one for the least singular value in Frobenius norm give
$$
 E Z |y|^2\le C_1\eta(L\|y\|^2+\beta^{-1}\|\nabla y\|^2),\qquad
                 |\nabla Z|^2\le C_2 L\beta/\eta^2.               \tag{3}
$$

## 2. Exponential bound at the component locations

Write $Z_e$ for each anchor's count. With graph distance on the cofacial links put $w_{ei}=\exp(-\operatorname{dist}(e,i))$ (zero between components), $\chi_e=\exp(t Z_e/2)$ and $(W_e z)_i=w_{ei}\chi_e z_i$. Let $M(t)$ be the supremum over unit band vectors of $\sum_e\|W_e z\|^2$. Empty band is trivial. The graph has at most $C(1+r)^4$ links within radius $r$ by lattice coordinates, so $M(0)\le C$.

For **every** unit vector in the band, by (3) and the localization calculation of HW194 (2),
$$
 \sum_e\|\nabla(W_e z)\|^2
                 \le C_3\beta(1+t^2 L/\eta^2) M(t).               \tag{4}
$$
In detail, the derivative localization error in comparing the sum of Hodge forms to $\operatorname{Re}\sum_e\langle W_e z,W_e\mathcal H z\rangle$ is the sum weighted by $|\nabla\chi_e|^2 w_{ei}^2$. The potential error is at most $C\beta M(t)$ since nonzero off-diagonal blocks are cofacial and the weights there have bounded ratios. The comparison term is at most $\beta M(t)$ by Cauchy since $\mathcal H z$ stays in the band with norm at most $\beta$. Subtracting the potential uses $\|B\|_{\rm op}\le24$. This proves (4) on pinned cubes as well, since the connection is still a product over the free links and the mixed blocks retain bounded degree.

Differentiate the sum at any fixed unit band vector. Using (3) on $W_e z$ and then (4), for $0\le t\le\eta$ this derivative is at most $C_4\eta L M(t)$. Integrate and take the supremum to get $M(t)\le M(0)\exp(C_4\eta Lt)$. Choose $\eta$ sufficiently small that $C_4\eta\le1/4$, and take $t=\eta$. On $E_e$ one has $\chi_e^2\ge\exp(tL/2)$. This proves the first term in (1). For the derivative use
$\chi_e^2|\nabla z_e|^2\le2|\nabla(W_e z)_e|^2+2|\nabla\chi_e|^2|z_e|^2$
and absorb the factor $1+L$ by decreasing $c$. All Lipschitz weights are allowed in the finite product form domain.

## 3. Physical scales and the signed test

For a cube of side $R$ in sites choose paired roots at pitch four inside it so $L\ge c R^4$ for large $R$. Outside the bad event the adjoint graph Laplacian with only the cube's internal edges satisfies
$$
  \sum_{x\in Q}|y_x|^2\le C(\beta+R^2)
    \sum_{(x,j)\in Q}|y_x-\operatorname{Ad}_{U_{x,j}}y_{x+\hat j}|^2
                                                                    \tag{5}
$$
for **every** vertex color $y$. Indeed the sum of squared adjoint changes of a color at a good root around the two faces is at least $4\eta^2/\beta$ times its squared norm, by the two singular values as in LS234 §4. Telescope around the link-disjoint squares. This bounds the sum on good roots by $C\beta$ times the energy. A fixed fraction of sites are such roots. On the scalar field $|y|$ the sum of squared deviations from its cube mean is at most $CR^2$ times the energy, by the reverse triangle inequality and averaging the one-dimensional path bound successively in the four coordinates. The squared mean times the volume is controlled by a constant times the good-root sum plus this deviation by averaging on the good roots. This proves (5). For the angle experiment a distance squared below $c R^4/\beta$ to a prescribed gauge orbit instead implies the bad event by telescoping the disjoint angle differences.

Thus at $R=\lceil\sqrt\beta\rceil$ failure of the color lower $c/\beta$ costs $C e^{-c'\beta^2}$ under both weights in (1). For each anchor a union over $\exp(o(\beta^2))$ prescribed free boxes is still allowed, in particular all boxes of this size in a polynomial physical window at $\beta\asymp\log m$. There is no comparison over all locations in unlimited volume. At fixed sufficiently large $R$ the same two-face proof, taking (1) small enough relative to a fixed interior share and joining each anchor to a good root, gives (6) of LS234 for **any** one-form in this band with that weighted interior share, for the same windows and eventual free neighborhoods. The field telescoped is the weighted field. This removes the small-deficit hypothesis for the physical gradient test of [GV233 (6)](gauge233.md).

For the actual [RG233](resolvent233.md) resolvent let $z=\nabla u/(6\sqrt\beta)$ and $v=qz$. One has $\|z\|^2=O(D)$ and $Q(z)=O(bD)$ with $b=\beta/\sqrt m$ by RG233 (5). Hence the omitted part above $\beta$ in $\mathcal H$ has squared norm $O(bD/\beta)$ and squared derivative norm $O(bD)$ by the form identity. The weights $q_i\le1$ are deterministic and parallel. For the boxes or union just described, (1) on the retained band and Cauchy yield
$$
 \begin{aligned}
 E\sum_i 1_{E_i}\big(|v_i|^2+\beta^{-1}|(\nabla v)_i|^2\big)
       &\le C(e^{-c\beta^2}+m^{-1/2})D,\\
 \beta E\sum_i 1_{E_i}|v_i\cdot(Bv)_i|
       &\le C\beta(e^{-c\beta^2}+m^{-1/4})D=o(D).
 \end{aligned}                                                      \tag{6}
$$
In the last line use the global operator bound on $B$. Thus the bad set can be dropped even in the signed comparison at scale $X/\beta$ when $X\ge c_0 D>0$.

**Decision.** Look for a signed lower on the surviving fields with (5) in every nearby $\sqrt\beta$ box. The missing step is still a surplus over $-24I\|v\|^2/\beta$ in the small-deficit test, or a mechanism at a larger distance. [HC193](curvature193.md) shows why a positive color Laplacian alone cannot control the sign of the action Hessian. Neither these estimates nor the reversed-order toron examples decide late return, the vacuum or matching. Reused the searches in LS234, the collinearity test in [AG193 §2](green193.md) and the weighted calculation of HW194. [Finite checks](field234.py) test the conditional forms, pairs and a failed parallel-color control. Same-family working argument only.
