# SD244. A relative drop detects exactly which linear Wilson signals survive

28 December 2026 UTC. Work with [CC243](critic243.md)'s four-dimensional isotropic pure Wilson SU(2), probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ per square. Take stationary time with both spatial half weights, time links integrated and the true Perron divisor on each spatial cylinder. Then take a local spatial limit through sides divisible by eight at each $\beta$, **without** selecting a component. Assume CC243 including the axial and diagonal reflection, symmetry, cone and moment inputs of [MT200](match200.md) and [ST227](tilt227.md). We use the separate pressure and local comparison inputs only in §§4–5. Same-family working argument.

Write $F=\sum_A g_A$ for the scalar cube of CC243, the sum of its 24 centered face actions divided by four. Its raw covariance has a possible atom at the common origin and a continuous density $S(q,p)$ off the origin in time angle $q$ and three spatial angles $p$ against normalized Haar. Write
$$
 D(r)=S(r,r,r,r),\qquad \Delta(r)=1-D(2r)/D(r)
$$
for small $r>0$. These are functions of the chosen coupling and law.

Take arbitrary sequences of such laws and integer waits $t\to\infty$. Over **all** finite future linear combinations $W$ of centered elementary face actions with $E|W|^2\le1$, the supremum of $\|R^t[W]\|^2$ tends to zero if and only if

* the scalar atom is eventually absent, and
* for every fixed $K>0$,
$$
                  \sup_{0<r\le K/t}\Delta(r)\ \longrightarrow\ 0 . \tag{1}
$$

There is no support or coefficient cutoff here. By CC243 §6, after shifting by at most four, only scalar cube sums of bounded raw norm matter, with the same static projection. The other terms have squared reflected norm $O(t^{-1/2})$ after the wait. Conversely scalar sums are allowed face sums. A nonzero atom gives supremum one even if it is arbitrarily small. Average the scalar over increasing future four-boxes. The raw mean-square norm and the reflected squared norm both tend to the atom by Fourier averaging (reflection only moves the boxes), for each fixed coupling and wait. Normalize before taking the next limit.

## 1. Upper estimate with the actual raw denominator

For a scalar time polynomial $A(z,p)=\sum_{j\ge0} a_j(p)z^j$, use the positive spectral measure $\nu_p$ of the single reflected cube. The coefficients at temporal lags $l\ge1$ are $\int z^{l-1}\,d\nu_p(z)$ by reflection through the common face of consecutive slabs. Indeed a cube based at time zero reflects to one based at $-1$. Use the positive transfer and joint spatial translations as in CC243 §3. The spatial marginal of this measure is dominated by the raw marginal by contraction against arbitrary translation polynomials. Away from the atom it thus disintegrates against $dp$, and $s=1-z\ge c|p|$ on its support, in the maximum norm. For almost every nonzero $p$, summation gives
$$
 S(q,p)=S(\pi,p)+\int
 \frac{2s(1+\cos q)}{(1+z)(s^2+2z(1-\cos q))}\,d\nu_p(z).           \tag{2}
$$
At given $p$ the reflected squared norm after $t$ integrates $z^{2t}|A(z,p)|^2$ against $\nu_p$. The raw one integrates $|A(e^{iq},p)|^2 S(q,p)$ against $dq$. All angles have normalized measure. For $|p|$ bounded below or $s\ge d_0$ fixed the former costs $O(e^{-ct})$ times the raw norm squared by contraction and the cone.

For $|p|\le p_0$ small, $S(q,p)\ge c>0$ at every $q$ by CC243 (2) applied to time-containing faces whose averaging factors are spatial. The statement for densities follows by testing all translation polynomials. For $0<d\le d_0$ one has
$$
 S(q,p)\ \ge\ \frac{c S(d,p)}{1+(q/d)^2}.
$$
For $|q|\le1$ compare the positive kernels in (2). For larger angles use the raw floor and $S(d,p)\le C/d^2$ from CC243 §2.

