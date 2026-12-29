# LR279. Conditional redraw of the next spatial row in LD279

29 December 2026 UTC. [Finite checks](likelihood279.py). Same-family working argument on [LD279 (3)](longer279.md) and the three-row idea of [SG65](sign65.md). No external theorem on Wilson dynamics is used. This is an obstruction to a particular way of *evaluating* the likelihood. The exact quantile is still open.

## 1. Statement

Use ordinary isotropic Wilson SU(2) in dimension four, Haar probability, cost $\beta(1-\operatorname{Tr}U_p/2)$ once per positive face. Write $x,y,z$ for consecutive spatial rows on an even period $L\ge4$, periodic spatial side $s\ge8$. The law $P$ of the three rows integrates out all temporal links. In $Q$ keep the true $x$ and draw $y,z$ independently given $x$ with their respective true conditional laws. There are absolute $c,C,\beta_0>0$ such that for $\beta\ge\beta_0$, $h=1+(1/s+1/L)\log\beta$,
$$
 \int \sqrt{dP\,dQ}\le C\exp(-c s^3/h^4).                       \tag{1}
$$
In particular draw an actual adjacent pair $x,y$. To evaluate $P_L(y\mid x)$ draw $B$ trials $z_i$ each from $P(dz\mid x)$ independently of $y$ given $x$, with any dependence between trials, and average the exact densities $P(y\mid x,z_i)$. This is conditionally unbiased. For $D=s^3/h^4\to\infty$, $B\le e^{cD}$ (reducing $c$ if needed), with probability $1-O(e^{-cD})$ the average divided by the true density is at most $e^{-cD}$. Indeed the expected square root of each ratio equals (1), and the square root of the average costs at most $\sqrt B$ times this bound by subadditivity. The conclusion still holds for any finer redraw record containing $z$ admitting the indicated conditional densities by conditional Jensen on that record. The samples are independent of $y$ given $x$, a requirement on each trial separately. This excludes no adaptive sampler tilted toward the observed $y$.

## 2. Layer cost and candidate separation

Write $H$ for a plaquette half trace. A single time step has cost $U$ including temporal plaquettes and the two spatial half weights. For $V=s^3$,
$$
 E e^{U/2}=\operatorname{Tr}(T_{\beta/2}T_\beta^{L-1})/I_L(\beta)
 \le [I_L(\beta/2)/I_L(\beta)]^{1/L}\le e^{C V h}.
$$
Here $I_L(\beta)=\operatorname{Tr}T_\beta^L$, with all constant shifts included. The first bound is trace Hölder on the symmetric transfers, even $L$. For the second put $N=VL$. Fix a spanning tree in an open box obtained by deleting all wrap edges. The usual tree gauge is just a change of variables. Keep the tree links, transport every other link to the root frame by the tree, and conditional Haar remains product on the latter. Restricting each of the $3N+1$ transported links to the identity cap of radius $\beta^{-1/2}$ costs at most $C$ in action per face, so
$$
 I_L(\beta)\ge e^{-C N}\beta^{-3(3N+1)/2}.
$$
For the numerator drop all faces using wrap edges. The open edges in direction $i$ with all coordinates $k>i$ zero form the tree, taking the union over $i$. For each remaining open edge in direction $i$ choose a coordinate $k>i$ with positive base value, and keep the face between that edge and its translate back one in $k$. Drop every other face. The chosen edge can be integrated out first in order of increasing $i$, decreasing base coordinate sum at fixed $i$. The two $k$ edges occur later or belong to the tree, as does the translated edge. Thus there is one Haar face factor at most $C\beta^{-3/2}$ by the cap integral for each of $3N+1-N(3/s+1/L)$ edges. Dividing proves the asserted $h$ bound. Thus $U\le C V h$ except with probability $e^{-c V h}$, increasing $C$. We use this for finitely many layers of either of two copies sharing $x$, each marginally ordinary.

Given $x$ draw two independent continuations around the circle. Show the observer $x$, the first next row $y$, and the two second rows in random order $z^+,z^-$. Call the sign of the true successor $\sigma$. Also allow the incoming temporal links from $x$ to $y$. Given all the displayed rows their law depends only on $x,y$, by factorization over temporal crossings. Thus the observer can simulate these links exactly without knowing the sign.

Take $M=\lfloor s/4\rfloor^3\asymp V$ separated spatial unit squares of orientation 12 based at $(4i+1,4j+1,4k+1)$, indices from zero to $\lfloor s/4\rfloor-1$. No spatial plaquette touches selected links of different squares. Write $F_p(u)=\beta(1-H_p(u))$. With probability $1-Ce^{-cM}$ at least $M/2$ squares have
$$
 |F_p(z^+)-F_p(z^-)|\ge d                                           \tag{2}
