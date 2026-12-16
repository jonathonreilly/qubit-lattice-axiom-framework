# PB36. Local heat-bath gaps after exterior updates

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, novel36. Working proof, same family. We test a route to the **whole** Wilson transfer edge through [KT28](kinetic28.md). The local estimate may fail on exceptional boundary conditions. The allowed exceptions depend on how the exterior moves under its own heat bath. Section 4 proves a quantitative obstruction on growing Wilson boxes, using [WS36](strip36.md).

## 1. A finite criterion and its converse test

Take the ordinary isotropic SU(2) Wilson law $\mu$ on a periodic four-torus, each period at least $2\ell+2$, $\ell\ge5$, with no pins. All operator norms and inner products here use $L^2(\mu)$. Let $Q_e=I-\mathbb E[\cdot\mid U_{\ne e}]$, $H=\sum_e Q_e$, one clock per link. Its kernel consists of constants by equivalence to product Haar at fixed cutoff. Define $X_z$ to be all positive links with **base** in $z+\{0,\ldots,\ell-1\}^4$, independent of whether the head also lies there. Let $\gamma_z$ be the ordinary conditional Poincaré gap of $\sum_{e\in X_z}Q_e$ on the interior variables given the exterior. This measurable number depends only on the exterior collar, since the conditional Wilson density involves only touching plaquettes. One can take the infimum of the conditional Rayleigh quotient over a countable uniformly dense algebra of continuous tests of the interior variables, omitting constants.

For $s=\ell-2$, $\alpha=\pi/(s+1)$, set
$$
 w_z(e)=\prod_{\nu=1}^4 \sin(\alpha i_\nu),\qquad i=\operatorname{base}(e)-z\in\{1,\ldots,s\}^4
$$
and zero elsewhere. Use
$$
 S_1=\cot^4(\alpha/2),\qquad S_2=((s+1)/2)^4,\qquad
 A_\ell=\frac{S_1^2}{\ell^4 S_2},\qquad
 \kappa_\ell=3(1-\cos\alpha)(5+\cos\alpha).
$$
Thus $S_j=\sum_z w_z(e)^j$, $A_\ell\to(8/\pi^2)^4$ and $\ell^2\kappa_\ell\to9\pi^2$.

For each patch allow a Markov operation $K_z$ updating only exterior links, preserving $\mu$, with cost $\tau\ge0$ in the sense that for every $v$
$$
 \int |v(y)-v(x)|^2 d\mu(x)K_z(x,dy)
 \le\tau\sum_{j\notin X_z}\|Q_j v\|^2 .                           \tag{1}
$$
The true exterior dynamics $\exp(-t\sum_{j\notin X_z}Q_j)$ costs $\tau=2t$ by spectral calculus. Joint conditional resampling of any exterior set of links with no two in a plaquette costs 2 by the commuting projection inequality $I-\prod(I-Q_j)\le\sum Q_j$. The identity costs zero.

Take any nonconstant $f$, set $D=\langle f,Hf\rangle$, $\eta=\|Hf\|^2/D$. Draw $(e,z,x)$ with law
$$
 \frac{w_z(e)|Q_e f(x)|^2}{S_1D}\,d\mu(x)
$$
using counting measure on $e,z$, and then $y$ by $K_z(x,dy)$. Denote this probability by $\mathbb P_f$. For any $g>0$ let $h=\mathbb P_f(\gamma_z(x)\ge g)$ and $p_f=\mathbb P_f(\gamma_z(y)\ge g)$. Then
$$
 \boxed{\quad A_\ell g h^2\le\eta+\kappa_\ell,\qquad
 |\sqrt{p_f}-\sqrt h|^2\le\tau(\eta+\kappa_\ell-A_\ell g h^2).\quad}       \tag{2}
$$
The sampling weights are **energy densities**. Mere rarity under $\mu$ need not give rarity with these weights.

In particular suppose for every $e$ and almost every $x$
$$
 S_1^{-1}\sum_z w_z(e)K_z1_{\{\gamma_z\ge g\}}(x)\ge p>0.           \tag{3}
