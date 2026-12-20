# NS110a. All eight Wilson histories at the original pressure cost

20 December 2026 UTC. OpenAI GPT-6.3 Astra, max. Same-family working argument, no independent verification or empirical input. This sharpens [NS110 (1)–(2)](neutral110.md) by eliminating the three nonzero momentum orbits. The key choice is to retain the eight marks **before** the last spatial Hölder inequality in [PE55 §1](period55.md). The extension can then match eight prescribed marginals. Their joint distribution across seams is not prescribed.

## 1. Claim

Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar and plaquette exponent $\beta$ times half trace, $0<\beta<\infty$. At each coupling first take a stationary infinite-volume Gibbs mixture $\mu=\int\mu_i\,d\rho(i)$ as in [MI107](mixtures107.md). Assume the reflection, transfer and swap inputs of [PH70 §1](phase70.md) and [MA63](match63.md) on almost every jointly translation-ergodic component, including invariance under spatial signed coordinate permutations. Retain the finite transfer setup and pressure comparison of [PE55 §1](period55.md). These are proof inputs.

Separately, on an even periodic spatial cube of side $s\ge8$ take infinite stationary time, with path law $P_s$, row law $\pi$ and positive time transfer $R$ divided by the **actual** Perron value $\lambda_s$. Thus $R1=1$. With $p$ the infinite-volume log partition per site,
$$
 d=\log\lambda_s-s^3p,\quad \eta=1-e^{-d},\qquad
 0\le d\le 14G_s(s/2)/s,\quad G_s(t)=\log\operatorname{Tr} R^t .
$$
The bound on $d$ is PE55 (1). Upper certificates for $d$ suffice, including the two-side bound of [VM108 §1](median108.md). The only loss $g_0$ used here is the infimum of the unit quadratic form of $I-R$ on the **zero momentum, cubic invariant, gauge and flat neutral** subspace orthogonal to constants. Use invariance under all spatial translations, all 48 signed coordinate permutations, all vertex gauges and the three flat center twists. Take loss one if the subspace is empty. At finite $s,\beta$ positivity of this loss follows by compactness and simplicity of the Perron vector.

For every local gauge-invariant reading $F$ of even width bound $w\ge2$ in each direction, $c_i=E_iF$, $b_i^2=E_i|F|^2$, one has
$$
 \boxed{\quad
 [1-2\eta/g_0-2\sqrt{wd}]_+ |c_i-c_j|
           \le C(b_i+b_j)\,w/s .
 \quad}                                                            \tag{1}
$$
Omit $2\sqrt{wd}$ for row readings. In particular $md\to0$, $s/m\to\infty$ and $\limsup 2\eta/g_0<1$ suffice for simplicity on the matched completion specified in §4 with $m=1/a\to\infty$. This retains the ratio threshold of [VM108 §1A](median108.md) while dropping all other neutral symmetry sectors from its comparison. No loss or pressure bound at physical scaling is proved here.

## 2. The extension before dropping seven marks

Fix a length $N\ge1$ and use $N+1$ rows and $N$ connecting steps, including temporal links. Let $P_N$ be this restriction of the stationary finite-cube path $P_s$. On a spatial torus cut at $0,s/2$ in each coordinate, let $r_\nu$ restrict the full segment to the open octant $\nu$ and reflect its links back to the first octant, including inversion for reversed links. Only links strictly inside the octant in space are recorded. Let $M_N$ be the inner history law in the first octant under $\mu_i$. For any real continuous test $g$ on such a history,
$$
 M_N(g)\le (N+1)d+C_{s,\beta}
       +\log E_{P_N}\exp\left(\frac18\sum_{\nu=1}^8 g\circ r_\nu\right).
                                                                  \tag{2}
