# FM117. Forecast costs with noisy temporal directions

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic117. Working extension of [FP117 (2)](forecast117.md) to the displays of [TM117](temporal117.md) on the same Wilson law. Same-family derivation only, no independent or formal verification.

Put $\lambda=\sqrt\beta$, $L=\lceil JR^2 b/N\rceil$, $N=R^{3/2}$, $H=\beta/\sqrt R$, $H_0=\beta R$. Then $\lambda\gtrsim R^{9/2}$. On these clocks the full $D=6(V/R^3)(L+2)$ satisfies
$$
 \int_a^c E e^{-L_h/n}\sum_i (|x_i||y_i|+|z_i|^2)\,dh
 \le C D\left[(c/H)^{1/3}-(a/H)^{1/3}
       + L^{-1}\log\frac{1+cL}{1+aL}\right]                       \tag{1}
$$
for $0\le a<c\le H$, $2\le n\le S^3$. This costs $O_B(D)$ on the whole interval. Every forecast uses the same preliminary record and all current observations. No thinning or end pins enter the forecasts.

## 1. Adjacent interior signals

Fix two consecutive length-$N$ groups on one interface. In the frames determined by the spatial trees and noisy temporal directions, let $s_t$ be the spatial mean of the actual crossing quaternions. If $Q_1,Q_2$ are the two time averages, we claim
$$
                     \|\lambda(Q_1-Q_2)\|_4\le C R^{1/4}.          \tag{2}
$$
Moment estimates here include the true field and the preliminary noises. Constants may depend on a fixed moment order $p\ge2$.

In either adjacent cube every spatial internal link has $L^p$ distance $O_p(\sqrt R/\lambda)$ from identity by FP117 (2) on its tree loop. Every temporal link has the same bound. Indeed compare first to the temporal link at the origin using the two spatial tree paths. Passing to the direction of the cube average costs the same by Jensen and $|d(x)-v|\le 2|x-v|$ for $|v|=1$. The noisy direction adds $O_p(H_0^{-1/2})$. Fix as $n_0$ one crossing at the first layer. Every crossing here has distance $O_p(R^2/\lambda)$ from $n_0$. At one time compare the two paths between the cube origins by FP117 (2), then use the mixed square and two temporal links at each of at most $2N$ steps. Face chords cost $O_p(1/\lambda)$ by LR114i on this circle.

Write $a_t,c_t$ for imaginary parts of internal spatial and temporal links and $m_t$ for the cube average of $c_t$. For any deterministic coefficients of magnitude at most one on these steps,
$$
                \left\|\sum_t d_t m_t\right\|_4
                    \le C\sqrt{N/H_0}.                            \tag{3}
$$
To see this, condition on the original field and spatial trees before drawing the preliminary noises. For the unrotated temporal mean $q_t$, let $g_t$ be the rotation already obtained from earlier steps, starting at the initial layer of the strip. Then
$m_t=|q_t|\operatorname{Ad}_{g_t}\operatorname{Im}(d(q_t)d(Y_t^0)^{-1})$.
The vector in this rotation is isotropic by Gaussian symmetry about $d(q_t)$, with fourth norm $O(H_0^{-1/2})$. Its rotated conditional law is independent of the preceding noises, so the fourth-power expansion proves (3). This conditioning serves only to prove the averaged moment bound. No future observation is held fixed in (3).

## 2. Summing the mixed squares

Use the flow $L_j$ from uniform volume to the face in TM117 for each cube $j=\ell,r$ and put
$$
 b_t=(L_\ell a_t^\ell)n_0-n_0(L_r a_t^r).
$$
Take $B_t$ and $P_t$ to be the imaginary parts of actual mixed squares with temporal side first, internal and averaged on the crossings respectively. Then [FL117 (2)–(3)](flow117.md) gives
$$
 \Delta_t(s_t+b_t)=P_t n_0+(L_\ell B_t^\ell)n_0-n_0(L_r B_t^r)
                   -m_t^\ell n_0+n_0 m_t^r+e_t,\qquad
 \|e_t\|_4\le C R^{5/2}/\lambda^2 .                              \tag{4}