$$
Then for every $0<b<p$ the gap of $H$ is at least
$$
 \min\{A_\ell g b^2,\;(\sqrt p-\sqrt b)^2/\tau\}-\kappa_\ell,       \tag{4}
$$
where division by zero here gives infinity. Indeed $p_f\ge p$ for every $f$, and (2) gives the bound on $\eta$ according as $h\ge b$ or $h<b$. A uniform positive bound on $\eta$ excludes spectrum between zero and that bound by the spectral theorem.

## 2. Proof of (2)

Write $W_z=\sum_e w_z(e)Q_e$, $c_{ej}=\sum_z w_z(e)w_z(j)/S_2$. Expand squares and retain the unused commuting terms. With ordered distinct noncofacial pairs in the last sum,
$$
 \frac{\sum_z\|W_z f\|^2}{S_2 D}
 +\underbrace{\frac1D\sum_{e,j\ \mathrm{noncofacial}}
       (1-c_{ej})\|Q_j Q_e f\|^2}_{q}
 \le \eta+\kappa_\ell .                                           \tag{5}
$$
Indeed links sharing no plaquette are conditionally independent given the rest, hence their projections commute. For cofacial pairs use $|\operatorname{Re}\langle Q_e f,Q_j f\rangle|\le(\|Q_e f\|^2+\|Q_j f\|^2)/2$. For each fixed link and each of three transverse axes the six partners have base displacements with respectively zero, one and two nonzero unit coordinates in counts $1,4,1$. The correlation for one shift is $\cos\alpha$ by the Dirichlet sine eigenvector, and products multiply. This gives exactly the cost $\kappa_\ell$.

For the first term in (5) subtract the conditional mean of $f$ on $X_z$. On $\gamma_z\ge g$ the conditional variance is bounded by the conditional sum of the squared link defects divided by $g$. Hence
$$
 h S_1 D=\sum_z\langle 1_{\{\gamma_z\ge g\}} f,W_z f\rangle
 \le\left(\frac{\ell^4 D}{g}\sum_z\|W_z f\|^2\right)^{1/2}.        \tag{6}
$$
Each link belongs to exactly $\ell^4$ patches. The event is exterior measurable, so conditional centering and the equality are exact.

We need the following geometric inequality to pay for the exterior motion,
$$
 \frac1{S_1}\sum_z w_z(e)1_{\{j\notin X_z\}}\le1-c_{ej}.            \tag{7}
$$
It suffices to replace $X_z$ here by the smaller support cube of the weight. In one dimension, for shortest displacement $0\le d\le s$, with $x=d\alpha$, the mass lost on shifting the support and the normalized autocorrelation are respectively
$$
 b_d=\tfrac12(1-\cos x+\tan(\alpha/2)\sin x),\qquad
 c_d=(1-d/(s+1))\cos x+\frac{\cot\alpha}{s+1}\sin x .
$$
These follow by summing sines and products of sines. For $d=0$ the assertion $1-b_d\ge c_d$ is equality, and for $d\ge s$ the supports have no overlap. Otherwise it is equivalent to
$$
 r(x)=\frac{1/2+(x/\pi-1/2)\cos x}{\sin x}
       \ge \tfrac12\tan(\alpha/2)+\frac{\cot\alpha}{s+1}=r(\alpha).
$$
The function is symmetric about $\pi/2$ and increasing up to that point. Indeed the numerator of $r'(x)$ over $\sin^2 x$ is $\sin x\cos x/\pi+1/2-x/\pi-\cos x/2$, zero at both endpoints of $[0,\pi/2]$, with derivative $\sin x(1/2-2\sin x/\pi)$ changing sign once from positive to negative. Multiply the retained fractions in four dimensions to prove (7).

To compare probabilities, in $L^2(w_z(e)\,d\mu(x)K_z(x,dy)/(S_1 D))$ including the sums over $e,z$, multiply the indicator of $\gamma_z(y)\ge g$ first by $Q_e f(x)$, then by $Q_e f(y)$. The norms are $\sqrt{p_f},\sqrt h$ by stationarity. The squared norm of their difference is at most $\tau q$ by (1) and (7). Indeed every exterior link is noncofacial with a positively weighted link because of the one-layer margin. Combining (5) and (6) proves (2). The identical difference bound applies to **any** event in place of the gap event with right side $\tau q$.