$$
for an absolute $d>0$. Indeed condition on all links except a single chosen edge of each square on the true second row, keeping $x$ fixed. These edges are conditionally independent with one-link density proportional to $e^{k u\cdot v}$ on the unit quaternion sphere, $k\le6\beta$. Each $H$ is a unit scalar projection of that link. Its density is bounded by $C(1+k)$ uniformly. To see this, take the angle $\phi$ of $v$ to the projection axis and scalar coordinate $\cos\theta$. For $k\ge1$, averaging the remaining two-sphere directions bounds the density against $d\cos\theta$ in absolute value by
$$
 C k^{3/2} e^{-k(1-\cos(\phi-\theta))}
 \frac{\sin\theta}{1+k\sin\theta\sin\phi}.
$$
The normalizer is at least $c e^k k^{-3/2}$ by a cap. The angular average uses $\sinh t/t\le C e^t/(1+t)$. If $\sin\phi\ge\sin\theta/2$ the fraction is $O(k^{-1/2})$, otherwise the exponential absorbs $\sqrt k\sin\theta$. Small $k$ is bounded directly. Hence the scaled density is bounded, and $d$ can give failure probability at most $1/4$ per square. The independent bounded tail gives (2).

## 3. Transferring two derivatives

Fix the sign and condition on everything except the selected links on row $y$. This conditioning is for the proof. The squares are conditionally independent. For one of them write $u$ for its four links, using positive orientations, and $a,b$ for the outgoing and incoming spatial neighbours transported into the frame of $y$ by their respective temporal links. Thus $F_p(a)=F_p(z^\sigma)$, $b$ is available and $a$ is hidden. The conditional weight is
$$
 W(u)K(u),\qquad
 W=e^{-S},\qquad K=e^{\beta\sum_e u_e\cdot a_e},
$$
where $S$ sums the full shifted incoming and spatial costs involving the four links, each distinct face once. Other links entering $S$ are observed. Let $\chi$ be a smooth function of $S/(K_0h^2)$ for a large absolute $K_0$ equal to one up to 1, zero above 2 and valued in $[0,1]$.

On each link let $D_i$ be the three orthonormal left rotation derivatives, indexed across all links. Put $v_i=(D_i u_e)\cdot a_e$ on its link $e=e(i)$ and $f=F_p(u)$. Then
$$
 D_i K=\beta v_i K,\quad
 \tfrac12(D_iD_k+D_kD_i)K=
 [\beta^2 v_i v_k-\beta\delta_{ik}u_{e(i)}\cdot a_{e(i)}]K.
$$
This uses the quaternion anticommutator. Write $D_{ik}$ for the symmetrized second derivative. The following observable uses no outgoing links,
$$
 A=\chi f-\frac{\sum_i D_i(W\chi D_i f)}{\beta W}
 +\frac{\sum_{i,k}D_{ik}(W\chi D_{ik} f)}{2\beta^2 W}
 +\frac{\chi}{2\beta}\sum_i D_{ii}f .                               \tag{3}
$$
It satisfies $|A|\le C h^2$. Indeed on the support, $f\le 2K_0 h^2$, first derivatives of $S,f$ cost $C\sqrt\beta h$ by the face chord bound, and second through fourth derivatives cost $C\beta$. Thus first and second derivatives of $W\chi$ divided by $W$ cost $C\sqrt\beta h,C\beta h^2$ respectively.

Call a square regular when every $|a_e-b_e|\le\beta^{-2/5}$. On such squares the conditional expectation satisfies
$$
 |E(A-\chi F_p(a)\mid\mathrm{rest})|\le C\beta^{-1/5}.                \tag{4}
$$
In fact integration by parts against Haar turns (3) into the expectation of
$$
 \chi\left(f+\sum_i v_i D_i f+\tfrac12\sum_{ik}v_i v_k D_{ik}f
 +\frac1{2\beta}\sum_i(1-u_{e(i)}\cdot a_{e(i)})D_{ii}f\right).
$$
On the support, $|u_e-b_e|\le C_{K_0}h/\sqrt\beta$ so $|u_e-a_e|\le C\beta^{-2/5}$. The rotation coordinates from $u$ to $a$ differ from $v$ by $O(\beta^{-6/5})$ since the tangent projection uses the sine of the angle. Taylor expansion along the rotations therefore costs $O(\beta\beta^{-6/5})$, and the last displayed correction costs $O(\beta^{-4/5})$. The integration and Taylor steps estimate a conditional mean, not each realization.

