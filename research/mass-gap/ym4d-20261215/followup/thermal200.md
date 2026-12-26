# TA200. Thermal activation after removing an affine log heat

26 December 2026 UTC. Working argument on the supplied isotropic pure four-dimensional Wilson SU(2) model with probability Haar and action $\beta\sum_p(1-\operatorname{Tr} U_p/2)$. No empirical input. The finite comparison uses the actual normalized transfer. The passage to an edge requires a locality estimate and a total thermal match.

[QC35 (2)–(4)](coding35.md) starts its code on a pure vacuum. Here the starting state is the whole Gibbs mixture on the tested circle. Its entropy and energy are credited before the first insertion. This removes **every affine function** of the period, including a large slope due to thermally dominant states away from the Perron energy. One cannot simply subtract that slope from [RR197 (1)](ratio197.md).

## 1. Finite bound

Use inverse lattice spacing $m$, even spatial side $s$, $L=s/m$ and the positive transfer $R$ with both spatial half weights, time links integrated and its Perron value divided out. Work on its support. Write
$$
 H=-m\log R,\qquad G(t)=\log\operatorname{Tr} e^{-tH},\qquad
 \rho_t=e^{-tH-G(t)}.
$$
The physical lengths $T<\tau$ have positive integral mesh lengths, large enough for finite heat and energy moments at and near all powers used below. For example $mT>4$ suffices by Hilbert–Schmidt compactness. Let
$$
 J=G(T)-G(\tau)-(\tau-T)\operatorname{Tr}\rho_\tau H,
 \quad K=G(T)+G(2\tau-T)-2G(\tau).
$$
Then $0\le J=D(\rho_\tau\Vert\rho_T)\le K$ by convexity. $J$ is also the **one-sided** integral $\int_T^\tau (v-T)\operatorname{Var}_{\rho_v} H\,dv$. No vacuum trace estimate is required in this identity.

Use finitely many ordered unitaries $U_i$ preserving the energy domain with bounded commutators with $H$, and effects $0\le Q_i\le1$. Start $\sigma_0=\rho_\tau$ and use independent bits with probability $p$ of activation,
$$
 \sigma_i=(1-p)\sigma_{i-1}+pU_i\sigma_{i-1}U_i^*,\quad
 F_i=\operatorname{Tr}\sigma_{i-1}Q_i,\quad
 A_i=\operatorname{Tr}\sigma_{i-1}U_i^* Q_iU_i,\quad
 C_i=U_i^*[H,U_i].
$$
For $0<p<1$,
$$
 \boxed{\quad J\ge p\sum_i \left[
 A_i\log\frac{1}{F_i+p}-\log2
 -T\operatorname{Tr}\sigma_{i-1}C_i\right].\quad}                  \tag{1}
$$
Indeed the entropy increment is the mean relative entropy of the two children against their mixture. Testing $Q_i$ gives at least the binary mutual information by measurement monotonicity as in QC35 §2. Retain only the occupied child and bound its binary entropy by $\log 2$. All entropies are finite by the Gibbs bound and finite energy, and mixtures increase the mean energy by exactly $p\operatorname{Tr}\sigma_{i-1}C_i$. Sum, keeping $D(\sigma_n\Vert\rho_T)\ge0$. Equivalently use the finite-support proof of measurement monotonicity on increasing spectral truncations of the initial state, normalized, with its finitely many unitary images. The right side converges by boundedness, and the initial Gibbs energy and entropy converge by the heat moment condition. Tests are taken immediately after their respective steps in separate runs. No joint measurement assumption enters.

## 2. Actual frequency filters

