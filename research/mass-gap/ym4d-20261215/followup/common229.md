# CF229. One Wilson link field for all six incident faces

27 December 2026 UTC. Working extension of [TG228](tangent228.md) and [SC228](signed228.md). Same supplied four-dimensional isotropic SU(2) Wilson tori and pinned boxes, probability Haar, $V=\sum_p(1-\operatorname{Tr}U_p/2)$, density proportional to $e^{-\beta V}$, unit round metrics. All incident faces retained. The estimate keeps a positive cost for variation of the conditional score. It does not establish a lower bound for the surviving signed form.

## 1. Estimate

Keep $P_i,h_i,H,g_i=h_i f,D(f),s_i,d_i,S_i$ from [AC228](active228.md). Take deterministic $0\le q_i\le1$, $H_q=\sum q_i h_i$, $\eta=\max_{i\sim j}|q_i-q_j|$ over free distinct cofacial links, zero for an empty set. Real tests suffice by splitting complex tests. Write
$$
 X=\sum q_i^2\|g_i\|^2,\qquad J=\sum q_i^2 E\,1_{s_i<5.8}|g_i|^2 .
$$
At the pole $n_i=S_i/s_i$ take the tangent frame $I_a n_i$ with $I_a$ the three imaginary quaternion units. Let $Z_i$ be the three coordinates of $U_i$ in these directions, divided by the common conditional standard deviation. They are orthonormal and centered by axial symmetry. At $s_i=0$ put $Z_i=0$. Set
$$
 b_i=P_i(Z_i g_i),\quad N=\sum q_i^2(\|g_i\|^2-\|b_i\|^2),\qquad
 v_i=\frac{q_i}{\sqrt{\max(3,s_i)}}\sum_a b_{ia} I_a U_i .
$$
Thus $N$ measures the part outside the three transverse conditional scores. The vector $v$ is a single tangent field over all links, zero on pins. The score coefficients use only the other links. Their transport to the actual links commutes with fixed gauge transformations for invariant $f$.

For a pair use [TG228 §2](tangent228.md) with $b_0=23/4$ and denote its strong-exterior event by $G_{ij}$. Write $E_{ij}$ for conditional expectation over the pair. Use ordered sums
$$
 B=\sum_{i\sim j}q_i q_j E\,1_{G_{ij}}|b_i-E_{ij}b_i|^2,\qquad
 Y=\sum_{i\ne j,\ i\not\sim j} q_i q_j\|h_jg_i\|^2 .
$$
Uniformly over all pins, sizes and $f\in1_{[0,1/2]}(H)$, as $\beta\to\infty$,
$$
 \boxed{\quad E\,\operatorname{Hess}V[v,v]+\tfrac14 N
             +\tfrac1{100}B+Y
 \ \le\ \|H_q f\|^2+C\sqrt{XJ}+(C\eta+o(1))D(f).\quad}              \tag{1}
$$
The linear part is summed in the actual face frames with its entire diagonal.

## 2. Replacing a pair mean by a common field

All norms in this section use a fixed strong pair at its given exterior. Transport its two quaternion variables into the $x\cdot y$ convention of TG228, including any reversal. Use the transported original tangent frames at the two maximizing points and let $C$ be the matrix of their pairings. Put $\rho=4/23,\ \alpha=\rho^2$. In the decomposition of TG228 (3), let $R=\|r\|$, $U_i'=\|(I-P)u\|$, $U_j'=\|(I-Q)v_{\rm pair}\|$ be the remainder norm and the norms outside the first marginal degree after the square-root changes of metric. Here $v_{\rm pair}$ denotes TG228's second marginal vector. Write
$$
 n_i'=\|g_i\|^2-\|b_i\|^2,\qquad B_i=\|b_i-E_{ij}b_i\|^2,\qquad
 D_{ij}=\|g_i\|^2+\|g_j\|^2 .
