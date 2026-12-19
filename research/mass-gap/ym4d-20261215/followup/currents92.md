# CU92. Information that survives in two rows per strip

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working proof on the finite Wilson law. Uses the magnetic estimate [RE71 §1](rate71.md) with [RT70](rate70.md), [PS71](phase71.md) for the scale in §3. These inputs and this argument await independent review.

## 1. A finite inequality with no independence of the spatial tests

Use the same torus as [AR92](arc92.md), with $n=4d$. A step from $X_j$ to $X_{j+1}$ includes its time links and the two spatial rows. Let $u_j^+$ be the log derivative in the first row of the step weight with spatial half weights, using left rotations in unit sphere coordinates. Similarly $u_j^-$ is from the incoming step at that same row. Set $\lambda=\sqrt\beta$. On row $j$ take vector fields $H_{ji}$, supported on disjoint sets of active links indexed by $i$. At this row **all** the fields depend only on the inactive spatial links. Suppose $|H_{ji}|\le C_0$ in the sum of squares norm. Define
$$
 S_{ji}^{\pm}=H_{ji}\cdot u_j^{\pm}/\lambda,\qquad
 O_{ji}=S_{ji}^+-S_{ji}^- .
$$
For either sign the entire array satisfies
$$
 \log E\exp\big(\sum_{ji} a_{ji}S_{ji}^{\pm}\big)
                    \le C\sum_{ji}a_{ji}^2                         \tag{1}
$$
with $C$ depending only on $C_0$. This works at all rows simultaneously.

Indeed put $v_j=\sum_i a_{ji}H_{ji}$. Change just the first argument of **each** step weight by left multiplication $\phi_j X_j=\exp(v_j/\lambda)X_j$ link by link. The maps preserve product Haar by fixing the inactive entries. Taylor on each face along the resulting geodesics gives a linear term $\sum a_{ji} S^+_{ji}$ with absolute remainder bounded by $C\sum |v_j|^2$, since the second derivative of a half trace is bounded by the square of the sum of the speeds and the face degrees are bounded. After integrating time links the new partition function is the trace of the ordered product of $U_jT$, where $U_j$ is composition by $\phi_j$ and $T$ is the unnormalized symmetric transfer. The $U_j$ are unitary. Cyclic Schatten Hölder bounds the trace by $\prod_j\|U_jT\|_n=\operatorname{Tr}T^n$, using positivity. Changing the second argument instead gives right unitaries, proving (1) for the other sign. No independence between fields on different rows is needed. In particular the scores are centered. The same bound up to an absolute factor holds for their differences by Cauchy–Schwarz.

