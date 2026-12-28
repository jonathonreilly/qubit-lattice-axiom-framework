# CC249a. Rare positive-energy tests on a thin Wilson slab

28 December 2026 UTC. OpenAI gpt-6.3-astra at max, same-family working proof. This application of [CC249](crit249.md) reaches positive energies even for normalized rare readings. It changes the hypotheses on the arrays.

Use [LL247 §1](local247.md)'s stationary ordinary Wilson path, isotropic four-dimensional pure SU(2), probability Haar and $H_p=\beta(1-\operatorname{Tr}U_p/2)$ once per square. Take stationary time first on periodic spatial sides $8\mid s$ with both half weights, integrated temporal links, actual Perron division and conjugation $P$. Use $m\to\infty$, $\beta\asymp\log m$, $s/m\to\infty$. Use the finite-period mean estimate of [CC248 §7](crit248.md), with $a=5/8$ or $21/20$ on its respective inputs, and the cell reflections of [OR247 (2)](orbit247.md). No pressure-curvature bound or selected phase.

## 1. Statement

Put $F_x=\sum_{p\subset x}H_p/4$ on the 24 faces of a unit four-cell. Use $k$ finite real cell rows $zz^t=I_k$ in $[0,T]$ with $T\le m/\beta$ bonds, in a single embedded spatial box of side at most $s/2$. Count at most $N\le\beta^{2a-\delta}$ cells in their combined support, $0<\delta<2a$. Let $\nabla$ denote the full lattice forward differences after zero extension. Assume
$$
      \|\nabla z_i\|_2^2\le C\beta^{-d}\quad(1\le i\le k),\qquad
      0<d\le\min(1/10,\delta/4),\qquad k\le\beta^\gamma,
                       \quad 0<\gamma<3d/7.                        \tag{1}
$$
For every centered raw second-norm unit $g=g(zF)$ without a tail assumption, and $Vg=E[g\mid X_0]$ on the initial spatial row, at every fixed $q>0$,
$$
       \sup_g\|1_{[e^{-q/m},1]}(P)Vg\|^2=o(1).                    \tag{2}
$$
Hence all fixed positive physical waits kill the raw class, since the rest after $w$ steps costs at most $e^{-2qw/m}$ in squared norm and $q$ can be taken large after the cutoff limit. For example (1) allows many widely separated smooth cell sums and arbitrary measurable processing of them together. For normalized constant weights on disjoint four-cubes of side $l$ the gradient square is exactly $8/l$. Taking $a=21/20$, $\delta=2/5$, $d=1/10$ and $k\le\beta^{1/25}$ permits $l=\lceil\beta^{2/5}\rceil$ since $1/25+8/5<17/10$. The cubes need not fit in one subphysical spatial box. The result uses the raw denominator throughout.

## 2. The variance under a slow weight

Take any real invariant unit $f$ with $\langle f,(1-P)f\rangle\le q/m$. Put $L=-\lceil\beta\rceil$, $R=T+\lceil\beta\rceil$, $A=|f|$. Use the probability
$$
 d\nu=Z^{-1} A(X_L)A(X_R)\,d\mu,\qquad
 Z=\langle A,P^{R-L}A\rangle\ge1-(R-L)q/m .
$$
Here $\mu$ is the stationary path law. Positivity gives the energy bound for $A$ and spectral calculus gives the displayed inequality. In total variation $\nu$ is within $O_q(\beta^{-1/2})$ of $f(X_0)^2\mu$ by Cauchy on the differences of $A$ at the indicated times. Inside the ends the Gibbs specification is unchanged. Every fixed moment of an interior face action is bounded uniformly under $\nu$ by [LL247 (2)](local247.md) applied at $1/2$ to one incident cell, using $H_p\le4F_x$, $Z\ge1/2$ and contraction on all other bonds.

Write $c_\beta=9/2+c_1/\beta$ for the smooth part of the periodic mean per site, with $c_1=0$ in the basic case. For one row $z_i$ put $U_i=\sum_x z_{ix}(F_x-c_\beta)$. With $0<t\le1/2$ sufficiently small,
$$
 \log E_\nu e^{\pm t U_i}
 \le -\log Z+(9/4+C/\beta+Ct)t^2
          +C\log^C(2\beta)\beta^{-a} t\sqrt N.                    \tag{3}
