# UF71. Two-sided fourth powers for a full Wilson pin

19 December 2026 UTC. Input 7ef0bfba8. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [BR71](bottom71.md) and the indicated local Wilson estimates. Independent verification open.

Use [RT70](rate70.md)'s ordinary isotropic periodic Wilson SU(2) law in four dimensions, exponent $\beta$ times plaquette half trace in product probability Haar. The spatial side $s$ is even, the time period $2B=4d$, $N=3s^3$. For the original first step with its temporal links let $u_A$ be the starting score in unit-sphere coordinates including the spatial half weight. Use the complete rows $X,Y,Z$ at times $0,d,2d$. Write
$$
 \Pi=E(\cdot\mid X,Y,Z)-E(\cdot\mid X,Z),\quad
 p=\Pi u_A,\quad j(0)=2E|p|^2/N,\quad
 \lambda=\sqrt\beta,\quad J=\log(2\lambda).
$$
For a sufficiently large fixed $A_1$ set $M=\beta^{3/8}/J^{A_1}$. Then for sufficiently large $\beta,s,d$,
$$
 \boxed{\displaystyle
 \max_e E|p_e/\lambda|^2+j(0)/\beta
                     \le C\min(s,d,M)^{-4}.}                        \tag{1}
$$
For each fixed $K_0$, when $s\ge d$ and $d\le K_0 M$,
$$
              c_{K_0}d^{-4}\le j(0)/\beta\le C_{K_0}d^{-4}.         \tag{2}
$$
The lower is RT70 (1), since its $L=\beta^{2/5}/J^{A_0}$ eventually exceeds $2K_0 M$. The new assertion is the upper, including its absolute constant on this range. [FP69 (1)](force69.md) reached $\beta^{1/3}$ with logarithmic losses. The per-link upper applies to the difference of predictions of the scaled forward electric face for the nested observations of BR71, replacing $d$ by the available clearance. No lower bound for arbitrary observations is intended.

## 1. A signed exterior estimate in second norm

Use the identity of [IM69 §2](image69.md) on the forward patch at $o$ with outer radius $R$ and clamped grid of BR71. Take $R$ dyadic, $c\sqrt\lambda\le R\le\lambda^{3/4}$ and all periods at least a sufficiently large fixed multiple of $R$. In this section $c\sqrt\lambda\le r\le C R$ is a dyadic shell radius. Bounds denoted by $\lesssim$ allow fixed powers of $J$, and $c,C$ are fixed. We prove
$$
 \left\|\sum_x w_x C_x F_x^G\right\|_2\lesssim\lambda^{-1/2},
       \qquad |w_x|\le C r^{-3},                                   \tag{3}
$$
for the local terms of that identity on the shell **before** $1/\lambda$. We also bound its real errors after their actual scaling by $\lesssim\lambda^{-3/2}$ per shell. No projection is taken in either estimate. Hence all auxiliary score integrations here may use links across the row at zero.

Remove the common inverse descent from the vector sum by orthogonality before taking components. Every remaining outer path is monotone up to a bounded terminal word, including after clamping. Use the actual two-path reduction [SF40 §1](suffix40.md) on the [W11.4](signed11.md) link and cube terms. The direct comparisons are differences of rotations and the cross term uses $\operatorname{Ad}_U-\operatorname{Ad}_{U^{-1}}=4\operatorname{Re}U[\operatorname{Im}U]_\times$ with $U$ a running product of transported elementary faces. After multiplication by $\lambda$ the coefficient error costs $O(\lambda^{-2})$ in fixed moments by [H17.3](heat17.md), hence $\lesssim r/\lambda^2$ in (3). The remaining summands have two paths $Q_x,G_x$ to $x$, each a descent with at most bounded extra steps. They share all but suffixes of length $O(u_x)$, $u_x$ the common outer side of a fixed neighborhood of the word. The count at fixed $u$ in a ball of radius $l$ is $O(l^4/u+l^3)$ and $u_x\le C r$ by centering.

Use the following dyadic radii with fixed prefactors chosen to fit the patches.
$$
   U\asymp\min(R,\lambda^{5/8}),\qquad
   t\asymp\sqrt\lambda,\quad t\le U/100,\qquad
   l_0\asymp\lambda^{1/4}.
$$
Use centered unrestricted trees $P^x$ of radius $U$ at each $x$. They have scalar potential $h_x$, $|h_x(y)|\le C K_U(y-x)$ with $K_a(v)=(1+|v|)^{-3}1_{|v|\le Ca}$, ordinary curl bounded by $C(1+|v|)^{-4}$. Use the same tree for the three colors. For a fixed output component $\xi$, put
$$
 \begin{split}
 c_{x\alpha}&=\lambda \xi\cdot
  (\operatorname{Ad}_{Q_x(P_x^x)^{-1}}-\operatorname{Ad}_{G_x(P_x^x)^{-1}})e_\alpha,\\
 d^x_{\alpha,y}&=h_x(y)\operatorname{Ad}_{(P_y^x)^{-1}}e_\alpha,\qquad
 a_y=\sum_{x,\alpha} w_x c_{x\alpha}d^x_{\alpha,y}.
 \end{split}