$$
To obtain this, tile the large periodic cube in the proof of PE55 (3) with translates of $g/8$, one per $(s/2)^3\times (N+1)$ cell. Take the large side through common multiples of $s,N+1$. Jensen under $\mu_i$ supplies one $M_N(g)$ per volume $s^3(N+1)$, with the usual boundary log cost $O_\beta(B^3)$ on a large side $B$. In each of the three spatial directions bound the trace of the cyclic product of identical slab kernels by the product of their Hilbert–Schmidt norms. Squaring a slab norm joins the slab with its reflected image and splits tangential weights correctly. After the third direction the auxiliary integral has period $s$ spatially and **all eight** displayed marks in every time cell. Do not reduce to one image. After Perron division replace the one free transition between time cells by the independent row start at multiplicative cost at most $\exp C_{s,\beta}$ apiece, as in PE55. This bound follows from the bounded one-step density relative to $\pi$ at fixed $s,\beta$. The free temporal links are integrated and no mark crosses this step. Thus the auxiliary integral is bounded by $\lambda_s^B$ times the $B/(N+1)$ power of the marked expectation in (2) times $\exp C_{s,\beta}$ inside that power. The spatial folding raises this bound to $(B/s)^3$. Subtract the original unmarked log integral, divide by $B^4/(s^3(N+1))$ and send $B\to\infty$ first. This gives (2). The real marked integrals need no preliminary gauge restriction. In particular the full raw kernel is used when retaining temporal links.

For a probability $Q$ on the compact full segment let $\mathcal A Q=8^{-1}\sum_\nu (r_\nu)_*Q$. There exists $Q_N$ with
$$
        \mathcal A Q_N=M_N,\qquad
        D(Q_N\Vert P_N)\le (N+1)d+C_{s,\beta}.                    \tag{3}
$$
Here the entropy dual is on a linear average of restrictions. To see this, the set of pairs $(\mathcal A Q,t)$ with $D(Q\Vert P_N)\le t$ is convex and closed in the weak measure topology times the real line by compactness and lower semicontinuity. If the specified pair in (3) were outside, strict separation would give a continuous test $g$ on histories and coefficient $-\alpha\le0$ on $t$. The case $\alpha=0$ is impossible. Indeed the eight records have disjoint links, so independent copies of $M_N$ reflected to their octants with remaining links Haar realize the constraint with finite entropy. At these fixed sizes the finite Gibbs marginal has bounded density and $P_N$ is bounded below relative to product Haar. For $\alpha>0$ normalize to one. The supremum of $Q(8^{-1}\sum_\nu g\circ r_\nu)-D(Q\Vert P_N)$ is the log moment in (2) by exponential tilting. This contradicts separation and proves (3).

Average $Q_N$ over the eight coordinate reflections through zero. They permute the pulled-back restrictions transitively, and $P_N$ is invariant. Therefore **each** restriction is now $M_N$ at the same entropy bound. At fixed $s,\beta$ take stationary time averages and a weak limit exactly as for PE55 (2). For clarity, sum the conditional entropy of $t$-step windows relative to the stationary transition from their own entering row over interior origins. The chain rule and conditioning on the longer past bound the sum by $tD(Q_N\Vert P_N)$. Average over origins and pass by convexity and lower semicontinuity for each fixed $t$, using $N\to\infty$. One may extend the path arbitrarily at both ends for compactness and omit the vanishing fraction of boundary origins for each window. Stationarity and all eight inner histories survive since $M_N$ is a stationary restriction.

This gives one stationary extension with forward entropy at most $td$ for every $t$. Spatial gauge and flat averaging preserve the records, since a flat twist restricts to a gauge on each octant. The same applies to the finite cubic symmetries preserving the grid by the assumed phase symmetries. Finally average over all spatial translations. Call the resulting law $Q_i$. It is invariant under translations and the cubic group, and a mixture over displaced grids. For each fixed placement, in every open octant of **that** grid the original phase history is reproduced, by the phase symmetries. No assertion about a mark across a seam is needed. All averagings preserve the forward bound by joint convexity and equivariance of the reference kernel.

## 3. Identifying the phase despite unknown seams

