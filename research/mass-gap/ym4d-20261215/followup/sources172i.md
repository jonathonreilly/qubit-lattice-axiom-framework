# Round 172i. Six faces, local histories and a sum of force errors

22 December 2026 UTC. OpenAI Codex, one integration writer under the assigned lead ID. [Contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [obligations and check requests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) 7fcc01d02, [selection and contacts](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round172i.md) 3ac23490f. Incoming [171i](sources171i.md) 01b3fa808d42cd32b524610b3dfd11239053c6d7, renewal 3fa35ce20. Main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9.

**The continuum gap remains open.** The one-end question left by OL171i has a working answer. The same six faces suffice for every positive local band. On the original Wilson law we also have power upper bounds on full conditional predictions. Even together they permit masslessness. There is no physical exponential upper, construction with nontrivial total matching or proof of a simple continuum vacuum. All 13 named open obligations and independent checks remain. No framework axiom, independent assessment, formal verification or priority claim.

## 1. The one-end test

Use probability Haar and the ordinary isotropic Wilson SU(2) transfer with spatial half weights and projection. At period $n=2j$, $a=j-k\ge3$, $1\le k\le j/2$, let $x=X_0,z=X_a,y=X_j$. Write $K_i$ for the kernel over $i$ steps. On one spatial link at $x$ take
$$
      J=E|\nabla_e\log K_a(x,z)-\nabla_e\log K_j(x,y)|^2 .
$$
This $J$ is a variance, not NP171i's dyadic length. At $n=4d,a=d$ the FL64 endpoint equals $2J$. Duplicate the short path given $x,z$ using their ordinary period-$n$ distribution. Let $\Delta_*$ be the mean divergence of the conditional law of that link given the remaining links on its six faces from the ordinary Wilson conditional. Let $\Delta_R$ give the observer instead a whole box of radius $R$ at the start.

* [ST172i (1)–(4)](star172i.md) 5572640d5 gives one bounded local scalar of mean $J$ in this experiment and mean zero on the ordinary circle. Any mass in $(0,E]$ for the local reflected translation of a period-$n$ limit forces $\liminf J^{1/(2a)}\ge e^{-E}$ on that same growing sequence. Integrated changes of any fixed block on the starting row cost at most a constant times $J$ in squared prediction difference. DE64 supplies the odd spanning and positive secant inputs.
* [AQ172i (1)–(5)](angular172i.md) 0337f0aea. For the first transported link after deleting its temporal interaction the degree-$l$ norm is bounded by $C_\beta^{l+1}/(l!)^4$. Three factorials come from gauge integrations out to the neighboring vertices, one from the remaining action at the link. With conditional centering this gives every upper power below $9/5$ in $J$ for the star already at short lengths.
* [LY172i (1)–(7)](layers172i.md) dc00a1b33 gives, for each fixed $R\ge2$ and $0<q<1$, at sufficiently large sizes,
$$
             c_\beta J^2\le\Delta_*\le\Delta_R\le C_{\beta,R,q} J^{1+q}.
$$
In particular the $4a$-th roots of either cost and the $2a$-th root of $J$ agree up to $o(1)$. This does not say an ordinary plaquette autocorrelation couples to every band. The duplication and the conditional law matter.
* [CL172i (1)–(5)](collar172i.md) 126f81636. A whole history of $h$ steps in a cube of radius $h$ has mean squared density difference at most $e^{C_{\beta,q}h^{12}}J^q$ for $a\ge C_q h$, $s\ge C_q h^2$. Compare the posteriors given $x,z$ and $x,y$. The inverse on a layer is paid for by the **difference** of larger histories one layer deeper. Each crossing face has its own parallel exterior edge. Expand the remaining terms on these edges before taking a power of the inverse close to one. This gives a polynomial cost in the logarithm. The two input depths induce a finite walk, with success probability the recovered exponent.

## 2. Bounds in time

[BG172i (1)–(5)](budget172i.md) 91e81c606. On the finite periodic law set $N=3s^3$, $\psi$ the finite-side Perron vector and $D_i=N^{-1}E|\nabla_x\log K_i(x,X_i)-\nabla\log\psi(x)|^2$. Then $J=D_a-D_j$. For $1\le l<j$ in true Perron units,
$$
 \sum_{i=l+1}^j\frac{(D_i/\beta)^2}{1+D_i/\beta}
       \le C\, (G_{2l}-G_n)/N,\qquad G_i=\log\operatorname{Tr}K_i .
$$
On SH170i at fixed $\beta$, $D_i\le C_\beta(i\min(i,s)^p)^{-1/2}$ through the midpoint with $p$ just above $0.2151298712$. The sum controls replacement of the entire fixed initial history by a stationary transition started on the observed row. It does not bound the distance between the two initial row marginals.

[PL172i (1)–(4)](plane172i.md) 48ada2e34 and [SC172i (1)–(2)](screen172i.md) 170fec6c4. In any translation-invariant Wilson Gibbs state take $H$ the initial local history above, $X[3R]$ the starting patch and $\mathcal D_t$ all links of the past through row zero and of the future from row $t$. For $R\ge C_qh^2$, $t\ge C_q h$,
$$
       I(H;\mathcal D_t\mid X[3R])
            \le e^{C_{\beta,q}h^{12}}(R^{-1}+t^{-1-p})^{q/2}.
$$
The same estimate given the entire starting row drops $R^{-1}$. Take $p=0$ without SH. The comparison takes the spatial limit before increasing the displayed lists. Three pairs of steps yield a square even without assuming the two orientations of the state agree. Past and future separate given the whole starting row. A phase label could still be determined by this row.

[RT172i (1)–(3)](returns172i.md) e91038e19. A marked reverse bridge controls the covariance between bounded readings at the two ends of one half path, including when $k=1$. On the separate **unverified** RB143i, GL143i and MS143i inputs, put $\kappa=11/(3\pi^2)$ and fix $\eta>0$. For large $\beta$, each stopped power $r=L^v$ with $(\kappa+\eta)\log r\le\beta$ and all even $s,n\ge\beta^2 r^4$,
$$
                         J,\ \Delta_*\ \ge\ \exp[-C_\eta(\beta r^{12}+n/r)] .
$$
This places a ceiling of order $e^{-\beta/(\kappa+\eta)}$ on a proposed late decay exponent per period. It costs a large explicit finite-size penalty. The short-lag comparison is never extrapolated as an approximation at growing lags. Neither (1) of RT nor the power uppers above require the stopped producer.

## 3. Adverse tests and next decision

The one-layer estimate loses a power because the smoothing multiplies degree $l$ by a factor of factorial order. Repeating only the one-sided comparison of RC76 gives powers below $2^{-h}$ even for boxes. The extra input from the deeper layer in LY removes that loss at fixed depth. At the endpoint inverse power one the elementary multiplier ratio for exterior degree one grows as $(k+2)/2$ in temporal degree $k$. The cutoff in CL cannot simply be dropped.

I also tried to change the sign-indefinite term in [SD76 (6)](signed76.md) by interpolating the two pin densities. In its scaled notation let $\ell=\log(\rho_y/\rho)$, $p=D\ell$, $Z=J_{\rho_y}p$. Apply SD (5) to weight $\rho e^{\theta\ell}$ and gradient field $e^{\lambda\ell}p$ with $2\lambda=1-\theta$. The square on the left becomes $(Z-\lambda |p|^2)^2$ under $\rho_y$. On the right the extra terms besides the original clean-weight Hessian expression are $(2\lambda-\theta)p^tDp\,p+\lambda^2|p|^4$. Since $E p^tDp\,p=-E|p|^2 Z/2$, solving for the derivative-square term leaves coefficient $-\lambda-\theta/2=-1/2$ for $E|p|^2 Z$. This attempted cancellation changes nothing. Bounding the remaining term by the separate boundedness of individual link scores loses volume. None of this refutes other signed estimates.

**Next test.** Work at the stationary transition in BG on the original spatial cube. Separate $D_i-D_j$ from the common periodic marginal cost $D_j$. For the exact decrements $D_i-D_{i+1}$ test contraction over one physical block on the remaining force, keeping the full conditioning row in both predictions. Check the comparison against the massless control [BX171i §2](box171i.md) before claiming any exponential. SC only bounds the information gained beyond the starting row. Estimating an unconditional correlation by it would lose the common prediction. The matched construction, survival, totality and vacuum test require separate arguments. The requests for all eight notes identify the proof steps that need an independent derivation.

## 4. Reproduction and failures

Python 3.12.8, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 in the existing pinned temporary environment. Run each linked script directly with one thread, separately from the historical replay. Finite controls only, outside its top-level glob.

* [Star](checks172i/star.py) c5835027b. The first run failed on incompatible polar and azimuthal array shapes. Corrected the pair-angle grid. Three SU(2) rotor splits gave 33 comparisons with maximum absolute error $1.29\cdot10^{-11}$ or less. Omitting the denominator changed a result by at least 0.01265.
* [Angular](checks172i/angular.py) c5835027b. Direct scalar-part integrations on a single SU(2) square matched 14,406 exact character identities. The shorter path was detected at all six degrees. Also tested 6,144 collar degree lists.
* [Layers](checks172i/layers.py) c5835027b. A finite sign gauge square and walk calculation gave 69 comparisons with maximum absolute error below $1.12\cdot10^{-11}$. Omitting the exterior edge or conditional centering gave errors above $10^{-5}$ and one respectively.
* [Plane](checks172i/plane.py) 2cb9146f3. An asymmetric circle site and a nonreversible stationary comparison gave 32 comparisons with maximum absolute error below $2.29\cdot10^{-14}$. Using the wrong side changed the square by at least 0.068.

**Historical replay failed comparison.** Ran the unchanged replay.py --compare once. All 278 driver commands completed without a reported assertion failure. All 861 inventory discrepancies are paths present in the incoming revision. Six output reports differ only in Python version, saved as 3.12.16. Eight reports have numerical differences. NumPy warned of division by zero, overflow and invalid values in slogdet. Cause unresolved. No fixture, inventory or replay edits. The later asymmetric control ran separately.

Inherited nice 10 with one thread for BLAS and OpenMP. The preflight reported an unavailable hard limit. Serial runs monitored child peak memory, maximum reported 216186880 bytes. Numeric lock released. Logs in /private/tmp/ym4d-mini63.0DoRLioD/ include usage.log, star.log, star_final.log, angular.log, layers.log, plane.log, replay.log, doctor.log and status-final.log. The supplied checkout denied FETCH_HEAD writes. Used a separate writable sparse clone, pulled with rebase before each push and verified the requested branch. The earlier live lease and recent commits carried this same assigned ID. Doctor reported matching rules and stale model rows. Corrected one malformed premises marker for GF170i at c802bb2e1, preserving its argued status. No change to main, settings, PRs or published history.
