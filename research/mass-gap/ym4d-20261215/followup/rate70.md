# RT70. A first-order current at a longer Wilson scale

19 December 2026 UTC. Input 616609bed. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [PL70](plane70.md) and the indicated lane estimates. Independent checks open.

Take the ordinary periodic isotropic Wilson SU(2) experiment of [FL64](flow64.md) with even side $s$, period $2B=4d$, $N=3s^3$ spatial links per row, probability Haar and half trace. At $X,Y,Z$ the rows at $0,d,2d$ use the outgoing step $A$ including temporal links, and the starting gradient $u_A$ of its log weight including the spatial half weight, in unit sphere coordinates. Put
$$
 p=E(u_A\mid X,Y,Z)-E(u_A\mid X,Z),\qquad
 j(0)=2 E|p|^2/N,\qquad \delta=I(A;Y\mid X,Z)/N .
$$
For some fixed sufficiently large $A_0$ put
$$
 \lambda=\sqrt\beta,\quad J=\log(2\lambda),\qquad
 L=\beta^{2/5}/J^{A_0},\qquad r=\min(s,B,L).
$$
Then for sufficiently large $\beta,s,B$,
$$
 \boxed{\ \min\{j(0)/\beta,\delta\}\ge c r^{-4}\exp(-CB/r).\ }       \tag{1}
$$
For every fixed $\epsilon>0$ and sufficiently large $\beta$ and $s,B\ge C_\epsilon L$,
$$
 \boxed{\ \min\{j(0)/\beta,\delta\}\ge c_\epsilon L^{-4}
                                      \exp(-\epsilon B/L).\ }         \tag{2}
$$
These exclude every positive lattice rate $\gamma_\beta$ with $\limsup L\gamma_\beta>0$ on any jointly diverging sequence at each fixed large coupling. In particular a mesh with $\liminf h_\beta\gamma_\beta>0$ needs $h_\beta/L\to\infty$ lattice units per physical unit. The assertions are lower bounds. The upper estimates of [VP69](price69.md) keep their old radius.

## 1. A source on two planes and the derivative it measures

Let $m$ be dyadic in [PL70 (1)](plane70.md). Choose the bump $b\ge0$ smooth, nonzero and supported in $(-1/16,1/16)^3$. In a spatial cell of side $4m$ use centered coordinates and the lower-corner spatial dyadic paths $G_x$ with moves in order $1,2,3$ inside each bit. Use the readings of [MP69 (1)](packet69.md) and the separated mask of [SH69 (2)](shear69.md). Explicitly let
$$
 f_{12}(x)=m^{-1}b(x/m),\quad f^*_{12}(x)=m^{-1}b(x/m-e_1/2),\quad
 w_1(x)=1_{\{x_2\ {\rm odd}\}}(d_s^*f^*)_1(x),\qquad w_2=w_3=0 .
$$
Other face components are zero. Here $d_s^*$ is the spatial curl adjoint. At time $t$ define
$$
 M_t=\sum_x f_{12}(x) F_{12}^G(t,x),\quad
 B_t=\Phi(M_t),\quad \Phi(v)=\sin |v|/|v|,\quad
 O_t=\sqrt m\,\nabla\Phi(M_t)\cdot D_t ,
$$
with $\Phi(0)=1$ and $D_t$ the sum with weights $w_i$ of the two scaled electric faces based at $t$ and $t-1$, both read from the spatial path at $t$, stepping back along the temporal link for the earlier face. Faces are scaled by $\lambda$ on their imaginary parts. Thus $O_0=H\cdot(u_A-u_C)/\lambda$, where $C$ is the reversed incoming step and $H_{x,i}=\sqrt m\,w_i(x)\operatorname{Ad}_{G_x^{-1}}\nabla\Phi(M_0)$. It is odd under reflection. We have $|H|\le C_1$ deterministically. None of the displayed spatial paths ever uses a first-axis link at odd second coordinate. The magnetic faces miss the mask by separation. Thus $H$ is determined without **any** link that it moves.

Here is the estimate to first order. For any fixed positive multiple $a$ of four,
$$
 \sqrt m\, E O_0 B_{am}
 \ \simeq\ - k_*(a)e^{-v}\int_{-1}^1 u e^{-u c(a)}\,du/2,
                 \qquad E O_0^2\le C_2 ,                           \tag{3}
$$
where $\simeq$ means arbitrary absolute accuracy for a sufficiently large fixed period margin followed by sufficiently large sizes. Use $dp=d^3p/(2\pi)^3$ in the following integrals and the unnormalized Fourier transform,
$$
 c(a)=\int (p_1^2+p_2^2)|\widehat b(p)|^2\frac{e^{-a|p|}}{2|p|}\,dp,
 \qquad v=c(0),\quad
 k_*(a)=\tfrac12\int p_2^2|\widehat b(p)|^2
                          \cos(p_1/2)e^{-a|p|}\,dp .
$$
A law comparison of the two magnetic readings to fixed accuracy would not establish (3).

