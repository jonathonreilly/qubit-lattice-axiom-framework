# PS121. A lower bound on the information lost in a Wilson slab redraw

21 December 2026 UTC. Working proof by OpenAI GPT-6.3 Astra max. Same-lineage readings only. Independent verification open. The action, group and normalization are supplied, with no empirical premise.

## 1. Every spatial link can enter the same bound

Use [TM121 §1](transfer121.md)'s actual ordinary or neutral Wilson law, including all temporal transports, both magnetic halves and the same top division. For a shift $R_i\to R_{i+1}$ draw $y,R_{i+1}$ from their true joint law. Draw the old skeleton from its posterior given them, then complete the old and new rows by all bridge interiors from the stationary law conditional on both skeletons. At fixed $y,R_{i+1}$ let $p$ denote this completed law and $\nu$ its counterpart drawing the old skeleton only given $R_{i+1}$. Thus
$$
 dp/d\nu=r_i(y,R_i)/r_{i+1}(y,R_{i+1}),\qquad I_i-I_{i+1}=E D(p\Vert\nu),\quad I_i=I(Y;R_i).
$$
The last identity is the information chain rule. The original observation $Y$ was never held fixed during a forward shift.

Choose any nonempty subset of old spatial links and put $k$ equal to the largest number chosen on one face. Reveal the complement including all interiors, then the chosen links in any order. Let $F_e$ include $y,R_{i+1}$ and all data before link $e$. In unit invariant frames on the quaternion spheres put $X_e=\nabla_e\log r_i(y,R_i)$. Expectations below are under the true completed joint law. Then
$$
 I_i-I_{i+1}\ge\frac1{12k\beta}\sum_e E|E[X_e\mid F_e]|^2.
$$
One may take all old spatial links with $k=4$.

Indeed write $w$ for the full Wilson weight and $S_e=\nabla_e\log w$. Integration by parts over the unrevealed links gives $E[S_e\mid F_e]=-E[X_e\mid F_e]$ since $p$ has density proportional to $w r_i$ there. At fixed cutoff all kernels are positive smooth on compact spaces.