Use dyadic $d$ with $s\in I_d=[d,2d)$. For brevity suppress $p$. Reproduce $A(z)$ by Cauchy's formula after multiplying $A(w)$ by $[(1-z^2)/(1-zw)]^2$, equal to one at $w=z$. The absolute kernel is at most $C d^{-1}(1+|q|/d)^{-3}$. Thus
$$
 \sqrt{dS(d)} |A(z)|\lesssim
 \int |A(e^{iq})|\sqrt{S(q)}\,\phi_d(q)\,dq,\qquad
 \phi_d=d^{-1/2}(1+|q|/d)^{-2}.
$$
The Gram entry of two such functions is bounded by $C\sqrt{\min(d,D)/\max(d,D)}$ using the smaller scale's first norm and the larger scale's supremum. Geometric row sums bound the synthesis norm by Cauchy and hence the analysis norm by duality. Summing the squared evaluations costs at most the squared raw norm times
$$
 C\sup_{d\le d_0} e^{-2td}\frac{\nu_p\{s\in I_d\}}{d S(d,p)} .     \tag{3}
$$
This estimates all coefficients at once, including low-overlap directions.

## 2. Compare every shell with the diagonal

The fraction in (3) is at most a constant by (2), and is zero for $|p|>C_0 d$ by the cone. It is bounded by $C[1-S(2d,p)/S(d,p)]$ by subtracting the kernels on $I_d$. At $|p|\le C_0 d$ and small fixed $\alpha>0$,
$$
 S(d,p)\le S(d,0)\le D(\alpha d)/(1-C\alpha^2),
 \qquad S(2d,p)\ge D(\max(2,C_0)d).
$$
Indeed, keeping the first angle $d$ fixed, add each spatial angle $\alpha d$. The cone in that axis gives $s\ge cd$, so the relative loss of its kernel in (2) is at most $C\alpha^2$. All pointwise comparisons extend by continuity off zero. Reduce the first angle last by coordinate monotonicity. A bounded number of doublings for each fixed $\alpha$ now gives a vanishing relative drop on $d\le K/t$ under (1), on sending $\alpha$ to zero. The rest costs $C e^{-2K}$. This proves sufficiency.

Conversely if $\Delta(r)\ge\epsilon>0$ at $r\le K/t$, one of four successive coordinate changes from $r$ to $2r$ loses at least $\epsilon D(r)/4$. By symmetry and continuity there is an open spatial patch $|p|\asymp r$ with
$$
 S(r,p)-S(2r,p)\ge c\epsilon S(r,p).
$$
Here $s\ge cr$. The contribution to this difference from $s>M r$ is at most $C(M^{-2}+r^2)S(r,p)$ by (2). Choose $M$ large depending on $\epsilon$. The kernel is at most $C/r$ on the remaining range, whence $\nu_p\{cr\le s\le Mr\}\ge c'\epsilon r S(r,p)$. Also $S(0,p)\le C S(r,p)$ by the cone. The time box $A(z)=\sum_{j=0}^{\lfloor1/r\rfloor-1} z^j$ therefore costs at most $C S(r,p)/r$ in raw square and retains at least $c_\epsilon e^{-C Mrt} S(r,p)/r$ in reflected square from that shell. Localize in the patch by spatial trigonometric polynomials. For instance approximate a smooth supported bump uniformly for the fixed law and time box, subtracting the value at zero to kill any atom. Contraction and finite raw measure justify this approximation with arbitrary accuracy before varying the parameters. This proves necessity.

## 3. Separate positive energies from zero

With inverse spacing $m\to\infty$ and $t\sim um$ for fixed $u>0$, write $E_{\rm phys}=-m\log z$.

* Nonvanishing squared norm along a subsequence in **some** band $0<a\le E_{\rm phys}\le b<\infty$ occurs exactly when a drop bounded below occurs at some $r\asymp1/m$ along a subsequence.
* Nonvanishing norm in bands $0\le E_{\rm phys}\le\epsilon_m\to0$ for **some** shrinking sequence occurs exactly when an atom recurs or a drop bounded below occurs at some $r=o(1/m)$ along a subsequence.