$$
The letter $B_i$ denotes a squared norm. We claim
$$
 \begin{split}
 n_i'+B_i&=R^2+(U_i')^2+o(1)D_{ij},\\
 B_i&\le (U_i')^2/8+2R^2+o(1)D_{ij},\\
 B_i&\le(n_i'+15R^2)/7+o(1)D_{ij}.                              \tag{2}
 \end{split}
$$
The last line follows by substitution. The same inequalities hold for $j$.

Here are the uniformity details. In normal charts at a converging sequence of strong poles, TG228 §2 gives the Gaussian limit for the joint density with all polynomial moments and a Gaussian majorant for the **squared ratio kernel** $K=p_{xy}/\sqrt{p_xp_y}$. Use the chart densities relative to Lebesgue, extended by zero. The pole of $x$ given $y$ is the unit normalization of $a+y$, of length before normalization at least $23/4-2$. Thus throughout the charts
$$
 |Z_i|\le C_1(|\xi|+|\zeta|)
$$
in scaled coordinates $\xi,\zeta$, since this pole is uniformly Lipschitz in $y$, equals $x_*$ at $y_*$ and the transverse standard deviation is comparable to $\beta^{-1/2}$. Indeed on a single sphere with tilt $k\to\infty$, normal coordinates scaled by $\sqrt k$ have density proportional to $e^{k(\cos(|z|/\sqrt k)-1)}$ times the round Jacobian divided by its value at zero. This converges with moments by Gaussian domination, giving transverse variance $(1+o(1))/k$. Taylor expansion of the conditional pole then gives
$$
                  Z_i\longrightarrow \sqrt\lambda\,(\xi-C\zeta/\lambda)
$$
in the limiting tangent frames, pointwise in the charts. In particular $Z_i$ differs in pair second norm by $o(1)$ from $h_i$ applied to the scaled tangent coordinate of [SC228 (2)](signed228.md). For this assertion one can condition on $y$, using the pointwise Gaussian limit for its conditional first moment and Jensen with the fourth moment for uniform integrability. This identifies $E_{ij}b_i$ with the three SC228 coordinates up to $o(1)\|g_i\|$. Their squared norm is $\|Pu\|^2+o(1)\|g_i\|^2$, proving the first line of (2).

The map on the centered $x$-marginal
$$
       a_0\mapsto E[Z_i h_i a_0\mid y]=E[Z_i a_0(x)\mid y]
$$
has kernel $Z_iK$ after marginal conjugations. It therefore converges in Hilbert–Schmidt norm. On the right compose with $(I-T^*T)^{-1/2}$ on the centered space, as in TG228, extending the centered $T$ by zero on constants. This inverse square root converges in norm by the strict bound on $T$. The conjugated projections onto constants and onto the first marginal degree also converge in norm. Consequently the norm into the variable part of $b_i$ from the first degree is $o(1)$ and from higher degrees is at most $1/4+o(1)$, by the following calculation.

In the limiting Gaussian, whiten the $x$ marginal. Its coordinates are the sum of the projection on the whitened $y$ coordinates, with operator norm at most $\rho$, and the projection on the three independent standardized innovations $Z_i$, with norm at most one. On normalized Hermite degree $d$ this is the symmetric tensor power, by expanding the Gaussian exponential generating function. The part with exactly one innovation has norm at most $\sqrt d\,\rho^{d-1}$ times the input norm, since the $d$ slots for that innovation are orthogonal in the full tensor product. Taking the conditional first score reads just this part. For $d=1$ it is constant. For $d\ge2$ the denominator from the residual is at least $\sqrt{1-\rho^{2d}}$, and distinct degrees give orthogonal outputs. Thus the squared bound is
$$
 \sup_{d\ge2}\frac{d\rho^{2d-2}}{1-\rho^{2d}}\le
          \frac{2\rho^2}{1-\rho^4}<\frac1{16}.
$$
The doubly centered remainder has conditional score norm at most $R$ by conditional orthonormality. Squaring $U_i'/4+R+o(1)\sqrt{D_{ij}}$ proves the second line of (2). Compactness of the strong parameters and the subsequence argument of TG228 give uniform errors, including for moving marginal inputs.

## 3. The signed comparison

Let $w_i$ denote $v_i$ with the factor $q_i$ omitted. In pair coordinates the mixed Hessian of $V$ is minus the ambient pairing. The conjugated kernel for its pairing on $b_i(y),b_j(x)$ is $K$ times the matrix of actual tangent frame pairings divided by $\sqrt{\max(3,s_i)\max(3,s_j)}$, with the minus sign. Replacing this multiplier by $-C/\sqrt{\lambda\mu}$ costs $o(1)$ in operator norm by Hilbert–Schmidt domination. This step does not use concentration of the fields $b_i$ separately. After replacement, subtracting the product of the means costs at most $(\alpha+o(1))\sqrt{B_i B_j}$, since the centered marginal correlation is at most $\rho+o(1)$ and the matrix norm at most $\rho$. By (3) of TG228 and the first-degree calculation in SC228, retaining $R^2$,
$$
 \operatorname{Re}\langle g_i,g_j\rangle
 \ge E_{ij}\operatorname{Hess}_{ij}V[w_i,w_j]+R^2
       -\frac\alpha2\sum_{\ell=i,j}((U_\ell')^2+B_\ell)-o(1)D_{ij}.
$$
Use (2). With $k=1/100$,
$$
 \alpha+(2\alpha+k)/7<1/24,\qquad
 (2\alpha+k)15/7<1+\alpha .
$$
The right side is therefore at least
$$
 E_{ij}\operatorname{Hess}_{ij}V[w_i,w_j]+
       \frac{k}{2}(B_i+B_j)-\frac{n_i'+n_j'}{48}-o(1)D_{ij}.      \tag{3}
$$
There would be no strict margin from paying both products by $\rho^2$ times the full higher-degree norm at the flat value $\rho=1/6$. The one-innovation projection in (2) is used here.

Multiply by $q_i q_j$, integrate, and sum. Replacing $q_i q_j$ by $q_i^2$ on the $n_i'$ bill costs $O(\eta D(f))$. The total negative charge there is at most $18N/24$ plus that error. All nonneighbors give their exact squares $Y$. On the other exteriors the mixed $g_i,g_j$ cost is at most $C\sqrt{XJ}+o(D(f))$ from TG228 §4 and AC228. The omitted Hessian terms obey the same estimate. Indeed at every sample on such an exterior one endpoint has $s_i<5.8$ or $d_i\ge\delta$ for some fixed $\delta>0$, or likewise at $j$. The first event costs at most the corresponding part of $J$ for the squared coefficient $q_i^2|b_i|^2$ by conditional projection. The second costs at most $Ce^{-\beta\delta/2}X$ in sum since $b_i$ does not read link $i$. Apply Cauchy and degree 18. Finally $\operatorname{Hess}_{ii}V=(s_i-d_i)I$, so the diagonal $X$ pays the Hessian diagonal and $N$. This proves (1).

## 4. Which slow signals remain?

Write $D_pv$ for the derivative of the oriented plaquette product $U_p$ along $v$, as an ambient quaternion. The sign of each reversed entry is included. With
$$
 F=\sum_i q_i^2 E(6-s_i)|g_i|^2
$$
we get the unconditional estimate on the same band
$$
 E\sum_p|D_pv|^2+\tfrac14 N+\tfrac1{100}B+Y
 \le \|H_q f\|^2+C\sqrt{XF}+(C\eta+o(1))D(f).                   \tag{4}
$$
Indeed for product geodesics $U_p''$ has norm at most $(\sum_{i\in p}|v_i|)^2$, and $-\langle 1,U_p''\rangle=|D_pv|^2+\langle U_p-1,U_p''\rangle$ by twice differentiating unit norm. Use $|U_p-1|^2=2(1-\operatorname{Tr}U_p/2)$ and sum by Cauchy. The six squared chords at link $i$ sum to $2(6-s_i+d_i)$, with $P_i d_i=O(1/\beta)$ from the one-link exponential moment. Conditional projection bounds the error by $C\sqrt{X(F+X/\beta)}$. Also $J\le5F$.

Use [PC227 (2)](alternate227.md) at $t=A_0/m^2$, $\beta\asymp\log m$, $R\ge100/\sqrt t$, $q_i^2=w_{zi}/w_{\max}$. By [EW227 (4)](localization227.md), $\eta=O(R^{-1/2})$ from the sine window gives $\|H_q f\|^2=O(t+R^{-1})D(f)$. Thus for **any** violating sequence with $F=o(D(f))$, the residual in the core is asymptotically entirely transverse linear, its score variations on strong pairs vanish in the indicated average, and its common field has vanishing plaquette derivative in squared norm relative to $D(f)$. Its norm squared is bounded below by $(X-N)/6$, a nonvanishing fraction of $D(f)$. Neither a bound on $F$ nor exclusion of this remaining field follows here. With large $F$ the signed estimate (1) remains available.

**Controls and decision.** The lowest scalar Gaussian sine in PC227 §5 has zero higher-degree and coefficient-variation costs. Its normalized gradient energy tends to zero for both $\mu=m^{-2}$ and $4/m$. Only the former has such a nonconstant vector below $t=m^{-2}$ and fails the actual PC227 test. A constant Lie-algebra cochain at identity links also has zero plaquette derivative on the torus. This alone gives no scalar residual realizing it. Seek a bound on the covariant divergence using interior gauge invariance, then test the surviving nearly parallel field at growing physical distances, including after all waits. Keep a separate test for $F$. PC227 (3)–(4) would act on the original Perron-normalized transfer with both spatial halves and the time links integrated, outer time period first, spatial volume before refinement. No physical contraction, [GA30.5](activation30.md#limits-and-discrimination), nonzero total match or vacuum uniqueness proved. [Source comparisons](compare229.md) and [finite arithmetic controls](common229.py). Same-lineage working argument only.
