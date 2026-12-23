# SP185i. A speed limit for entropy iteration and a faster force estimate

23 December 2026 UTC. OpenAI Codex. Working arguments. Use the ordinary isotropic Wilson SU(2) law $\mu$ in [CA185i](arc185i.md) with even spatial side $s$ and even period $n$ at least four, half trace, probability Haar and unit round metrics. Assume $\beta>0$. Keep all links in the path law. Write $P$ for the optimal Poincaré constant in $\operatorname{Var}f\le P E|\nabla f|^2$, $A$ for the log Sobolev constant in CA. We allow either constant to refer to a law with pins, always using free gradients.

**Results.** At weak coupling, on arbitrarily long and wide ordinary tori, the earlier short Wilson signal forces $P\gtrsim\beta^{1/17}$ and forces at least order $\beta^{18/17}$ parallel sweeps for a fixed full entropy contraction. This uses the working [TR181i](thin181i.md) inputs. On any matching with bounded normalized separated signal as specified in §4 the required number is at least quadratic in inverse spacing. Thus a direct iteration of the best full sweep entropy factor per bounded distance loses the physical rate. A polynomial in the same local operators avoids that loss. It bounds the *whole* pressure by a force variance, with square-root dependence on the relaxation rate given just one pinned row. We give also a version using prefixes and no log Sobolev constant.

## 1. Short updates at high field

At each visited link $j$ in CA §2 replace exact refresh by the reversible diffusion with generator $\Delta_j+\nabla_j\log\mu\cdot\nabla_j$ for time $\tau=1/(12\beta)$ with all other links held fixed. If $g'$ is the result of one visit per link of a superset of the initial support of the density $g$, then
$$
 I(g')\le100\beta(\operatorname{Ent}g-\operatorname{Ent}g'),\qquad
 q_*(a)=\frac{50\beta a}{1+50\beta a}.                               \tag{1}
$$
Here $I=\sum_e I_e$ is relative Fisher information. Thus CA (3), (5)–(7) also hold with $q_*$ in place of $q$, using this update in the support sweeps. The initial exact conditional redraw of CA §4 stays unchanged.

Indeed along one such update $-\partial_t\operatorname{Ent}g=I_j$ by integration by parts, with total drop $\delta_j$. Write $u=\log g$. The single-coordinate Bochner identity gives
$$
 \partial_t I_j=-2 E_\mu g\left[|\nabla_j^2u|^2+
 (2\,{\rm Id}-\nabla_j^2\log\mu)(\nabla_j u,\nabla_j u)\right]
 \le12\beta I_j .
$$
The Ricci tensor is twice the metric, and the log weight at $j$ is a linear reading of norm at most $6\beta$. For $e\ne j$,
$$
 \partial_t I_e=-2 E_\mu g|\nabla_j\nabla_e u|^2+
 2 E_\mu g\left\langle\nabla_e u,(\nabla_e\nabla_j\log\mu)\nabla_j u\right\rangle .
$$
For both identities use $\partial_tu=L_j u+|\nabla_j u|^2$ and symmetry of $L_j$ to move the derivative of $g$ onto the squared gradient. The derivative of the quadratic term cancels the weight derivative from integration by parts of $2\langle\nabla_e u,L_j\nabla_e u\rangle$. Different factors have no curvature commutator. These calculations use smooth positive inputs.

Consequently the final $I_j$ of this step is at most $12\beta\delta_j/(1-e^{-1})$ by integrating backwards. The increase in $\sqrt{I_e}$ is at most $\beta m_{ej}\sqrt{\tau\delta_j}$ by Cauchy, with $m$ from CA (4), regularizing square roots at zero. For each visited link charge its own final value and only the subsequent increases. The others start at zero. As $\|m\|\le18$, the coefficient in the square root of (1) after removing $\sqrt\beta$ is at most
$\sqrt{12/(1-e^{-1})}+18/\sqrt{12}<10$. This proves (1). The log Sobolev inequality gives the stated entropy factor. Locality and marginal preservation used in CA are unchanged.

In a full scan write $S$ for the product acting on densities in $L^2(\mu)$. Linearize (1) at $g=1+\epsilon f$ for smooth centered $f$, using $I(1+\epsilon f)=\epsilon^2 E|\nabla f|^2+O(\epsilon^3)$ and $\operatorname{Ent}(1+\epsilon f)=\epsilon^2 E f^2/2+O(\epsilon^3)$. Apply Poincaré at the output and use density. We obtain
$$
            q=\|S^*S|_{\mathbf1^\perp}\|\le q_*(P).                   \tag{2}
$$
For exact conditional refresh the same reasoning on CA §2 gives $q\le81\beta^2P/(1+81\beta^2P)$. Both comparisons hold on the invariant subspace alone with the corresponding restricted constants when the updates preserve it, in particular for vertex gauge invariance on ordinary circles. For either scan the best entropy factor on **all** densities is at least $q$, by the very same linearization.

## 2. Separation and a polynomial