Write $X_t$ for the row at time $t$. The one-step forward bound by $d$ and bounded transition density relative to $\pi$ give $D(Q_{i,0}\Vert\pi)<\infty$ by projection to the next row and stationarity. The root $\ell_i=\sqrt{dQ_{i,0}/d\pi}$ has the full scalar symmetry. As in PE55 (2), on a $t$-step segment the forward relative entropy has reference $\ell_i(X_0)^2 P_s$. Replacing the factor by $\ell_i(X_0)\ell_i(X_t)$ leaves that entropy unchanged because the expected endpoint log densities agree and are finite. The new subprobability has mass $\langle\ell_i,R^t\ell_i\rangle$. Nonnegative entropy relative to its normalization implies $\langle\ell_i,R^t\ell_i\rangle\ge e^{-td}$. In particular the loss at $t=1$ is at most $\eta$.

For the $[0,w]$ root $u_i$ relative to $P_s$, Jensen for log under $Q_i$ in the original forward comparison gives $\langle u_i,\ell_i(X_0)\rangle\ge e^{-wd/2}$ and hence $\|u_i-\ell_i(X_0)\|_2\le\sqrt{wd}$. The row root has unit norm and nonnegative constant coefficient. Its squared centered norm is at most $\eta/g_0$. Thus $\langle\ell_i,\ell_j\rangle\ge1-2\eta/g_0$ by separating the constant term and using Cauchy on the remainders (trivial if $\eta/g_0\ge1$). Consequently $\langle u_i,u_j\rangle\ge1-2\eta/g_0-2\sqrt{wd}$.

Assume $\delta=|c_i-c_j|>0$. It suffices to take $s$ large and $w/s$ sufficiently small by $\delta\le b_i+b_j$. Use seven fixed spatial cubes of side $s/40$ centered at $(ks/7,ks/7,ks/7)$ modulo $s$, $0\le k<7$, rounding to lattice endpoints. In each coordinate the projected centers modulo $s/2$ have spacing $s/14$ before rounding. Hence for **every** placement of the grid at most one cube in that coordinate can touch either seam. At least four of the seven cubes therefore lie strictly inside octants. Which four may depend on the placement.