$$
For the raw generator $D^x_\alpha$ with field $d^x_\alpha$, write $A^x_\alpha=e_\alpha\cdot F_x^{P^x}-\mathcal D d^x_\alpha$, with $\mathcal D$ the scaled adjoint in the full law. The scalar contribution in (3) is exactly
$$
       \mathcal D a+\lambda^{-1}\sum_{x,\alpha}w_x
             (D^x_\alpha c_{x\alpha}+c_{x\alpha}\lambda A^x_\alpha). \tag{4}
$$
This is SF40 (4) multiplied by $\lambda$. By [SR40 (1)–(2)](surface40.md) the scaled loop cost at length $v$ up to logs is $g(v)=\sqrt v+v^2/\lambda$ through any required fixed multiple of order $J$ for the specified paths. In particular $\|c_{x\alpha}\|_q\lesssim g(u_x)$ and the unscaled full-box comparison costs $b=g(C R)/\lambda\le C\lambda^{-1/2}$.

### The divergence

Let $f_x=|w_x|g(u_x)$. Then
$$
 \|f\|_{\ell^2}\lesssim r^{-1}+\sqrt r/\lambda,\quad
 \|K_U*f\|_{\ell^2}\lesssim1,\quad
 \|K_U*f\|_\infty\lesssim r^{-2}.
$$
For the first bound sum $r^{-2}g(u)^2/u$ over dyadic sides in the square. For the others use $g(u)\le C u$ and the ball count in [H37 (9)](heat37.md), with the actual lifted support of size polynomial in $\lambda$. Thus the field in the counting second norm of entrywise fourth norms and its scaled gradient in Hilbert–Schmidt second norm both cost $\lesssim1$. Indeed the short path derivatives of $c$ cost $\sqrt{u_x}$, while differentiating shared prefixes and all other rotations costs $\lesssim g(u_x)\sqrt R/\lambda$.

In the exact square H37 (8) the one-link bracket and final holonomy error cost $\lesssim1/\lambda$. The transported curl costs $\lesssim\|f\|_{\ell^2}+\sqrt U/\lambda$ in norm. For each summand individually use the inner tree to compare the four insertions around a face, as in SF40 §1. The ordinary curl kernel has log-bounded first norm and the relative short link in that tree costs $\lesssim\sqrt U/\lambda$. For the reversed derivative product, the terms with two short derivatives cost $\lesssim\|w\|_\infty\sum|w_x|u_x\lesssim r^{-2}$ by H37 (10). Two long derivatives cost $\lesssim R/\lambda^2$. One of each costs
$$
       \lesssim\lambda^{-1}\|K_U*f\|_\infty\sum |w_x|u_x
                    \lesssim 1/(\lambda r).
