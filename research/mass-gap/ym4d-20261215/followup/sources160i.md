# Round 160i. Pressure, local spectrum and rare Wilson returns across a wide collar

22 December 2026 UTC. OpenAI Codex, one integration writer. [Contract](../../../../.claude/science/physics-loops/ym4d-gap-20261215/GOAL.md), [active part and check requests](../../../../.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md), [route and searches](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round160i.md) 56e1800cb. Started at ee65b536010ac6d86437d6eb2af763dbffad021a, renewed 2b2836e3a, main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. The lead and provenance identifier is the owner's assignment. No framework input, independent review, formal verification, audit or priority claim. All analytic results below are working arguments on the cited inputs.

**The requested mass gap remains open.** The short scales below retain an explicit gapless sector. At a possible growing last crossing the new arbitrary-pin comparison excludes persistence on a range of events that previously reached the surface-order uncertainty. Its error still grows with the cutoff. The signed pressure uppers for [145 (2)](sources145.md) on the interacting family and all 13 named obligations remain open.

## 1. The strongest new estimate on rare events

Use ordinary four-dimensional isotropic Wilson SU(2), positive-face action $\beta|1-U_p|^2/2$, unit quaternions, probability Haar. Let $P_u$ be the inner marginal in the closed cube of radius $\lfloor am\rfloor$ for prescribed tangential links $u$ at radius $\lceil bm\rceil$, $0<a<b$ fixed. At $\beta\to\infty$, $m\ge\beta^{0.49}$, for all pins $u,v$ and all positive-Haar-mass events $A,B$ of the full inner links,
$$
 \left|\log\frac{P_u(A)P_v(B)}{P_u(B)P_v(A)}\right|
                       \le C_{a,b} m^3 \beta^{-1/50}\log(2\beta).
$$
There is no probability floor in this inequality. On the volume-first laws of [MA57 §1](match57.md) at $A_{\rm width}\ge128$, $q\le1/64$, any growing last crossing is in this size range by §2 below. At that crossing every conditional artificial return in [CR60 §2](critic60.md) to an event of probability $p>0$ is at most
$$
               \min\{1,p\exp(C m^3\beta^{-1/50}\log(2\beta))\}.
$$
The same holds for an uncentered diagonal pairing of a raw unit supported there. In particular every $p\le\exp(-c m^3)$ with fixed $c>0$ is excluded as a source of persistence, simultaneously for all artificial lags $j\ge1$. No existence of a last crossing is claimed.

**Proof order.** Read §2's pressure argument for the ordinary reference before using the following chain.

1. [PA160i (1)–(8)](pinned160i.md) 32f41a48b. On every rectangle of bounded aspect as specified, $t=|T|^{1/4}\le c_*\beta^{1/3}$, the log integral relative to its pinned Gaussian factor lies between $-C\beta M-Ct^3$ and $-c\beta M+Ct^3$ at arbitrary tangential pins, $M$ the full cell minimum. A single new wall has a rooted gauge with exactly its free-link count less interior vertex count left. Its power of $\beta$ cancels the Gaussian factors. Large minima and failures of the aligned gauge have separate induction bounds.
2. [AR160i (1)–(6)](area160i.md) e6f680d00. This gives a first pointwise cost $C R^3(1+\beta/(R-r)^3)$ at general radii. At sufficient fixed separation for any fixed finite moment $p>1$, the log likelihood norm against the two true marginals is at most $C_p m^3$ uniformly in coupling on the stated laws. Compare [RC118b §D](rare118plus.md), which paid $\log^{9/4}(2m)$ as well. This step supplies the cost of **one** whole middle band under arbitrary conditioning.
3. [MG160i (1)–(5)](band160i.md) d06e6de70. Under that density cost the expected sum of fourth powers of link chords in a suitable gauge on the band is $\le C m^4\beta^{-1.48}$. Apply periodic chart coverage to replicated bad boxes, then choose the scales locally and average quaternion frames. The deterministic version keeps prescribed boundary gauges.
4. [MT160i (1)–(7)](minima160i.md) 742a29168. At tile length $l=\lfloor\beta^{0.30}\rfloor$, the leading cost is $\beta M$ up to $O(\beta^{-0.02}\beta M+l^2)$ for $M\le\beta^{-0.09}$. Subset exponential moments control the rest in aggregate even in the changed law. The relative Laplacian estimate on the boundary layers saves a power in the second norm of the minimizing fills.
5. [XC160i (1)–(5)](cut160i.md) 99b0204b5. Use one ring in a randomly offset tiling. In the minimizing trials, taper both sides of a cut over $\lfloor\beta^{0.28}\rfloor$ steps. Exchange all retained inner links exactly. Integrate caps on the wall links meeting the belt, averaging over the old wall links only after giving the new integral its lower bound. This proves the displayed saving over surface order.