## 3. Which exceptions can be removed, and the physical consequence

For example take a face of the exterior collar, with two-dimensional tangential grid of side $\ell$ and a set of $k\gtrsim\ell^2$ separated tangential squares there. Refresh one exterior link of each square, with the selected links pairwise noncofacial. Given the other links the updated square holonomies are independent on the unit sphere $S^3$, each with density proportional to $\exp(r m\cdot u)$ with $0\le r\le6\beta$ for a unit pole $m$. Their densities are bounded by $C(1+\beta)^{3/2}$ by integration on a cap of radius $(1+r)^{-1/2}$. Thus for a sufficiently small absolute $d>0$ the probability that a given holonomy lies within chord $d/\sqrt{1+\beta}$ of either center element is at most $1/8$. The probability that at least half do so is at most $2^k8^{-k/2}$ from **every** starting configuration. This explicit near-flat boundary event has probability at most
$$
 \left(2^{-k/4}+\sqrt{2(\eta+\kappa_\ell)}\right)^2
$$
even under the initial energy weights in (2). This uses the arbitrary-event version of the difference bound. It addresses a class of exceptional conditions motivated by [SC35](contraction35.md). The two pinned interior planes there are a different geometry. The calculation makes no assertion that near-flat boundaries exhaust the low-gap cases.

For a concrete physical target take $\ell\sim B/a$ for fixed $B>0$, $na\to\infty$, and require (3) for all sufficiently long temporal periods at a given spatial cutoff, with
$$
 g=1024/\ell^2,\quad p=3/4,\quad \tau\le10^{-4}\ell^2 .
$$
Using $b=1/2$ in (4) gives a lower bound $c/\ell^2$ with $c>0$ at large $\ell$ since $256(8/\pi^2)^4>9\pi^2$ and $10^4(\sqrt{3/4}-\sqrt{1/2})^2>9\pi^2$. This would pass to the true stationary cylinder at fixed spatial cutoff for every local-in-time test by Perron convergence, first for bounded continuous cylinders and then by approximation. Only the defects in its support enter and the conditional single-link kernels are local. [KT28 §§3–4](kinetic28.md) would give a lower transfer edge in physical units throughout the invariant vacuum complement. Explicitly, a centered unit vector with transfer spectrum above $e^{-aE}$ gives, through (5) there at $m=\lceil1/a\rceil$, a centered stationary test of norm squared at least $e^{-E}-o(1)$ and energy at most $11664 a^2 E$. Taking sufficiently small fixed $E>0$ contradicts the lower bound. This would control each fixed physical interval after any wait and would pass to matched centered limits. The local gap premise is open. Neither construction nor matching follows.

## 4. A Wilson obstruction on smaller scales

The small-box test is substantive even allowing the exterior updates. Let $\beta,\ell\to\infty$ with
$$
 \ell^{3/2}\log^2(2\ell)=o(\beta).
$$
Take all four periods $n=4\ell$ for the moment. For a growing time average use instead a temporal period $u$ specified below, keeping the three spatial periods $n$. There is a sequence of centered gauge-invariant unit tests $f$ on those tori with $\eta=o(\ell^{-2})$. Consequently, for the **same** initial energy distribution for every admissible exterior update of cost $\tau=o(\ell^2)$, and each constant $G>0$,
$$
 \limsup \mathbb P_f(\gamma_z(y)\ge G/\ell^2)
 \le\sqrt{\frac{9\pi^2}{(8/\pi^2)^4 G}} .                          \tag{8}
$$
For instance the right hand side is below $0.45$ at $G=1024$. Hence the numerical target in §3 with subdiffusive update cost cannot hold at these smaller sizes, even if every refresh set and the operation itself may depend on the patch. This conclusion concerns the stated finite-size test. It does not force a slow state at physical scale.