For the upper restrict (3) to intersecting shells, respectively $d\asymp1/m$ or $d=o(1/m)$. The diagonal comparison at fixed small $\alpha$ uses only scales within constant factors of $d$. For the lower keep only the shell used in the time box, giving $cmr\le E_{\rm phys}\le 2Mmr$ eventually. CC243's remainders after the fixed support shift vanish after the wait, also under spectral projection. These are assertions about the tested raw-unit span at each cutoff. Arbitrarily extended arrays need not define local continuum fields.

## 4. Every prescribed tuning, including pressure exceptions

Use in addition [AN34 (4)](scalar34.md), [UT34H (10)](tensor34-high.md) on even periods at least $4096(\sqrt\beta)^{11/15}$ and [SC33.6](scalar33.md) with their stated unseeded inputs. Write $c_*=9/2$ and $\epsilon=C\log^C(2\beta)\beta^{-21/20}$ for the error in the mean action per site. For any sequence $\beta\to\infty$ and **any** diverging waits,
$$
 E|W|^2\le1,\quad \epsilon\|w\|_1\longrightarrow0
       \quad\Longrightarrow\quad \|R^t[W]\|^2\longrightarrow0        \tag{4}
$$
where $w$ are the original face coefficients. In particular arbitrary placements of at most $\beta^{21/10-\delta}$ faces suffice for each fixed $\delta>0$, since $\|w\|_2\lesssim1$ by CC243 (2).

Indeed CC243 §6 uses a finite filter, so the scalar coefficients $a$ have second norm bounded and first norm at most $C\|w\|_1$. For any such real array and $|v|\|a\|_\infty\le1/2$, the pressure inequality and integration of the mean estimate give
$$
 \log E\exp(\pm v\sum a_x F_x)
 \le (c_*/2+O(\beta^{-1}+|v|\|a\|_\infty))v^2\|a\|_2^2+
                    C\epsilon |v|\|a\|_1 .
$$
Use sufficiently long tori for all shifted couplings before the spatial limit. The smooth terms per weight $y=\pm va_x$ are $c_*[-\log(1-y)-y]$ and $(d/\beta)y^2/(1-y)$ for the common mean coefficient $d$ in UT34H. Average the two exponential bounds, use $\cosh x\ge1+x^2/2$ and take $v\to0$ slowly enough that $\epsilon\|a\|_1=o(|v|)$. Then
$$
 \operatorname{Var}\sum a_x F_x\le c_* \|a\|_2^2+o(1).
$$
Split complex coefficients into real and imaginary parts. This variance bound also works after multiplication in frequency by a fixed smooth real even cutoff $\phi$, equal to one in a neighborhood of zero and supported in $|q,p|\le\eta$ for fixed small $\eta$. Its Fourier coefficients are summable, preserving the hypotheses. Use finite truncations first and then absolute summability at fixed coupling.

SC33.6 on the same cube gives $S\ge c_*-C\eta^2-o(1)$. Indeed pass the finite spatial cylinder bound against continuous nonnegative frequency tests to each spatial limit by weak convergence of raw covariance measures, and use continuity off zero. Thus the integral of $|\phi a|^2|S-c_*|$ plus the atom contribution is at most $C\eta^2+o(1)$. Here $a$ in the integral denotes the Fourier polynomial. This applies also to its reflected translate, so controls their pairing by Cauchy. The remaining multiplier $(1-\phi^2)S+c_*\phi^2$ is uniformly Hölder in time angle for fixed $\eta$ by CC243 §2. Its Fejér approximation of degree below the separation pairs to zero and its approximation error tends uniformly to zero. Let $\eta\downarrow0$. This proves (4) even with a possible atom. The scale of the first norm matters. A comparison consisting of noise plus a frozen sign of amplitude $\epsilon$ permits the linear pressure error above, yet $\epsilon^{-2}$ coefficients each of size $\epsilon$ recover a static part of order one.

## 5. Pressure control on unrestricted arrays