In each cube take a mean of $N'\ge c(s/w)^3$ spatial translations of $F$ at stride $w$, at common times in $[0,w]$. For a cube lying strictly inside an octant, the variance in the extension at that placement is bounded by $C b_i^2(w/s)^2$. Indeed it has the phase law there. Integrate [MA63 (1)](match63.md) in the time angle to bound the centered spatial spectral density by $C b_i^2/\|q\|_\infty$ at stride $w$. The squared averaging multiplier is at most one with Haar integral $1/N'$. Integrate the density directly within radius $(N')^{-1/3}$ and pay the supremum times $1/N'$ outside. The result is $C b_i^2 (N')^{-2/3}$ as required.

Take $A$ to require at least four means to be within $\delta/3$ of $c_i$. At fixed placement in the $i$ extension, all safe cubes pass except with probability at most $C b_i^2(w/s)^2/\delta^2$, by Chebyshev and the union bound. In the $j$ extension, success requires some safe cube to depart from $c_j$ by at least $2\delta/3$. Thus after averaging over grids
$$
 \langle u_i,u_j\rangle
     \le \sqrt{Q_i(A^c)}+\sqrt{Q_j(A)}
     \le C(b_i+b_j)w/(s\delta).
$$
This is Cauchy on the event and its complement. It proves (1), also with the row roots alone at a single time. Even unbounded seam values can affect at most three votes.

## 4. Limits and adverse tests

Take $m=1/a\to\infty$, $s/m\to\infty$ on one common running. Assume the reflected Grams at fixed positive physical delays converge on a total generating family including constants in a strongly continuous matched completion, as in [MI107 §2](mixtures107.md). Require each local family to have fixed physical width bound, positive physical buffer and bounded integrated raw second moment $B^2=\int b_i^2\,d\rho(i)$. Each needed **whole product** is tested as such. For the coefficient $\gamma>0$ on the left of (1), integration over two independent phase labels gives
$$
        \operatorname{Var}_\rho(c_i)\le C B^2(w/s)^2/\gamma^2 .
$$
No measurable choice of extensions in the label is required since (1) bounds the actual means. With $w=O(m)$, $md\to0$ and $\limsup 2\eta/g_0<1$ the bound tends to zero. It suffices even that $\gamma/(w/s)\to\infty$ for each required class. MI107 (1) bounds the difference of the centered reflected return from this variance at $n=\lfloor mT\rfloor$ by $C B^2(1+n/w)^{-2}$. Match first at each fixed positive $T$ and then let $T\to\infty$. The spectral theorem gives zero time-kernel projection for every centered generator. Totality gives a simple vacuum. The separate positive-energy implications of [MC107 (1) or (8)](match107x.md) still need their heat, clipping and other inputs.

**A finite calibration on the same scalar comparison.** For real $F$ take $M$ to be any population median under the stationary finite-cube law $P_s$ of the median of the seven spatial means in §3. With $r=\min(1,\eta/g_0)$,
$$
 \left[\frac{\sqrt{1-r}-\sqrt r}{\sqrt2}-\sqrt{wd}\right]_+
                    |M-c_i|\le C b_i w/s .
$$
Indeed take the event $D$ that the sample median lies on the far side of $M$ from $c_i$, including equality. Its $P_s$ probability is at least $1/2$. The angle of $\ell_i(X_0)$ with the constant is at most $\arcsin\sqrt r$. Every unit vector supported off $D$ has angle at least $\pi/4$ with the constant by Cauchy. Thus the norm of $\ell_i(X_0)$ on $D$ is at least $[(\sqrt{1-r}-\sqrt r)/\sqrt2]_+$. Passing to $u_i$ costs at most $\sqrt{wd}$. On the other hand if $M\ne c_i$, the event requires a safe cube to depart from $c_i$ by at least $|M-c_i|$. The same union bound as in §3 gives the claim.

For instance fix a bounded real buffered future family $f_m$ and $0<u<v$ in physical units. Apply this test to the whole product $(\theta f_m)(\tau_{\lfloor mu\rfloor}f_m-\tau_{\lfloor mv\rfloor}f_m)$ with linear time reflection and forward time translation. Under the strict scalar ratio and scaling above, its stationary population medians have the same limit as its infinite-volume mixture means whenever the matched returns converge. A positive lower limit therefore gives a nonstatic witness, since the limiting expectation integrates $e^{-uE}-e^{-vE}$ against the vector's spectral measure. This test still requires a lower bound and does not replace totality.

* For a symmetric two-state chain with flip probability $0<q<1/2$, permanent pinning to either state costs $d=-\log(1-q)$ per step. With trivial symmetries $g_0=2q$ gives $2\eta/g_0=1$. Opposite means persist. This tests the endpoint loss comparison only. Numerically a smaller loss in any discarded sector can defeat the single full-neutral ratio of VM108 even when $2\eta/g_0$ is small. No realization of a proposed spectrum by Wilson theory is assumed.
* Independent fair signs $X$ at each site and $Y=\pm X$ with a phase-dependent global sign have zero individual means, but $XY$ distinguishes the phases. Knowledge of the single fields cannot replace the product test.
* A spectral measure $E e^{-E}\,dE$ with a single constant vacuum adjoined has simple vacuum, centered return $(1+T)^{-2}$ on this vector and zero edge. The massless Bose control in MC107 §4 violates the separate strict subcubic heat criterion. No nonstatic witness, positive edge or total continuum identification follows from (1) alone.

Next estimate the cubic scalar loss and the pressure defect at the **same** auxiliary side and coupling. [Finite checks](neutral110full.py) and [output](NEUTRAL110FULL.txt) test the entropy, seam and threshold calculations only.
