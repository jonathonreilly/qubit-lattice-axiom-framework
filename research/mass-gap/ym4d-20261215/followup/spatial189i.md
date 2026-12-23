# SG189i. How much of the signed response can be carried by small spatial momenta?

23 December 2026 UTC. OpenAI Codex. Working proof, [selection](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round189i.md). On **ordinary finite circles** the estimate is for a specified part of the signed form, including pairs with arbitrarily small energy difference. On **any local weak limit** at fixed coupling it gives a time bound for the whole form. The infinite-law exponent is $5/2$ for bounded multipliers of the whole row and four for bounded local multipliers of fixed range. Neither is the required exponential.

## 1. Finite statement

Use the positive transfer, temporal integrations and signs of [OL188i §§1–2](link188i.md). The isotropic pure SU(2) action has exponent $\beta$ times the sum of plaquette half traces, probability Haar, $0<\beta<\infty$, even spatial side $s\ge8$, time $2j\ge8$. Let $X$ be row zero, $Z$ row $j$, and $a_e,c_e$ the two half scores at a fixed spatial link in row zero, in the unit sphere metric, including their spatial half weights. Put
$$
 O=W(X)\cdot(a_e-c_e),\qquad |W|\le1,\qquad b=\min(\beta,\beta^2).
$$
Use any real measurable covariant field, allowing all links of $X$. Define $R(y)=E O\,U_y O$ at spatial displacement $y$ and $C(t,y)=-E O\,U_y\tau_t O$ for $2\le t\le2j-2$. In particular $C(j,0)$ is twice the tested mixed derivative in OL (3). Use the unnormalized Fourier sum in $y$ and **probability** counting measure $dp$ on the $s^3$ momenta. Write $|p|$ for maximum principal angle.

For any frequency set $D$,
$$
 \boxed{\quad
 0\le\int_D\widehat C(j,p)\,dp
    \le {1\over j-1}\int_D\widehat R(p)\,dp
    \le {C_0 b\over j-1}|D|_{dp}^{1/2} .\quad}                    \tag{1}
$$
Here and below $C_0$ can change by absolute factors. Thus a window $|p|\le h$ costs at most $C_0 b(h+1/s)^{3/2}/j$. All eigenvalue pairs contribute with positive weights at fixed momentum transfer, so this upper survives restricting the pairs. For a smooth local $W$ supported within radius $r$ of the link, one may replace the numerator $C_0 b |D|_{dp}^{1/2}$ by
$$
 C_0 (1+r)^3(b+\|\operatorname{div}_e W\|_\infty^2)|D|_{dp}.       \tag{2}
$$
No smoothness or radius is required in (1).

**Time sign.** Apply the skew insertion formula to spatial sums. At a given $p$ one can average the real cosine and sine tests to recover the Fourier sum, dividing by $s^3$ and summing both real tests. Time reversal and translations give even spatial correlations. Each real test has a nonnegative, symmetric, log-convex correlation with the minus sign on the stated interval. The variance of the sum over the $j$ even times therefore gives
$$
 (j-1)\widehat C(j,p)\le\sum_{\ell=1}^{j-1}\widehat C(2\ell,p)
           \le\widehat R(p).
$$
This works for odd $j$ too. Equivalently in the trace each temporal eigenvalue pair has weight given by the squared matrix element of the spatial Fourier insertion, averaged over the two signs of $p$. The stripe $|\log(\lambda_a/\lambda_b)|\ge H$ for positive eigenvalues contributes at most $\widehat C(2,p)/\cosh((j-2)H)$ at the midpoint, by pairing the two orders. Kernel terms have zero midpoint contribution.

**Spatial sum.** Use [BC86 (2)](cut86.md)'s double centering, here on a circle **with both pins**, keeping the coupling constant. Given $X,Z$ the two open arms are iid. Let $\Sigma$ be the conditional covariance of the vector $a$ of all link scores on one arm. For any finite list $L$ of distinct spatial links at zero set
$$
 S=\sum_{i\in L} \Delta_i \rho/\rho ,
$$
where $\rho$ is the full density. Each summand has zero conditional mean given all links except $i$, and uses only incident plaquettes. Its second norm is at most $C_0\beta$. Indeed the log Laplacian costs at most $18\beta$ and the squared log gradient has this order in second norm by [UT188i (2)](uniform188i.md), bounded incidence and $|\operatorname{Im}U|^2\le 2(1-\operatorname{Re}U)$. Thus $E S^2\le C_0\beta^2 |L|$ by bounded overlap.