## 4. From classification to (1)

Keep squares with $F_p(z^\pm)\le K_0 h^2$ for both signs. Write $m_p$ for their midpoint in $F_p$, and $q_p$ for the sign of their difference, plus candidate minus minus candidate, taking zero for ties. On kept squares sum
$$
 J_p=q_p(A-\chi m_p)
$$
and predict the sign of the sum. This uses only allowed data. For regular kept squares (4) gives, conditional on the rest,
$$
 E(\sigma J_p\mid\mathrm{rest})\ge
 \tfrac12|F_p(z^+)-F_p(z^-)| E(\chi\mid\mathrm{rest})-C\beta^{-1/5}.
$$
Discard and regularity flags are fixed in this conditioning. The layer bound of §2 gives, except with probability $Ce^{-cMh}$,

* $O(M/(K_0 h))$ discarded squares and $O(M/(K_0 h))$ squares with $\chi<1$,
* $O(M h\beta^{-1/5})$ irregular squares since each requires an incoming or outgoing chord of at least $\beta^{-2/5}/2$.

For the first count, $\sum S$ is bounded by the incoming plus spatial costs. For the second, use $1-u\cdot b=|u-b|^2/2$. The same $O(M/(K_0 h))$ bound holds for $\sum E(1-\chi\mid\mathrm{rest})$ outside another event of probability $Ce^{-c_{K_0}M/h^2}$ by conditional independence and the bounded tail applied to its difference from the realized sum. All bounded tails here follow by integrating twice the tilted variance bound $(\text{range})^2/4$ for the log moment generating function and optimizing.

Choose $K_0$ sufficiently large that the discard and mean cutoff losses together are at most $M/4$. All subsequent constants can depend on this fixed choice. Thus (2) gives a conditional mean of the signed sum at least $c M$ except with probability $Ce^{-c_{K_0}M/h^2}$. Irregular squares cost at most $C M h^3\beta^{-1/5}=o(M)$ even using the absolute bound. Conditional bounded tails at range $C h^2$ now give error at most $Ce^{-cM/h^4}$ for either sign. The exceptional-event transfer above is unconditional. No independence after imposing a layer bound is assumed.

Let $p_z(y)$ denote the true conditional density at fixed $x,z$, and $p(y)=E_{z|x}p_z(y)$. The affinity of the two hypotheses equals
$$
 H_{+-}=E_x\int (E_{z|x}\sqrt{p_z(y)})^2dy.
$$
Incoming simulation does not change it. Splitting by decision and applying Cauchy gives $H_{+-}\le 2\sqrt{\text{maximum error}}$. Another Cauchy against $\sqrt{p(y)}$ gives $(\int\sqrt{dP\,dQ})^2\le H_{+-}$. This proves (1).

## 5. Scope

At $s=2j$, $L=4j$, $j/m\to A_0>0$ and $\beta\sim11\log m/(3\pi^2)$ on [UV235](outside235.md), (1) forces an exponential cost in $m^3$ for this independent redraw average even with exact three-row conditionals. Using such averages on both directions in [LD279 (3)](longer279.md) with the partition and transfer exact underestimates $X$ by at least $c jD$ with high probability. In fact the perturbed statistic is negative with probability tending to one independently of any physical gap input. By [LD279 (1)](longer279.md), $E X_+\le 4G_j/3$. Here $G_j\le G_2\le C V\log\beta$, since $I_2\le1$ and the constant trial in $T$ costs at most $C V\log\beta$ in the negative logarithm by the raw single-step identity caps. Markov thus gives $P(X\ge c j D)=O((\log\beta)/j)$ as $h$ stays bounded. Adding an independent hidden bit as in LD279, using the *exact* bit contribution, still gives negative perturbed values with high probability by additivity and the bit's $O(1)$ positive-part expectation. The true heat with that bit is at least $2-o(1)$. At $\beta=0$ the ratio is identically one. The obstruction addresses adjacent microscopic correlations, without deciding any low energy. It does not disprove the exact quantile, supply it, bound cost for other algorithms or decide the physical gap. The hidden slow bit, massive and massless comparisons, all-waits implication via OR263, and separate construction requirements of LD279 are unchanged.

## 6. A matching upper for this experiment

