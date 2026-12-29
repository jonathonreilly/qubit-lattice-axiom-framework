# AF272. Angular loss at the critical precision on the ordinary Wilson circle

In the [CW272](window272.md) regime, for **every fixed** $K$ and $0\le t\le K V^{-1/4}$, the angular contribution $I(D_t;E_\beta\mid (|D_{t,e}|)_e)$ is $o(1)$ as $\beta\to\infty$. This uses the spatial action absent from the [ZC272](center272.md) restricted control. The radial contribution is still required. Working argument, no independent verification.

Given a first crossing signal $v=X+U$, independently randomize its vertex gauges as permitted even given the other display. Write $r$ for the first radii, $y$ for the unit directions. Relative to independent uniform directions the angular density is
$$
 F_v(r,y)=E_g\prod_e
 \frac{\exp(\sqrt t r_e y_e\cdot(gv)_e)}
 {\int\exp(\sqrt t r_e y'\cdot(gv)_e)\,dy'} .
$$
Use the **same radii** in the reference $F_w$ with $w_e=2$ the constant real quaternion. Integrate squared differences against independent directions and the actual product radii law given $v$. For each of $F_v^2,F_vF_w,F_w^2$ take independent gauge families. After integrating one edge its factor is $1+u_e$, $|u_e|\le Ct$, centered under either free endpoint gauge. Indeed each normalized directional likelihood minus one has second norm $O(\sqrt t)$ under the radius and uniform direction by the exponential mean-value bound and uniform Gaussian radial tails. The same bound for its derivative in the input follows by differentiating the normalized likelihood, uniformly on the ball of radius two. Thus $u_e$ is Lipschitz with constant $Ct$ in either vector, keeping the integration law fixed.

Expand as in [DC271 §4](critic271.md). Only components of size at least four survive, and all terms containing a component of size at least five cost at most $CVt^5 e^{CVt^4}$ absolutely by distinguishing that component in the exponential series. Every four-edge component is a square. On that square alone gauge-transform $X$ to identity on three edges. The fourth differs from identity by the plaquette chord. Thus the sum of distances from $v$ to $w$ there is bounded by
$D_p=2|1-X_p|+\sum_{e\in p}|X_e-U_e|$.
Independent Haar changes of variables in each family justify this comparison independently on disjoint components. The integrated component product differs from the reference product by at most $Ct^4 D_p$ by telescoping. Distinguish a changed square and sum the others. Hence the mean squared difference is bounded by
$$
 C e^{CVt^4}(Vt^5+t^4\sum_p E D_p)=o(1).
$$
Indeed [PC272 (3)](critique272.md) at zero precision, with axes exchanged also for spatial squares, gives $E D_p=O(\beta^{-1/2})$. Both second moments are bounded by $e^{CVt^4}$. The [FP272 geometry checks](fold272.py) and [ZC272 controls](center272.py) cover only geometry and sign comparisons.

Under the joint law of radii and opposite display times independent uniform directions, the conditional density given both and that given radii alone are therefore both $o(1)$ in second norm from the same $F_w$ by conditional Jensen. Their integrals of $x\log x$ differ by $o(1)$ by uniform integrability from bounded second moments and continuity. The difference is the desired conditional information. This proof leaves growing $K$ beyond the exponential budget and the full radial signal open. Test the conditional radial means through this scale before enlarging the window.