Remove the conditional projections onto the pins with each arm separately and add back the projection onto the pins. This orthogonal projection sends $S$ to
$2\sum_{i\in L}(a_i-E[a_i\mid X,Z])\cdot(c_i-E[c_i\mid X,Z])$.
Squaring gives $4\sum_{i,k\in L}E\|\Sigma_{ik}\|_{\rm F}^2$. Take all translates of $e$ and use stationarity. Since
$$
 R(y)=2E\, W(X)^t\Sigma_{e,e+y}(U_y W)(X),
 \qquad \sum_y |R(y)|^2\le 4\sum_y E\|\Sigma_{e,e+y}\|_{\rm F}^2,
$$
Parseval gives $\|\widehat R\|_2\le C_0\beta$.

For (2) use instead $H_e=\operatorname{div}_e W+W\cdot(a_e+c_e)$. Its conditional mean off $e$ is zero by integration on that sphere. Its spatial autocorrelation thus vanishes beyond distance $2r+4$, and $E H_e^2\le C_0(b+\|\operatorname{div}_e W\|_\infty^2)$. Its covariance quadratic form dominates that of $O$ on every spatial sum. Indeed the two conditional variances given the pins are identical, while only $H_e$ can have a nonzero conditional mean. This proves (2).

**Small couplings in (1).** For $\beta\ge1/200$ the previous $\beta$ bound suffices. Below this threshold condition on the pins. Changing one other link in a one-link specification costs at most $e^{4\beta}-1$ in total variation per common plaquette by the density ratio. The sum of the influences is at most $\alpha=18(e^{4\beta}-1)<1/2$. In an arm freeze the three other links of the forward face at $e$ at two different values. Couple the remaining links by uniform random single-link updates with maximal agreement. Start with the two equilibrium marginals. Average the mismatch probabilities over the first $n$ updates and take a convergent subsequence. At each free coordinate the limiting mismatch is bounded by the influence sum applied to the other limiting mismatches, assigning one on the frozen coordinates. This follows by telescoping its changes at the updates, with volume fixed. Iterating to graph distance $l$ from the frozen set bounds it by $\alpha^l$. The graph connects links of a common face and one step changes the spatial base by at most two. Thus the oscillation of the other conditional mean score at $e+y$ costs at most $C_0\beta e^{-c|y|_\infty}$ with cyclic distance. Multiply by the bounded centered first score to obtain $\|\Sigma_{e,e+y}\|_{\rm F}\le C_0\beta^2e^{-c|y|_\infty}$. This proves the stated $b$ bound and completes (1).

## 2. Infinite-law statement

At fixed coupling let both lengths tend to infinity in any order giving a local limit with both lengths divergent. Use [OL188i §§3–4](link188i.md) for the independent halves given $X$ and positive row transition $P$. Use [QR129i (1)](rigidity129i.md) for swap reflection positivity on fixed boxes, hence the argument of [MA53 (2)](match53.md) on each time-space pair. Indeed for each fixed box QR's error tends to zero by taking its approximation radius arbitrarily large after the size limit. Interchanging coordinates and signs in that argument is allowed even for unequal lengths since the input permits arbitrary aspect. No finite torus cone is presumed.

Put $v=[\tau_1 O]$, $E=-\log P$ with $+\infty$ allowed, and use real covariant $W$ of the **limiting** whole row. Bounded measurable fields are obtained by raw second-norm approximation with bounded cylinder fields and gauge projection. At any integer $t\ge2$ the reflected pairing is $C(t,0)=\langle v,P^{t-2}v\rangle$. For $0<h\le1$,
$$
 \boxed{\quad
  \sup_{|W|\le1}\|\mathbf1_{[0,h]}(E)v\|^2\le C_0 b h^{5/2},
 \qquad \sup_{|W|\le1} C(t,0)\le C_0 b t^{-5/2} .\quad}             \tag{3}
$$
Both are little-oh at a fixed law as $h\downarrow0$ or $t\to\infty$, respectively, still uniformly in $W$. In particular in the gauge-invariant row space, for a real unit $g$ in the band through $h$,
$$
                      E_{\rm law}|\nabla_e P g|\le C_0\sqrt b\, h^{5/4}.
                                                                    \tag{4}
$$
The field attaining the dual test is the measurable unit direction of this gradient where nonzero. Equation (4) uses OL (6) and the reflected minus sign. It is a first absolute moment.

