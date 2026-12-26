# MC214. Separated Wilson products from typical placements

26 December 2026 UTC. Same-lineage working argument. Use one spatial-volume-first law at each cutoff of the ordinary isotropic four-dimensional SU(2) Wilson model. The action is $\beta\sum_p(1-\operatorname{Tr}U_p/2)$ with probability Haar. Both spatial half weights, temporal integration and the actual Perron division enter the stationary transfer. Assume [AX211b §§1–2](axes211b.md)'s positive reflected transfers, cones, axial symmetries and joint translation ergodicity, together with coordinate permutations on this **same law**. Use [AZ212c (1)](shell212c.md) as an input. No interchange with a finite torus is made. The result is conditional and concerns identification and vacuum simplicity. No mass-gap lower or interacting signal is assumed in the proof of simplicity.

## 1. A condition on typical placements

Take inverse spacings $m\to\infty$, for example a prescribed $\beta\asymp\log m$. Use a countable family of gauge-invariant marks $h_{j,m}$ closed under conjugation and signed coordinate permutations. Each is supported within $o(m)$ links of its center in **all four** coordinates. For each mark and fixed finite $p\ge1$ assume $\log^+\|h_{j,m}\|_{p,\mathrm{raw}}=o(m)$. Polynomial normalizations are allowed. Include the constant.

