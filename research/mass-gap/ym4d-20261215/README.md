# The four-dimensional SU(2) mass gap

Working research record started 15 December 2026. The continuum mass gap remains open. This is a collection of exploratory arguments and finite diagnostics on a supplied model. No framework axiom enters. The arguments import specific results as hypotheses. There is no claimed independent review, formal verification or priority.

For verification, each note has a corresponding diagnostic in tests, with one-box using one_box.py. No note is independently verified. All nine analytic verification obligations remain open. The lead of the OpenAI Codex investigation wrote the one-box and bridge notes, and the strong-coupling note with the seed worker. The cube, seed, scrutiny, detect, slab and outside workers wrote the corresponding notes. The lead read the material for synthesis. All are of the same lineage.

See [the current research handoff](../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) for subsequent work.

## Reproduce the research record

The [research goal](../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md) and [active obligations](../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md) are the starting points for a new session. The [follow-up index](followup/README.md) links the arguments, source studies, failed approaches and their individual outputs.

Run the [full replay](replay.py) from this directory in a Python 3.12 environment.

    python3 -m pip install -r requirements.txt -r followup/requirements.txt
    python3 -E replay.py --compare

This runs the original and follow-up diagnostics with assertions enabled. It checks the script inventory and compares their output with all stored reports, including [both finite starting values](followup/aligned7.md#finite-negative-control) for the growth calculation. Exact output comparison can depend on the interpreter and numerical libraries. The recorded run used Python 3.12.16. Omit --compare to see the results without requiring identical formatting. These are finite diagnostics only.

To rebuild the original nine-note brief from the maintained Markdown, use [brief/build.py](brief/build.py) with Pandoc, XeLaTeX, Latin Modern, Latin Modern Math and Lato installed. Run `python3 brief/build.py` in this directory. It creates SU2-first-nine.pdf without overwriting an existing copy. The brief covers the first round only. Later corrections and results are indexed above.

## Current lead result

[defect20.md](followup/defect20.md) proves charge-Hamming-local log multiplier bounds with exact leading coefficient and all-λ surface-area translation estimates; actual normalized heat still requires the thermal-versus-Perron parity discrepancy. [polymer20.md](followup/polymer20.md) constructs a positive defect-fugacity interpolation, removes all large components at fixed size with vanishing true normalized heat error at exponential box sizes, and retains a coupled bounded-range field/defect gas. [continuous20.md](followup/continuous20.md) computes the genuine anisotropic Wilson low-cluster curvature and controls the high-trace tail: turning on spatial Wilson coupling increases normalized heat near the electric-only endpoint at short aspect, so monotone kinetic comparison fails. Same-lineage audits found no blocker in these scoped derivations; no independent proof or isotropic gap.

[ward20.md](followup/ward20.md) replaces the seeded sparse packet entropy estimate by conditional Haar Ward differentiation with summable tails and obtains an actual neutral Wilson low-energy rank floor at polynomial weak-coupling scales. [matching20.md](followup/matching20.md) derives, conditionally on ordinary Wilson susceptibility saturation and the inherited Fourier cap, nonlinear block-score decoupling in dense smooth action smears via conditional CLT. Both are same-lineage checked, not independent proofs; neither gives a matched physical gap.

[F20.1–10](followup/flux20.md) use simultaneous defect-mark costs, local two-slice Eulerian filling, and a gauge-invariant nearest closed spatial-code decoder (all magnetic classes allowed, with tie label) to isolate actual adjoint magnetic blocks without deleting extensive small defects. At K=⌊β^(1/4)⌋ and n,P≥8K+20 the actual adjacent-label mismatch is at most C N[exp(−cβ^(5/4))+exp(−cnβ^(1/4))], uniformly in time period; the stationary limit at fixed spatial cutoff gives the same Rayleigh loss for the blockwise positive transfer. The true normalized heat ratio and relative HS powers agree as u times this error vanishes, including any fixed exponential n,u growing with β. This is a sector pinching, not individual block heat or Wilson equivalence; both source lines revisited with exact pins and mirror caveats. Same-lineage audit found no blocker under inherited S19.3.

[CF19.1–3](followup/codefloor19.md) maximize the exact independent conditional bit-law probability of the neutral parity code over each Bernoulli probability in [q,1−q]. Multi-affinity reduces to the corners; the binary character projector has nonnegative coefficients at the zero codeword. Its maximal conditional code mass is exactly (1−q)^(6V) times the code weight enumerator at e^(−2β), attained at flat identity (not representative of Gibbs typicality). The min-six closed-component bound gives the sharper all-period pressure floor 6 log(1+e^(−2β))−C e^(−12β), and the same floor at the actual unrestricted adjoint Perron top per cell. This is sharp given only the conditional probability box, and strengthens O19.2; does not claim the true pressure has coefficient 6 or yield any normalized heat bound. Same-lineage check only.

[O19.1–6](followup/obstruction19.md) prove in the exact joint augmented Q that every face bit has probability at least (1+e^(2β))^−1 conditionally on all adjoint links. Face-disjoint cube parity tests imply Q(db=0)≤exp[−(2V/19)(1−(1−2qβ)^6)], hence raw defect pressure density ≥(24/19+o(1))e^(−2β). Global defect-free comparison genuinely fails when Ve^(−2β)→∞, including the hypothetical one-loop matched box exponent (not assumed). A separate deterministic short dual-cycle fill and KL/data-processing argument gives a complementary pressure upper bound ≤log64/V+Cβ^109e^(−αβ) when the stated wrapping tail is paid. D19 all-period signed folds are stronger on the upper side. Both lower and upper raw Perron pressure bounds coexist; neither estimates p_def(u)−p_def(∞) at inverse-volume accuracy or continuous adjoint heat. This is an explicit failure test and alternate proof, not a no-go for the intended physics.

[S19.1–5](followup/sharpen19.md) apply the simultaneous mixed-orientation adjoint fold to get the full six-face cube price α=6−3√3; relative spectrum/heat comparison under Nu(N+logβ)β^27e^(−αβ)→0, and if either heat is bounded at even u then Nuβ^27e^(−αβ)→0 suffices (c<α/4 for n≈e^(cβ), u≤n). Orientation forest further lowers polynomial costs. [D19.1–5](followup/defect19.md) removes arbitrary frustrated crossing signs via a central unitary inside Schatten Hölder, then pays each defect-cube energy once with the maximum face incidence 4. Dual Eulerian component counting with 64 exact-class quotients per defect word proves 0≤−log Q(C0)≤log64+CVt^4, t=Cβ^(9/2+27/n_min)e^(−αβ/4), and the actual unrestricted adjoint Perron pressure density is between zero and Cβ^(18+108/n)e^(−αβ), uniformly without any long-period rare-event premise. This controls the extensive pressure, not its finite-time minus Perron remainder or magnetic-sector-selected heat; same-lineage audit only.

[W19.1–11](followup/ward19.md) sum the electric Hodge test before applying Ward errors, uniformly through τ≤m, and use exterior L² conditional means and martingale orthogonalization to prove extensive slow directions; a separate unseeded stationary Perron passage gives neutral heat ≥1+c_b(L/m^(1+b))^3 exp(−C_b u/m), any fixed b∈(0,1] and growing m≤λ^α, α<1/3, with the stated box margins. [M19.1–6](followup/match19.md) subtract the Gaussian contact susceptibility, sum an actual common noncontact frequency budget and control arbitrary one-slice predictions; [refinement](followup/refine19.md) uses the inherited mixed rectangle/two signed Ward recurrence to strengthen the linear CL action witness exclusion from η<1/12 to η<1/9 in the stated log-coupling windows. These bounds pass massless controls, do not rule out engineering-normalized nonlinear witnesses, and do not prove a physical edge. Same-lineage checks and finite diagnostics only.

[A19.1–14](followup/adjoint19.md) extend the uniform winding pressure bound to near-commutation modulo center, and use the augmented SO(3) cosh Wilson law with face bits. Exact bit-fiber normalizations, removal of all twist sectors, and a slice projection selecting exact preferred spatial parity give true relative finite-period trace bounds. Then compare both actual Perron tops and even power operators in HS norm. With κ=1−√3/2 the relative error vanishes when Nu(N+logβ)e^(−κβ)→0, and absolute spectral-weight comparison when either heat is bounded and Nu e^(−κβ)→0, by an explicit top-inversion inequality. This is a positive continuous adjoint operator comparison, not equality of all sectors or a heat bound. Inherited H17.1–3 and C18.2; same-lineage adversarial check only.

[H19.1–8](followup/heat19.md) prove a relative complex endpoint tilt, exponential total Peter–Weyl degree tail, rank bound and repeated-compression neutral *excess* comparison with the compressed operator's own Perron normalization. At log(β)+log(K/σ)=O(N), rank is at most [Cβ^(3/2)]^(2N+1), with additive KΔ≤σ and multiplicative exp(σ/(1−σ)) errors simultaneously through K blocks. [RF19.1–2](followup/rotor19.md) give a spatially cubic/gauge/flat-invariant analytic positive rank-two kernel (also injectable with padding) with bounded normalized heat and genuinely slow neutral eigenvalue. It is not a microscopic Wilson-local 4D kernel; exact finite rank and analytic tails alone are insufficient. Same-lineage check only.

The [mixed-orientation full erasure estimate](followup/audit19.md) applies two Schatten Hölder factorizations to actual nonuniform transfer slabs, without a six-orientation tilt penalty. Full-tilt fractional moments give expected log large-component truncation $O(V\rho^k)$ with $\rho\le C\beta^{9/2}e^{-\beta}$ (fixed $k>K$ when $V\le e^{K\beta}$), block-boundary cost $O(|B|\beta^{27}e^{-6\beta})$ and actual antipodal sign entropy $O(N\beta^{18}e^{-4\beta})$. The [orientation-forest and MAP argument](followup/map19.md) sharpens per-mark deletion price to $C\beta^{3/4+9/(2n_{\min})}$, and to $C\beta^{9/(2u)}$ for arbitrary spatial marks. Exact and nonexact MAP-disagreement component counts give expected slice Hamming loss $O(N\beta^{18/u}e^{-4\beta})$, using the true Wilson law, not a fictitious spatial conditional Gibbs law. The common spatial sign projection then compares actual Perron-normalized thermal weights with relative error controlled by $u\beta^{18/u}e^{-4\beta}/a$ at Hamming fraction $a$ and has rank-one fibers over the adjoint slice for exact MAP acceptance. These improve prior sign deletion estimates, not the continuous adjoint heat itself.

The [sign-pair refinement](followup/pair18.md) improves the small-polymer mean log boundary cost to $O(|B|(1+\beta)e^{-\beta/2})$ using the exact conditional activity-ratio involution and minimal six-face exact support. Individually inadmissible nonexact components cannot be paired; the large-component and normalization costs remain. The [slab extension](followup/slab18.md) gives auxiliary full time-slab conditional refresh deficit $O(\tau/m)$ at fixed $\alpha<1/3$, $m\le\lambda^\alpha$, $\tau\le m^\gamma$, $0<\gamma<\min(1,1/\alpha-3)$, with a common-frame Ward sum and stable rectangle path sorting. Both are explicit further tests, not physical edge or matched construction.

The [antipodal information upper bound](followup/audit18.md) uses the actual positive two-arc neutral law, not its stationary replacement. The Wilson score controls finite-label information loss and both endpoint Casimir truncation, with relative squared-weight loss at most $\varepsilon$ and rank at most $[C(\beta/\varepsilon)^{3/2}]^{2N+1}$ after tree gauge counting. No bound on the retained finite adjoint information or heat is yet established. The [thin magnetic packet](followup/flow18.md) yields an actual bounded spatial-slice mark of variance bounded below and adjacent-slice difference square norm $O(1/m)$ at dyadic $m\le\lambda^\alpha$, $\alpha<1/3$. A universal auxiliary whole-slice resampling comparison loses at least order $m$; this is not a physical transfer gap estimate. The [relative sign polymer pressure](followup/polymer18.md) bounds both quenched and expected log truncation errors, permitting a fixed component cutoff on $V\le e^{K\beta}$ with fixed $k>48K$, and a mean log block-boundary price. It controls the conditional partition at the sampled lift, not the normalized adjoint dynamics. These are same-lineage deductions with explicit massless and rare-state controls.

The [joint sparse-face estimate](followup/heat18.md) uses four successive positive trace Holder replications to bound arbitrary joint Wilson action tails, including electric-twisted weights. The resulting exact common-adjoint twin swap gives exponential decay of the integrated parity-code dependence with separation or nontrivial cohomology area, and a MAP decoder bound for the electric twist given the whole adjoint record. It sharpens the compression deletion error to at most $3\exp(-\beta\lceil k/3\rceil/8)$ for $k=\lfloor3N e^{-\beta/4}\rfloor+1$ at sufficiently large coupling. Rare-state and massless controls show that this does not control the remaining neutral adjoint heat.

The [susceptibility argument](followup/coarse18.md) proves coordinatewise monotonicity of the cube-action Fourier covariance using the ordinary transfer. Local Gaussian moments and the exact Wilson differentiation identity give convergence of susceptibility to $9/2$ in growing, and suitable shrinking, log-coupling windows. On that set of couplings every central-limit-normalized linear four-dimensional action smear at diverging $n=o(L)$ has contact-only limiting covariance. Massless and rare constant-mode controls pass. This excludes that normalization as a nontrivial reflected witness there, not other renormalizations or exceptional tuning.

The [spectral compression](followup/compress18.md) gives a two-sided Perron-normalized thermal comparison with relative error controlled by $u p_*/a$, plus a bound on all low spectral weights, by a common spatial sign projection. The retained fiber has dimension at most $\exp[3N h(a)]$ over the continuous adjoint slice; the one-label model has an exact constrained temporal sign kernel. The actual finite-period insertion is essential; a rare stationary mode is a counterexample to using vacuum rarity alone.

The [Euclidean and Hilbert–Schmidt Stein refinement](followup/norm17.md) improves unseeded full exterior signed variation, including comparison directly to the nondegenerate cycle Gaussian, to every fixed dyadic cell power $b\le\lambda^\alpha$ with $\alpha<1/11$. It keeps signed Ward residuals, uses rank-two Hermite orthogonality and common-cell seam counts; the error is explicit. The [Haar heat entropy comparison](followup/info17.md) upgrades this to vanishing mutual information per coordinate throughout that range, and vanishing **total** information for $\alpha<1/27$, charging arbitrary rare labels and shared-exterior replication using the true Wilson score. Entire-exterior massless controls pass. The audited bounds exclude a larger class of microscopic matching routes, still leaving dense physical smears and the neutral excess uncontrolled.

The [localized Ward/Stein comparison](followup/match17.md) bounds joint signed variation of a gauge-fixed tiny cell and all exterior links from the product marginals, uniformly for dyadic $b\le\lambda^\alpha$, each $\alpha<1/21$, where $\lambda=\sqrt\beta$. The unseeded bound excludes bounded probes and sparse arrays of them as physical-scale witnesses under the conditional scale comparison; it controls the total overlap of the bounded tiny-cell family with finite physical energy windows. The [phase reconstruction](followup/phase17.md) uses passing sequences and diagonal RP to identify all raw coordinate invariant algebras. Ergodic disintegration retains hypercubic reflections and gives clustering, a simple OS vacuum and, when the local band witness is included, nontrivial phases at the selected scale. It supplies neither interacting matching nor a strict positive edge there. The [strip pressure and adversarial audit](followup/audit17.md) derives conditional pressure and force estimates; the charged-sector floor and a massless heat pressure invalidate inference of a gap from them alone. These are same-lineage working arguments with finite reproducible checks.

The [axial Haar calculation](followup/heat17.md) gives the two-sided rectangular partition estimate $Z(\beta)=e^{O(V)}\beta^{-9V/2+3/2}(1+\log\beta)$, uniformly for periods at least four and $\beta\ge2$, removing the length restriction for unseeded single-face exponential moments. The normalized heat upper is still extensive. The [weighted tensor comparison](followup/adjoint17.md) compresses the sign residual simultaneously across finitely many cuts with explicit deletion cost, and on passing packet sequences shows that the adjoint slice alone transmits extensive information; binary mixing cannot answer the full trace test. The [diagonal difference argument](followup/scalar17.md) gives the conditional uniform density bound $\mu(E\ge\epsilon, |q-q_0|_\infty\le h)\le C(h/\epsilon)^3$ for bounded local marks, excluding finite-momentum atoms at positive energy but not massless spectra or the joint vacuum atom. Same-lineage audit found no blocking issue after edits; all remain working estimates.

The [dense noisy-label comparison](followup/entropy16.md) gives $\log\operatorname{Tr}(\Pi R_{n^3}^{2m})\gtrsim(n/m)^3$ in the high-difference packet regime and hence $\beta\le C_\epsilon u^{16/7+\epsilon}$ for the actual passing time $u$ in (J9.1). It uses a conditional entropy estimate against all earlier labels, then the ordinary trace comparison back to side $n$. This remains a necessary condition. A slowly growing coupling such as $\log n$ at fixed short aspect is not excluded.

For the passing parameters of [the exterior estimate](followup/exterior16.md), each fixed open positive interval for $-m\log R$ has neutral rank at least $c_I(L/m)^3$. Noisy shared labels give a separate lower bound $c_b(L/m^{1+b})^3$ on the logarithm of the neutral heat trace at time $2m$. Both use actual Wilson conditional averages.

In the passing regime of [the new rank argument](followup/multiplicity16.md), the neutral spectral rank in each open positive interval for $-m\log R$ divided by $(L/n)^3$ tends to infinity. The simultaneous trace-norm comparison uses all translates in a single Wilson field. The source follow-up records both tensor readings and the mirror dependency.

The [joint assembly](followup/passing16.md) gives $\beta\le C_\epsilon n^{16/7+\epsilon}$ at every sufficiently large short neutral seed for each $\epsilon>0$. It uses [exact derivative loops](followup/eight16.md), the extremal field estimate, and averaged cube errors. It also extends the gapless joint packet limit to $\lambda\ge m^{8/7+e}$ for $k>4/e$ under the stated assumptions.

The [extremum over deterministic weights](followup/high16.md) controls arbitrary bounded weights on aligned cells, $\|Q_R\|_2\lesssim R^{-2}+G/M$. The [averaged real terms](followup/real16.md) vanish already at $\lambda\ge m^{1+e}$ for high differences under the seed, using ordinary area moments. Neither estimate alone controls the full phase.

The [multiscale spatial differences](followup/scalar16.md) give $\int P/E\,d\mu\le C'(C)$ for all the bounded marks of physical16 on passing sequences, $P=\min(1,t\max_i |p_i|)$. This confines any zero-energy atom to zero scaled momentum and still allows $P=E\downarrow0$.

The [joint profile estimates](followup/profiles16.md) reach $4/3+e$ for unrestricted smooth magnetic profiles and $6/5+e$ for integral zero, in powers of $m$ for $\lambda$ on passing sequences. For high differences the [signed list calculation](followup/sign16.md) controls all coefficient derivatives at $7/6+e$ with four induction levels.

The [single-difference estimate](followup/one16.md) uses only the earlier two-thirds perimeter range and obtains the joint limit at $\lambda\ge m^{9/7+e}$ for one difference or a smooth spatial-face profile of integral zero. Its borderline potential has logarithmic cost.

A [variable-radius test](followup/gain16.md) extends the second-norm estimate on mixed-difference weights beyond the old perimeter threshold. The [self-test](followup/q16.md) gets $G/M$ at smaller radius under the indicated exponents $la\le1$. Both use [the perimeter input](followup/plane16.md) and the passing seed.

The [diagonal reflection argument](followup/physical16.md) bounds the inverse first moment by $6800C$ for unit-bounded marks minus their signed-permutation average at width $w\le Ct$, $t=o(L)$, $L/n\to\infty$, on passing sequences. It compares local laws through a skew quotient. This excludes zero atoms in that sector while permitting gapless continua.

The [boundary moment induction](followup/plane16.md) argues a perimeter bound in every fixed moment through $T\le\lambda^a$, each fixed $a<1$, using the passing seed and sufficiently large even volumes. The multiplier is a power of the same Wilson loop. The induction keeps signed planar merges and all partner hits.

The [singleton expansion](followup/low16.md) obtains the joint characteristic limit for arbitrary smooth magnetic profiles, including nonzero integral, at $\lambda\ge m^{3/2+e}$ under the passing and period assumptions. The centered products gain $m^{-1/2}$ even at large fixed depth.

The [joint frame calculation](followup/joint15.md) extends the gapless color-singlet representation of bounded magnetic probes to $\lambda\ge m^{6/5+e}$ along passing sequences, with fixed difference order $k>4/e$ and the stated large periods. It controls the joint characteristic function even when the reflected and translated trees disagree on every scale.

At $m^2\log^2(2m)=o(\sqrt\beta)$ the [hybrid path comparison](followup/frames15.md) controls translated and reflected local probes jointly. The [singlet calculation](followup/singlet15.md) identifies the time representation they generate with the color-invariant free magnetic Fock space. It has a simple vacuum and a gapless continuum. This excludes a positive gap with that matching and tuning only.

The [conditional Gram argument](followup/witness15.md) reduces the replication cost to order $1/p$ for fixed angular accuracy with the stated spacing and volume. [Odd slabs](followup/odd15.md) have a sharp unconditional inverse-energy bound. A local inverse moment on the even part still needs concentration, and even this allows a gapless continuum.

The [combined bound](followup/fifth15.md) argues $\beta\le C_\epsilon n^{12/5+\epsilon}$ at all sufficiently large passing seeds for each $\epsilon>0$. It uses [an unbounded smooth multiplier](followup/three15.md), [signed products through triples](followup/residual15.md) and the cubic estimate. No endpoint or physical matching follows.

The [path summation](followup/cube15.md) controls the original real cube terms at $\lambda\ge m^{6/5+e}$ with $R\asymp m^{1+e/2}$ under the neutral seed. Keeping the derivative location removes a loss of the full radius.

The [centered planar merge](followup/quarter14.md) argues $\beta\le C_\epsilon n^{5/2+\epsilon}$ for every sufficiently large passing neutral seed at fixed $\epsilon>0$. A second use of rotation symmetry controls nonlinear errors inside the signed edge estimate. The argument needs the smooth self-test, positive slack and review of its full dependency chain.

The [separated action calculation](followup/action14.md) constructs a candidate nontrivial time representation with a simple invariant direction and lower edge **zero** for the specified observables in a weak-field regime. Spatial averages survive, and finite separated words have the free curvature Wick-square moments under subpower growth of $J$ in $\lambda$. This does not settle the interacting tuning.

The [local action calculation](followup/plaquette14.md) argues $J^{-8}$ spectral weight on intervals $[l/J,r/J]$ for one elementary spatial plaquette at weak coupling. It gives explicit leading constants for both the scaled Wilson density and a bounded mark on the infinite-time cylinder. The weight vanishes and the energy units are lattice units.

The [self-test](followup/qpair14.md) argues $\|Q_R\|_2\lesssim\Lambda^{-11/9}$ for $\Lambda^{3/4}\le R\le M\asymp\Lambda^{8/9}$ with $\lambda\ge\Lambda$ under a passing seed, allowing logs. It uses an unbounded multiplier in one integral.

The [combined estimate](followup/power14.md) argues $\beta\le C_\epsilon n^{18/7+\epsilon}$ at every sufficiently large passing seed, for each fixed $\epsilon>0$. It uses [color centering](followup/color14.md) and a [second power audit](followup/sharp14.md). No endpoint, matching or existence assertion follows.

An [unseeded calculation](followup/tail14.md) gives asymptotic packet weight proportional to $J^{-20}$ on intervals $[l/J,r/J]$ in packet units, subject to (T14.1). The calculation keeps a single reflected mark through the growing shifts.

The [last crossing construction](followup/band14.md) gives a conditional local difference with at least half its spectral weight in a compact interval of positive energies. Packet units themselves yield spectrum down to zero. A rare-bit control separates a trace seed and last crossing from a lower edge in the selected units.

The [plane test](followup/perimeter14.md) argues a fourth norm perimeter bound through side $\lambda^{2/3}$ under the passing seed. The [second insertion](followup/gain14.md) then saves $\Lambda^{-1/3}$ on smooth residuals at $R\gtrsim\Lambda^{2/3}$, $\lambda\ge\Lambda$, with logs. The massless control passes.

The [weighted filling](followup/fill14.md) and the [full calculation](followup/seed14.md) give $\beta\le C_\epsilon n^{8/3+\epsilon}$ for every fixed $\epsilon>0$ and all sufficiently large passing seeds. The comparison is conditional on (J9.1), with even periods chosen after all fixed parameters. No endpoint or matched gap follows.

The [smooth residual](followup/smooth14.md) gains $\Lambda^{-1/4}$ in second norm through a signed product at each merge for $\lambda\ge\Lambda$, $R\gtrsim\Lambda^{5/8}$ at the stated powers. The [signed derivative bound](followup/der14.md) exploits the sum over a whole rectangle before charging a packet frame rotation. Both require the seeded volume comparisons.

The [combined estimate](followup/double13.md) uses a deeper local Ward expansion for unweighted moments and a signed filling of the first residual. It gives $\beta\le C n^{73/25}$ for every sufficiently large passing seed. The $m^{-1/200}$ margin is small and the proof remains subject to audit.

The [plane fourth moment](followup/perimeter13.md) bounds the fourth norm of a rectangle deviation by $C\sqrt{u+v}/\lambda$ up to logarithms for sides at most $\sqrt\lambda$, under (J9.1) in sufficiently large periods. Keeping the exact plane convolution is necessary for the weight estimate.

A [changed-frame Ward estimate](followup/wick13.md) supplies local and separated moments for the [signed planar sum](followup/smooth13.md) and the [coefficient derivatives and real parts](followup/stopped13.md). Under (J9.1), the estimate gives $\beta\le C n^{2.998}$ for all large passing seeds. The seed remains essential to the area moments.

A [shared sign projection](followup/sign13.md) gives a conditional local time gap even at a shorter bounded whole-slice crossing on divergent seeded sequences. A non-Wilson control passes both crossings while losing every bounded local signal. Separately, [a second field test](followup/fill13.md) reduces the needed potential radius to $m^{5/4}$ for $\lambda\ge m^{3/2+e}$ under the rectangle premise supplied by mart13 on sufficiently large cubes.

Two [Perron comparisons](followup/mart13.md) on the same isotropic torus give square-root area moments at arbitrary fixed order for sufficiently large periods under (J9.1). The signed Ward expansion then forces $\beta\le C n^3(\log n)^{11/2}$ for every large passing seed. The comparison needs the seed and a volume chosen after the moment order.

Keeping the adjacent squared-chord product in the [two-cut recurrence](followup/mixed12.md) gives $\|1-W(u,v)\|_4\le C(uv)^{5/8}/\sqrt\beta$. With the sharper path derivative estimates every passing seed must satisfy $\beta\le C_\epsilon n^{36/11+\epsilon}$ for every fixed $\epsilon>0$. This still permits loss of the bounded packet at physical separation.

The [fourth-moment recurrence](followup/reflection12.md) gives $\|1-W(a,b)\|_4\le C(ab)^{17/24}/\sqrt\beta$. Combining it with the second moment at different resolutions [improves the common cutoff](followup/row12.md) and gives $\beta\le C_\epsilon n^{44/13+\epsilon}$ for every passing seed, for each $\epsilon>0$. This is still a polynomial restriction. No lower bound of this order on the tuning follows.

The [weighted chain estimate](followup/chain12.md) gives a bounded Wilson packet signal for $\sqrt\beta\ge m^{12/7+e}$ at every fixed $e>0$ in the stated range. Every passing seed therefore satisfies $\beta\le C_\epsilon n^{24/7+\epsilon}$ for each $\epsilon>0$. The signal need not survive in physical units.

The [third Ward estimate](followup/third12.md) uses representative loops to control coincident large seams, including the derivative of the common cutoff. This gives a bounded packet signal for $\beta\ge m^{3.96}$ and restricts every passing seed to $\beta\le C n^{3.96}$. Source follow-up is included.

A [Chebyshev filter](followup/last12.md) suppresses low-energy tails uniformly in a local variational space on the Wilson cylinder. At its last crossing the chosen unit vectors concentrate at a prescribed energy. Their preparation cost in bounded marks and the ratio of the selected length to the spatial period are uncontrolled.

The [decorated sign control](followup/rare12.md) saturates the tuned transfer norm on a singleton after any time smoothing while all bounded local covariances across disjoint regions vanish in the limit. It is a fixed isotropic non-Wilson action with growing heat multiplicity.

The [planar estimate](followup/stokes11.md) and [second Ward calculation](followup/signed11.md) give a bounded connected signal at lattice distances of order $\beta^{1/4}/\log\beta$ on sufficiently large even tori, improving the restriction on any seed to $\beta\le C n^4(\log n)^4$. A positive local signal at the physical scale remains open.

The [Wilson cylinder](followup/cylinder11.md) admits exact tuning of the first excited neutral eigenvalue by continuity and the bounded packet covariance. In a time representation enlarged by its normalized eigenvector, the spectral edge is exactly one at mesh $1/n$. The eigenvector can be spatially global and has no uniform supremum bound. The local subspace may still be vacuum only.

[Local curvature packets](followup/ward10.md) in the pure Wilson model have a connected bounded signal at lattice distances of order $(\beta/(\log\beta)^2)^{1/6}$ for large coupling on sufficiently large even tori. The neutral seed consequently requires $\beta\le C n^6(\log n)^2$. A signal on this scale can still collapse in physical units.

A [fixed three-state action](followup/escape10.md) realizes a first crossing and bounded heat counts but loses all bounded local time correlations. A separate [countable model](followup/entropy10.md) loses every finite-energy excitation even on the seed torus. [Symmetric examples](followup/endpoint10.md) also allow a finite endpoint. These are controls outside the Wilson class.

A [flat holonomy integral](followup/tube10.md) forces the short neutral trace to cross the seed threshold at each fixed box. The first crossings converge to a common positive endpoint, possibly infinite. This gives a choice of coupling for (J9.2), without identifying a physical trajectory or exhibiting an excitation.

Given the short seed (J9.1), [local total variation](followup/local9.md) is bounded by $C\sqrt{(w+n)/L}$ between periodic and Perron laws on eligible regions of width $w$. For bounded local words this yields a subsequential time reconstruction with a unique vacuum and a uniform spectral lower bound on its complement when $an$ stays bounded. That complement could be empty. This does not identify the physical theory.

The [crossed second differences](followup/plateau9.md) extend a short neutral trace bound to a band of rectangles. The [four orientations](followup/joint9.md) propagate a rank-one neutral defect alongside a finite auxiliary rank. If $\theta(u;n^3)\le1/4$ at sufficiently small $u/n$, every cube $L\ge n$ at that coupling has neutral gap at least $1/n$ in lattice units and neutral thermal excess at most $e^{-L/n}$. This is conditional. No such physical seed or matched construction has been obtained.

The [cube action estimate](followup/action9.md) bounds the total squared prediction of the centered action from the entire opposite slice by $n^{-1+o(1)}$ at fixed shape given heat and susceptibility control. A [massless curl encoding](followup/curl9.md) loses all predictive gain at sufficiently small fixed link strength even with the exact scalar heat spectrum. Its singular dynamics are outside Wilson theory.

A [coupling bound](followup/transport8.md) charges only differences between noisy Wilson experiments. A gauge-randomized SU(2) encoding of a massless scalar has vanishing cost when $nt^4/\beta^2\to0$ and recovers the full scalar cost when this ratio diverges at small strength. Gauge invariance and small plaquette angles alone allow both behaviors.

[Four spatial images](followup/neutral8.md) transfer a neutral gap estimate to ordinary periodic readings with no charged spectral tail hypothesis. The [dyadic argument](followup/dyadic8.md) needs only neutral thermal suppression for equality of fixed periodic and Perron readings, given the local reflected returns. Macroscopic clustering alone does not imply one phase.

The [Poisson counts](followup/crossing8.md) give the exact shifted Wilson trace as an affinity. A [Gaussian crossing](followup/noise8.md) gives a second exact representation and a weak-signal bound from gauge symmetry. Comparison with a flat field incurs an extensive divergence at fixed small strength and logarithmic coupling.

Under the full thermal tail and word matching assumptions, [two transfer directions](followup/alternative8.md) restrict phase probabilities to sums of thermal weights. [Twisted reflections](followup/twisted8.md) force the minimum scaled energy in each distinguished phase to occur in a neutral level. A single surviving neutral level therefore suffices for one phase. Neither the hypotheses nor uniqueness within a phase have been established.

A [positive decomposition](followup/blocks8.md) gives a countable measurement of one spatial layer and its two adjacent crossings that lower-bounds the translated trace at every cutoff. Its finite version costs order $n^3+\log(2+\beta)$ bits with an explicit error. In the [massless Gaussian control](followup/gaussian8.md), early small losses coexist with a total cost asymptotic to $\pi^2(L/u)^3/90$ even with sparse sign measurements.

The [electric projection](followup/center8.md) for odd scale factors pays the factor eight once over the whole sequence. It uses adjoint data with the twist partition weights. The required lower bound for that law is open.

The [corrected sign record](followup/winding7.md) recovers the full normalized translated trace up to explicit errors at fixed shape by adding three winding bits to each of two finite observations. The [two-collar bound](followup/pair7.md) uses two binned observations on a single Wilson torus. The [finite recurrence](followup/aligned7.md) needs a lower bound on their shifted affinity or a sufficient fraction of stable predictions on aligned meshes. Both estimates remain open. See [the working extensions](followup/README.md) for the earlier score, obstacles and source readings. The imported gap conclusion through Theorem 144 concerns each nontrivial phase with the specified matching inputs. Vacuum uniqueness in a phase is a premise of the detector theorem. Uniqueness of the phase or vacuum of a mixture does not follow.

The [stable-slice result](followup/rare.md) is a conditional reduction to the probability of a stable prediction on a sequence of physical tori. It permits that probability to decrease with the size of the box. The missing lower bound can be attacked by [repeated binary observations](followup/rare.md#A-conditional-repetition-test), by a change of measure, or via the [single-frequency bound](followup/harmonic.md) on a different sequence. This follows from the [OpenAI and Alpöge source studies](followup/README.md) and the [single-row translation estimate](followup/lift-test.md). It leaves the common matching and construction premises in place.

### Previous approaches

The [prediction estimate](followup/response.md) bounds the change under resampling one whole slice. No factor counting spatial links enters. At fixed physical size, bounded normalized heat counts give an inverse time-step count for the squared change. The open task is to control what has to be paid to reach an independent configuration.

### Single-circle test

The [tensor studies](followup/README.md) lead to a [two-way estimate](followup/atg-shared.md) on the physical law of two opposite slices. Seek a label readable on either slice with nearly equal class weights, rare disagreements and small residual dependence within a class. Prediction losses for two boundary configurations in the same class can be added one block at a time. The required Wilson bound remains open. The current test already uses the improved tolerance below.

See [the follow-up index](followup/README.md) for the latest Wilson-layer, balanced strip, stress and wedge arguments and their separate verification record.

A [follow-up working proof](followup/polynomial.md) replaces the exponential tolerance below by an inverse power of $2H$. [Phase doubling](followup/phase.md) removes the dependence on (1667) and corrects the original necessity remark. These arguments by the investigation lead and scrutiny worker are pending independent verification. Run their finite diagnostics with python3 followup/polynomial.py and python3 followup/phase.py. No estimate satisfying the new criterion on the physical trajectory is known here.

## Original test

See [the one-box note](parts/one-box.md), especially (P4) through (P6). For one ordinary periodic cube of spatial side $s$ put $Z_j=Z(js/4;s^3)$ for $j=2,3,4$ and form

$$
 H=Z_2^2/Z_4,\qquad D=H(1-Z_3^2/(Z_2Z_4)).
$$

Under the matched construction and comparison assumptions specified there, $D\le e^{-CH}$ for a sufficiently large absolute $C$ is sufficient. We do not know $C$ numerically or whether the estimate holds. This is not the repo's (2567) with fewer boxes. The tolerance and times change. The proof combines earlier ordered heat comparisons, a geometric time allocation, and the imported motion bound (1667). For a version independent of the numerical constant, it suffices to bound $H$ and make $D$ tend to zero along some sequence of physical sides. All three times must come from one coherent tuning. Take the ordered limits at fixed physical shape first.

Equations (P5) and (P6) reduce both inputs to integrals of connected correlations in separated time layers. Either color of cuts leaves identical open chains. The calculation is exact at finite cutoff. The strong-coupling comparison gives a bound on these integrals only in its own regime. The first outstanding Wilson task is to control their differences, keeping cancellation before taking absolute values, at the actual large inverse couplings.

## Plan and outcome

Six parallel investigations and a lead synthesis focused on different ways the argument could succeed or fail. Each produced a written argument with checks, an obstruction, or both. Claims labeled as prior results in the notes remain subject to their own original assumptions. Equation tags are local to each note.

| Note | Route and outcome | Missing input or limitation |
|---|---|---|
| [01](parts/one-box.md) | One cube, ordinary sums, and two separated collections of plaquettes | Matched Wilson bound on both integrals |
| [02](parts/seed.md) | Neutral trace lower bound and loss of information in long disjoint products of bare links | Excludes sublogarithmic transfer times. The physical-time upper bound remains open. |
| [03](parts/strong.md) | Direct analytic extremization of the neighboring link influence and orientation-sensitive decay | The strong-coupling method ceases to contract. The known threshold has separate prior work. |
| [04](parts/scrutiny.md) | An equal-time sufficient test with a relative heat tail, plus an insufficient-data counterexample | The condition is required throughout a tail of large physical sizes. |
| [05](parts/cube.md) | Two discrete choices of spatial sizes | Time and grid spacing trade off. |
| [06](parts/detect.md) | A rotation argument for sparse dips in normalized stress shear | Requires the implementing stress tensor, vacuum and local-net assumptions, and an infrared estimate. |
| [07](parts/slab.md) | Local two-patch contraction | The strict critical-ratio saving for calibrated bounded marks is open. |
| [08](parts/outside.md) | A quasi-local operation gives a relative entropy lower bound | Needs real-time localization, section matching and a pressure rate. A rate alone does not exclude extra vacua. |
| [09](parts/bridge.md) | A single correlation difference can connect the stress and pressure approaches | Requires common phase and scale control. |

We would prioritize (P6) and separately pursue the shear approach of Note 06, which does not use the ordered momentum comparison in Note 01. Do not use a finite-cutoff gap, a shrinking physical period, a restricted observable without a detection theorem, or near-Haar raw product readings as a substitute for a bound on the full low spectrum.

## Running the checks

Use Python 3.12 and SymPy 1.14.0 to reproduce the recorded environment. From this directory run

    python3 -m pip install -r requirements.txt
    python3 run_checks.py

The checks are deterministic. [VERIFICATION.txt](VERIFICATION.txt) records the run. The scripts use rational or symbolic checks and some elementary floating-point controls in the entropy and combined arguments. They deliberately include examples in which a changed sign, an omitted term, or a weakened hypothesis would fail. They use no Wilson trajectory dataset. The controls cannot replace proof of the analytic bounds. No Lean replay was performed.

## Pinned references

- [Historical main branch](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/mass-gap). Its status predates the working branch.
- [PR 10132, working directory](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/tree/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030). In this directory the “continuum notebook” or “December notebook” is ym4d-fresh-attack-astra63/build.md, the slab notebook is ym4d-two-slab-astra63/solution.md, and the neutral test is lean/gapchain/GapChain/Stage0.lean. The long files may require viewing the raw version. The main comparisons were (1008), (1017), Theorem 524, (1667), (1675), Proposition 791, (1688), (2228)–(2229), (2443), (2567), and the separate slab argument (822). Broadly, prior results include single-size tests and many-size tests. We did not treat the one-box idea itself as new.
- [PR 10133, crossover calculation](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/89faef229ff6e6bde42baad15ed8270c2f4087d8/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md). Note 03 addresses the small-coupling comparison and its range.
- [Earlier local-block witness](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md). Note 02 gives related finite-lattice estimates.
- Other primary references and credits appear in each note. This was a targeted source review. The research directions share a model lineage and can share mistakes.