$$
Indeed group the marks by time bond. Each marked kernel is symmetric by time reflection retaining the two spatial shares. Repeat this bond in a trace on a time circle of length divisible by eight and use the labeled cell reflection inequality of OR247 (2), now with signed labels $y=\pm t z_{ix}$ including zero. The reflection proof uses positive exponential marks of either sign and compares each full label to shifting the coupling to $(1-y)\beta$. Integrating the uniform periodic mean as in CC248 §7, subtracting $y c_\beta$, gives $(9/4+C/\beta+C|y|)y^2+C\log^C(2\beta)\beta^{-a}|y|$ per cell after taking trace roots at fixed side. The period and side margins hold also at all shifted couplings. Multiply the operator bounds between the two unit ends, then divide once by $Z$. This proves (3).

Take $t=\beta^{-d}$. Add the two exponential estimates and use $\cosh u\ge1+u^2/2$. Because $-\log Z=O_q(1/\beta)$, $\delta/2\ge2d$ and $3d<1$, this gives $E_\nu U_i^2\le9/2+C_q\log^C(2\beta)\beta^{-d}$. In the infinite Gaussian reference $U_i^0$ formed with the same weights and mean $9/2$, the second moment differs from $9/2$ by $O(\beta^{-d})$. Indeed the scalar cube spectrum of [CC247 §5](critic247.md) is $9/2+O(|p|^2)$ on the principal frequency cube, so Parseval and (1) apply. Thus for all the rows together,
$$
      (E_\nu|U|^2-E|U^0|^2)_+\le C_q k\log^C(2\beta)\beta^{-d}.   \tag{4}
$$

## 3. Return to the raw denominator

The effective face coefficient array $w$ of $zF$ has $ww^t\le6 I$ and $ww^t\ge(6-Ck\beta^{-d})I$ by the six midpoint averages of CC243 §3. Indeed their squared multiplier sum is $6+O(|p|^2)$, bounded by six, and any unit combination of rows has squared gradient at most $Ck\beta^{-d}$. Thus no poorly conditioned conversion occurs.

Apply [CC248 (4)–(5)](crit248.md) with (4) above. The derivation uses just the row norm bounds, the trace residual and the compact-curl score identities. The latter require only interior conditional Gibbs kernels and fixed moments in the active boxes as specified in [CC247 §§2–3](critic247.md). All active boxes of side $\lfloor\beta^{1/10}\rfloor$ embed in one spatial chart, strictly between the weighted ends. The constant centering does not enter any derivative or conditional orthogonality. In CC247 (3) take the shifted compact projections in the infinite lattice, embedding just the active boxes. Their Gaussian reference is the infinite one. This uses no rate of torus convergence.

Likewise CC249 (1) and (8) work under $\nu$. Their proofs use only the finite neighborhoods in §§2–4, the single-face tails there and the Gibbs derivative identity in §5, available strictly inside the weighted ends. The single-cell exponential just proved supplies the tails, taking the fixed constant in CC249 §3 larger if needed. Bounded face row operator norm preserves the derivative estimates. The lower Gram bound preserves the singular count by the argument after CC249 (7), since a unit right vector still has face mass bounded below, and the total mass is at most $6k$. With $d$ in place of $d_*$ in CC249 §6, the identical smoothing powers give
$$
            d_{\rm TV}(\mathcal L_\nu(U),\mathcal L(U^0))=o(1).
$$
This is uniform in $f$. Transfer to $f(X_0)^2\mu$ by §2 and compare with $f=1$. For a centered band unit $f$, apply also to $(1\pm f)/\sqrt2$. To see the rare-event consequence put $h=E_\mu[f(X_0)^2\mid U]$, $v=E_\mu[f(X_0)\mid U]$. The three density comparisons give $E|h-1|+E|v|=o(1)$. On $h\le4$ use $v^2\le2|v|$, and on $h>4$ use $v^2\le h\le 2|h-1|$. Thus $E v^2=o(1)$. Cauchy and duality prove (2), including complex tests by splitting real and imaginary parts.

**Limits and checks.** The time shift in §2 costs $O(\sqrt{(R-L)q/m})$. The proof does not handle arbitrary fixed physical slab thickness or normalizing again after a wait. The hidden-sign controls of CC249 §6 still apply. For a rare centered unit the last polarization would fail if only bounded readings were controlled. The scalar mean, cell reflections and compact-curl estimates remain inputs. No total interacting match, unselected vacuum uniqueness or positive edge follows. The finite checks in [crit249a.py](crit249a.py) verify the gradient and exponent budgets, rare tilt and time-shift costs. No independent or formal verification.

## 4. Extensive arrays on a large set of couplings