Use the reflected grid of MP69 §1 at outer radius $K m$, $K$ fixed large dyadic compared with $a+1$. Place the lower spatial corner of the cell on its $4m$ grid with margin, time starting at zero, temporal moves last in each generation. At time $am$ and at zero the $4m$ descents have only spatial moves. At time $-1$ they are followed by exactly the backward temporal step. Therefore the full paths change each gauge-invariant reading by zero, since both factors of the current rotate together.

Use any fixed scalar colors. Put $U(q)=\langle q,F^G\rangle$ with either of these deterministic sources in the full paths.

* A bounded linear combination of magnetic arrays $f$ on the two rows.
* The **multiplied** electric array $q_{0i}(t,x)=m w_i(x)(1_{t=0}+1_{t=-1})$.

In both cases the largest weight is $O(1/m)$ and the absolute sum is $O(m^2)$. Write $g$ for a cut lattice Green function at radius $K m$, equal to the full Green function on all source differences with margin. Set $h=d_{\rm c}^*(g*q)$, $l=d_{\rm c}(g*q)$ for the lattice exterior derivative $d_{\rm c}$. Let $a_h$ be the link coefficients $h$ transported back on the full paths. The first-difference kernel restricted to one three-plane has logarithmic first norm, so $\|h\|_\infty+\|l\|_\infty\lesssim m^{-1}$.