At bounded $h$ the exponential order in (1) is also sufficient for accuracy with **independent** conditional trials. More precisely for some absolute $c,C>0$, $B\ge\exp(C V h)$ independent $z_i$ given $x$, independent also of $y$ there, give relative error at most $e^{-c V h}$ except on a set of probability at most $C e^{-c V h}$. The pair and trials are both included in the probability. This assumes exact densities given the two neighbors and exact draws. Also
$$
        c V/h^4-O(1)\le I_P(y;z\mid x)\le C V(1+\log h).              \tag{5}
$$
Thus at the stated physical aspect the ordinary three rows retain order $s^3$ nats of conditional information. This concerns consecutive rows, not opposite rows.

**Proof.** Set the two successive crossing layers to identity by transporting the next two rows into the frame of $x$, obtaining $Y,Z$. In the integral change the vertex frames at these rows only, with frames the temporal links and their successive products. The two frame arrays have independent product Haar law and are independent of $x,Y,Z$ after the remaining temporal links are integrated. Indeed the action is invariant, Haar is preserved on all other links at fixed frames, and the map from the two temporal arrays to their cumulative products preserves product Haar. The next crossing outside these two is integrated without a constraint. Thus applying independent Haar vertex gauges to $Y,Z$ recovers the original rows while fixing $x$. This channel sends both the framed joint law $\widetilde P$ and its conditional product $\widetilde Q$ to $P,Q$ respectively.

Let $n=3V$ and use row Haar densities. The framed density $p_1(Y\mid x,Z)$ is bounded by $(C\beta^{3/2})^n$. Given all other links of $Y$, each link has the one-link form of §2 with concentration at most $6\beta$, hence supremum $C\beta^{3/2}$ by the cap bound. The remaining path depends only on $x,Z$. Integrate the single-link conditional over unobserved links to bound each successive factor in the chain rule. Compare with the probability density
$$
 r(Y\mid x)=a_\beta^{-n}\exp(-U_0),\qquad
 U_0=\beta\sum_e(1-x_e\cdot Y_e),\qquad a_\beta\le C\beta^{-3/2},
$$
where $a_\beta$ is the one-link cap integral. Then $\log(p_1/r)\le C V+U_0$. Section 2 bounds $U_0$ by $CVh$ outside probability $Ce^{-cVh}$ under $\widetilde P$. With $p_0(Y\mid x)$ the actual framed marginal, the event $p_0<e^{-Vh}r$ has probability at most $e^{-Vh}$. Consequently $\widetilde P(A)\le e^{C Vh}\widetilde Q(A)+Ce^{-cVh}$ for every event, also after applying the channel. Take $A=\{p_z(y)/p(y)>2e^{CVh}\}$ to get $P(A)\le 2Ce^{-cVh}$. The information lower follows by Jensen on (1). For the upper, data processing bounds it by $E_{\widetilde P}\log(p_1/p_0)$. Replacing $p_0$ by the analogous reference $r$ at coupling $\beta/h$ increases this expectation by a nonnegative divergence. The pointwise bound becomes $CV+n(3/2)\log h+U_0/h$, with $E U_0\le CVh$ by the exponential layer estimate.

For clarity let $R_i=p_{z_i}(y)/p(y)$ and $K=2e^{CVh}$. Under trial sampling, conditional on $x,y$, $E R_i=1$. Dropping the terms $R_i>K$ costs $P(A)$ in *unconditional* mean by changing measure. This bounds both the expected lost empirical average and its expected conditional mean. The truncated empirical average has conditional variance at most $K/B$ since each truncated square costs at most $K R_i$. Markov on the two lost terms and Chebyshev on the truncated average prove the claim after enlarging the exponent for $B$ and reducing $c$. No upper cost for a shared collection of identical $z_i$ follows.

At UV235 the two directions can therefore be evaluated to $o(1/j)$ relative precision with $\exp(C s^3)$ such ideal trials. The constants in the exponents are not identified. This is not an efficient estimator and does not supply the partition. [The checks](likelihood279.py) include the adjoint and affinity orientations. A preliminary single-link test counted the diagonal Hessian three times. Contracting $\sum_{i,k}D_{ik}D_{ik}f$ for $f=1-\operatorname{Re}u$ gives $-3\operatorname{Re}u$, as in the corrected Haar-moment check. Default-branch and open-PR searches for Wilson likelihood heat and Wilson likelihood gave no matching estimate.

**Decision.** Retire independent redraws with subexponential sample count at this microscopic cut. Keep the exact LD279 comparison and seek an analytic estimate with the observed row already included in the proposal, or a cancellation of the two extensive terms before any sampling. An exponentially small likelihood on independently paired rows concerns short distances. It gives no physical spectral exclusion.
