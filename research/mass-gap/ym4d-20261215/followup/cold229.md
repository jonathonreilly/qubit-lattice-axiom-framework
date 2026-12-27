# CL229. A pinned Wilson obstruction if the coupling can grow arbitrarily fast

27 December 2026 UTC. Working control for [PC227 (2)](alternate227.md) and [SC228 (1)](signed228.md). This uses the actual low spectral projection of the conditional Wilson update. It deliberately changes the relation between coupling and box size. The counterexample does **not** apply to $\beta\asymp\log m$.

Take integer $m\to\infty$, $R=m^2$ and $t=m^{-2}$ in the PC227 pinned cube with **all exterior links identity**. The choice $R\ge100/\sqrt t$ holds eventually. There are couplings $\beta_m\ge m$ and strictly interior gauge invariant
$f_m\in\operatorname{ran}1_{(0,t]}(H)$ with $D(f_m)>0$ such that, for $q_i^2=w_{zi}/w_{\max}$,
$$
 \liminf_m\frac{\sum_iq_i^2\|h_i f_m\|^2}{D(f_m)}\ge\frac14,\qquad
 \sum_i E(6-s_i)|h_i f_m|^2=o(D(f_m)).                                  \tag{1}
$$
Here $H=\sum_i h_i$ is the sum of true one-link conditional losses for probability Haar and density proportional to $e^{-\beta V}$, $V=\sum_p(1-\operatorname{Tr}U_p/2)$ with every incident face. Since $W/(Mw_{\max})\to(2/3)^4(2/\pi)^4<1/4$, every fixed $\gamma<1$ in PC227 (2) fails on this sequence. This leaves open a restriction to selected pins.

## 1. The fixed box

Write $d$ for scalar oriented curl from free edges to all incident faces, using zero extensions, $B=d^*d$ in counting norms. At the identity the Hessian of $V$ in unit quaternion coordinates is $B\otimes I_3$, since the linearized imaginary part of each plaquette is the curl and the Hessian of one minus its real part is the identity in that variable. In particular $B_{ii}=6$.

Every minimizer is flat on internal plaquettes. Every edge lying along a boundary wall is identity because some retained face has just that one free edge. By path independence on the cubical complex, flat links are pure gauges, and the gauges may be taken identity on the connected boundary. The identical linear argument shows that $\ker B$ consists of gradients of vertex values vanishing on the boundary. Path independence here follows by commuting consecutive coordinate steps across squares and erasing backtracks, or by transport on increasing paths from a corner.

Choose a forest with one edge from each strictly interior vertex towards the boundary, for example in the negative first direction. Use interior gauges to make all these edges identity. Conditional on the forest variables in the product Haar integral this rotates each remaining link by fixed left and right factors, so for gauge invariant integrands the remaining links use product Haar with the same action restricted to the slice. Every $h_i$ commutes with the gauge action, including on the edges in the forest. **Conditional updates are always evaluated before restriction.** In particular no forest link has been removed from $H$.

On the slice the minimum is isolated and nondegenerate by the kernel description. Let $S$ be the inclusion of omitted-forest coordinates, padding the forest itself by zero. With angles scaled by $\sqrt\beta$, write the resulting full infinitesimal field as $X$. At fixed $R$ and $\beta\to\infty$, $X$ tends to the Gaussian with covariance $S(S^*BS)^{-1}S^*$ in each color. For clarity, in a small fixed exponential chart on the slice, $V$ is bounded below by a positive constant times the squared angles. The normalized scaled integrands after dropping the Jacobian scale are dominated by a Gaussian times a constant, and the complement costs exponentially by compactness and uniqueness. This proves convergence of every fixed moment. Consequently
$$
             \operatorname{Cov}(BX)\ \longrightarrow\ B
$$
per color. Indeed $B^{1/2}S$ spans $\operatorname{ran} B^{1/2}$ by the direct decomposition of all edges into the forest-zero slice plus interior gradients.

For any fixed real array $c$ supported on internal faces let $w=d^*c\ne0$. Fix one unit color. Transport the holonomy of each such face to a fixed boundary vertex along a fixed free path, take the imaginary component in that color, and sum with coefficients $c$. The resulting smooth function $u$ is invariant under interior gauges. Its differential at identity is $w$ in the chosen color since the path and its reverse cancel to first order. Set $v=\sqrt\beta\,u$.