$$
Indeed internally $B=\Delta a-\nabla c$ up to fourth norm $O(R/\lambda^2)$ by multiplying the four factors and using eighth moments. The flow has first norm at most $R$. For a crossing $U$ the exact identity is
$p U_t=C_t^\ell U_{t+1}(C_t^r)^{-1}$
with $C$ the temporal links. Subtract $U_t$, replace the three small chord factors by their imaginary parts and use $n_0$ beside each such factor. The errors are bounded by products of their eighth norms with $O(R^2/\lambda)$, or by squared chord norms. This avoids squaring the larger crossing error on its own. The scaled sum of all errors is $O(NR^{5/2}/\lambda)=O(1)$.

We record the precise plane estimate used in (4). For each orientation sum actual imaginary plaquettes with deterministic weights $f$ in either cube, or on the crossing face, over the $2N$ layers. For the latter choose the initial point on the left. If $\|f\|_1\le C R^{5/2}$ then
$$
       \big\|\sum f_p\lambda\operatorname{Im}p\big\|_4
                  \le C(\|f\|_2+1).                              \tag{5}
$$
Use [PF115 §2](prefix115.md) with [MP114i](planes114i.md), choosing one face axis as time, the original time for mixed faces. An inverse orientation at the same base only changes sign. Use a root line and simple lower-row paths inside the same cube to the bases, with total path lengths per base $O(N)$ including the root line. For nonzero $f$ divide by its second norm. The normalized first norm is at most $C(R^3 N)^{1/2}$ by the actual support. In the trace proof the sum of loads is therefore at most $C N(R^3N)^{1/2}/\lambda=O(1)$ at either unit tilt. This bounds the maximum load as well by $o(1)$ as $R$ grows. For bounded $R$ use the single-face moments directly. The extra root cost is $O(N\log(2\beta)/T)=o(1)$. Thus the aligned sum has fourth norm at most $C\|f\|_2$. This use of the trace proof keeps the actual number of faces instead of the full $N^4$ box. A change of the initial root frame rotates the whole sum and preserves its length. Restoring the individual observed frames costs $O(R^2/\lambda)$ per scaled face in fourth norm, by the internal link estimates over $O(N)$ steps and eighth moments. Multiplication by $\|f\|_1$ proves (5).

Average the telescoped (4) over a time in each group. Every step has a deterministic weight of magnitude at most one. The mixed flow weights have squared sum $O(N/R)$ by TM117 and first norm $O(NR)$. The averaged crossing weights have squared sum $O(N/R^2)$ and first norm $O(N)$. Thus (5) and (3) together cost $O(R^{1/4})$ after scaling. It remains to remove each **averaged** $b_t$. By the tree interchange argument of TM117 each $L_j a_t$ is a signed combination of internal spatial curls with first norm $O(R^2)$ and second norm $O(R)$ on the coefficients. Replacing curls by actual imaginary squares costs $O(R^3/\lambda)$ after scaling. Averaging a whole group leaves the first norm bound unchanged and reduces the second norm to $O(R/\sqrt N)=O(R^{1/4})$. Apply (5) separately before multiplication by the common unit $n_0$. This proves (2).

## 3. From signals to the forecasts

For an interior mean estimate it by averaging $Y_{h,j}/h$ over $k$ consecutive interior means including it. By (2) and independent Gaussian noise the squared fourth norm of the estimation error is at most $C(k^2/H+1/(hk))$. Use $k=\min(L,\lceil(H/h)^{1/3}\rceil)$ or the zero estimator. On singleton ends use only the own observation or zero. Every forecast contrast has fourth norm at most four times the corresponding error norm by conditional Jensen, since the same estimator cancels. Cauchy with $E e^{-2L_h/n}\le1$ gives a per-interior-entry bound $C[(h/H)^{1/3}/h+1/(1+hL)]$ for the integrand. The end entries cost $C/(1+h)$ each. Integrating proves (1). The required strict physical bounds remain open.