Let $p(\beta)$ be the infinite-volume log partition per site and put
$$
 \kappa(\beta)=\liminf_{u\to0}\frac{p(\beta(1-u))+p(\beta(1+u))-2p(\beta)}{u^2}.
$$
Existence follows by tiling boxes and bounding the omitted boundary interactions by their count times $2\beta$. Apply AN34 (4) with weights $\pm u$ on any finite four-box and zero elsewhere, taking stationary then spatial limits. Add the two log bounds and take $u\to0$. The variance of the centered box sum per cube is at most $\kappa$. Taking growing boxes kills any atom when $\kappa$ is finite and gives $\sup_{(q,p')\ne0}S(q,p')\le\kappa$ by the product Fejér kernels and monotonicity toward zero. In particular $\kappa\to9/2$ suffices for (1) with no atom at any sufficiently late index by SC33.6.

With the extra inputs of §4, for $B$ large and $0<L\le B$,
$$
 \frac1L\int_B^{B+L}|\kappa(\beta)-9/2|\,d\beta
 \lesssim \log^C(2B)(B^{-5/24}+B^{-1/20}/L).                    \tag{5}
$$
Indeed $p$ is convex, $\kappa=\beta^2p''$ almost everywhere, and its integral is bounded above by integrating $\beta^2$ against the full nonnegative derivative measure of $p'$. Both one-sided slopes satisfy $-\beta p'_\pm=c_*+d/\beta+O(\epsilon)$ by integrating the uniform finite-volume mean estimate over intervals before taking one-sided differences. In the integration by parts the smooth part gives $c_*+2d/\beta$ per unit length, the remainder costs $O((B+L)\sup\epsilon)$ in total including endpoints. SC33.6 bounds the negative deviation by $C\log^C(2B)B^{-5/24}$ using $\eta=B^{-5/48}$. This proves (5), discarding any singular curvature only in the upper. Hence even windows of additive width $B^{-a}$, $0<a<1/20$, have relative measure tending to one on which all these linear sums die after diverging waits. There is no inference from this averaging to the exact physical tuning.

## 6. Discrimination and decision

The scalar comparison $S=1+g^2/[(\mu g)^2+4\sum_i\sin^2(q_i/2)]$ is unit noise plus a lattice Gaussian. At $g=1/m$ both $\mu=1$ and $\mu=0$ give a fixed positive drop at $r=1/m$. Only the latter persists to $r=o(1/m)$ in that pair. For $g=m^{-2}$ and $\mu=1$ the drop at $1/m$ disappears but the one at $m^{-2}$ detects collapse. In contrast take $S=1+\sum_{k=1}^J 4^{-k}/(4^{-k}+4\sum_i\sin^2(q_i/2))$. Its susceptibility is $1+J$ but the drop numerator is bounded by summing two geometric tails and $D(r)\gtrsim1+\min(J,\log(1/r))$. Thus (1) holds as $J,t\to\infty$. An independent invisible massless or frozen factor leaves the measured covariance unchanged. The test is limited to this span.

**Decision.** At a calibrated tuning test $\Delta(r)$ on both the physical and all smaller scales in the same law, plus the atom. Small arrays in (4) cannot supply the match. An unbounded susceptibility alone does not supply a surviving reading. Keep nonlinear observables and the full-complement test. A simple unselected vacuum, interacting match and physical edge remain open.

[Finite controls](scalar244.py) check the kernel, box ratios, slow divergence and zero sector. Compare CC243, SC33, AN34 and UT34H. Main and open PR searches for Hankel scalar Wilson plaquette and susceptibility Wilson chessboard found no matching argument. The cone comparison was motivated by Jehu Lara and Reperta Laboratory, [Proposition 7, pp. 6–7](https://hexagonmath.org/pdf/2612.10218v1#page=7), projecting a weighted spectral measure before applying a Poisson multiplier. Its three-dimensional discussion supplies no relative drop here. The dyadic sum in (3) uses one raw coefficient array and pays its Gram bound. The source distinctions and independent-path costs of [BL244 §4](blocks244.md) apply. No arithmetic, empirical or formal verification input.