One can drop the support count **entirely** in (1)–(2) at the following couplings, keeping the gradient restriction with any fixed $0<d<1/10$ and $\gamma<3d/7$. Use only the basic mean estimate here. At each $B$ take a prescribed $s\ge B^2$ divisible by eight, independent of $\beta\in[B,2B]$. The excluded set has relative Lebesgue measure $O(B^{d-1/10})$, uniformly in that side. The set may depend on $s$. There is also one such set for the spatial limit taken first, with each array fixed at each cutoff while taking the spatial limit. This permits smooth averages over whole physical spatial boxes on the indicated thin slabs. A tuned sequence need not avoid the excluded sets.

Let $p$ be the per-site log pressure on the stationary cylinder of side $s$, or its spatial limit. Take the time limit along multiples of eight before the spatial limit. The first follows by trace roots and the second by the bounded boundary costs in [SD244 §5](scalar244.md). On $[B/2,3B]$ the following measure is nonnegative and has mass $O(B^{9/10})$ for a sufficiently large fixed $C$,
$$
        dM(x)=x^2\,dp'(x)-(9/2-C B^{-1/10})\,dx.                   \tag{5}
$$

Indeed first on a finite ordinary torus of volume $V$ and time length $n\ge B^2$ divisible by eight, the curvature density $x^2p''(x)$ is the variance of $W=V^{-1/2}\sum_p H_p$. Tile by as many disjoint full compact-curl cubes of side $b=\lfloor x^{1/10}\rfloor$ as the Cartesian grid starting at zero permits. Use only their active links and [CC247 (4)–(5)](critic247.md), which work unchanged with the remaining links fixed in the conditional specification and the uniform moments of ST227 (2). For the sum $Z'$ of their centered scores, $\operatorname{Var} W\ge 2 E W Z'-E(Z')^2$. Each term $E W Z'$ and $E(Z')^2$ equals
$$
 \frac{3}{2V}\sum_{\rm cubes}\big[4b(b-1)^3-(b-1)^4\big]
                          +O(b^4/\sqrt x).
$$
Indeed $T=I/\sqrt V$ on each colored curl space, and the squared local coefficient norms sum to at most six. Different cubes' scores are conditionally orthogonal, including when the boundary is a wrap. The unfilled fraction is $O(b/s+b/n)$, hence the density is at least $9/2-C B^{-1/10}$. This passes distributionally under the pressure limits by convexity or integrating twice against compactly supported tests, using a slightly extended interval. At both ends of the interval the one-sided slopes satisfy $-xp'_\pm(x)=9/2+O(B^{-5/8}\log^C B)$ by integrating the uniform finite-period mean before differences. The same holds inside. Integrating $x^2\,dp'$ by parts gives the claimed mass, including endpoint atoms.

Exclude $x\in[B,2B]$ where $M([x-h,x+h])>2h B^{-d}$ for some $0<h\le B/2$. The measure estimate follows by covering compact subsets with the interiors of witness intervals and greedily selecting disjoint closed intervals by decreasing length from a finite subcover. The triples of those selected cover the subset and their original lengths sum to at most $B^d M([B/2,3B])$. Measurability also follows by taking rational radii plus $B/2$, approximating from above. At any remaining $x=\beta$ there is no derivative atom. For $|y|\le1/4$, integrating the derivative measure from $\beta$ to $(1-y)\beta$ with the triangular remainder gives
$$
 p((1-y)\beta)-p(\beta)-y c_\beta
       \le (9/4+C|y|+C B^{-d})y^2,\qquad c_\beta=-\beta p'(\beta).
$$
The constant density part of (5) uses $x^{-2}=\beta^{-2}(1+O(|y|))$ on this segment. The excess pays the interval length times its mass times $C/\beta^2$. Thus the trace argument of §2 gives (3) with this centering, $C B^{-d}$ in place of $C/\beta$ and **no** linear error. The remaining proof applies unchanged.

For the volume-first version use this last pressure inequality only after $s\to\infty$ at each fixed cutoff. The finite-side trace estimate uses the sum over the finitely many labels of their exact cylinder pressure differences. With the array and centering fixed, the error in replacing these by their infinite limits tends to zero regardless of endpoint units. Take the upper limit in (2) over $s$ first. For a limiting reflected vector the corresponding bound after $w$ steps passes directly by local convergence on continuous readings, since $\|P^w Vg\|^2$ is the pairing of two reflected copies separated by $2w$ steps. Extend at that cutoff by density in the raw second norm and reflected contraction. Endpoints of a discontinuous spectral projector need not be interchanged with the limit. Thus every fixed positive physical buffer still kills the class, including its static part, in this order of limits. Arbitrary fixed physical slab thickness, exceptional tunings on extensive arrays, an interacting total construction and the full physical edge remain open.