Take self-adjoint gauge-invariant row multipliers $M_i$, $\|M_i\|\le1$, translated from one bounded mark. More generally use any translated bounded self-adjoint operators on the support. Write $P_d$ for the energy projections at finite cutoff. Fix $0<e<E$, a smooth function $\chi$ compactly supported inside $(e,E)$ and use
$$
 B_i=\sum_{d,d'}\chi(d'-d)P_{d'}M_iP_d,\qquad
 w=\operatorname{Tr}\rho_\tau B_i^*B_i .
$$
Interpret the sum by the absolutely integrable time filter of QC35 §3. Its norm and that of $[H,B_i]$ are bounded uniformly by the Fourier integral norms for $\chi$ and $x\chi(x)$. Set
$$
 U_i=e^{i\theta(B_i+B_i^*)},\qquad
 Q_i=B_i(B_i^*B_i+\varepsilon I)^{-1}B_i^*.
$$
With $\langle\cdot\rangle=\operatorname{Tr}\rho_\tau(\cdot)$,
$$
 \begin{aligned}
 \langle Q_i\rangle &\le \varepsilon^{-1}e^{-\tau e}w,\\
 \langle U_i^*Q_iU_i\rangle &\ge \theta^2(w-\varepsilon)-O(\theta^3)-O_\varepsilon(e^{-\tau e/2}),\\
 \langle C_i\rangle &\le \theta^2 E w+O(\theta^3).
 \end{aligned}                                                       \tag{2}
$$
In the first line exchange input and output weights in $\langle B_iB_i^*\rangle$. For the second use the Hilbert–Schmidt norm of $Q_i^{1/2}U_i\rho_\tau^{1/2}$. The identity and $B_i^*$ terms have exponentially small norm and the remainder has norm $O(\theta^2)$. The squared norm of $Q_i^{1/2}B_i\rho_\tau^{1/2}$ is at least $w-\varepsilon$ by the scalar spectral inequality $x^2/(x+\varepsilon)\ge x-\varepsilon$. For the third expand the bounded commutator integral for $U_i^*[H,U_i]$. The linear trace is zero by stationarity. The quadratic coefficient is the average over input energies of the squared matrix entries of $B_i+B_i^*$ times output minus input energy. The downward part is nonpositive and the upward part costs at most $Ew$. Boundedness of $B_i+B_i^*$ and its first commutator controls all further terms. In particular the error does not contain the mean extensive energy.

The remaining locality cost may use **actual expectations on the evolving mixture**. For fixed $\theta,\varepsilon$ suffice with
$$
 \max_i \sum_{j<i}\max_{D\in\{Q_i,U_i^*Q_iU_i,C_i\}}
  |\operatorname{Tr}\sigma_{j-1}(U_j^*DU_j-D)|\le L^{o(1)}.           \tag{3}
$$
Then each of the three actual inputs to (1) differs from (2) by at most $pL^{o(1)}$, by telescoping. Operator norm summability of the corresponding commutators suffices. For example mutual real-time commutation of translated $M_i$ on $|u|<\operatorname{dist}(i,j)-c$ in physical units on a separated grid gives (3). The double integrals of the two time filters outside that region are rapidly decreasing in separation, also with the derivative filter. Use the product, exponential and inverse commutator rules as in QC35 §4. Exact real-time commutation **is not assumed to hold for the lattice logarithm**. The dense-domain vacuum bounds of [SS136 (4)](match136.md) do not give (3) on the growing thermal preparation.

## 3. What a strict saving would imply

Take $m,L\to\infty$, $T/\log L\to C>0$, $\tau/T\to b>1$, and $n=L^{3+o(1)}$ translates. Suppose on a common sequence
$$
                 J\le L^{\delta+o(1)},\qquad 0\le\delta<3 .          \tag{4}
$$
The same upper on $K$ suffices. Take any $E<\alpha<\min(be,(3-\delta)/C)$, use $p=\exp(-\alpha T)$ and require (3) for these choices at each sufficiently small fixed $\varepsilon,\theta>0$. Then $w\to0$. Indeed along a subsequence $w\ge c>0$, (2)–(3) give $\log(1/(F_i+p))\ge \alpha T-o(T)$ uniformly. Choose first $\varepsilon$ then $\theta$ so that $\alpha A_i-\operatorname{Tr}\sigma_{i-1} C_i$ is bounded below by a positive constant. Equation (1) forces $J\gtrsim nT e^{-\alpha T}$, contradicting (4). The parameters can depend on a fixed putative overlap, however small.

For row multipliers the ordinary circle two-point function at fixed positive time $v$ is $\operatorname{Tr}(e^{-(\tau-v)H} M_i e^{-vH} M_i)/e^{G(\tau)}$ at mesh times. Its upward energy-difference measure is $\sum_{d' >d}e^{-\tau d-G(\tau)}\|P_{d'} M_i P_d\|_{HS}^2\delta_{d'-d}$. Downward differences contribute the reflected exponential $e^{-(\tau-v)(d'-d)}$ against that measure. On compact subsets away from zero this term vanishes and its mass in any limit is supported at zero, since on $[0,\eta]$ its variation between fixed times is at most $O(\eta)$ and total mass is bounded. Thus if the ordinary fixed-time returns match finite positive Laplace laws, their measures on $(0,\infty)$ are the limits there of these upward measures. To see this take weak subsequences on $[0,\infty]$ and use uniqueness of the Laplace transform, dropping infinity for positive times. Mesh rounding is harmless by uniform convergence of the exponentials away from time zero.