With $\partial,\mathcal D$ as in PL70 and $P=d_{\rm c}d_{\rm c}^*\Delta^{-1}$ on the infinite lattice,
$$
 \|U(q)-\mathcal D a_h\|_1\le C/K^2+o_K(1),\qquad
 E\left|\langle a_h,\partial U(f')\rangle-\langle Pq,f'\rangle\right|
                      =o_K(1)                                      \tag{4}
$$
for either marked magnetic source $f'$ in a fixed color. Constants in $o_K$ may depend on the geometry. The first bound follows by summing the action variation and the signed cube expansion of [IM69 §2](image69.md) on the full lattice. The ordinary cochain coefficient is $q-\psi*q$ for $\psi=1_0-\Delta g$. The Haar divergence of the frame vanishes. A reversed temporal link in the path to its own positive tail must be the last step and its derivative contributes the trace of a bracket, zero. PL70 §4 bounds the signed local errors including the real terms in first norm. A logarithmic factor in the weights is harmless by increasing the power in PL70 (1), **on the local errors only**. The smooth annular source has maximum $C m^2/(Km)^4$ and counting second norm $\le C/K^2$. Use the absolute constant in PL70 §4 for this term without the log loss.

For the second bound the direct face derivative has coefficient $d_{\rm c}h=Pq$ on the marked faces after aligning the four incidences. On each marked row the relevant neighbor words are purely spatial after prefix cancellation. Their local sides $u$ have counts $O(m^3/u)$ and $\sum g_0(u)\lesssim m^3$ over those sites, where $g_0(u)=\sqrt u+u^2m^{-5/4}$. Thus final holonomy and alignment errors cost $\lesssim m/\lambda$. For differentiating the paths themselves use [IM69 (2),(3),(5)](image69.md) at singleton radius $T\asymp\sqrt\lambda$. In the coefficient multiplying a marked face the sum of insertions costs $b_*=O_K(m\|h\|_\infty/\lambda)$, its scaled gradient costs $\lesssim b_*\sqrt m/\lambda$ and its contraction with the singleton costs $\lesssim b_*/\lambda$ by path summability. These estimates follow by counting the path to the insertion and the prefix, as in MP69 (5). The unrestricted singleton itself uses only radius $T$. For these coefficient bounds no loop estimate beyond that radius is needed. PL70 (5) gives $\|K_T*|f'|\|_2\lesssim m$ and $\|f'\|_1\le C m^2$. The path derivative therefore costs $\lesssim b_*(m+m^2/\lambda)=o_K(1)$. This proves (4). No bound on the full derivative norm of $M_0$ at the longer scale is presumed.

For $Y=\xi\cdot M_0+\eta\cdot M_{am}$ in the full paths and its source $f_Y$, first apply (4) with $q=f_Y$ against $e^{itY}$, $0\le t\le1$. Adjunction gives
$$
   (\partial_t+t\langle Pf_Y,f_Y\rangle) E e^{itY}
                       =O(K^{-2})+o_K(1).
$$
Integrate with initial value one. For unit colors the limiting characteristic value is $\exp(-v-(\xi\cdot\eta)c(a))$, by the magnetic kernel in MP69 §3. Now take $q$ the multiplied electric array in color $\xi$ against $e^{iY}$. Its spatial adjoint is $m w$ times the difference of the two unit-offset layers, its temporal part orthogonal to the magnetic adjoint. Hence its pairing at zero is zero and at $am$ the time multiplier is exactly $m e^{-am\omega}$ where $2(\cosh\omega-1)=\sum_i4\sin^2(p_i/2)$. This follows by subtracting the kernels $e^{-(am\mp1)\omega}/(2\sinh\omega)$. The constant half of the mask gives $k_*(a)$ after rescaling. The other half shifts one smooth transform by $\pi$ and vanishes by repeated differencing. This is the discrete subtraction of SH69 §1, before taking any limit. The result for $m E[(\xi\cdot D_0)e^{iY}]$ is $i(\xi\cdot\eta)k_*(a)$ times the magnetic characteristic up to the errors in (4). Multiply by $i$ and integrate independent uniform unit colors to get (3).

For the second moment fix first the opposite row and every untouched link of $X$. Translate the active links in the two half kernels by opposite left rotations $\exp(\pm tH/\lambda)$. Their product integral is at most the original by Cauchy and Haar preservation. The step log has second derivative bounded by $C|H|^2$ since each link meets boundedly many faces. Taylor before integrating the steps gives $E e^{tO_0}\le e^{Ct^2}$, proving the stated absolute bound. This avoids the separate derivative estimate MP69 (6).

## 2. From the current to the endpoint, with the volume retained

The right side in (3) is at least $c a^{-9}$ uniformly for these $a\ge4$. Indeed $c(a)\ge c' a^{-4}$ by a ball near zero and $-\int u e^{-cu}du/2\ge c/3$ over $[-1,1]$. The negative second derivative in coordinate two of $a/(\pi^2(a^2+|x|^2)^2)$ is bounded below by $c a^{-5}$ on differences of the two supports, by direct differentiation. This is the shifted Poisson kernel in $k_*$.

Here are the needed steps of [SH69 §§2–4](shear69.md). Use a fixed $a$ and $d\ge(2a+4)m$. For $2\le t\le B$ set $Q(t)=-E O_0 O_t$. Skewness of the two-step insertion and positivity of the transfer make $Q$ nonnegative, log convex and decreasing through $B$, by its sum of squared entries times $\lambda_i^{t-2}\lambda_j^{2B-t-2}$ for transfer eigenvalues $\lambda_i,\lambda_j$. Reflection at $am$ and its opposite gives $Q(2am)\ge |E O_0 B_{am}|^2\ge c a^{-18}/m$. Nonnegative variance of a sum on $4m$ successive even rows gives $Q(4m)\le C/m$, by keeping lags up to $4m$ and using the second moment in (3). The secant therefore gives
$$
 Q(t)\ge(c a^{-18}/m)\exp[-c_a t/m],\qquad 2am\le t\le B,\qquad
                c_a=(C+18\log a)/(2a-4).
$$
Let $\mathcal F$ be the whole forward segment from $Y$ through $Z$. For $g_i=E(O_{0,i}\mid\mathcal F)$ in each spatial cell, pair with the average of the same current on $d+1,d+3,\ldots,d+2m-1$. Its squared norm is $\le C/m$ by the cross signs. Cauchy gives $E g_i^2\ge c a^{-36}m^{-1}e^{-2c_a B/m}$. The projection on $(X,\mathcal F)$ is $H_i\cdot p/\lambda$. Packing $c s^3/m^3$ disjoint cells and using $|H_i|\le C$ proves the force bound.

For information put $V=\sum_i g_i H_i$. Conditional on $\mathcal F$ the translation $\phi X=\exp(tV/\lambda)X$ preserves Haar since all active links are avoided. The step density $k_A$ of [PA66 §1](pair66.md) includes the spatial half weight. Test posterior relative entropy by $\log(k_A(\phi X)/k_A(X))$. Its reference exponential mean is $T^{2d}(\phi X,Z)/T^{2d}(X,Z)$. The product with the forward ratio using $T^d(\cdot,Y)$ has conditional mean one by substitution, so Jensen twice yields $N\delta\ge 2E\log(k_A(\phi X)/k_A(X))$. Differentiating the Haar identity at zero cancels the sum of the forward and backward scores. The linear term is thus $t\sum_i E g_i^2$ and the remainder costs $C t^2\sum_i E g_i^2$ by disjoint supports. Take a fixed small $t>0$.

For (1) use $a=4$ and a dyadic $m$ comparable to a sufficiently small fixed multiple of $r$. Choose $A_0$ large enough for (1) of PL70 including the logarithm in (4). If the upper condition $\lambda\le m^{151/100}$ fails, $r\le C\lambda^{100/151}$ and $r=\min(s,B)$ for large coupling. Then [SH69 (1)](shear69.md) applies directly with this $r$ since $100/151<2/3$. For (2) take $m\in[L/2,L]$ dyadic. Choose $a$ sufficiently large for $4c_a\le\epsilon$ **before** fixing the size margins and accuracy in (3). This proves the claims. At even period $l$ the decrease of $G_l=\log\operatorname{Tr}(T/\|T\|)^l$ satisfies the same lower envelopes divided by spatial volume, with $l$ replacing $B$. Indeed use [PA66 (3)](pair66.md) at $d=l,k=l/2$. Convexity gives $G_l-G_{4l}\le(3l/2)(G_l-G_{l+2})$ and (2) can be applied with half the desired exponent.

The lower (2) allows an arbitrarily late fourth power, and also allows eventual exponential decay at rate $1/L^2$. It does not give the positive rate at fixed coupling.