On the slice, in second norm as $\beta\to\infty$ at fixed box,
$$
                    h_i v=\tfrac16 w_i (BX)_i+o(1)                         \tag{2}
$$
in that color. In a small chart the conditional field length is bounded below, so replacing the conditional mean of $u$ by its value at the conditional pole costs $O_R(1/\beta)$. This follows by Taylor expansion at the pole, vanishing mean tangent displacement by rotational symmetry and second angular moment $O(1/\beta)$ by integrating the tilted Haar density. The derivative of the maximizing pole map in angle coordinates is $-\sum_{j\ne i} B_{ij}X_j/6$, by differentiating the minimum equation using diagonal Hessian six. This is the pole for the **original free link**, including for a forest edge. Thus subtracting and scaling gives (2), with remainder $O_R((1+|X|^2)/\sqrt\beta)$ on the chart. Outside, boundedness of $u$ and exponential concentration suffice.

Summing at this fixed size gives
$$
 \|h_i v\|^2\to w_i^2/6,\qquad
 \frac{\|Hv\|^2}{D(v)}\longrightarrow\frac{\langle w,Bw\rangle}{6\|w\|^2},
 \qquad
 \frac{\sum_i E(6-s_i)|h_i v|^2}{D(v)}\longrightarrow0.                   \tag{3}
$$
For the last use the same domination and $s_i\to6$ in the chart. No Jacobian, partition function or gauge volume survives the normalized comparison.

## 2. An interior circulation and the true projection

Let $\ell=2R$, $b(k)=\sin^2(\pi k/\ell)$ on $0\le k\le\ell$, zero elsewhere. Use $c$ on $(1,2)$ faces with base $x$ given by $\prod_{\nu=1}^4 b(x_\nu-2R)$, zero on other orientations. The two nonzero components of $w$ are products with one factor replaced by a backward difference, up to sign. In particular $w$ is supported on bases in $[2R,4R]^4$, where the minimum of $q_i^2$ tends to $1/4$.

For forward difference $\partial$ and $\Delta=\partial^*\partial$, put $\delta=1-\cos(2\pi/\ell)$. Trigonometric summation gives, for $\ell\ge4$,
$$
 \|b\|^2=3\ell/8,\quad \|\partial b\|^2=\ell\delta/4,\quad
 \|\Delta b\|^2\le \ell\delta^2/2.
$$
The last follows from $-\delta\cos(2\pi k/\ell)$ in the interior and half the endpoint values. On the infinite grid $\|dw\|^2\le\sum_\nu\|\partial_\nu w\|^2$, since the Fourier multiplier of curl is exterior multiplication by $(e^{ik_\nu}-1)_\nu$ with norm at most the length of that vector. The field is supported away from the boundary. Hence
$$
                  \frac{\langle w,Bw\rangle}{6\|w\|^2}
       \le\frac{2\delta+3(2\delta/3)}6\le\frac{\pi^2}{3R^2}.              \tag{4}
$$

For each $m$ choose $\beta_m\ge m$ sufficiently large that (3) gives $\|Hv\|^2/D(v)\le4/R^2$, the last ratio at most $1/m$, and the weighted fraction for $v$ within $1/m$ of its limit. No uniform approximation in dimension is asserted. Let $f_m=1_{(0,t]}(H)v$. The projections preserve interior invariance and
$$
               D(v-f_m)\le \|Hv\|^2/t\le 4m^{-2}D(v).
$$
This proves (1) by the triangle inequality for the direct sum of residuals, also after multipliers $q_i$ or $\sqrt{6-s_i}$ of bounded norm.

For every fixed $6>b>b_0>\sqrt{18}$, $J=o(D)$ by (1). [EW227 (4)](localization227.md) gives $\|H_q f_m\|^2=o(D)$ by the window differences. Thus SC228 (1) requires
$$
          \mathcal S(f_m)\ge (1-18/b_0^2-o(1))X(f_m).
$$
This defeats a fixed strict margin for all pins with no upper restriction on the coupling relative to $m$. It does not obstruct the proposed logarithmic running, a coverage argument, or a physical transfer gap. Searches of the working handoffs and main for weak coupling, Gaussian pinned boxes, Maxwell modes and Wilson heat bath, and a literature search on weak-coupling Gaussian limits and Wilson heat bath, gave no input for the proof. No independent or formal verification.

[Finite checks](cold229.py) test the sine sums and the free-edge covariance identity, including the changed nullity if exterior faces are omitted. No large-volume extrapolation.