$$
Indeed at indices $(y,z)$ the long entry is bounded in second norm by $\lesssim\lambda^{-1}\sum_x f_x K_U(y-x)L_{xy}(z)$ for its path counts $L_{xy}$. In the reversed short entry the path count at $y$ is independent of $z$, so sum over $z$ first using $\sum_z L_{xy}(z)K_U(z-x')\lesssim1$. All paths have linear growth in balls up to logs. This includes the path to the field index itself. These costs give $\|\mathcal D a\|_2\lesssim\lambda^{-1/2}$.

### The two remaining terms

Normalize $w_x$ now by dividing by $r$, so $|\bar w_x|\le C r^{-4}$. For the first term in parentheses in (4), the color sum and signed suffix formula SF40 (5) give
$$
 \left\|\sum\bar w_x D^x_\alpha c_{x\alpha}\right\|_2
 \lesssim l_0^{-3/2}+J/\lambda+
            \sqrt{l_0}/\lambda+r^{-2} l_0^2+\lambda^{-1},           \tag{5}
$$
with the sum over $\alpha$ understood. A suffix from a varied tail at distance $v-1$ to $x$ has length $O(v)$, and so does the centered inner connection after cancellation. The color trace of the bracket is zero at identity. Thus each dyadic shell past $l_0$ costs $\lesssim v^{-2}g(v)$, summable as shown. Through $l_0$ the signed loop expansion in SF40 §2 costs $\lesssim\sqrt{l_0}/\lambda$ in second norm by the fourth moments in each unit swap. The surviving deterministic linear list has first norm $\lesssim1$ and maximum $\lesssim r^{-4}l_0^4$. Apply IM69 (4) at radius $t$ to this list. Its proof permits paths of length $O(R)$ here since $t\sqrt R/\lambda=O(1)$ and only the inner mismatch uses the loop estimate at $t$. No common orientation of all suffixes is required.

For the last term of (4), use [SF40 (6)](suffix40.md) on $\lambda A^x_\alpha$, separating the local sum through $l_0$. The rest, including all real errors, costs
$$
             \lesssim \lambda/U^2+\lambda^{-1/3}+1/l_0+U/\lambda
$$
in second norm by H37 (5)–(7),(11) at radius $U$ with inner scale $t$. These estimates apply with $U$ between fixed multiples of $\sqrt\lambda$ and $\lambda^{5/8}$, by the patch margin and $t\le U/100$. The same bound holds after averaging with $\bar w_x c_{x\alpha}$ by $\sum|\bar w_x|g(u_x)\lesssim1$. Here and below a second-norm residual is first interpolated to order $2+C/J$ using a polynomial sup bound. All the integrations are local, so the polynomial is independent of the total volume.

We bound the retained term in **second** norm by adapting [CW40 (4)](carry40.md). Its cost is
$$
 \lesssim r^{-5/4} l_0^{3/2}+l_0/r+b+l_0^{3/2}/\lambda+r^{-2} l_0^2 .
                                                                    \tag{6}
$$
We give the checks since a first-norm result on characteristic tests would not suffice. In the seam sums use $\sum_x g(u_x)\lesssim r^4$ and $\|g(u_x)\|_{\ell^2}\lesssim r^{9/4}$, from $g(u)\le C u^{3/4}$ here. The inner local side $v_z$ at distance $h-1$ from $x$ is $O(h)$ and $\sum_{z:\,h\le C l_0} K_{C l_0}(z-x)\sqrt{v_z}\lesssim l_0$ with the sum over sites. Apply the centered unrestricted singleton at each such $z$ at radius $\asymp\sqrt r$ with squared radius at most $\lambda$. Its residual costs $\lesssim l_0/r$ by interpolation and logarithmic moments of both coefficients. By [DA33 §1](divergence33.md) the divergence costs
$$
       \lesssim r^{-4}\sqrt r\, l_0^{3/2}\|g(u_x)\|_{\ell^2}.
$$
Indeed both the field and scaled gradient satisfy this square-sum bound in second norm by Young, using the first norms of $K_{\sqrt r}$ and $K_{C l_0}(\cdot)\sqrt{1+|\cdot|}$. Outer and inner coefficient derivatives cost $\lesssim g(u_x),\sqrt{v_z}$ in fourth norm and path rotations add a relative $O_{\log}(\sqrt R/\lambda)$, bounded here.

In the contraction the rotations and the inner coefficient cost $\lesssim l_0/\lambda$. This uses the vanishing aligned derivative against its own color as in BR71 §2, now with the third tree centered at $z$. For a short insertion in the outer coefficient, put $q_x(z)=\sum_y L_x(y)K(z-y)$ with $L_x$ its suffix counts and $K(v)=(1+|v|)^{-3}$. The sum of $K(z-x)q_x(z)$ on shell $h$ is $\lesssim1/h$ by CW40 (5). Thus the full-box alignment error times $\sqrt{v_z}$ sums to $\lesssim b$ in second norm by Hölder. The common-prefix and undifferentiated word errors cost $\lesssim l_0/\lambda$ by retaining $g(u_x)/\lambda$ on each such term. At alignment sum the three colors of each tree before replacing any rotation. The third rotation cancels by orthogonality and the inner linear map in the test color is conjugated by the outer-to-inner rotation as in CW40 (6). This leaves one scaled word with deterministic contractions, since the inner words and weights are common to all three colors. Its expansion at side $v_z$ costs $\lesssim v_z^{5/2}/\lambda$ in second norm by fourth moments in the swaps. With the $1/h$ estimate this sums to $\lesssim l_0^{3/2}/\lambda$. The remaining linear list has first norm $\lesssim l_0$ and maximum $\lesssim r^{-4}l_0^3$ by the per-face swap count and the $O(h^4)$ possible $x$ near a swept face. IM69 (4) gives $\lesssim r^{-2}l_0^2+l_0/\lambda$. This proves (6) including repeated faces.

All costs in (5)–(6) are $\lesssim\lambda^{-1/4}$ for $r\ge c\sqrt\lambda$. The last two terms of (4) therefore cost
$$
         \lesssim (r/\lambda)(\lambda^{-1/4}+\lambda/U^2)
                   \lesssim\lambda^{-1/2},
$$
using $r\le CR$ also when $U$ is capped by the available box. This proves (3).

For the real terms use the exact expansion in [WM39 §3](critical39.md) after multiplying by $\lambda^2$. Each gives signed local cubic lists up to error $\lesssim b+1/\lambda$ in second norm by fixed higher moments of the face chords. Under $\bar w$ the cubic lists cost $\lesssim r^{-1}+b$ by CW40 (3). Its proof uses the singleton at $\sqrt r$, the deterministic list bound above, and alignment of the two other face derivatives at full-box cost $b$ by SR40. Paths of length $O(R)$ still add only $O_{\log}(\sqrt R/\lambda)$ in scaled derivatives. Thus the real terms cost $\lesssim (r/\lambda^2)(r^{-1}+b+1/\lambda)$ as claimed.

## 2. The outer cutoff and the projection

Use the forward image identity IM69 (6) at height zero. The cutoff shell has weights $\psi_t+\psi_{t+1}$ on electric faces at times $t\ge0$. Keep the absolute constant in the paired-path bound of FP69 §3 for all $t\ge1$ paired with the previous face. Specifically the row derivative factor $\sqrt R/\lambda$ stays bounded. Conditional on the row and its opposite the difference of the two step scores has the second moment of the centered sum. Reflection makes each negative even-lag form positive semidefinite. The constant-weight sum on $8R$ even rows and polarization then bound the squared norm of the varying list by $C\sum_t\|\psi_t\|_{\ell^2}^2\le C R^{-4}$. The margin includes the whole test interval. For the unpaired $\psi_0$, IM69 (4) gives $\lesssim R^{-5/2}+1/(\lambda R)$.

For the path change use IM69 (3),(5) at $T\asymp\sqrt\lambda$, on the unconditioned torus. The difference of rotations costs $\lesssim b$ at logarithmic order and in scaled gradient. The convolution costs $O(T R^{-2})$ by Young. The residual and contraction each cost $\lesssim b/\lambda$. For the latter, in either path separately each generator brackets its own color after alignment, so the comparison loop from that insertion costs $\lesssim b$ in the actual bracket before the scaled derivative factor. The kernel sums on the paths. Consequently the whole cutoff costs at most
$$
        C R^{-2}+C J^C(R^{-5/2}+1/(\lambda R)+b T R^{-2}+b/\lambda).
                                                                    \tag{7}
$$

The image divergence avoids the observations and the bottom term is known. The remaining inner terms through $T$ cost $\lesssim\lambda^{-3/2}$ by BR71 (1) and the absolute real error there. The exterior costs the same by (3) and the real estimate, summing logarithmically many shells. The forward electric face is the scaled starting score less its known spatial part. Thus if $R\asymp c_1\min(s,d,M)$ dyadic with small fixed $c_1$, $R\ge\sqrt\lambda$, we obtain $\|p_e/\lambda\|_2\le C R^{-2}$. Indeed $b T\le C(\sqrt{R/\lambda}+R^2/\lambda^{3/2})$ and $b/\lambda\le C\lambda^{-3/2}$. Choose $A_1$ larger than the finitely many fixed logarithmic exponents in these bounds.

If $R<\sqrt\lambda$ and $\lambda\le C R^3$, take $T=R$ and use BR71 throughout. The projected local terms and real errors cost $\lesssim 1/(\lambda R)+R/\lambda^2$. In (7) use $b=C\sqrt R/\lambda$ by the reduced-scale proof there and replace $1/\lambda$ on the singleton residual by $1/R^2$, including on the single layer. Every logarithmic loss is now absorbed by $R^{-1/2}$ or better relative to $R^{-2}$. If $\lambda>R^3$, [EP68 (3)–(4)](endpoint68.md) directly gives $C R^{-2}$. This proves (1)–(2).

## 3. A block consequence

With $U_t,V_t,D_*,H_F,n$ as in [MV70 (3)–(6)](shift70.md) for the force case, $s\ge d$ and $d\le K_0 L$, (1) applies to $H_F$ with clearance $d-n$ and RT70 gives $D_*\ge c_{K_0}d^{-4}$. Thus for $1\le b_0\le n/2$,
$$
 \frac{\sum_{t=0}^{n-b_0}(|U_{t+b_0}-U_t|+|V_{t+b_0}-V_t|)}
 {(n-b_0+1)D_*}
       \le C_{K_0}\frac{b_0}{d}\max(1,(d/M)^4).                    \tag{8}
$$
This is $O(b_0/d)$ through $d\asymp M$ and $\lesssim b_0\beta^{-3/10}$ at $d\asymp L$. It strengthens the exponent $2/15$ there. It does not bound the relative change of a prescribed pair at a prescribed position. At fixed coupling (1) has a floor. No new entropy upper, variance-weighted estimate or positive exponential rate is inferred from the projection alone.
