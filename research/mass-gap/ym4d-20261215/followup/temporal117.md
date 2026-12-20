# TM117. Noisy directions of temporal means and longer spatial seam groups

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working Wilson argument with [SF117 §§1–4](seam117.md) and [FL117 (2)–(4)](flow117.md), same family, independent and formal verification open. Retain the original model, lags, choices of $b$ and coupling restrictions there. For the elementary tail argument here use
$$
 R\asymp_B\min\{(\beta/b)^{1/9},\sqrt{u/b}\},\qquad
 N=R^{3/2},\quad H=\beta/\sqrt R,\quad H_0=\beta R,\quad
 w=2+N\lceil JR^2b/N\rceil .
$$
Round down to a power of four with the same choice order as SF117, $R\ge4$. Then SF117 (1)–(2) hold with
$$
            D=6(V/R^3)(2+\lceil JR^2 b/N\rceil)
                    \le C_B V b/R^{5/2} .                           \tag{1}
$$
This counts the spatial means whose precision is varied. The following $2(w-1)V/R^3$ extra quaternion observations are fixed before the interpolation and cost zero initial information.

## 1. Preliminary observations

Read **only the spatial trees** of SF117 exactly, and send them to identity. At each cube and pair of successive layers of the strip let $Q$ be the mean of all $R^3$ temporal links joining those layers there, and $d(Q)=Q/|Q|$. Zero has probability zero by Haar absolute continuity. Use an arbitrary unit value there. Display
$$
                     Y^0=H_0 d(Q)+\sqrt{H_0}\,G
$$
with independent standard Gaussian vectors. Even given the spatial trees and both target rows the directions are product Haar. Indeed common vertex rotations in each cube and layer preserve the identity trees and act on the directions by endpoint multiplication. These cube-to-cube-in-time edges form disjoint open paths. Randomizing independently at their vertices proves the assertion by integration along each path. Thus the preliminary display, with the trees, is independent of the targets. The spatial mean signals below need not be independent of it.

Given this record use the same rotations, now chosen deterministically to send every observed unit direction to identity. Transform the exterior interactions too. In these frames the conditional density retains the factor $\exp(|Y^0|\operatorname{Re} d(Q))$ for each temporal group. It is a density on ordinary product Haar coordinates before other weights. No temporal link is fixed and no nonlinear constraint is imposed. Observe all spatial seam means in these frames with clock $h\in[0,H]$ as in SF117. The information and signed interpolation arguments there apply conditionally on the entire preliminary record, which is never refreshed.

## 2. Deterministic bound at the centers

In SF117 (3) add the term $C R^5\sum |m_t|^2$ on the right, where $m_t$ is the mean temporal variation in a cube at step $t$. Each temporal group has identity centers unless entirely fixed. The spatial core comparison is unchanged. In a nonfixed temporal group, differences from the temporal link at the origin are bounded by the same tree paths as in SF117 since the spatial tree variations vanish. Hence the squared fluctuations around $m_t$ cost $C R^4$ times the sum of squared mixed derivatives there. The remaining cost is $R^3|m_t|^2$.

For the temporal fluctuation of an ordinary seam replace the flow of FL117 by the mean of the straight normal runs from **uniform cube volume** to the face. Each edge count in absolute mean is at most $R^{-2}$, hence $\|L\|_2^2\le1/R$. Further $|La|^2\le C R^2\sum |d a|^2$ when the spatial cochain vanishes on the tree. For each run compare the tree path to one endpoint with the tree path to the other followed by the run in its positive orientation. Both are monotone to the endpoint of larger normal coordinate. The same bounded-repetition interchange proof as FL117 applies.