Every point of $(0,(3-\delta)/C)$ lies in such a narrow interval. With the match and (3) for all needed filters and a total family, there is no spectrum there. Independently proving vacuum simplicity on that same construction would then give
$$
 \Vert e^{-(u+h)H_{\rm lim}}v\Vert\le
 e^{-(3-\delta)h/C}\Vert e^{-uH_{\rm lim}}v\Vert
 \quad(v\perp\Omega,\ u\ge0,\ h>0).
$$
This takes the matching limit at fixed times first. A row algebra need not be total on the intended continuum space. For other bounded operators one must establish their thermal spectral identification too.

## 4. Adverse tests and decision

* On the massless power control take $m^{2+\epsilon}\le\beta\le m^5$, $\log L\to\infty$ at most a fixed power of $\log m$. Use [AX158i (1)](extend158i.md) as extended by [SQ160i §5](pressure160i.md), with its chart and pressure hypotheses. At every fixed $x>0$,
$$
  [G(xT)-G(T)]/(L/T)^3\longrightarrow (\pi^2/15)(x^{-3}-1).
$$
Indeed the common $3\log\beta/2+\log\log\beta$ cancels, $s/(mT)\to\infty$, and the dispersion integral has $6t^3 I(t)\to\pi^2/15$ in lattice units. Use neighboring mesh lengths and monotonicity for rounding. Convex secants at $b\pm\eta$, then $\eta\downarrow0$, also give convergence of the rescaled derivative at $\tau/T$. Consequently
$$
   J/(L/T)^3\longrightarrow (\pi^2/15)
       [1-b^{-3}-3(b-1)b^{-4}]>0.                                  \tag{5}
$$
Thus even the one-sided test fails (4) before using locality. No inference at logarithmic running.
* Independent massive bits of energy $\mu$ have $J\le L^3 e^{-\mu T}$ and commute across sites. A passive independent static bit leaves $J$ unchanged. For a simple top with $D=\lceil e^{L^4}\rceil$ excited states all at $L^3$, $G(t)=\log D-tL^3+O(e^{-L^4/2})$ on the three periods. This finite spectral example passes (4) despite a large slope and an enormous trace. It warns against identifying the thermal mixture with a chosen vacuum. Repeating a single two-state degree of freedom at all nominal positions can have the same positive response everywhere with $J$ bounded. Its commutator cost need not be small. These last examples do not supply Wilson trajectories.
* Repetition on $k$ independent systems adds $k$ copies of $J$, multiplies the heat normalizations and repeats the energy cost. The $n$ bits in (1) are instructions on **one** Gibbs state. No sampling complexity bound is asserted. [Finite checks](thermal200.py) include a noncommuting preparation and the massless coefficient.

**Decision.** Keep the affine cancellation when measuring thermal signals. Next bound the one-sided energy variance integral at a common interacting calibration and the disturbance in (3), particularly $F_i$ at exponentially small occupation. Discard this route for a family if it has only a vacuum spectral identification with no thermal match, or if a retained signal just measures a shared label. No gap, uniqueness or nontrivial matching is established. Same-lineage working proof only.