Here is the proof. Repeat double centering on a finite list using the full local conditional density at each link and only $X$ for the pins. Projection still works on the two open halves. Increase $L$ through cubes of translates and divide by cardinality. The fraction of pairs retained at any fixed displacement tends to one. Thus $\sum_y E\|\Sigma_{e,e+y}\|_{\rm F}^2\le C_0\beta^2$. For the small-coupling improvement use the same update comparison in finite subboxes of the half given $X$ and exterior. Arbitrary boundary disagreements add at most $\alpha^{l'}$ per observed free coordinate at distance $l'$ from the outer boundary, by iteration to the smaller distance. Send the boxes to infinity at each fixed displacement. These conditional rules follow from the Gibbs equations since the first row separates the half. Hence the spatial raw measure has a nonnegative $L^2(dp)$ density $\widehat R$ of norm $\le C_0 b$ on the ordinary Brillouin torus with probability Haar. Fourier uniqueness identifies it. Moreover these densities have uniformly small $L^2$ tails in their Fourier **coefficients** by the common summable bound above.

Write $d\nu(E,p)$ for the time-energy and spatial-momentum measure of $v$. Apply the raw variance bound on consecutive even translates of a spatial polynomial applied to $O$. Divide by their count and send that count to infinity. The nonnegative coefficients have weights twice the triangular weights tending increasingly to two. Thus, as measures in $p$,
$$
         2\int {d\nu(E,p)\over 1-e^{-2E}}\le \widehat R(p)\,dp .      \tag{5}
$$
At $E=0$ the geometric sum diverges, excluding such mass. Polynomial squared tests suffice by uniform approximation. By the cone, $E\le h$ implies $|p|\le C_0h$. On this window use $1-e^{-2E}\le2h$ and Cauchy on its Haar volume $O(h^3)$. This gives (3)'s band estimate. For little-oh first discard all but a fixed finite list of Fourier coefficients with arbitrarily small uniform $L^2$ error. The retained trigonometric polynomials are uniformly bounded and give $O(h^4)$. Integrating the band bounds against $(t-2)e^{-(t-2)h}\,dh$ for $t>2$, with the total mass bound $C_0b$, proves the time assertions (including $t=2$ by that mass bound).

## 3. Fixed spatial support

For any even $w\ge2$ containing the support widths of $O$ in all four coordinates,
$$
 \|\mathbf1_{[0,h]}(E)v\|^2\le C_0 b\min(1,(wh)^4),
 \qquad C(t,0)\le C_0 b\min(1,(w/t)^4).                           \tag{6}
$$
This includes nonsmooth local multipliers. More generally replace $b$ by $E_{\rm law}|O|^2$ on the right for an arbitrary square integrable, gauge-invariant time-odd mark on rows $-1,0,1$ and their two strips. The proof permits the time-odd mark to be odd about its own middle even if the spatial parities are mixed.

Use stride $w$ on the raw translation spectrum of the mark. For each of its eight spatial parity pieces the time reflection in its middle has sign minus. For spatial parities take the reflections about the middle of a containing spatial box of side $w$; they preserve the time support. In time the support need only lie in $[-w/2,w/2]$. In [MA63 (3)–(4)](match63.md), condition the time angle on the other three coarse angles. The conditional probability of $I=[\pi/2,2\pi/3]$ is at least its Haar length since the sign is minus and $\cos q\le0$ there. A possible mass at zero has no effect on the formula off zero. Conversely with the time angle in $I$, successively conditioning in each spatial axis bounds the joint measure there by $C_0 E_{\rm law}|O|^2$ times spatial Haar, as in MA63 (6). This uses the cone with each spatial axis as transfer direction, obtained by the same swaps. No removal of the common origin by ergodicity is needed. Hence the spatial marginal alone has density bounded by $C_0 E_{\rm law}|O|^2$. Sum pieces by Cauchy.

Apply (5)'s variance argument at spacing $w$ instead of two, now against polynomials in the **coarse** spatial translates. Its left weight becomes $2e^{-(w-2)E}/(1-e^{-wE})$ and its momentum variable is $wp$ modulo $2\pi$. For $wh\le1$ this weight is at least $c/(wh)$ through energy $h$, where the coarse momentum is in a cube of side $C_0wh$. This gives (6) by integration. For a larger band use raw contraction.

The cone gives an actual exponential outside any fixed momentum neighborhood. It gives no positive minimum inside one. In particular (3) and (6) do not bound the full finite-circle supremum at moving time. A derivative of a free massless scalar gives a test of the fourth power. No vacuum or continuum identification follows here. Independent checks pending.
