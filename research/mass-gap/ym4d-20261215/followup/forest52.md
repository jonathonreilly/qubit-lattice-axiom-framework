# FC52. Noisy Wilson directions cost cycles, with a finite price at closure

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead52 with comparison52. Same-family working argument. This bounds the actual tilted information term in [HS51 (3)](static51.md) for a family of labels observing every link. A bound on how much uncertainty remains **after** observing them is still needed. The second result explains why that part can be hard even with strong information bounds.

## 1. A finite comparison

Use ordinary isotropic pure Wilson SU(2) in four dimensions at $\beta>0$, probability Haar, half trace, even spatial torus of side $n\ge4$, stationary time first. Use the actual normalized transfer, the path with two separate completions on each short edge, and any indicated occurrence $W=W_\tau$ of [HS51 §1](static51.md). The following upper bounds hold for **any** joint law of $W,Y$ and therefore at the true tilt for any period, endpoint separation and allowed projection. Given $W$ form
$$
 U_e=W_e/|W_e|,\qquad
 D_e=\sqrt{s_e}\,g_i U_e g_j^{-1}+G_e,\qquad e=(i,j).
$$
Use any unit quaternion at a zero entry. The $g_i$ are fresh independent vertex Haar rotations, hidden, the $G_e$ independent standard four-coordinate normals, all independent of the input. One gauge per observation of the whole lattice. Write $Q_u$ for the resulting channel from a fixed unit field $u$, $q_e=1-e^{-s_e}$. Fix any ordering of the unoriented edges and let $l(C)$ be the last edge of a simple cycle $C$. Then
$$
 \begin{split}
 I(D;Y)&\le I(D;W)\le\sup_{u,v}{\rm KL}(Q_u\|Q_v)\\
 &\le \mathcal B:=\sum_C 2s_{l(C)}
                       \prod_{e\in C\setminus\{l(C)\}}q_e.          \tag{1}\\
 {\rm KL}(P Q\|P' Q)&\le
 (1-p_{\rm f})\,{\rm KL}(P\|P'),\quad
 p_{\rm f}=\Pr\{\text{independent }q_e\text{ bonds give a forest}\} .
                                                                        \tag{2}
 \end{split}
$$
Here $P,P'$ can be any laws of the input field, and (2) also holds starting at $W$. All logarithms are natural. If $p_{\rm f}=1$ the output is independent of the input and the bound is zero also for infinite input divergence. For constant $s_e=s$ and $q=1-e^{-s}<1/5$,
$$
 \mathcal B\le 6 n^3\,s(5q)^3/(1-5q),\qquad
 p_{\rm f}\ge 1-3 n^3 q(5q)^3/(1-5q).                              \tag{3}
$$
Indeed the number of unoriented cycles of length $l$ is at most $n^3\,6\,5^{l-1}/(2l)$, including winding cycles. Use the union bound for (2). One can also use $p_{\rm f}\ge\prod_C(1-\prod_{e\in C}q_e)$ by positive association of decreasing events for independent bits. The latter follows by inducting on the bits and separating conditional covariance from covariance of the two decreasing conditional means.

## 2. Erasure and stopping

For one edge write $k_x$ for the Gaussian density given direction $x$, and $r=\int k_x\,d\mu(x)$ for any prior. For two inputs, Cauchy gives
$$
 \int k_x k_z/r\ \ge (\int\sqrt{k_x k_z})^2
    =\exp(-s|x-z|^2/4)\ge e^{-s}.
$$
For any square-integrable real $f$ the mean conditional variance is the integral of $(f(x)-f(z))^2/2$ against $\mu(dx)\mu(dz)$ times the left side. Thus the variance of the posterior mean contracts by $q$. Applied to a density, this contracts chi-square divergence. It also contracts relative entropy for arbitrary competing priors. For clarity, with $\mu_t=(1-t)P'+tP$ use
$$
 {\rm KL}(P\|P')=\int_0^1 \chi^2(P\|\mu_t)\frac{dt}{1-t},
$$
obtained by scalar integration against a common dominating measure. The density at $0<t<1$ is bounded. This argument needs no uniform lower bound on the Gaussian density.

Now compare two output laws, possibly already carrying **exact** transformed edges from preceding choices. At an edge to be processed, let $Z$ be all other data, including the as yet unprocessed noisy edges. The chain rule and the preceding single-edge bound, conditionally on $Z$, bound the joint divergence by
$$
 (1-q_e){\rm KL}(\text{laws of }Z)+
 q_e{\rm KL}(\text{laws of }Z,\ g_i U_e g_j^{-1}).
$$
This uses conditional independence of the observation given the transformed edge. Infinite right sides are allowed. Iterating without stopping gives (2). On a forest the exact transformed links have product Haar law for **every** input, by integration at leaves. On other graphs use data processing, including the hidden independent rotations. In particular (2) is a uniform bound even for rare components.

To bound the divergence between two fixed fields, exact revelation of one closing edge could cost infinity. Instead, whenever its endpoints are already connected by the preceding retained edges, erase this edge and pay $2s_e$. This bounds the conditional divergence by convexity for mixtures of normals whose means have distance at most $2\sqrt{s_e}$. The retained edges stay a forest, with zero final cost. All intermediate data then have positive densities relative to product Haar on the exact forest times Lebesgue on the remaining readings. Couple the decisions to independent presampled bits of probabilities $q_e$, ignoring the bit when the endpoints are connected. If a charge is paid, the edge completes a simple cycle whose other edges all had successful bits. Summation proves (1), with the mutual information assertion by convexity.

**Source check.** Polyanskiy and Wu, [arXiv:1806.04195v2 pp. 5–6](https://arxiv.org/pdf/1806.04195#page=5), (9)–(14), use the conditioned Markov chain and a less-noisy comparison for discrete hidden variables. Their Theorem 3 uses tensorization and Remark 3 compares to erasure. Abbe and Boix-Adserà, [arXiv:1806.03227 §§3.3–3.4, proof of Theorem 3.6](https://arxiv.org/pdf/1806.03227#page=14), condition on the output modulo its involution in symmetric binary synchronization. The continuous Gaussian comparison here is proved directly. The finite cost at closure matters even though the vertex group is compact.

## 3. Physical scale, conditioning and replication

* Take $a=1/m$, $L=na$, $s=\beta a/t$ for fixed $t>0$. Under $\beta=O(\log(1/a))$, $(t/L)^3\mathcal B=O(\beta^4 a/t)\to0$ uniformly in the side. This pays the information in **either** order of [BP51 §§1–2](bridge51.md), under the stipulated trajectory, including the maximum over all occurrences. For a fixed physical cube even the unscaled bound vanishes. For the distinct calibrated experiment one may choose smaller $s$ freely. At growing $L$ with bounded $n^3s^4$ the information charge stays bounded and $p_{\rm f}$ is bounded below by the product estimate. No coupling schedule has been deduced.
* There is a limitation. Let $\rho$ be the stationary input and $\rho_d$ its posterior. Entropy decomposition and (2) applied to the prior tilted by $f^2$ give
$$
 E_D\operatorname{Ent}_{\rho_D}(f^2)
       \ge p_{\rm f}\operatorname{Ent}_{\rho}(f^2).                \tag{4}
$$
The same statement holds for variance by perturbation about one. Also, writing $m_f=E_\rho f^2$, (1) and joint convexity give
$$
  \operatorname{Ent}_\rho(f^2)-E_D\operatorname{Ent}_{\rho_D}(f^2)
  =m_f\,{\rm KL}(((f^2/m_f)\rho)Q\|\rho Q)\le m_f\mathcal B
$$
when $m_f>0$. Thus a common integrated conditional inequality with $A,b$ implies one with $A,b+\mathcal B$ even on very large cubes. This is useful when $p_{\rm f}$ is small.

**Variable defect.** Suppose instead each stationary component inequality of HS51 has common $A$ but nonnegative defect $b_D$ with only $\bar b=E_{\mathcal R} b_D<\infty$ under the tilt. This refinement is due to crreview52 and couplingcritic52. Write $\Delta=\min(1,\sqrt{\mathcal B/2})$, $R$ for the tilted label law, $F=f^2/m_f$, $\nu=(F\rho)Q$. Then
$$
 c_0\operatorname{Ent}_\rho f^2
 \le 2A E_\rho|\nabla f|^2+\bar b\,m_f+
       \min\{\mathcal B m_f,(1-p_{\rm f})\operatorname{Ent}_\rho f^2\},
 \qquad c_0=\frac{e^{-\mathcal B}}{1+\Delta}.
$$
Indeed $R,\nu$ are mixtures of the same label kernels, so (1) bounds $\mathrm{KL}(Q_w\|R)$ and $\mathrm{KL}(\nu\|R)$ by $\mathcal B$. Fix $f$ first and multiply each component inequality by $g=1/\max(1,d\nu/dR)$ before integrating under $\rho Q$. Thus $g\nu\le R$, $E_R(1/g)=1+{\rm TV}(\nu,R)\le1+\Delta$, and
$$
 -\log E_{Q_w}g\le E_{Q_w}\log(1/g)
   \le {\rm KL}(Q_w\|R)+\log E_R(1/g)\le-\log c_0
$$
by Jensen and entropy duality. With $\Phi(x)=x\log x-x+1$ integrate
$$
 \operatorname{Ent}_{\rho_D} F=E_{\rho_D}\Phi(F)-\Phi(E_{\rho_D} F).
$$
The first term gives at least $c_0\operatorname{Ent}_\rho F$ by positivity. The subtracted term costs at most $\mathrm{KL}(\nu\|\rho Q)$ since $g\le1$. Apply (1), (2) and undo the normalization. This yields coefficient $c_0+p_{\rm f}-1\to1$ at fixed box on the stated schedule with no defect beyond $\bar b$, even without uniform control of the largest defect. For **constant** defect $b$, (4) alone already gives an unconditional inequality with $A/p_{\rm f}, b/p_{\rm f}$. On fixed boxes a cheap direction channel cannot explain away an arbitrarily bad original constant. Equations (1)–(4) say nothing comparable after revealing the hidden gauges.

* For $k$ independent noises on the **same** rotated field, an orthogonal transform of the observations leaves one channel of strength $ks$ and ancillary noise. The small-strength bound then costs $O(n^3 k^4s^4)$. With fresh hidden gauges each time the conditional output laws given $W$ are product, so the pairwise bound costs only $k\mathcal B$. For independent full paths the corresponding channel costs also add. If a label is copied verbatim there is no additional information. None of this supplies iid Wilson paths. A bounded scalar of magnitude at most one needs at most $\lceil1/(\delta u^2)\rceil$ independent exact draws for additive error $u$ at failure probability $\delta$ by the variance bound. Estimating a log likelihood requires its own integrability and sampling analysis.

## 4. Lower bounds on the actual tilted input and the radial failure

Use $W=W_0$, $\beta\ge1$, $0<s\le1$ uniform, with any integer-slice reweighting as in [LB51 §1](labels51.md). For large $n$,
$$
 I(W;D)\ \ge\ c n^3 s^4/\beta^2 .                                  \tag{5}
$$
For the otherwise identical Gaussian channel $\widetilde D$ with $W_e/(2\sqrt\beta)$ in place of $U_e$,
$$
 I(W;\widetilde D)\ \ge\ c n^3 s^2/\beta^2 .                         \tag{6}
$$
These are **not** lower bounds on the much smaller possible $I(Y;D)$. At $s=\beta a/t$ the normalized right side of (6) grows as $t/a$, so paying with the whole input information fails for that natural alternative even on a logarithmic trajectory.

Here are details, including the angle estimate needed near antipodal sums. Use the separated squares, private slice and additional slice in [LB51 §§2–3](labels51.md). Given the integer slices the common midpoint has independent standard noise around the scaled sum. Thus the expected number of regular squares is $\gtrsim n^3$. Condition also on that midpoint, the additional slice and the private links other than one preselected edge in each regular square. The remaining links $x$ are independent with densities proportional to $e^{k v\cdot x}$, $|v|=1$, $k\le C\beta$, by the four spatial staples, one extra slice interaction and the midpoint. The actual neighbor $x'$ is fixed.

**Angle estimate.** For unit $z$, $\theta=\arccos(z\cdot y)$ with $y=(x+x')/|x+x'|$ has density at most $C\sqrt{1+k}$ even without a lower cutoff on the sum. The initial density is bounded by $C(1+k)^{3/2}e^{-k|x-v|^2/2}$ by integration on a cap of radius $(1+k)^{-1/2}$. Write $r=y\cdot x'>0$, $w=x'+v$, so $x=2ry-x'$ and the spherical Jacobian is $8r^2$ by doubling the polar angle. On $|w|/4\le r\le |w|$, use
$$
 |2ry-w|^2=(2r-|w|)^2+2r|w|\,|y-w/|w||^2 .
$$
On each latitude the area in any ball of radius $R$ is at most $C R^2$ by the two-sphere cap formula. Integrating $r^2 e^{-k|2ry-w|^2/2}$ over the indicated region of the latitude therefore costs at most $C|w|^2/(1+k|w|^2)$. Else $|2ry-w|\ge r$ and the integrand is at most $C/(1+k)$. This proves the claim including $w=0$. The same density bound for $x$ directly uses the latitude estimate about $v$. Consequently either scalar $z\cdot y$ or $z\cdot x$ has variance at least $c/\beta^2$. Indeed an interval of width $h$ on the cosine scale has angular length at most $C\sqrt h$, so a sufficiently short interval of length $c/\beta$ about the mean carries at most half the mass.

For (5) use the real part of the oriented product of the four normalized output vectors on each selected square. Conditional on the inputs and gauges its expectation is $b_s^4$ times the real part of the corresponding $U$ product, by independent noises and conjugation invariance. Here $E[(\sqrt s\,u+G)/|\sqrt s\,u+G|]=b_s u$ for unit $u$ and $b_s\ge c\sqrt s$ by integrating the odd part of the Gaussian likelihood, using $\sinh z\ge z$ for $z\ge0$. The input square's scalar is $z\cdot y$ for a fixed unit $z$, also for reversed orientation. For (6) use instead $e^{-|\widetilde D_e|^2/2}$, with conditional expectation $\frac14 e^{-s(1+x\cdot x')/8}$ whose derivative magnitude in $x\cdot x'$ is at least $cs$. Both bounded readings have conditional laws independent of the gauge frame. Hence after the exterior conditioning the selected local input and output readings are independent across squares. The information per square is at least half the variance of the conditional mean of its bounded reading, by Pinsker. Sum and average. This lower bounds the original information because the output given $W$ uses private randomness independent of that exterior, so $I(W;D)\ge I(W;D\mid\text{exterior})$, and likewise for (6).

## 5. What would disprove the route

An independent centered sign of energy tending to zero, tagged onto a massive system and omitted by the channel, retains all its predictive information. Even if encoded in the input, (2) leaves at least the fraction $p_{\rm f}$ of its information conditional on the observation. This applies to a rare sign as well. A label price alone has no spectral consequence. The massless gas in [BP51 §3](bridge51.md) has constant positive limiting scaled pressure, so it violates the **combined** contraction and vanishing-charge estimate. Fixed positive energy signs at finite physical density pass the tail recurrence. Neither control is a Wilson measurement. The next target is a bound on the entropy retained by the actual long-arc columns from one noise level to the next, including the late and small-overlap directions. The conditional bound of HS51, simplicity and nontrivial matching remain open.

[Checks](forest52.py) · [output](FOREST52.txt). The finite examples test stopping, the power, radial leakage and the cost of a shared gauge. They do not check the infinite-dimensional or continuum steps.