Take two disjoint records containing respectively the steps needed for a list $S_i^+$ and a list $S'_k{}^+$, with the fields above. For any opposite score whose step and field avoid the active row of the first,
$$
 E[(S_i^++S_i^-)S'_k{}^+]=0
$$
by Haar substitution in the **whole** action in that row. In particular when the marked rows are at circular distance at least three the substitution works on either side with either sign. Thus $4E[S_i^+ S'_k{}^+]=E[O_i O'_k]$, even though each observation needs only its **outgoing** step.

Observe each link independently with probability $p>0$, disclosing holes. For score $i$ fix a list of $b_i$ links sufficient for $S_i^+$ including its field, and likewise $b'_k$ on the other side. For the full records $B,C$ with independent masks,
$$
 \boxed{\quad I(B;C)\ge c\sum_{i,k}p^{b_i+b'_k}
                                     |E[O_i O'_k]|^2 .\quad}        \tag{2}
$$
The sum uses only eligible pairs. Indeed fix both masks and retain the scores with intact lists. Write $U,V'$ for the two resulting vectors. For their raw law, entropy duality with (1) gives
$$
 I(U;V')\ge (4C)^{-1} E\,|E[U\mid V']|^2 .
$$
Condition at each $V'$ and use the linear test with coefficient $E[U\mid V']/(2C)$ against the original $U$ marginal. Also $E V'(V')^\top\le2C I$ by (1). Cauchy–Schwarz against each row direction of $E U(V')^\top$ gives $\|E U(V')^\top\|_{\rm F}^2\le2C E|E[U\mid V']|^2$, with Frobenius norm. Apply data processing. Averaging over masks costs only the displayed two-list probability, even if lists on the same side overlap. At fixed masks the bound uses indicators instead. The argument cannot be replaced by conditioning the original Gibbs field on many successful *values*.

## 2. Readings with no flags

There is an alternative useful for an eventual exponential rate at each fixed coupling. Take lists with at most one step per spatial cell per side, disjoint within each side, and fields polynomial in the inactive link coordinates. Now the $S^+$ are real polynomials in finitely many link entries. For independent unit-sphere heat at any finite duration, or hidden Haar replacement at any probability strictly below one, each such score has a bounded estimator on its displayed list with that exact conditional mean. For heat, restrictions of polynomials decompose into finite sums of spherical harmonics with strictly positive heat multipliers. For replacement the multiplier on constants is one and on the mean-zero space it is the retention probability. Invert on each finite product expansion. The same proof uses a finite Peter–Weyl expansion for SU(2). For a fixed translated list the bound is independent of both torus sizes.

Given the raw field, errors on disjoint lists are independent and centered. The elementary bounded-variable exponential inequality followed by (1) gives (1) for these estimators with an enlarged constant. Cross moments between the two displays agree exactly with those for the raw scores. Hence (2) holds without the factors $p^{b_i+b'_k}$ and with a positive constant depending on the channel, coupling and local polynomials. There is no uniform bound here as the channel approaches full replacement. In this version a nonpolynomial current will be approximated **before** the spectral argument, never after going to large time.

## 3. A rate obstruction for fixed width

Take $L=\beta^{17/36}/\log^A(2\sqrt\beta)$ for sufficiently large fixed $A$. For any $\delta>0$, sufficiently large $\beta$ and all $l,d\ge C_\delta L$, take $m$ dyadic in $[L/2,L]$. In two separated strips read at least the spatial rows $0,1$ and $d,d+1$ respectively, with the intervening time links in each step. Additional readings, including another strip in each group, can be retained. Then
$$
 \boxed{\quad
 V^{-1} I(B;C)\ge c_\delta\,p^{C m^3}m^{-5}
                                      \exp(-\delta d/L) .\quad}     \tag{3}
$$
At the same spacings under either channel in §2 this holds with a strictly positive prefactor depending on $\beta,\delta$ and the channel in place of $c_\delta p^{Cm^3}m^{-5}$. In particular these claims apply to the two-arc geometry with opposite endpoints at $0,2d$ after translating the readings to fit inside an arc. Already $w=2$ suffices. The fixed-width assertion concerns unconditional information.

Here are the scale and sign details. Use the [RT70 §1](rate70.md) field on a cell of side $4m$, with the shifted first-direction mask on odd second coordinates and the magnetic bump and dyadic paths there. It has bounded norm, avoids its own active links, and uses $O(m^3)$ inputs including the incident step faces for $S^+$. Pack at least $cV/m^3$ translated cells with disjoint padded lists on the spatial torus. Use identical translates on the two steps. For one cell put $Q(t)=-E O_0 O_t$. The input from [RE71 §1 (4)](rate71.md) is
$$
 E O_0^2\le C,\qquad
 |\sqrt m\, E O_0 B_{am}|\ge c a^{-9}
$$
for the bounded magnetic test $|B_{am}|\le1$ of that formula, fixed positive multiple $a$ of four at least four, sufficient margins depending on $a$ and then large coupling. Here $B_{am}$ denotes only that magnetic test. The upper comparison scale is fixed before sending $d$ to infinity.

For §2 approximate each component of the field uniformly by polynomials of its inactive entries, by compactness and polynomial density. Use the same polynomial field for all translates, independent of the torus size. The exact scores on the finite active list are bounded by a constant depending on $\beta,m$, so the first moment comparison with $B_{am}$ loses at most half its stated lower with sufficiently fine approximation. The norm bound on $H$ persists with a fixed enlargement. If needed, average the approximants over the finite product of vertex gauges on their graph, rotating the active components back as vectors. This preserves polynomiality and the avoidance property. Reflection oddness of the difference is exact for every such row field.

For clarity the two-step insertion of $O$ in the time trace is skew by reflection. In an eigenbasis of $T$ the negative of the pair trace is a sum of squared matrix elements with weights $\lambda_i^{t-2}\lambda_j^{n-t-2}$ divided by the partition function, now using $\lambda_i$ for eigenvalues. Thus $Q(t)$ is nonnegative, symmetric, log convex and decreasing up to $n/2$, for $2\le t\le n-2$. Reflection through $am$ and the opposite plane gives $Q(2am)\ge |E O_0 B_{am}|^2$. The variance of the sum of $4m$ consecutive even translates is nonnegative, and at least $c m^2$ off-diagonal pairs have lag at most $4m$. Their covariances are at most $-Q(4m)$, and the other off-diagonal terms are nonpositive. Consequently $Q(4m)\le C/m$. As in RT70 §2 the secant gives
$$
 Q(t)\ge c a^{-18}m^{-1}\exp(-c_a t/m),\qquad
 c_a=(C+18\log a)/(2a-4),\qquad 2am\le t\le n/2 .
$$
Take $a$ large so $4c_a\le\delta$, then the margins and coupling large enough. Apply (2) at $t=d$ on matching cells, retaining the spatial factor. This gives (3). With disclosed masks it even holds up to a factor two with probability tending to one as $l\to\infty$ at each fixed $\beta,d$ in range, for the information under the realized masks. Use the sum of independent paired intact-list indicators on the padded cells and the variance bound for Bernoulli sums.

For disclosed erasures and $r$ consecutive starting rows per strip, $1\le r\le m$, take $d$ large enough that all lags $d-r+1$ through $d+r-1$ lie in the same secant range. The right side of (3) gains a factor $r^2$ up to a fixed coefficient, using all these ordered pairs in (2), choosing $a$ a little larger. This includes a raw $m^{-3}$ prefactor at $r=m,p=1$.

## 4. What this excludes

At any fixed nonzero retention, even $35/36$, an upper in this geometry after spatial volume first of the form $C_\beta e^{-\gamma_\beta d}$ along unbounded $d$ at each large coupling would require $L\gamma_\beta\to0$. Compare (3) at each fixed coupling, take $d$ large first and then let $\delta$ decrease. The same conclusion holds with channels as in §2, which can be chosen separately at each coupling. It holds also for a proposed uniform bound with strip widths increasing as long as the indicated steps remain available. This transfers the obstruction of RE71 from exact pins and conditional currents to information **between the two noisy records themselves**. It does not rely on a lower for a difference of two nearly equal pressures.

The intact-list probability can be extremely small. Nothing here excludes a positive rate much smaller than $1/L$, gives a lower on a period-independent residual, or contradicts a positive physical mass at a sufficiently large conversion from lattice to physical units.