Now the face average in FL117 (2) is $m_t+\Delta_t L a_t-L B_t$. Thus the right side of FL117 (3) acquires $-m_t^\ell n+n m_t^r$, where $n$ is the common seam center. In the length-$N$ inequality for $s+b$ of that proof, the averaged seam derivative itself has squared cost at most $R^{-2}$ times the local seam sum. The two internal mixed terms have squared cost at most $C/R$ times their local sum. After multiplication by $R^2N^2$ the derivative costs are at most $C RN^2=C R^4$ and the mean costs at most $C R^2N^2=C R^5$. Removing the spatial correction still costs at most $C R^4$ by the second flow bound. This proves the modified inequality with bounded overlap. Only neighboring layers in the same interior group enter. End layers remain singleton groups. First-stage exceptions below fix adjacent seams, and later pins keep their ordinary centers and zero variations.

## 3. Local failures, curvature and the clock

Take $\delta=K_0 R^{5/2}\sqrt{b/\beta}$. Add to the core flags one per temporal group for $|Y^0|\notin[H_0/2,2H_0]$ or any member outside its identity cap. On failure reveal the whole group. As in SF117 flag every seam incident to a cube column with any core failure. With the same face cutoff $\epsilon=C_{B'}\sqrt{b/\beta}$ each temporal link differs from the one at the origin by at most $C R\epsilon$ by the spatial tree path. The unit mean direction therefore differs from each by at most $C R\epsilon$, and the noisy direction adds $O(\sqrt{b/H_0})$ except on a local tail. Spatial seam members differ by at most $C(R^2+NR)\epsilon$ by the old paths and consecutive mixed faces. The spatial display noise costs $O(\sqrt{b/H})$. Thus all failure estimates and the second-stage thinning of SF117 apply. For the pre-flag selected-link density bound add $2\sum |Y^0|$ over temporal groups touched by that subset, by oscillation of the bounded log tilt. This also works near $Q=0$. All new group sizes and Gaussian second moments are polynomial in $e^b$. The conditional information bound for the extra reveals follows unchanged. If a temporal group is good the domain is just the product of its ordinary caps, with any later pinned members held fixed.

On those caps use imaginary coordinates $U_e=(\sqrt{1-|\xi_e|^2},\xi_e)$ and write $M=R^3$. At the origin the differential of $d(Q)$ is the mean imaginary variation. Throughout the caps the difference from this differential has norm at most $C\delta/\sqrt M$ and the second differential costs $C/M$ in operator norm. Indeed $|Q|\ge\cos\delta$, the mean has first and second derivative bounds $C/\sqrt M,C/M$, and the normalization map has bounded first two derivatives there. Since $|d(Q)-1|\le C\delta$, differentiating $|Y^0||d(Q)-1|^2/2$ gives the lower
$$
       c H_0 |m_t|^2-C H_0\delta M^{-1}\sum |v_e|^2 .
$$
The error is at most $C(\beta/R^4)R^2\delta$ per link. Take the prefactor of $R$ sufficiently small, so $R^2\delta$ and $R^4(\sqrt{b/\beta}+\delta^2)$ are small. The positive term pays for $R^5|m_t|^2$ at scale $\beta/R^4$. The spatial means have $H/(R^2N)=\beta/R^4$. All temporal mean Hessian blocks are at one time, causing zero weighted symmetrization error. For spatial means $\gamma N=c_1/\sqrt R$ is absorbable at $\gamma=c_1/R^2$. This gives the same interior lower and end-to-end bound as SF117. Neither end spatial boundary has a mixed display derivative. The initial independence, posterior clocks and local comparison prove (1) with the stated SF117 conclusions. The physical middle upper is still open.

**Control.** The alternating potential in the FL117 length check now has nonzero temporal mean differences before zeroing an origin link. If the new $R^5|m_t|^2$ cost is omitted then even the pure gradient with all temporal links left in place has zero curl and zero seam means, contradicting the bound. This is also why assigning ordinary single-link precision to the temporal average would not pay the displayed coercivity proof.

[Finite controls](temporal117.py) check normal flow, precision costs, the alternating-wave obstruction and the scalar dual of BD117. Python 3 output was “TM117 normal flow, precision choices, alternating-wave cost and BD117 dual pass”. No claim about a physical gap follows.
