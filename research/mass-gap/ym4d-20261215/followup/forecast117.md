# FP117. Absolute Wilson forecast costs over the whole precision interval

20 December 2026 UTC. OpenAI GPT-6.3 Astra max lead and critic. Working argument on [FL117](flow117.md), [SF117](seam117.md) and the indicated local inputs. No independent check or empirical or framework input.

## 1. The interval

Use the complete normalized law at either lag of SF117, with the geometry of FL117, $H=\beta/R$, $N=R$, $L=2+\lceil JRb\rceil$ time groups per spatial interface and $D=6VL/R^3$. The two singleton ends remain. No exceptional flags are used in a forecast. For $0\le a<c\le H$ put
$$
 A_\sigma=(c/H)^\sigma-(a/H)^\sigma+
       L^{-1}\log[(1+cL)/(1+aL)].
$$
Uniformly at $2\le n\le S^3$,
$$
 \begin{split}
 \int_a^c E e^{-L_h/n}\sum_i |x_i|\,|y_i|\,dh&\le C D A_{1/2},\\
 \int_a^c E e^{-L_h/n}\sum_i |z_i|^2\,dh&\le C D A_{2/5}.
 \end{split}                                                     \tag{1}
$$
$L_h$ is the conditional row log likelihood with all earlier outputs retained. This removes the endpoint $W(c)$ and logarithmic loss on the whole absolute integral, since $\log(1+HL)=O_B(L)$ in both ranges. No subcubic physical bound follows.

## 2. A short loop in the ordinary circle

At $R^4\le C\lambda$, $\lambda=\sqrt\beta$, any closed path of boundedly many straight coordinate segments of lengths $O(R)$ in a box of side $O(R)$ has quaternion product $U$ satisfying
$$
                \|\lambda(U-1)\|_{L^p}\le C_p\sqrt R               \tag{2}
$$
for each fixed $p\ge2$. Compare the wider-scale perimeter work [SR40](surface40.md), [MV40](margin40.md). We give the specific finite-circle justification.

Fix an axis-ordered tree gauge on a nonwrapping four-dimensional cube of side $O(R)$ containing the path. Each edge closes with the tree by commuting that edge through $O(R)$ steps, so its chord distance to identity has every fixed $p$ norm at most $C_p R/\lambda$ by [LR114i (2)](likelihood114i.md) as in [PF115 §2](prefix115.md). Write $X_e=\lambda\operatorname{Im} U_e$. The additive curl $dX$ differs from the corresponding scaled imaginary plaquettes in $p$ norm by $C_p R^2/\lambda$ per face by the $2p$ link bounds. Indeed products of unit quaternions have second-order remainder at most the squared sum of chord lengths by telescoping twice. The real linear error of each factor is minus half its squared chord. Thus the scaled loop itself differs from the signed sum of $X$ along it by at most $C_p R^4/\lambda$ in $p$ norm.

Use the deterministic expected signed fillings of [HW114i §2](window114i.md). The path has at most $C l$ edges in any ball of radius $l\ge1$ by the fixed segment count. The expected multiplicity from each edge at distance $r$ is at most $C(1+r)^{-3}$. Squaring the sum over the loop and summing faces costs $O(R)$ by the convolution bound $C(1+r)^{-2}$ in dimension four and this ball count. Thus the signed sum equals $\langle b_*,dX\rangle$ with $\|b_*\|_2\le C\sqrt R$, $\|b_*\|_1\le CR^{5/2}$.

For each of the six orientations use [MP114i (1)](planes114i.md) with its finite-circle proof PF115 §2. Bring each face along a simple lower-row path to a common spatial root and join the roots by the temporal line. For a list of squared sum one the log moment at $t=\pm1$ is bounded by $1/2+C R^3/\lambda+C R\log(2\beta)/n_0$ at circumference $n_0\ge T$. This gives every fixed moment on each normalized vector sum, unaffected by common rotation. Changing back to the tree gauge costs $C_p R^2/\lambda$ per scaled face in $p$ norm by the $2p$ estimates on the $O(R)$ comparison links and scaled plaquette. Thus the sum costs $C_p(\sqrt R+R^{9/2}/\lambda)$ in $p$ norm. This proves (2).

## 3. Doubling and forecasts

For each crossing take the path between cube origins via the two trees and the crossing. Its copies at distance $j$, compared using straight temporal rails at the origins, give a difference of $L^p$ norm $d_p(j)$, $p=2,4$. This equals the corresponding loop chord norm and the difference norm of the actual crossing links in the forest frame, hence $d_p(j)\le C\sqrt{R/\beta}$ for $j\le R$. Concatenating rails gives subadditivity.

Condition on the central full spatial row and its antipode. The two arc interiors are conditionally independent and interchanged by time reflection. Subtract the central path after transporting both outer paths at $\pm j$ into the central frame for $j<T/2$. The resulting vectors $U,V$ are conditionally iid. Hence
$$
 d_2(2j)^2\le2d_2(j)^2,\qquad d_4(2j)^4\le8d_4(j)^4.
$$
Indeed condition throughout and put $m_0=EU$, $a_0=E|U|^2$, $b_0=E|U|^4$, $c_0=E[(|U|^2-a_0)(U-m_0)]$. Then $|c_0|^2\le a_0(b_0-a_0^2)$. Expansion bounds $E|U-V|^4$ by $2b_0+6a_0^2-8(a_0m_0+c_0)\cdot m_0\le8b_0$ by completing the square, the zero case immediate. Binary decomposition of $\lfloor j/R\rfloor$ and a remainder below $R$ gives $d_p(j)^2\le C H^{-1}(1+j/R)^{\nu_p}$, $\nu_2=1,\nu_4=3/2$ throughout the strip. Jensen over positions and pairs of times gives $\|Q_i-Q_j\|_p^2\le C H^{-1}(1+|i-j|)^{\nu_p}$ along each list.

For $h>0$ estimate $Q_i$ with the average of $Y_{h,j}/h$ on $k$ consecutive entries containing $i$. Unconditionally the error squared in $L^p$ costs at most $C(k^{\nu_p}/H+1/(hk))$. One may also use zero. Each of the four posterior means minus this same estimator has no larger $L^p$ error by projection. Take $k=\min(L,\lceil(H/h)^{1/(1+\nu_p)}\rceil)$. With $\sigma=1/(1+\nu_p)$ the cost is at most $C[H^{-\sigma}h^{\sigma-1}+(1+hL)^{-1}]$. If clipped at $L$, $L^{\nu_p}/H\le C/(hL)$, and use zero when $hL<1$.

Conditional Hölder as in SE116 §2 removes the likelihood from each individual squared $x$ or $y$. Use $p=2$ there. For $z$ use Cauchy and $E e^{-2L_h/n}\le1$, so the weighted second moment costs at most $\|z_i\|_4^2$. Use $p=4$ and the four errors. Integrate to obtain (1). The same $p=2$ proof bounds $I(A;Y_H)$ by $O_B(D)$ by SE116 (2). This is specific to the fixed temporal root gauge. The result permits the massless shell order in SE116 §5. For joint-heat isolate common slow components of the two forecasts before Cauchy. No finite or formal verification of the integral is claimed.