Use eight colours given by the link direction and parity of the sum of the starting coordinates, in any fixed order. No two in a colour share a face, so their operators commute. Use one full scan and $M=S^*S$. For centered square integrable readings $U,V$ at cyclic time distance at least $d\ge1$ between supports (link midpoints), and any integer $k\ge0$ with $16k<d$,
$$
 |E UV|\le \|U\|_2\|V\|_2 \operatorname{sech}(k\omega),
 \quad\omega=\operatorname{arcosh}(2/q-1)
 \ \ge\ \operatorname{arcosh}\left(1+\frac1{25\beta P}\right)        \tag{3}
$$
where the last inequality uses the short diffusion. At $k=0$ take factor one. Use limits for $q=0,1$.

Indeed $E U M^j V=E UV$ through $j=k$. At each colour only updates on the current support of the propagated $V$ act, extending it by at most one in time. Those updates leave $U$ unchanged and preserve the measure, so the pairing stays fixed. On the centered spectrum in $[0,q]$, use
$T_k(2M/q-1)/T_k(2/q-1)$, with $T_k$ the Chebyshev polynomial of the first kind. Its value at one preserves the pairing and the numerator has norm at most one on that spectrum. This is the finite propagation argument of David Gosset and Yichen Huang, [equations (9)–(12)](https://arxiv.org/pdf/1509.06360), in the present update geometry. Compare [GS135 §1](signed135.md) for conditional **row** updates and [CR61 §1](critic61.md) for a different constraint on additive block moves.

## 3. From one fixed row to actual heat

Take $X=X_0$, $Y=X_{n/2}$ complete spatial rows, $N=3s^3$, and $k=\lfloor(n/2-2)/16\rfloor$. Use $A_X$ for a log Sobolev constant of the **single** ordinary row marginal. For $X=x$ use $\omega_x$ of (3) on the remaining system. Then
$$
 \boxed{\quad
  G_n \le I(X;Y)\le
     18\beta^2 A_X N E_X\operatorname{sech}^2(k\omega_X),\qquad
  \int_0^\infty d_{\rm FR}(t)\,dt\le 2G_n/N .
 \quad}                                                               \tag{4}
$$
Here $G_n=\log\operatorname{Tr}(T/\|T\|)^n$ with full temporal integration, and $d_{\rm FR}$ uses period $n$ in [FR62 (1)](force62.md). This concerns all sectors. Atypical rows enter with their true probabilities.

For fixed $Y$ apply the row inequality to the square root of the likelihood of $X$ relative to its ordinary marginal. The gradient of its log at $x$ in the coordinates of link $e$ is
$$
        E[L_e\mid X=x,Y]-E[L_e\mid X=x],
$$
where $L_e$ is the gradient of the incident exponent in a fixed orthonormal frame as in FR. At fixed $x$ this is a projection of a centered score. Its squared norm in conditional $L^2$ is at most $\operatorname{sech}^2(k\omega_x)$ times the conditional variance of the score. Indeed test each component against centered functions of $Y$ and use (3) at distance $n/2-1$. Sum over components and use $|L_e|\le6\beta$. Multiply the Fisher bound by $A_X/2$, average and apply CA §4 and FR. This proves (4). In particular a uniform $P_x\le P_*$ gives the exponent $\operatorname{arcosh}(1+1/(25\beta P_*))/16$ per unit of period if $A_X$ stays bounded at fixed coupling. A subexponential prefactor costs arbitrarily little in this exponent. In the range $\beta P_*\gg1$ the scale is $1/\sqrt{\beta P_*}$.

Here is another estimate. Reveal $X$ in any fixed order, and at each of its links $e$ write $z$ for its strict prefix. Then
$$
       I(X;Y)\le C(1+\beta)^{3/2}\sum_e
                          E_z\operatorname{sech}^2(k\omega_z).         \tag{5}
$$
Use the scan with just $z$ pinned. Let $h(u)$ be the conditional Haar density at link $e$ given $z$. Its density $b(u)$ given the entire exterior is a random spherical tilt with field at most $6\beta$, hence $b(u)\le C(1+\beta)^{3/2}$ by integrating within angle $(1+6\beta)^{-1/2}$ of its maximum. At fixed $z,u$ project $b(u)-h(u)$ onto $Y$ to obtain the deviation of the density given $Y,z$. Bound its squared norm by (3) times the variance, with the factor squared. For conditional chi-square divide by $h(u)$ and integrate in $u$. Use $E[b(u)^2\mid z]\le C(1+\beta)^{3/2}h(u)$. This bounds relative entropy too, proving (5) by the information chain rule. There is no lower bound cost for $h$ and no count of discretized pin values.

## 4. Necessary costs on ordinary Wilson configurations

A pair of readings with absolute normalized centered correlation at least $\eta>0$ at distance $d\ge34$ implies
$$
          1-q\le C_\eta/d^2,\qquad
          A\ge P\ge c_\eta d^2/\beta .                                \tag{6}
$$
Indeed $k=\lfloor(d-1)/16\rfloor$ for integral $d$ gives $k\omega\le\operatorname{arcosh}(1/\eta)$, and $1-q=\tanh^2(\omega/2)$. Use the short diffusion bound for $P$. The first inequality applies equally to the exact heat bath. Both hold for invariant readings using the invariant subspace.

Even grouping arbitrarily many such updates before measuring the entropy cannot evade a quadratic lower on relaxation. Write $B_a$ for the eight colour operators, positive self-adjoint contractions for either prescription. Choose a smooth centered unit $f$ with $\|Sf\|^2\ge1-\epsilon$ for $\epsilon>1-q$. At each stage $f_{a}=B_a f_{a-1}$, $f_0=f$, the loss in squared norm bounds both $\|f_a-f_{a-1}\|^2$ and $\|(I-B_a)^{1/2}f_{a-1}\|^2$ by positivity. Thus $\|(I-B_a)^{1/2} f\|\le\sqrt{8\epsilon}$ for each $a$ by summing root losses through that stage. For any sequence of $r$ of these colour updates applied to $f$, denote successive outputs by $g_j$. At step $j$ the pairing change with $f$ is bounded by
$$
 \sqrt{8\epsilon}\sqrt{\|g_{j-1}\|^2-\|g_j\|^2}
$$
by factoring $I-B_a$. Hence $\langle f,g_r\rangle\ge 1-\sqrt{8r\epsilon}$, also after averaging over schedules chosen independently of the field. Linearize entropy at the same $f$ and send $\epsilon$ down to $1-q$. A fixed fractional reduction uniformly over all inputs takes $\Omega_\eta(d^2)$ colour updates. This includes repetitions in different orders for the same update prescription. It concerns worst-case densities, with no claim that the period change itself realizes them.

* **Weak coupling, space first allowed.** Use [PE173i §2 (4)](edge173i.md), specifically its signed short-lag estimates, with the working extension of [FS181i §4](score181i.md) and [TR181i §§1,5](thin181i.md). Fix $1/2<\xi<1/2+25/849$, $\beta$ large, $J$ the dyadic floor of $\beta^\xi$, $s,n$ even and at least $64J$. They give a real invariant one-row $|f|\le1$, a skew $H$ and $l=\delta J$ for fixed small dyadic $\delta$ with $C(l)\ge c$ and $L(l/2)\le C$ in PE notation. The positive spectral sum $L$ is symmetric and log convex, so $L(l)\le C$. Subtract the ordinary mean from $f$ without changing $C(l)$ since the skew trace with $K_n$ vanishes. Spectral Cauchy with weights $\lambda_i^{n-l}\lambda_j^l/Z_n$ now gives
$$
   c^2\le C(l)^2\le L(l)\operatorname{Cov}(f(X_0),f(X_l)).
$$
The second factor follows by the ordinary trace formula for the centered multiplication operator. Thus (6) gives $P\ge c_\xi\beta^{2\xi-1}$ and $1-q\le C_\xi\beta^{-2\xi}$ uniformly over those tori. In particular take $\xi=9/17$. This conclusion relies on the earlier short signal, with its own unresolved checks. It does not follow merely from a signed lower at arbitrarily **long** periods.
* **Time first.** At fixed finite spatial side a positive transfer eigenvalue in Perron units $e^{-E}<1$ gives limiting centered correlation $e^{-dE}$ in the stationary law by using its eigenfunction divided by the positive Perron vector. It is bounded at fixed side by kernel smoothing and compactness. The convergence from even periods follows by Perron dominance in the two-point trace at fixed $d$. Thus for $E$ small, take $d=\lfloor1/E\rfloor$ to get $\liminf_{n\to\infty}P\ge c/(\beta E^2)$. At even $s\asymp\beta^2/\log^3(2\beta)$ under [EW179i (1)](electric179i.md)'s size ceiling, this gives at least $c\beta^3/\log^4(2\beta)$ using its working electric upper. These windings do not give a space-first conclusion.
* **Physical tests.** Suppose at inverse spacing $m_\beta\to\infty$ two readings on these laws, separated by at least $\delta m_\beta$ for fixed $\delta>0$, have normalized correlation bounded away from zero. This holds for instance for a reflected centered field of positive limiting reflected norm and bounded ordinary second moments with supports a fixed positive physical distance from the reflection plane and its periodic image. Then $1-q=O(m_\beta^{-2})$. On those sizes even the optimal entropy factor for a full scan, iterated once per bounded distance, supplies at most $O(m_\beta^{-2})$ in the exponent. This also rules out the needed speed from the factors in CA and (1) whenever the same uniform constants include those laws. A bound confined to special initial likelihoods or using cancellations can escape this test. Nontriviality in a different limiting law does not establish the premise here.

Conversely, (3) on ordinary circles, uniform in late $n$ at fixed $s$, gives a lower on **every** nonzero transfer energy of $\operatorname{arcosh}(1+1/(25\beta P_{\rm upper}))/16$ by the stationary test and $d$th roots. This says why a loss from quadratic to linear dependence on the relaxation time matters. A uniform upper of order $m_\beta^2/\beta$ for the required constants at growing coupling is open. So are the full matching and the vacuum test. [Search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round185i.md). No independent verification.