Here are details establishing $\eta$, without assuming a slow stochastic eigenfunction. Use the winding average $F$ of [WS36 §3](strip36.md), with $h=\min(n,\lfloor\sqrt{\beta/n}/L_n\rfloor)$. Write $d=n/(\beta h^2)+(nL_n/\beta)^2$. The hypotheses give $d=o(1/n)$ and $hn/\beta=o(1)$. On the ordinary torus of arbitrary $u\ge4$, $\mathbb EF^2\ge1/8$ eventually and $\mathbb E(F_1-F_0)^2\le C d$ by the finite-circle proof of (7),(9) in WS36. The spectral pairing there in the temporal direction gives $\mathbb E(F_k-F_0)^2\le C k d$ for $1\le k<u$. Choose $u=\lfloor c_0/d\rfloor$ with sufficiently small absolute $c_0>0$. Thus $u\gg n$ and $A=u^{-1}\sum_{i=0}^{u-1} F_i$ is centered with $\|A\|^2\ge1/16$.

Only $un h^2$ links enter $A$. For one such link use as a trial predictor the other three sides of an adjoining square in its place, oriented to give the same endpoints. The change in its fundamental normalized trace is bounded by the square chord. The elementary square second moment is at most $C/\beta$ by WS36 §2 read across that square. Therefore
$$
 \langle A,H A\rangle\le C u n h^2/(\beta u^2 h^4)
 \le C' d^2 .
$$
By the spectral theorem $A$ has nonzero projection onto $(0,C''d^2]$ for a sufficiently large absolute $C''$, since $A$ is centered and the kernel consists of constants. Normalize that projection to get $f$. Gauge transformations and the flat flip commute with $H$. Equation (8) now follows from (2). In fact for the concrete $\tau\le10^{-4}\ell^2$ one still gets a bound below $3/4$ on $p_f$, using $\sqrt{p_f}\le\sqrt h+\sqrt{\tau(\eta+\kappa_\ell)}$. For a criterion that requires arbitrarily long time periods at a fixed spatial cutoff, one may instead take $A$ on a consecutive window of $\lfloor c_0/d\rfloor$ times in any larger period. The same estimates apply verbatim, including when the period is arbitrarily large.

As a massless control take the real Gaussian field on this link index set with independent orientations and precision $\mu_0^2 I+\Delta_+$ on each, $\Delta_+$ the positive nearest-neighbor lattice Laplacian. For $\mu_0>0$ the full sum of coordinates in one orientation is an $H$ eigenfunction of eigenvalue $\mu_0^2/(8+\mu_0^2)$ by its conditional mean. On a patch the centered Dirichlet product sine in that orientation, used as coefficients of a linear test, gives $\gamma_z\le(\mu_0^2+8(1-\cos(\pi/(\ell+1))))/(8+\mu_0^2)$ for **every** pinning. For $\mu_0\ell\to0$ the numerical local hypothesis fails even after arbitrary updates. This is a separate model testing the scale of the premise.

## Sources and remaining test

The operator squaring follows the program of Stefan Knabe and the weighted translation method of Marius Lemm and David Xiang, [Theorem 2.2 and §§3.3–3.5](https://arxiv.org/pdf/2112.07756#page=3). Their Euclidean theorem assumes frustration-free nearest-neighbor projectors on a periodic spin lattice and uses an open subsystem gap. Their proof expands weighted squares and uses Jensen on a translation eigenstate. Here (6) uses an exterior-dependent event and sums centered Cauchy inequalities. Kshiti Sneh Rai, Ilya Kull, Patrick Emonts, Jordi Tura, Norbert Schuch and Flavio Baccari, [§2.1, equations (4)–(6)](https://arxiv.org/pdf/2411.03680#page=3), drop distant positive products for a local certificate on spin chains. In (5) those products control resampling, which is why the boundary need not be uniformly good. Neither spin theorem is assumed for the continuous Wilson law. Main and open-PR searches for Knabe, finite-size criterion and rare boundary located no corresponding application. The local controls in KT28 and SC35 were read at branch b5ecd6c. [Finite check](patch36.py) tests the sine inequality and the omitted commuting terms. The remaining obligation is a conditional Wilson lower bound at physical $\ell$ on exteriors satisfying (3), particularly ordinary configurations with slow singlet variations. Same-family only, no independent or formal check.