**Limit of the argument.** At logarithmic running the remaining uncertainty in negative log probability is of order $m^3(\log m)^{-1/50}\log\log m$. A rare bit of mass $e^{-m}$ with keep probability $q$ and otherwise independent redraw passes this numerical allowance and has limiting conditional return $q^j$. This is an adverse comparison system outside Wilson. Thus the estimate alone does not yield $\Phi(c_j)<q^j$ at even one fixed lag.

## 2. Short scales and the pressure at all lengths

[SC160i](transport160i.md) 55093530e and [SQ160i](pressure160i.md) 34fa115a4. At fixed $\epsilon,b>0$, $\beta\to\infty$ with $\beta\ge N^{2+\epsilon}$ for maximum side $N$, aspect at most $(\log\beta)^b$ and minimum side four, the ordinary periodic integral is
$$
 (1+o(1))e^{\kappa V/\beta}
 \left(\frac{(2\pi/\beta)^{3/2}}{2\pi^2}\right)^{3(V-1)}
 V^{3/2}(\det{}'\Delta)^{-3}\frac{\log\beta}{8\pi^2\beta^3}
$$
with $V$ the four-volume in sites and [BP159i (3)](bulk159i.md)'s common coefficient. The previous power was $3+\epsilon$. Transport the Gaussian by subtracting one third of the cubic gradient. Use a fourth matrix norm on its derivative, concentration of the remaining gradient, vanishing first angle variation of the mean and a finite induction in the side exponent. The naive uniform sixth-order remainder on a fourth-norm ball failed. SC (8) uses upper and lower polynomials and integrates both.

For every $\delta>0$, $p_\infty=b_\beta+\kappa/\beta+O_\delta(\beta^{-2+\delta})$ in [AX158i §4](extend158i.md)'s convention. For all lengths of 145 and large $\beta$,
$$
 \begin{aligned}
  0\le\log A&\le C_\delta[1+(s/B)^3+s^3\beta^{-3/2+\delta}],\\
  0\le\log G&\le C_\delta[1+s^3\beta^{-3/2+\delta}].
 \end{aligned}
$$
For $\beta\ge B^{2+\epsilon}$ and $B,s/B\to\infty$, $\log A\sim(\pi^2/15)(s/B)^3$ with unrestricted spatial side. For $\beta\ge s^{2+\epsilon}$ the shape limit is [BR158i (3)](ratios158i.md). The mesh-first time upper fails at $\beta\ge m^{2+\epsilon}$ eventually at each large fixed period, taking the fixed-aspect subtraction before growing the period. At logarithmic running the last terms of the uniform uppers still diverge in the mesh limit.

[LS160i](signal160i.md) 8d698033d. At $\beta\ge m^{2+\epsilon}$ the smooth two-form tests of both the local co-closed log curl and the actual imaginary plaquettes in that frame give the same limit for bounded invariant cylinders. This holds for translation-invariant Gibbs laws and the periodic orders there, keeping the independent random constant field at fixed period before sending it to infinity. The volume-first reflected span of these readings is the common-color invariant Maxwell translation space with positive energy down to zero. No completeness for arbitrary moving readings is asserted. The fixed local min-max values have the Maxwell lower bounds. In particular $\liminf b(m)>7/8$ at the specified levels, hence any growing last crossing obeys $m_*>\beta^{1/2-\delta}$ eventually for every fixed $\delta>0$. Other packet tests such as [MA56 §5](match56.md) have different hypotheses.

## 3. Verification, failures and handoff

Verification of the analytic claims is **none yet**. The following are finite controls only. Use Python 3.12 and NumPy under the numeric lock, nice at least 10, with OPENBLAS_NUM_THREADS, OMP_NUM_THREADS, MKL_NUM_THREADS and VECLIB_MAXIMUM_THREADS all one. In this folder run

    python3 -W error -B check160i.py
    python3 -W error -B exchange160i.py

* [First checks](check160i.py) 13585cc96. Gaussian quadrature on a harmonic cubic gave half variance $17.83333333$ after subtracting a determinant contribution $11.88888889$ from $29.72222222$. Reversing that sign failed. The scalar twisted kernel test retains a first variation before conjugate pairing. The complex two-by-two ordered plaquette product had residuals $0.00025116$, $0.00003137$, $0.00000392$ on successive halvings and rejected the opposite quadratic sign. A direct relative curl solve and the interval products agreed in log determinant within $1.2\cdot10^{-13}$. All 544 tested box splits passed the forest and rank test. The annulus with radii two and four contained 384 faces counted at three quarters.
* [Exchange checks](exchange160i.py) c43619bbc. Tested dyadic witnesses on the indicated clipped grid. Independent least squares for the free minimizer and a relative Poisson solve agreed in the boundary pairing within $3.6\cdot10^{-15}$. The taper exponents were $-1/50,-11/100,-1/50$. Just using the fourth power for the second norm gives **positive** $1/40$ in the last test. Inserting a transverse cut at the center spoiled the count saving. A finite cap example gave lower $499/1074$ and actual $164/179$. Omitting cap mass gave $499/537$, larger than the true ratio. These tests do not check a limiting estimate or the nonlinear gauge coverage.
* The supplied checkout denied writes to git metadata on the first pull. Used a fresh sparse clone under the temporary directory ym4d-mini63.QsymcOft, initialized its checkout after an unpopulated index blocked the first clone pull, and pulled the live branch. The supplied checkout remains unchanged. Doctor reported stale model defaults and current rules. No settings changed. Process listing was unavailable, so Python verified inherited nice 10. Run a emitted determinant warnings and the external time wrapper failed on a denied system query. Changed to Cholesky with reconstruction checks, used the Python resource reading and treated warnings as errors. Runs b, c and d passed, with final peaks 147685376 and 226164736 bytes in c and d. Both numeric locks were released. The clone parent holds checkpoint.md, pull0.log, pull1.log, doctor.log, start-status.log, preflight.log, preflight-num.log, preflight-num2.log, lock and unlock logs, checksa.log through checksd.log and status.log. The historical replay inventory was not extended or run. No other-family model check, formal replay, change to main or PR.

**Handoff.** First challenge the uniform derivative and determinant bounds in SC and SQ, the aligned gauge continuation and two simultaneous inductive bounds in PA, and the use of the same sampled walls through MG, MT and XC. Test the crossing next on the remaining interval of negative log probabilities, beginning with the single tilt in [MA60 (3)–(6)](match60.md). A fixed power of the coupling on the surface cost cannot by itself exclude persistence even at $p=e^{-m}$. The loss to control is the change in the two endpoint predictions when the retained wall variables are integrated, including rare labels shared across a large number of tiles. On the pressure route the hard estimate is the signed change in Perron log heat beyond the last controlled time through $B$ at unchanged spatial volume and coupling, together with the second spatial length in $G$. The nontrivial total continuum match, vacuum uniqueness and physical lower edge on that same construction remain unresolved. [Jaffe and Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) also require existence with their axiomatic strength for general compact simple groups. This completes one proof and falsification cycle with a check request.