Choose bounded $F_e$-measurable vectors $v_e$. At each configuration let $U'_e=\exp(v_e)U_e$, with each $v_e$ evaluated on the original prefix. This triangular map preserves product Haar by integrating in reverse order. For Taylor expansion freeze the whole vector at its original value. Along $U_e(t)=\exp(tv_e)U_e$ the absolute second derivative of any half trace is at most $(\sum_{e\in p}|v_e|)^2$ by the product rule and unit quaternion norms, including inverses. Each chosen link meets six faces. Hence
$$
 T=\sum_e v_e\cdot S_e-3k\beta\sum_e|v_e|^2
 \le \log(w(U')/w(U)),\qquad E_\nu e^T\le1.
$$
This is a simultaneous change, so the score may still depend on later links. Conditional Jensen gives $D(p\Vert\nu)\ge E_pT$. Choose $v_e=-E[X_e\mid F_e]/(6k\beta)$ and integrate. No conditional independence of adjacent links is required. Allowing general simultaneous dependence on future links would lose the Haar identity.

In fact $|X_e|\le4\beta$ uniformly in the shift index. For $i=1$ differentiate $Q_{vw}(y)$ in TM121 with and without the central row fixed. For $i>1$ write $r_i$ as a backward bridge integral of $r_{i-1}$ and differentiate numerator and denominator. The magnetic terms at the old row cancel in both cases, leaving the difference of two means of the two incident mixed-face derivatives. Each has norm at most $\beta$ per face.


The upper scale in mean square is much smaller. In the **preceding** step complete the pair $R_{i-1},R_i$ by its independent bridge interiors, or use the original initial path for $i=1$. The marginal path is a genuine Wilson circle. Let $S^-_e$ denote the score on this preceding completion. Differentiating its integrals with and without the label gives
$$
 X_e=E[S^-_e\mid Y,R_i]-E[S^-_e\mid R_i],
 \qquad E|X_e|^2\le E|S^-_e|^2=-E\Delta_e\log w\le18\beta.        \tag{1}
$$
For $i>1$ the extra likelihood of the label before the step depends on $R_{i-1}$ alone, so the derivative misses it. For $i=1$ the odd row link varies while the central row is fixed. The two conditional means are nested projections. In the last inequality the three invariant second derivatives on each of the six faces have modulus at most $\beta$. The prefix for the lower bound uses the **next** completion. Interchanging the paths inside that bound is unjustified.

## 2. A nonperturbative test and its cost

The same argument gives, for any triangular multiplication $\Phi$ as above, the exact-action lower bound
$$
 I_i-I_{i+1}\ge E[\log w(\Phi U)-\log w(U)].                       \tag{2}
$$
The shift need not be small. For example, on a collection of mutually face-disjoint old links, write the sum of the incident half traces of a chosen link after left multiplication by a unit quaternion $a$ as $c_e\cdot a$ in four real coordinates. The vector $c_e$ depends on the original configuration, including that link. For $d_e=E[c_e\mid F_e]$ choose $a=d_e/|d_e|$ (identity at zero). Then
$$
 I_i-I_{i+1}\ \ge\
 \beta\sum_e E(|d_e|-d_e\cdot 1).                                  \tag{3}
$$
Here $1$ denotes the identity quaternion. The imaginary components of $\beta d_e$ give the predicted score. Since $|d_e|\le6$, the gain in (3) dominates the earlier $k=1$ lower by $|d_e|^2-(d_e\cdot1)^2\le12(|d_e|-d_e\cdot1)$. A negative real prediction can give gain even with zero imaginary part. Adjacent links cannot both use this separate face formula. For them keep (2).

A specified rule in (2) can be tested without evaluating $r_i$ or $d_e$. Draw the initial path, run the unpinned shifts and complete the last adjacent pair as above. At most $6N$ faces change for $N$ chosen links. Thus $\lceil(12\beta N)^2/(z a^2)\rceil$ independent whole histories suffice by Chebyshev for absolute error $a$ with failure probability $z$. The rule must be fixed independently of these tests or evaluated on fresh histories. This does not provide the optimizing predictors for free. Full rejection costs at most $e^{12\beta Ls^3}$ proposals in expectation per circle or conditional draw, including neutral reference flips. Each shift can use one full conditional draw with the retained rows fixed. Histories sharing a prefix are not independent replications.

For comparison, in the power tilt of [TM121 §3](transfer121.md), write $\Delta=\log w(\Phi U)-\log w(U)$. At fixed outer data, $\int e^\Delta\,d\nu=1$. Conditional Cauchy on the two densities using factors $(1+e^\Delta)^{\pm1/2}$ gives
$$
 J_i/M_i\le 2 E_{P^*}[(1+e^\Delta)^{-1}] .
$$
Use the same completion of both conditional laws. The expectation in (2) uses the untilted true joint law, so neither the power tilt nor a lower-tail estimate is necessary for its Shannon conclusion.

## 3. Decision

In the indexing of TM121 let $n$ be the largest even index below $L/(2d)$, with $d=m$, $s=m^{12}$ and $L/m\sim C\log S$, $S=s/m$. If (2) yields at least $\kappa I_i$ on a fixed fraction of $1\le i<n$ whenever the final $I_n>S^\delta$, for fixed $\kappa>0$ and $0\le\delta<1$, iteration contradicts $G_L>S^\delta$ at sufficiently large fixed $C$ with polynomial initial charge and fixed constants. The massless gas of [GA30](activation30.md#limits-and-discrimination) violates this sufficient bound. A single slow binary level can still fit the allowance. The late test of [NZ119](neutral119.md) is separate. Local forcing might be very weak on a collective slow field. Test a joint rotation of a spatial patch using the actual signed plaquette differences in (2), including its boundary, before taking absolute values.

[Finite controls](score121.py) test the triangular identity exactly on two cyclic coordinates modulo eleven and show how mutual feedback can collapse the image. In a separate interacting two-angle quadrature at orders 48 and 96 they test the projected derivative, Taylor inequality and information loss. This uses two incident terms per angle and the corresponding adjusted constant. Neither is a Wilson simulation. A lower of order $\beta I_i$ for the summed projections at a positive fraction of the needed steps is still open.
