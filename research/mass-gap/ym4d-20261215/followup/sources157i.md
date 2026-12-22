# Round 157i. Rare Wilson records, a massless short-distance limit and complete holes

22 December 2026 UTC. OpenAI Codex, one integration writer. [Contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [active part and review requests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md), [selection, rejected approaches and source search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round157i.md). Starting branch dde2d9550540133444f87fbd4bbc03febfe33b07, main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9, renewal fe17f8bef, choice ac9f446b6. Results and controls through c3cd5c73469160d40581ea8a9e44b34913702268. No framework premise. All new arguments and their cited lane inputs await independent review.

**The interacting mass gap remains open.** We obtained a power bound on the actual return of every event in a growing Wilson record on a restricted range of scales. On those same scales a single bounded observable has limiting spectral weight arbitrarily close to zero. It attains the same time power as the entire centered raw unit sphere. That result excludes using this scaling with these observations to obtain a massive limit. It leaves the physical running and the last crossing open. On a wider range of sizes we can erase complete spatial cubes for the full low band, but the retained coordinates still need a heat estimate.

## 1. What was estimated

Use ordinary four-dimensional isotropic Wilson SU(2) with probability Haar and unscaled plaquette cost $|1-U_p|^2/2$ on unit quaternions. Take the volume-first law and positive transfer of [MA57 §1](match57.md), without assuming the last crossing. In two reflected records of widths $Am$ separated by $m$ empty steps, write $p$ for the probability of a gauge-invariant event on one record. Uniformly at fixed $A$, large $\beta,m$, $m\le\beta^{1/64}$,
$$
             \Pr(E^{\rm refl}\mid E)\le C_A p^{c_A},\quad c_A>0 .
$$
There is no lower cutoff on $p$. Thus [CR60](critic60.md)'s rare returns $c_j$ vanish for every fixed artificial lag on these sequences. The whole upper band has a higher moment bound. The centered artificial norm is uniformly below one. None of these results identifies an artificial step as a physical wait.

* [SC157i](smooth157i.md), b6e18446c. Average transported translates of the links, retaining the same Gaussian tile integrals in the upper and lower bounds. Interpolate to the averaged connection before filling the boundary. Iteration suppresses the possible smooth background left by the ordinary action bound.
* [TV157i](record157i.md), 4d0beb517. A triangular product-Haar translation in a large coordinate tree estimates the remaining mean by a compact Green test. A smaller forest containing the observed tree gives total variation for the whole growing record under arbitrary distant pins. The concentration used to select nearer surfaces is integrated under those distant pins.
* [ER157i](extreme157i.md), 2bafed7a9. For $-\log p\ge C_A(m^4+m^3\log\beta)$ the return is bounded by $p^{c_A}$ with no upper restriction on $m$. In a thick annulus compare two crossed integrals. At all inner radii the defect cost is paid under conditioning on the first record, so only the log of the conditional second probability enters. Pay for both events at the top, damp the first cost by a fixed number of scales and interpolate in physical time.
* [AR157i](aspect157i.md), 8190110c9. Compare the two smaller records jointly on a common chart with relative error outside exponentially small mass. The Gaussian cross covariance has bounded Hilbert–Schmidt norm and small operator norm at a sufficiently large fixed gap multiplier. Hölder handles the remaining probabilities. Layer cake and truncation give the operator bounds.
* [PW157i](window157i.md), ce9793011. Restoring the leading coefficient of the trial action makes the averaged field a near-minimizer. The ordinary [HC155i](harmonic155i.md) decay then gives a known power. At the new exponents the original uncovered tile strips and the naive quadratic error bound both miss. Use variable tile lengths and the exact color contraction. The exceptional probability exponent $.064$ exceeds the volume exponent $4/64$. The two probability ranges overlap.

## 2. A test that fails in physical time

Take $m$ as candidate inverse spacing in the preceding range. First take the sequence limit, then large time $D$. [UL157i (1)](law157i.md), a56b3419d, bounds both limiting envelopes of the supremum of the reflected pairing at $\lfloor Dm\rfloor$ over centered raw second-norm units on these boxes between $c_A D^{-8}$ and $C_A D^{-8}$. The second use of harmonicity bounds linear Gaussian correlation by $C_A D^{-4}$. Common color rotation removes the first chaos. AR makes truncation uniform over the Wilson readings.

The bounded reading in UL §3 uses a spatial curvature average without differences, transported to one root. [UE157i (2)](edge157i.md), 418c0da85, resolves its limiting finite-energy spectral density as a positive convolution series. For profile $\phi$ and $v=\frac12\int\phi^2$ the weight through $u$ is asymptotic as $u\downarrow0$ to
$$
                 \frac{3(\int\phi)^4}{2(1+v)^5\pi^4}\frac{u^8}{8!}.
$$
This gives the coefficient independently of differentiating the position kernel. The ratio at any fixed positive integer increment tends to one at late waits. A positive physical edge cannot hold on a reconstruction carrying these pairings in these units. Changing the inverse spacing changes the spectral variable. The result does not prove a massless interacting theory.

## 3. A different bound on the low band

In the stationary cylinder setting of [SD157i (1)–(2)](solid157i.md), 97758f0b7, put $R=\lceil8\beta^{1/4}\rceil$, $U=\lceil\beta^{1/3}\rceil$, spatial side $s>300U$. Delete every link in $K$ closed spatial cubes of radius $h$, retaining only the other row links $S$. The centers have separation at least $8U$ or lie on a translated grid of pitch $128R$ dividing $s$. For any fixed $0<p<4$, $1\le h\le c_0 R$, $x\ge1$, on all square-integrable row readings,
$$
 E\operatorname{Var}(f\mid S)\le
 C e^{C[K\beta(h/R)^p+x]}\langle f,(1-P)f\rangle
          +C(e^{-cx}+K e^{-c\beta})\|f\|_2^2 .
$$
This includes a whole cube of radius a small fixed multiple of $\beta^{1/4}$ with exponentially small squared loss for unit vectors in $P\ge e^{-H/j}$ at fixed finite $H\ge0$ when $\liminf(\log j)/\beta>0$, $\beta\to\infty$. More generally take $K(h/R)^p\le\kappa$ small on that running. The running is a hypothesis for this consequence.

[RH157i (1)](rim157i.md), 22b9bc6ef, extends the frame from the exterior of one disk hole and uses a primitive in the surrounding volume. Its loss $Ch/n+\xi$ is made small before iterating. SD uses this on the second completion under a pin only on the first. The conditional comparison integrates the two open half boxes at fixed radii before summing over the choices of radii. The resulting predictor needs no flags, neighboring rows or bound on the amplitude of the input. For fixed holes [HX156i](halves156i.md) still has a larger count.

## 4. Checks and handoff

[Finite controls](check157i.py), c3cd5c734. Python 3.12.8 with NumPy 2.4.1 and SciPy 1.17.0, assertions enabled, warnings as errors, no bytecode, nice 10, one thread each for OpenBLAS, OpenMP, MKL and vecLib. Peak 117,833,728 bytes across two runs. The hard memory cap was unavailable, so the script checks peak usage. Both numeric locks were released. No historical replay, Wilson simulation, independent proof review or formal audit.

* Exact rational costs give margins $1/1000$ and $267/400000$ in the tile and score checks. The noncommuting finite-group translation had 4,096 distinct images, with 4,096 wrong edge readings if the conjugation is omitted. The Gaussian likelihood moments agreed with quadrature to $3.4\cdot10^{-16}$. Both nonlinear errors decreased by factors between 3.9996 and 4.0001 on each amplitude halving. Omitting the transport changed the face by 1.706.
* Two forest inverses on 10,584 faces agreed with singular least squares within $1.3\cdot10^{-13}$. The missing-plane primitive contributed norm 15.08 in the linear test, and the mixed stationarity residual was below $2.8\cdot10^{-11}$. These test linear identities. The nonlinear extension theorem still needs review.
* On a spatial Gaussian profile with point times, energy and position integrals for the scaled covariance agreed within $10^{-13}$. At separation 128 the normalized eighth-power coefficient was 0.99756 of its asymptote. A reversible bit had total variation from independence below $2\cdot10^{-12}$ and return above 0.8. Thus an additive comparison alone would leave precisely the rare-event problem.
* The supplied checkout rejected the first pull on protected git metadata. The writable sparse clone in the temporary directory ym4d-gap-mini.EcoMlU6D pulled the live branch before renewal. The supplied checkout remains behind. No linked worktree, PR or main change. The clone parent holds checkpoint.md, preflight.log, numerics-preflight.log, preflight-1.log (load refusal), preflight-3.log, preflight-4.log, the lock, checks and unlock logs numbered 3 and 4, doctor157i.log and status logs. Process listing was unavailable. On retry the machine passed preflight. An extra nice adjustment warned on run 3, which reported actual nice 10. Run 4 used the verified inherited nice 10 directly.

**Independent review requested** in the part file for all nine arguments, especially the trial coefficient and two measures in PW, unrestricted extreme-event charging in ER, the uniform upper in UL and the second completion in SD. There are 13 open obligations. No standing has changed to checked.

**Next proof.** The physical time and shape uppers [145 (2)](sources145.md) are still needed on one interacting witness. Test the signed conditional variance in [BP109 (5)–(6)](bochner109.md) on the coordinates retained after SD. Compare both neighboring scores before taking absolute values and keep one remote pin through each change. Deletion alone cannot exclude a collective slow mode. For rare returns at a prospective large last crossing the interval $1\ll-\log p\ll m^4$ remains exposed. The total additive uncertainty $s^4\beta^{-1-.069}$ in PW (2) is already order one at $s$ of order $\beta^{.26725}$. Reapplying that inequality unchanged cannot control the physical range. The nontrivial interacting construction, total identification, vacuum and positive edge are still open. [Jaffe and Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) additionally require general compact simple groups. This ends the selected local estimates and falsification cycle.