For each fixed list of $k\ge1$ marks use successive relative spacetime displacements $y_i\in m^{-1}\mathbb Z^4$ with strictly positive time coordinates, $1\le i<k$. Put the first center at $(\lfloor bm\rfloor,0,0,0)$ in lattice units, $b>0$ fixed, and add $m y_i$ successively. Let $V_m(b,y)$ be the time-reflected vector of the product. On **each fixed closed rectangular box** $Q$ of relative coordinates with nonempty interior and time coordinates strictly positive require
$$
 \lim_{K\to\infty}\limsup_m
 \frac{\#\{y\in Q_m:\|V_m(b,y)\|>K\}}{\#Q_m}=0,\qquad
 Q_m=Q\cap m^{-1}\mathbb Z^{4(k-1)}.                              \tag{1}
$$
Use every fixed $b>0$ and the singleton convention for $k=1$. Each ratio counts geometries. It is not a Wilson probability of a large field value. Pointwise bounded norms for almost every fixed set of relative coordinates rounded down imply (1), by integrating the indicators, allowing a vanishing boundary strip. There is no bound as time differences shrink.

**Consequences.** On every such box the ordinary moments of every fixed list are uniformly bounded. They admit locally bounded holomorphic approximations on fixed complex neighborhoods of each interior point with mesh errors $O(e^{-c m})$, $c>0$ depending on the box and order. A single subsequence gives locally uniform convergence on strictly time-ordered configurations, including moving geometries approaching such configurations. The limit is real analytic there. One obtains a separable Hilbert match with strongly continuous time evolution and spatial translations on the completion of the positive-time words and the constant. Its vacuum is simple, including products of every fixed length. For every centered such word $v$ in the limit,
$$
         \langle v,e^{-TH}v\rangle=O_{v,\epsilon}(T^{-2+\epsilon})
           \qquad (T\ge1,\quad 0<\epsilon<2).                     \tag{2}
$$
Conversely locally uniform boundedness of all strictly time-ordered ordinary moments implies (1) immediately by reflection. No estimate at coincident times, distributional extension or identification with the full physical theory follows.

## 2. A finite mesh estimate

Here is the analytic step used to pass from (1) to a bound on **every** placement. Let $\Gamma=\prod_{j=1}^d\Gamma_j$, each coordinate grid in $[-1,1]$ of size $L_j$ with spacing at least $1/L_j$. Set $N=\lfloor\min_j L_j/16\rfloor\ge1$, $C=512$, $\epsilon_1=1/4$ and for $d>1$
$$
       \epsilon_d=\min(2^{-d},\epsilon_{d-1}/(4(d-1))).
$$
Choose $\rho>0$ so that $r_1=\rho$, $r_j=C^{j+1}r_{j-1}$ for $2\le j\le d$ satisfy $r_d<1/2$. Fix $R>2$ with $3/(R-1)\le \rho^2$.

Suppose $f$ on $\Gamma$ extends on each coordinate line separately to a function holomorphic on a neighborhood of the closed complex disk of radius $R$ about zero. On every line the disk bound is $K\rho^{-N}$, $K\ge1$. In **each** direction all but a fraction $\epsilon_d$ of lines have disk bound $K$. Lines are indexed by the other coordinates. There is a polynomial $P$ of degree $<N$ separately with
$$
 \sup_{|z_j|\le2}|P(z)|\le A_d K,\qquad
 \max_\Gamma |P-f|\le A_d K r_d^N.                                \tag{3}
$$
The constants $A_d$ can depend on dimension. The line extensions need not be given on any joint complex domain.

**One variable.** From at least half of one grid choose $1\le n\le N$ nodes spaced by $1/(8n)$ or more. Each choice removes at most $1+L_j/(4n)$ candidates. The sum of absolute Lagrange weights on $|z|\le2$ is at most $(48n)^{n-1}/(n-1)!\le C^n$ by the ordered spacings. For disk bound $D$ the interpolation error there is at most $2D(3/(R-1))^n$ by integrating the Cauchy kernel times the ratio of node polynomials on the circle of radius $R$ (here $R\ge4$). Consequently for any tensor polynomial of degree $<n$ separately, a bound on a fraction $\ge1-2^{-d}$ of the mesh extends to the complex polydisk of radius two at cost $C^{dn}$. Indeed for at least half the last-coordinate levels the fraction in the remaining grid is $\ge1-2^{-(d-1)}$. Induct there, then interpolate the last variable.

**All variables.** Prove (3) with $n$ in place of $N$ in the degree and error for **every** $1\le n\le N$, keeping the original line hypotheses. For $d=1$ the sole line is good, so use the preceding interpolation. For $d>1$ write a grid point as $(x,y)$ with $y$ last. For at least half of the $y$ levels the first $d-1$ directions simultaneously meet the inductive good-line fractions. Indeed the excluded fraction is at most $(d-1)\epsilon_d/\epsilon_{d-1}$ by counting. The original $N$ can be kept throughout, since the remaining grids have sizes at least $16N$.

Choose $n$ well-spaced such levels and interpolate in $y$ their inductive degree-$<n$ polynomials in $x$, obtaining $P_n$. At any mesh point
$$
 |f(x,y)-P_n(x,y)|\le A_{d-1}K(Cr_{d-1})^n+2D_x\rho^{2n},         \tag{4}
$$
where $D_x$ is the last-line bound. This compares first to interpolation of the true values, then charges the errors of the $n$ level polynomials. On the good last lines use $D_x=K$. Hence for $1\le n<N$ the bound on the full polydisk of radius two is
$$
  \|P_{n+1}-P_n\|_\infty
       \le 2(A_{d-1}+2)K C^{d(n+1)}(Cr_{d-1})^n
       =2(A_{d-1}+2)K C^d r_d^n .
$$
This uses the polynomial estimate on a fraction at least $1-2^{-d}$, even if all bad lines meet one another. At $n=N$ in (4) use $D_x\le K\rho^{-N}$ everywhere. Summing the geometric differences backwards gives the error at every $n$. Since $P_1$ is a constant bounded by $A_{d-1}K$, summing forwards bounds the polynomials. This proves (3). Using only (4) at $n=N$ would leave a potential cost $C^N$ in the complex bound.

## 3. The cost of a Wilson slice

For the ordinary moment of a fixed ordered list of length $k\ge2$, use the $d=4(k-1)$ individual relative coordinates. Work on a sufficiently small fixed box with time gaps $\ge\delta>0$. Cut at gap $i$. In physical units reserve $b=\delta/8$ to each side. Reverse and conjugate the earlier word in time, and translate the two resulting words so the nearest center in each starts at lattice time $l=\lfloor bm\rfloor$ and spatial position zero. Write their vectors as $L_i,B_i$. By undoing reflection and the translations the moment is
$$
      \langle L_i,R_0^{m y_i^0-2l} U_{m\mathbf y_i} B_i\rangle .     \tag{5}
$$
All other displacements enter only those two vectors. The earlier word uses the reversed order and reversed spatial displacements. Its factors include the time-reflected conjugate marks. Fixed positive gaps and the $o(m)$ support condition place every factor inside its assigned half-space eventually.

Extend any one coordinate of $y_i$ from its grid by the exponential in the joint spectral representation, with principal momenta $p_j$ and lattice energy $E=-\log R_0$. The cone gives $|p_j|\le4E$ by splitting at one. Every extension to a disk of physical radius $\delta/32$ about the corresponding box center is bounded by $\|L_i\|\|B_i\|$. The remaining positive time exponent absorbs the imaginary spatial displacement, and kills the infinite energy part. These are genuine disk bounds, not estimates just at the mesh samples.

Rescale the small box affinely to $[-1,1]^d$, with half widths $<\delta/(64R)$ so the required complex disks fit. At large $m$ the rescaled grids have spacing $\ge1/L_j$, and $N\ge c_Q m$. Every line bound is $\exp(o(m))$ by raw Hölder and reflected Cauchy. Thus the worst line satisfies the large cap in §2. For any prescribed fraction $\epsilon_d$, by (1) all but that fraction in each direction have bound $K$ independent of $m$, after increasing $K$ once for the finitely many cuts. Indeed the left and right internal coordinates are separate sublists of the other grid coordinates, up to signed permutation. The unused coordinates of the selected gap merely repeat lines. Counting each failing set suffices. No independence of Wilson readings is needed.

Apply (3). Single-mark means are bounded by (1) with the constant as the opposite vector. Cover compact sets of separated times and bounded displacements by finitely many smaller boxes. Extract on a countable cover and all fixed lists by compactness of the bounded holomorphic polynomials on smaller polydisks (Cauchy estimates and diagonal extraction suffice). Agreement on overlaps follows from vanishing mesh errors. This gives the asserted moment convergence. In particular bounded changes in rounding have no effect. Positivity of reflected Grams passes at every strictly positive set of times because each side contributes a list of strictly ordered times. Translation of an entire word in space and forward in time preserves the corresponding unitary and positive contraction identities by the same limit. Continuity of the Grams gives strong continuity on the span, then on its completion by contraction. Rational positions suffice by continuity. Positive time evolution is $e^{-TH}$ for $H\ge0$ by the semigroup spectral theorem.

## 4. Reaching every product and removing the vacuum

First suppose all the centers of a word differ pairwise in **each** of their four coordinates. For the centered product in a box of radius $w=O(m)$ take $n=2w+2\lceil m\rceil$. Every pairing in [AX211b (1)](axes211b.md), with all four axes used, is uniformly bounded. For axis $i$ move $i$ into time by permuting coordinates of the same law. Within each copy the new times differ strictly on the physical scale. The two copies are separated by at least two physical units. The rotated factors are in the list, so §3 bounds the pairing, including all subtractions. This works uniformly on compact sets with a positive lower bound on all coordinate separations. Joint ergodicity kills the centered cutoff atom. [AZ212c (1)](shell212c.md) then gives an $O(T^{-2})$ centered return for the word in the limit. For example take the actual future word in the box $[-w,w]^4$, use the time pairing in the parity sum at distance $\lfloor mT\rfloor$ for $T$ large and apply the parallelogram bound there. The bound uses only fixed $T$ before sending $T$ to infinity.

Such words are dense by §3. Thus the projection onto time invariants kills every centered word. This proves simplicity on the stated completion without a quantitative continuity assumption. The argument does not cover the [MX213x §4 cycle](matching213x.md), whose slow phase reaches over a fixed physical spatial cube. After a swap its internal factors need not be separated in time.

For (2) perturb center $j$ by $j x(1,1,1)$ in physical space and call the limiting centered vector $v(x)$. The kernel $\langle v(x),v(y)\rangle$ is real analytic near $(0,0)$ by §3, including the centering terms. On a complex bidisk of some radius $r>0$ it has a bounded analytic continuation in the two real parameters complexified separately. Take $a>0$ small enough that every $x\in[a,2a]$ avoids all coordinate collisions, and $2a<r/2$. Interpolate $v(0)$ from $n$ equally spaced nodes in $[a,2a]$ (use $a$ for $n=1$) with real coefficients of total absolute value $\le C^n$ by the same spacing computation. The squared norm of the error applies the evaluation-minus-interpolation functional in **both** kernel variables. Cauchy's interpolation remainder in each variable therefore gives norm error $\le C_v(4a/r)^n$, after reducing $r$ if needed. With $q=4a/r<1$ this gives
$$
       \|e^{-TH/2}v(0)\|\le C_v q^n+C_a C^n/T,\qquad T\ge1 .
$$
Take $n=\lceil\log T/\log(C/q)\rceil$ for $T>1$ and then choose $a$ small enough that $2\log(1/q)/\log(C/q)>2-\epsilon$. This is (2). There is no uniformity as the geometry, order or $\epsilon$ varies. An arbitrary vector in the closed span need not have this power.

## 5. A Wilson signal at the prescribed spacing

Now let $\beta\to\infty$ with $m\to\infty$ at **any** joint rate, after volume at each cutoff. Require the same phase to be a translation-invariant Wilson Gibbs law with the axial site and bond reflections and reflection positivity used in [TP202 §3](phase202.md). Put $a_p=1-\operatorname{Tr}U_p/2$,
$$
   h_\beta=\frac{\beta}{24}\sum_{p\ni0}(a_p-Ea_p),\qquad
   C_\beta(k)=E[h_\beta\,\tau_{k e_0} h_\beta].
$$
Here the sum is over the 24 unoriented elementary faces incident at the origin. Subtract the **same phase** means before taking any returns. This is a hypercubic scalar of radius one. Then on the microscopic inputs below,
$$
 C_\beta(2m)>0\ \text{eventually},\qquad
                 -\log C_\beta(2m)=o(m).                           \tag{6}
$$

**Scope of the microscopic inputs.** Use TP202 §3's one-face exponential moment and fixed-box Gaussian limit for the phase, based on [LS191 §2](scores191.md). Only the leading pressure difference is needed. In detail, the same-tile comparison after LS191 (3), with periods sent to infinity first, gives $p(u\beta)-p(\beta)\to-(9/2)\log u$ for fixed $1/2\le u\le2$. For a translation-invariant Gibbs law the mean of minus the six face actions per site is a pressure subgradient by Jensen on a box and the surface error in the conditional partition function. The two secants therefore give the scaled mean $9/2$ in the limit. Doubling a single strictly interior $e^{\beta a_p/2}$ in a side-three box by site reflections and enlarging the insertion to all faces gives log moment $\le3^4[p(\beta/2)-p(\beta)]$, uniformly bounded. These are exactly the inputs to the local rooted integration by parts in LS191 (4). That identity uses local conditional laws, fixed paths and the vanishing fixed-loop transport errors. It identifies Gaussian variables on finite curls. The limiting sum of color second moments of the six scaled imaginary plaquettes is nine by $|\operatorname{Im}U_p|^2=2a_p-a_p^2$. The projection onto curls has trace nine per site. Hence there is no residual second norm on any basis entry, as in LS191 §2. In particular the joint fixed-list limit of the $\beta a_p$ is half the squared norms of the three-color Gaussian curls, including convergence of second moments. This reasoning does not use the volume limit of a chosen torus as the phase's mean. Under ergodic decomposition the local conditional identities pass almost surely since a translation-invariant event belongs modulo null sets to the exterior of any finite box by approximation with far translates. Keep the required reflection and permutation hypotheses on the selected component as well. No assertion is made for arbitrary boundary selections without these properties.

**From microscopic to macroscopic.** All fixed raw moments of $h_\beta$ are uniformly bounded. For each fixed $k>2$ the limiting connected covariance is a sum of nonnegative terms by Gaussian pairing, since for two centered scalar Gaussian entries the covariance of their half squares is half the squared cross covariance. Keep a single spatial 12-face with the same orientation and base at the two points, and a single color. The Fourier diagonal of the curl projection in this component is $(s_1^2+s_2^2)/\sum_{j=0}^3s_j^2$, $s_j=2\sin(p_j/2)$, by projecting onto the two-forms containing the discrete gradient direction. Integrating the time frequency gives cross covariance
$$
 \int_{[-\pi,\pi]^3} \frac{s_1^2+s_2^2}{2\sinh\omega}\,e^{-k\omega}
                      \frac{d^3p}{(2\pi)^3},
 \qquad \cosh\omega=1+\tfrac12\sum_{j=1}^3s_j^2 .
$$
Indeed the time denominator is $2(\cosh\omega-\cos p_0)$, whose Fourier coefficients follow by geometric summation. The cube $1/(2k)\le p_j\le1/k$ gives $\ge c k^{-4}$. Thus $\lim_{\beta\to\infty} C_\beta(k)\ge c' k^{-8}$.

The actual reflected time transfer gives $C_\beta(n)=\int r^{n-2}\,d\nu_\beta(r)$ for $n>2$, with $r\in[0,1]$ and total mass at most a fixed $D\ge1$. Pad by mass at zero up to $D$. For $2m\ge k>2$ Jensen gives
$$
       C_\beta(2m)\ge D\big(C_\beta(k)/D\big)^{(2m-2)/(k-2)}.
$$
Take any fixed $k$ first. The upper limit of $-\log C_\beta(2m)/(2m)$ is at most $(8\log k+O(1))/(k-2)$. Then let $k$ increase. This proves (6) without a Gaussian approximation at growing lags.

For the proposed generator $g_m=h_\beta/\sqrt{C_\beta(2m)}$ the raw cap of §1 is therefore automatic. Its centered vector at buffer $m$ has squared norm **exactly one**. If (1) holds on the normalized products, including any other generators needed for totality, the match of §1 is nonzero above the vacuum. In fact the linear signal is then nonzero after every finite further wait by the limiting positive semigroup. This requires no retuning of the spacing. It does not give [FL213x (1)](floor213x.md)'s polynomial floor on a logarithmic trajectory. A normalization $\exp(o(m))$ may be much more costly. Even the one-mark part of (1) requires, for every fixed $0<b<1$,
$$
              C_\beta(2\lfloor bm\rfloor)/C_\beta(2m)=O_b(1).       \tag{7}
$$
This is an open, stronger shape test. It already implies $-m\log\|R_0\|_{\rm centered}=O(1)$ by spectral comparison of the two lags. It gives no positive lower bound on that edge.

## 6. What can fail

Use the independent four-dimensional Gaussian lattice fields $\phi_\delta$ of [FL213x §3](floor213x.md), with lattice covariance multiplier $[\delta^2+\sum_{i=0}^3s_i^2]^{-1}$. They have the positive transfers, cones and mixing at each cutoff. Let $G_\delta(k)$ denote the axial covariance. For $X$ any finite real linear combination of independent copies, the centered point scalar $\sin X$ has return $e^{-\operatorname{Var} X}\sinh G_X(k)$.

* With $X=\phi_{\mu/m}$, $\mu\ge0$, normalization at $2m$ grows as a positive constant times $m$. On compact separated time boxes each distinct-position covariance is $O(m^{-2})$ by Fourier inversion and the free dispersion. In a product of $l$ sines expand into signed exponentials and then expand the cross factors $e^{-\sigma_i\sigma_j G_{ij}}=1+O(m^{-2})$. Each surviving term has no isolated vertex by the sign sum, hence at least $\lceil l/2\rceil$ cross factors. This proves (1) at every order. Only pairings survive at even order in the limit, with the common variance factor canceled by normalization. The resulting Gaussian theory has one-particle edge $\mu$ and higher sectors with additive energies by the Gaussian chaos decomposition. Thus a genuinely positive edge and a massless edge both pass.
* With $X=\phi_{m^{-1/2}}+e^{-3\sqrt m}\phi'_{\mu/m}$, $\mu>0$, the full physical edge tends to $\mu$. Nevertheless at $t=1,2$ the log return at $tm$ is $-t\sqrt m+o(\sqrt m)$. For the first field, $\omega(0)=m^{-1/2}+O(m^{-3/2})$. Use the zero-lag variance as prefactor for the upper and restrict $|p|\le1/m$ for a lower with only polynomial cost and $\omega(p)-\omega(0)=O(m^{-3/2})$. The second field contributes $O(e^{-6\sqrt m})$. The sine formula gives the stated asymptotics. The normalization is $\exp(\sqrt m+o(\sqrt m))$, satisfying the raw cap and (6). The squared norm at buffer $\lfloor m/2\rfloor$ blows up as $\exp(\sqrt m+o(\sqrt m))$. Thus (7) fails even with a finite positive full edge.
* Change the preceding coefficient to $e^{-m^{1/4}}$. At every fixed positive physical time the first field is now negligible compared with $m^{-2}e^{-2m^{1/4}}$, uniformly on compact separated configurations. The sign-sum argument in the first control applies with this smaller covariance scale. All orders pass (1) and the limit has edge $\mu$, yet the unnormalized return at $2m$ is smaller than any power of $1/m$. Thus (1) plus nontrivial matching can genuinely avoid a polynomial floor.
* With $X=\phi_{\mu/m}+e^{-m}\phi'_0$, $\mu>0$, all fixed normalized product limits are those of the massive field by the first calculation. But each cutoff has edge zero, even in the cyclic return of the sine, by its nonzero first-chaos coefficient on the massless field. For any positive physical energy threshold the thrown-away weight can dominate after a sufficiently long wait. More precisely any positive spectral mass below half the threshold makes the fraction above threshold tend to zero after waiting, by the two exponential bounds. This illustrates the separate need for a fixed-interval loss on the full centered space after **all** prior waits. If that loss holds on the same laws, $\|R_0^{n_m}\|_{\rm centered}\le q<1$ with $n_m/m\to h>0$, the matched edge is at least $-\log(q)/h$ by the fixed-time Grams and density. No such Wilson upper is supplied here.

**Cost.** For a bounded word of modulus at most $B$ a single reflected product has modulus at most $B^2$. At fixed geometry, $\lceil B^4/(\eta^2\zeta)\rceil$ independent exact draws suffice by Chebyshev for absolute error $\eta$ on the squared norm with failure probability $\zeta$. To estimate the bad fraction for a fixed norm threshold $K$, take $J$ independent uniform geometries. Their exact empirical fraction costs at most $1/(4J\xi^2)$ failure probability for error $\xi$. Use the previous per-geometry bound with $\zeta/J$ to bracket the fraction using squared thresholds $K^2\pm\eta$, adding failure probability $\zeta$. Repeated factors within a word use one field. No conditioning on a favorable Wilson configuration or independence of sites is allowed. Estimating $C_\beta(2m)$ itself to relative precision costs the same bound with the unnormalized mark and tolerance proportional to the unknown return. This permits subexponential but superpolynomial costs at logarithmic running. There is no sampler, infinite-list certification or statistical guarantee for unbounded words here.

## 7. Source scope and decision

The analytic problem is related to [Jan Boman, *Siciak's Theorem on Separate Analyticity*](https://staff.math.su.se/jabo/Siciak_2017.pdf), pp. 135–136, 143–144, Proposition 1′ and proof. Two bounded real intervals have fixed complex neighborhoods and every real slice continues in its own neighborhood. Boman obtains boundedness on subintervals by Baire and propagates an extension. Here the data are on changing meshes, with only a fraction of controlled lines and a large cap on the others. The finite induction and last-degree charge in (3) are needed. Compare [Shanlin Huang, Gengsheng Wang and Ming Wang](https://arxiv.org/pdf/2411.11573), §3.2, Remark 3.9 (3.33) and Lemma 3.10 (3.34). The positive-length Remez bound is exponential in degree. The log-content version incurs a different degree loss. The mesh has zero length and we prove the needed bound by separated nodes. No extension or observability theorem is imported.

[Arshid Shabir, Bobby Eka Gunara and Mir Faizal](https://arxiv.org/pdf/2612.30552), pp. 27–31, Theorems 6.3–6.4, Hypothesis 6.5 and Theorem 6.6, require form and physical-time matrix element convergence on the comparison family, and for the spectral conclusion cutoff vacuum simplicity and common exponential decay on a dense centered subspace. Their Theorem 7.2 on pp. 33–34 additionally uses the local-field identification including an onto unitary. Here (1) gives the matrix elements on the named completion and §4 gives vacuum simplicity there. It supplies neither their exponential hypothesis nor that unitary. These are targeted primary readings of the linked texts. No archive or Lean verification is claimed.

Main code searches for Wilson vacuum products, Wilson spectral scaling and mass gap translation returned no matching code. Open-PR searches also returned broad assembly, crossover and earlier open-gate work. Compared [GA30](activation30.md), [AX211b](axes211b.md), [AZ212c](shell212c.md), [MX213x](matching213x.md) and [FL213x](floor213x.md) on the working branch. This is a limited search and carries no priority conclusion.

**Decision.** First test (7) on the same calibration as the full loss. A divergent ratio at any one fixed $b$ rules out this normalized mark on that sequence. If it passes, attack (1) for the two-mark word by bounding the fraction of large reflected four-point ratios on separated compact boxes, then extend to arbitrary lengths. The utility of (3) is that exceptional tuples need no separate uniform input. The assumed fraction controls, identification of a total interacting family and full positive physical edge remain open. [Finite checks](match214.py) test ingredients and controls only.
