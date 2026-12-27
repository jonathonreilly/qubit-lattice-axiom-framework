# SC228. The signed part of the Wilson score comparison

27 December 2026 UTC. Same-family working extension of [TG228 (1)–(4)](tangent228.md) on the same four-dimensional isotropic SU(2) Wilson tori and pinned cubes, probability Haar and action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$. Use its degree-one case with $6>b>b_0>\sqrt{18}$. One can keep the **sign** at every strong pair and subtract the part of the higher-degree bill already paid by the two projections. This permits a large score norm in an unfavorable direction for cancellation.

## 1. The comparison

Use TG228's $X,J,q,H_q$ and $g_i=h_i f$. Take the same strong pair coordinates, so the common face contributes $x\cdot y$ to the exponent divided by $\beta$. Put
$$
 c_i^{ij}=E_{ij}\!\left[\sqrt{\beta\lambda}\,
        \operatorname{proj}_{x_*^\perp} x\,g_i\right],\qquad
 c_j^{ij}=E_{ij}\!\left[\sqrt{\beta\mu}\,
        \operatorname{proj}_{y_*^\perp} y\,g_j\right].
$$
These are expectations over the **full pair** at its fixed exterior. The two tangent vectors are in one ambient four-space. Changing the common frame rotates both. Use an arbitrary measurable choice of the isometries putting the face in this form and the same choice in both orders. Write $\alpha=b_0^{-2}$. Sum over ordered adjacent pairs, integrating only on their strong exteriors, with
$$
 \mathcal S(f)=\sum_{i\sim j}
 E\left[1_{\rm strong}
 \left(\frac{q_i q_j}{\sqrt{\lambda\mu}}\,
            \operatorname{Re}\langle c_i^{ij},c_j^{ij}\rangle
 -\frac{\alpha}2(q_i^2|c_i^{ij}|^2+q_j^2|c_j^{ij}|^2)\right)\right].
$$
With $f$ in the full update band through $1/2$, we obtain
$$
 (1-18\alpha-o(1))X
 \ \le\ \|H_q f\|^2+\mathcal S(f)+
                36\sqrt{X\left(J+C\beta^{-p}D(f)\right)} .          \tag{1}
$$
The error in the coefficient tends uniformly to zero as $\beta\to\infty$. A large **positive** value of $\mathcal S$ is needed for a slow direction carrying interior cost if the remaining staple term is small. Independent per-link estimates on the norms cannot detect the sign.

## 2. Proof

On a strong exterior apply TG228 §3 and use orthonormal frames of the two tangent spaces. The three components of
$e_i=h_i(\sqrt{\beta\lambda}\operatorname{proj}_{x_*^\perp}x)$
span the image of $P$ under the isometry there. Likewise $e_j$ for $Q$. Their pair Gram matrices are
$$
 \langle e_i,e_i\rangle=I+o(1),\qquad
 \langle e_j,e_j\rangle=I+o(1),\qquad
 \langle e_i,e_j\rangle=-C/\sqrt{\lambda\mu}+o(1),                 \tag{2}
$$
with entries taken componentwise and $C$ the matrix of frame pairings. Indeed TG228 §2 gives marginal convergence for the scaled components and operator convergence for conditional projection from either marginal to the other. This suffices for every entry by expanding $h_i,h_j$ before pairing. In the limiting Gaussian of that proof with tangent variables $\xi,\eta$, the two components as vectors become
$$
  \sqrt\lambda\,(\xi-C\eta/\lambda),\qquad
  \sqrt\mu\,(\eta-C^*\xi/\mu).
$$
The first is orthogonal to $\eta$ with identity covariance and its cross covariance with $\xi$ is $I/\sqrt\lambda$. This gives (2) by multiplication. Uniformity again follows by subsequences.

The actual projection of $g_i$ to this three-dimensional span has coordinates $(I+o(1))c_i^{ij}$ by the first Gram matrix and $P_i g_i=0$. Its squared norm is $\|Pu\|^2=|c_i^{ij}|^2+o(1)\|g_i\|^2$, and similarly for $j$. Their mutual inner product is precisely $-\langle QTPu,v\rangle$ in TG228 (3) by polarization of the two residual maps, giving the first signed term with the minus sign, up to $o(1)\|g_i\|\|g_j\|$. Moreover the two mixed blocks $QT(I-P)$ and $(I-Q)TP$ have norm $o(1)$ because the limiting Gaussian preserves degree. The remaining block has norm at most $\alpha+o(1)$. Pay its cross term after multiplying by $q_i q_j$ by
$$
 \frac{\alpha}{2}\big(q_i^2(\|g_i\|^2-|c_i^{ij}|^2)+
                       q_j^2(\|g_j\|^2-|c_j^{ij}|^2)\big)
        +o(1)(q_i^2\|g_i\|^2+q_j^2\|g_j\|^2),
$$
using $\|u\|\le\|g_i\|$ and $\|v\|\le\|g_j\|$. This is also valid when a coefficient vanishes. Drop the nonnegative contribution from the doubly centered part. Integrating and summing yields (1) by the weak-exterior calculation of TG228 §4, including AC228 at the charged link. No determinant or rank cost is incurred in the volume. Two independent pair draws at one fixed exterior would evaluate the product of the two means. Using both components on one pair draw instead adds their conditional covariance. No independent sampling algorithm for the exterior or uniform estimator variance is asserted.

## 3. A sign test and the next step

Take one standardized normal pair with correlation $0<\rho<1$. For $f=x\pm y$ the two update energies are both $1-\rho^2$, and the residuals are $x-\rho y$ and $\pm(y-\rho x)$. Their cross is $\mp\rho(1-\rho^2)$. Thus the higher-degree bill should vanish and the same score norms permit opposite outcomes. These identities can be reproduced from the two-by-two covariance matrix by multiplication. For the isotropic nearest-neighbor Gaussian bulk of PC227 the massless sine makes the first-score payment necessary, with no uncontrolled higher degrees. At mass $4/m$ and $t=m^{-2}$ there is no such low vector.

**Decision.** For the PC227 core choose $q_i^2=w_{zi}/w_{\max}$ as in TG228. Try to bound $\mathcal S(f)$ above by $\theta X+\epsilon D(f)$ with fixed $\theta<1-18/b_0^2$ and sufficiently small $\epsilon$, together with sufficiently small $J/D(f)$. Equation (1) would absorb these terms by Young's inequality and the window estimate. The open test retains the orientation of the single shared face, including its reversal when putting both variables in one frame. The cubic alternative of TG228 still permits the lower cutoff $2.1$. Neither the signed estimate needed here, GA30, a nonzero total match nor the physical gap and vacuum conclusion is established.
