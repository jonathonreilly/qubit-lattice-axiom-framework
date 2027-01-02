# Repo search

Row 2071 at `b40433171`. Research text by Codex. PROVED means a hand argument in its stated scope. CITED identifies a source. ARGUED marks an interpretation. GUESSED marks an open input. The row-specific prior file is absent. The brief gives rows 1383, 2048, 2064 and 2067 as prior work.

I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). The narrow terms were “running ceiling”, “propagated stiffness”, “dressed slab”, “M5-P”, “midpoint curvature” and “net stiffness”. This search returned no hits. A second search for magnetic versus temporal harmonics, first-harmonic mixtures and their convex hulls, the electric-section Fisher score, and total variation under a Wilson link rotation also returned no hits. Broader terms included Schrödinger functional, one-bond convolution, minorization, twist, zero staple, Birkhoff contraction and McBryan–Spencer.

- **CITED.** Lüscher, Narayanan, Weisz and Wolff use the full boundary effective action. Their stability theorem identifies the Abelian minimizer for its specified angles and box sizes. Their scale calculation is at one loop. Row 720 identifies the transfer matrix element with both end states prescribed. It leaves the periodic thermal seed open. See `origin/main:research/mass-gap/library/prior/gap-fullread-1.md` §8 and `research/mass-gap/library/gap-phys-seed.md` Q6.
- **CITED.** On main, `research/mass-gap/library/gap-form-exercise.md` gives contraction to Haar for exact two-dimensional plaquette convolution. In `research/mass-gap/library/gap-transfer.md`, A3.5 gives a finite-volume minorization of a ground-state transformed kernel. Its constant depends on the regulator. In PR 10114, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MANUSCRIPT_RG.md` gives a negative score covariance on a six-plaquette zero-staple core. It leaves the rough-exterior average open. Their connection to the present target ends at covariance or finite-volume kernel control.
- **CITED.** Row 1383 proves that a projected score loses its conditional variance. Its §2.4 uses root gauge averaging to separate scores with different tails. Its §3 shows why a saving against the bare reference can be spent once. Row 2064, (6) and (7b), gives the Gaussian decrement at the classical trace, with pinned-wall fraction above $35/44$. Row 2067 gives exact Haar sewing, the reflected identity (4), and the one-time bare gain (5c). See `library/gap-short-step-variance-fable.md`, `library/gap-net-screen-astra62.md` and `library/gap-p4-slab-astra62.md`.
- **CITED.** The November 8 search records the retained free covariance as a hypothesis in `pr/10141:research/ym4d/library/tp1.md` (lines 71–88). The free slice projection is proved in `YM4_sketch_500.tex`, lines 26020–26036. Ethan Sussman and Levent Alpoge, with Claude and Codex, prove the one-bond character formula GL3 and the same-normalizer elimination GL16 (lines 2195–2229, 2510–2540). RF10 asks for the lattice coefficient. RF23 gives a drift of at least $3c_0/4$ per weak step up to a bounded total error, on an already formed prefix (lines 20338–20369 and 20760–20797). See `library/sa-index/`, chunks 02, 19 and 24, and `library/prior/repo-search-2026-11-08.md` §2.
- **CITED.** At source revision `31a47c543775`, `theorem_0_complete_account_raw_I.tex`, lines 3882–3930, cites Tadeusz Bałaban, CMP 109 (1.22), Theorem 3, and CMP 116 (2.41), for the bounded cumulative one-loop error. CA-II, `theorem_0_complete_account_raw_II.tex`, lines 27042–27079, assumes H7 and the flow inputs. CA-III, `theorem_0_complete_account_raw_III.tex`, lines 108223–108249, takes infrared decay or a gap as an input. See `library/lit-balaban.md`. Registry entries C-one-loop, H-OL and OL-TRANSFER concern the ultraviolet coefficient. I found no registry assignment for the order-one slab gain.
- **CITED.** The simple-loop convolution eigenvalue is already $\rho^n$ for a loop of $n$ distinct links in `pr/10114:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md` (5)–(8). I use this test at the stationary midpoint. Row 667 supplies the finite-volume transfer. Row 669, `library/gap-skeleton-max.md` N3(b), identifies the conditional spin chain on a tube and quotes an area-law tension of order $-\log\tanh(bA)$ there. Main's `docs/ADMISSIBILITY_RULE_SPHERE_STATIC_LAW_PLANAR_COMPLEX_ROTATION_CORRELATION_UPPER_BOUNDS_BOUNDED_THEOREM_NOTE_2026-09-15.md` bounds a two-dimensional spin correlation by complex angular shifts. Here the shift estimates the winding coefficients of a Wilson boundary partition function. Row 1709, Corollary 15, and `library/gap-largen-lv4-fable-check-astra62.md` at line 203 of its reviewed source use the half-turn of a single first-harmonic staple. The two-link magnetic factor in (B) has a second harmonic.

## Result at this scope

On an ordinary SU(2) cubic stack with homogeneous microscopic strength in a fixed positive compact interval, a ceiling propagated on full faces drops by at least $(3/4)g_1\log2$ on a growing prefix. A sufficient range of child heights $d=h/a$ is $d\le c(\log N_t/\log\log N_t)^2$ for large cubic side $N_t$. Equations (C2) and (F) give the size test. Equation (F1) covers all fixed integer dilations. Equation (F3) also permits slowly growing microscopic strengths. Equation (F2) gives the cost of changing units. The induction keeps a full face until its time plane is released. The prescribed disk contains the full face at both microscopic heights $a$ and $2a$. Projection back to the disk gives the ceiling at each original pin, including rough pins. Equation (E1) gives the price if the supplied ceiling lives only on a partial disk at a later start.

The bound (D) continues to discount a running ceiling outside that prefix. Equation (13) gives strictness on the last reflected cut at finite volume. The results depend on the cutoff geometry and the microscopic Wilson strength. Row 2067's estimate (7) remains open on the full calibrated band.

## A running bound on the original Wilson marginals

**PROVED.** Use one finite stack, a fixed time origin, the same outer walls, and the nested Haar coordinates of row 2067. Keep the common volume normalization $V$. Let $w_j$ be the retained internal pins at level $j$. Larger $j$ means fewer pins. Let $Z_j(E,w_j)>0$ be the unnormalized density after moving each prescribed electric mean by left multiplication with $\exp(v_t EH)$. Here $v_t=a(t-t_0)$ in physical units and $H$ is a unit imaginary quaternion. All prescribed outer terms stay in $Z_j$. Use the same speed on a surviving plane at both levels. Set $S_j=\partial_E\log Z_j$ and $h_j=-\partial_E^2\log Z_j/V$ at zero.

At a coarser pin $y$, let $P_{i|k}$ be the conditional expectation on level $i$, with the actual zero-source Wilson density, for $i<k$. Then

$$
 h_k(y)=P_{i|k}h_i(y)-V^{-1}\operatorname{Var}_{i|k}(S_i)(y).
 \tag{1}
$$

Indeed, integrate $Z_i(E,\cdot)$ over every deleted coordinate. A translation of each deleted mean by its own prescribed speed preserves its Haar volume. This gives $Z_k(E,y)$ for every $E$. Differentiate the positive compact integral twice. This also gives $S_k=P_{i|k}S_i$. Equation (1) holds at each pin because the integrals are smooth and the denominator is strictly positive. It is the pinwise slab version of row 1383's projection identity. Its immediate running bound $h_k\le x$ uses any incoming ceiling $x$, including one below the bare coupling.

A stronger use will be important. Suppose $h_i(w)\le x$ at all child extensions and $h_i(w)\le B_i(w)$ on a specified set. Set $B_i=+\infty$ elsewhere. Then at **every** later level,

$$
 h_k(y)\le x-P_{i|k}\big[(x-B_i)_+\big](y)
                  -V^{-1}\operatorname{Var}_{i|k}(S_i)(y).
 \tag{2}
$$

This follows by inserting the smaller upper bound in (1). The transported saving has its original conditional Wilson mass, even after many releases. Only one conditional expectation is needed. Identical savings on two levels cannot be added by this formula. For consecutive steps the score variances *can* be added after conditional averaging. This follows by writing $S_i-S_k=(S_i-S_{i+1})+(S_{i+1}-S_k)$ and conditioning on $w_{i+1}$ in the cross term. The results below give explicit $B_i$ and a strict gain on a stationary cut where the variance term is identically zero.

## A strict discount for every rough parent of a full face

**PROVED.** Give all plaquettes the same strength $b>0$. Take ordinary spatial periods $n,p_1,p_2\ge2$, with electric period $n$ and transverse area $A=p_1p_2$ in sites. Use the same transverse tree and corrected frame on copies of the transverse torus, as allowed in row 2067. Let ${\cal D}$ consist of child planes that are fully observed up to gauge and completely released by this step. There is a positive $c_A(b)$, specified below for the fixed transverse torus, such that for **every** parent pin $y$ and every incoming ceiling $x$,

$$
 h_{\rm child}\le x\ \text{on its extensions}\quad\Longrightarrow\quad
 h_{\rm parent}(y)\le x-\frac{n c_A(b)}{V}\sum_{t\in{\cal D}}v_t^2.
 \tag{A}
$$

There is no comparison with the bare ceiling in (A). There is no restriction on the rough parent pins. The discount is independent of $x,n$, and the time depth, apart from the displayed geometric factor. The constant in (C) depends on the transverse mesh. Equations (C1) and (C2) improve this dependence.

For the prescribed disk, **both $h=a$ and $h=2a$ observe the whole physical face**, since $2\sqrt2/a<\pi/a$. Hence (A) adds two discounts on the original class. For example, on a centered stack of height $8a$, the first release has speeds of absolute size $3,1,1,3$ in units of $a^2$. The second has speeds $2,2$. Every $4a$-level parent therefore satisfies $h_2\le x-7c_A(b)/(2A)$, from any valid $a$-level $x$. The two subtractions are $5c_A(b)/(2A)$ and $c_A(b)/A$. They remain in the ceiling at every later level of this stack by (1). On longer stacks use the actual speeds in (A) at each of the two levels.

**Isolating a score.** At a released full plane $t$ and one longitudinal section $s$, let $D_{t,s}$ rotate just its electric mean on the left along $H$, at unit angular speed. Let $J_{t,s}=D_{t,s}\log Z_{\rm child}$ at zero source. Conditional on $y$, the child density and Haar volume are invariant under an independent root gauge change at $(t,s)$. Choose one sending $H$ to $-H$. It reverses $J_{t,s}$. Each electric derivative with a different tail is fixed under this gauge change, since left and right multiplications commute. The physical wall derivatives are fixed too. Thus $J_{t,s}$ has mean zero and is orthogonal to all the other tail scores at this parent. This uses the tail symmetry of row 1383, §2.4, inside the released fiber. In (1) the lost variance is at least $\sum_{t,s} v_t^2 E[J_{t,s}^2\mid y]$ over these planes. It suffices to bound one such expectation from below.

**A magnetic plaquette supplies a second harmonic.** Work at a full child plane and use raw spatial links there. Averaging the redundant site gauges gives the same physical density. A rotation of the stored electric mean changes all $A$ electric links in section $s$ on the left in the corrected transverse frames. Those frames depend only on the transverse links. Keep as a local integration patch the $A$ electric links and the $4A$ transverse links in sections $s,s+1$ on this plane. All other observed data may be fixed. Along a unit rotation by $\alpha$, the local child density has the form, up to a positive factor independent of $\alpha$,

$$
 f(\alpha)=e^{c\cos(2\alpha-\xi)}
 \int e^{P\cos\alpha+Q\sin\alpha}\,d\sigma(P,Q),
 \qquad c\le B,\quad P^2+Q^2\le B^2,\quad B=2bA. \tag{B}
$$

Here $c\ge0$, and $\sigma$ is a probability. The $2A$ magnetic plaquettes contain two rotated links each. Their exponents have a constant and only a second harmonic. Each amplitude is at most $b$, because each trace lies in $[-1,1]$. The two adjacent sets of time plaquettes contain at most $2A$ single occurrences. For every configuration of their other links these give a first harmonic of amplitude at most $B$. Push forward all the other positive weights to get a measure $\sigma$ that may depend on the exterior. The log derivative of $f$ on this orbit is the actual marginal score. No microscopic score has been substituted for it.

There is positive local Haar mass $v_A$ on which $c\ge c_0=b/(2p_1)$. To specify $v_A$, take the product Haar probability of this very inequality on the $5A$-link patch. It depends only on the transverse mesh and the chosen frame, since $c/b$ is fixed by the patch. Here is a proof of strict positivity. Put the same transverse field in both sections. Choose an electric-frame axis $H=i$ and give one transversely winding, length-$p_1$ loop based at the root holonomy $j$. This is possible by taking every transverse link one except a single link of this loop. Set the electric links to the identity in the corrected frames. Write $Q_e$ for the corrected transverse links. The rooted product remains $j$, since the root transport is one. Each relevant magnetic trace then equals
 $1-|Q_e^\perp|^2(1-\cos2\alpha)$, by quaternion conjugation, with $Q_e^\perp$ denoting the component perpendicular to the real span of $1,i$. Projection of the winding-loop factors onto this span produces a product in the same span. Its distance from $j$ is at least one. Telescoping the two products bounds that distance by $\sum_{\rm loop}|Q_e^\perp|$, since projected and original factors have norm at most one. Cauchy–Schwarz gives $\sum_{\rm loop}|Q_e^\perp|^2\ge1/p_1$. Thus $c\ge b/p_1$ at this patch. Continuity supplies an open set for $c>c_0$. The set with $c\ge c_0$ is invariant along the rotation, which changes only the phase $\xi$.

**The temporal mixture cannot erase that harmonic.** Choose an integer $k\ge1$ with $k+1\ge B^2/c_0$ and $2^k\ge2e^{3B}$. Define

$$
 d_0=\tfrac12 e^{-5B}(c_0/2)^k/k!,\qquad
 c_A(b)= e^{-60bA} v_A\, d_0^2/(4\pi^2)>0 . \tag{C}
$$

For the second factor $F$ in (B), its Fourier coefficient at $2k$ has modulus at most $e^B (B/2)^{2k}/(2k)!$. Indeed the coefficients of $e^{t\cos\alpha}$ at $l\ge0$ are
 $\sum_{j\ge0}(t/2)^{l+2j}/[j!(l+j)!]$. Multiply the two exponential series in $e^{i\alpha}$ and $e^{-i\alpha}$ to see this. The sum is bounded by $(t/2)^l/l!$ times the constant coefficient of $e^{t\cos\alpha}$, which is at most $e^t$. Rotation of the phase does not change this upper bound.

Write $\bar f$ for the circle mean. It is at least $e^{-2B}$. The $2k$-th coefficient of $\bar f e^{-c\cos(2\alpha-\xi)}$ has modulus at least $\bar f(c/2)^k/k!$, by the first term of the same series. On $c\ge c_0$, the upper bound for $F$'s coefficient is at most half this lower bound because their ratio is at most $e^{3B}[B^2/(2c_0(k+1))]^k$. Yet the difference of the two functions is $e^{-c\cos(2\alpha-\xi)}(f-\bar f)$. Its coefficient has modulus at most $e^B\operatorname{osc} f$. It follows that $\operatorname{osc} f\ge\tfrac12 e^{-3B}(c_0/2)^k/k!$. Since $f\le e^{2B}$, $\operatorname{osc}\log f\ge d_0$. Integrating its derivative between a maximum and minimum and using Cauchy–Schwarz gives the circle mean of $J_{t,s}^2$ at least $d_0^2/(4\pi^2)$.

Conditional on the exterior data, the patch density relative to product Haar is at least $e^{-60bA}$. At most $6(5A)$ plaquettes touch its links, each shifted weight lies in $[e^{-2b},1]$, and integration over hidden links preserves the same comparison to the weight with these plaquettes omitted. Product Haar on the patch is invariant under the rotations with the transverse links fixed. Average on the good orbits just constructed, then apply the lower density bound. This gives $E[J_{t,s}^2\mid y]\ge c_A(b)$ and proves (A).

At a partially observed released plane one can insert a full auxiliary cut to define $J^{\rm full}_{t,s}$, keeping the other observations at their original resolution. Its conditional expectation given all the actual child data is the observed score, by differentiating the Haar integral over the missing coordinates. Thus the full-cut lower bound survives with the subtraction $E[\operatorname{Var}(J^{\rm full}_{t,s}\mid w_{\rm child})\mid y]$, truncated at zero. At full observation the subtraction is exactly zero. At smaller pass bands the second harmonic in (B) itself depends on the hidden links. The proof of (C) applies before this last projection. It supplies no bound on that subtraction. At a stationary midpoint $v_t=0$, (A) prices no gain even on a full cut.

### A local bound independent of transverse area

**PROVED.** When $p_1,p_2\ge3$, the constant in (A) can be replaced by $c(b)>0$ independent of **all** spatial periods, the time depth and the mesh. This avoids prescribing an entire transverse field. Define $\omega(u)=8u^3/(3\pi^3)$ for $0<u\le1$. In (C) take $B=10b,\ c_0=b/32$, with $k,d_0$ as there. One choice is

$$
 c(b)=e^{-118b}\,\omega(1/32)^8\,\omega(1/4)\,d_0^2/(4\pi^2).
 \tag{C1}
$$

Constants uniform on $0<b_-\le b\le b_+<\infty$ follow by using $10b_+$, $b_-/32$ and $e^{-118b_+}$ in this expression.

In the transverse field at $(t,s)$ take two unit plaquettes in opposite quadrants at one vertex. They have eight distinct links under the period condition. Prescribe values giving their based products $P=i,\ Q=j$. For example use one nontrivial edge per plaquette, with its orientation taken into account. If every link is within geodesic distance $1/32$ of its value, each product changes in quaternion norm by at most $4/32$. The norm of $PQ-QP$ is then at least $2-16/32\ge1$. Haar probability of a ball of radius $u\le1$ is $(2/\pi)\int_0^u\sin^2 t\,dt\ge\omega(u)$, by $\sin t\ge2t/\pi$ on $[0,\pi/2]$. At most $48$ plaquettes touch these eight links. At **every parent pin** the event $|PQ-QP|\ge1$ has probability at least $e^{-96b}\omega(1/32)^8$, by the same shifted-weight bound used for (C).

The commutator norm is unchanged on passing to the corrected frames. If all eight corrected links had perpendicular components of norm less than $1/16$, each based product would differ by less than $4/16$ from the product of its projections onto ${\rm span}(1,H)$. The projected products commute and have norm at most one. Subtracting in each order would give $|PQ-QP|<1$. On the event, select the first edge with $|U_e^\perp|\ge1/16$ in a fixed ordering.

Condition on the transverse data and the other observed data **outside the electric section**. This information and the edge selection are invariant under the section rotation. In that section retain only the electric links $G_1,G_2$ at the two ends of the selected edge, in the corrected frames. Integrate all other electric links of the section. The score for simultaneously rotating this pair is the conditional expectation of $J_{t,s}$. To see this, translate all eliminated links of the section by the same rotation in the pair integral. Jensen's inequality bounds the second moment of the full score from below by that of the pair score.

Only one magnetic plaquette contains both retained links. Write its trace on the rotated pair as $\operatorname{Re}(e^{\alpha H}D e^{-\alpha H}U_e^{-1})$, where $D=G_1 U'_e G_2^{-1}$ and $U'_e$ is the transverse link one column farther along $s$, with consistent orientation. Its second harmonic amplitude is $c=b|D^\perp||U_e^\perp|$, by planar rotation of $D^\perp$ through $2\alpha$. At most ten other plaquettes contain a single retained link. Integrating their other fields gives exactly the mixture in (B) with $B=10b$. Under pair Haar, $D$ is Haar for every $U'_e$. The invariant set $|D^\perp|\ge1/2$ contains a ball of radius $1/4$ around a unit quaternion perpendicular to ${\rm span}(1,H)$. It gives $c\ge b/32$. All eleven incident weights together give the pair marginal density at least $e^{-22b}$ times Haar under this conditioning. Apply the circle estimate of (C) on the pair orbits. Multiply the two conditional probability bounds to get (C1). No independence of transverse plaquettes or temporal spins was used.

### The section score grows on a wide face

**PROVED.** Fix $0<b_-\le b\le b_+<\infty$. For each $J<\infty$ there exists $m_J$ such that

$$
 E[J_{t,s}^2\mid y]\ge J
 \quad\text{if}\quad
 \lfloor p_1/5\rfloor\lfloor p_2/5\rfloor\ge m_J. \tag{C2}
$$

This holds for every parent pin and each completely released full face. An explicit sufficient size below has $\log m_J\le C\sqrt{1+J}\log(2+J)$. The proof tests a finite rotation of **the entire electric section** and allows the local pairs to be correlated.

**Distinguishing two angles in one pair.** Fix $0<\delta<\pi$ and $b_-/32\le c\le b_+$. On an angular orbit of a selected pair use its magnetic phase as origin. Its magnetic factor is $e^{c\cos2\alpha}$. With the other microscopic links fixed its remaining factor is $e^{\operatorname{Re}(a e^{i\alpha})}$, $|a|\le10b_+$. The origin is determined only modulo $\pi$. We will use $\pi$-periodic tests. At this fixed $c$ the closed convex hull of these normalized angular laws and the hull of their translates by $\delta$ are disjoint, even on tests of period $\pi$.

To prove this, represent a mixture, absorbing each positive normalizer into a finite positive measure, by
$$
 e^{c\cos2\alpha}F(e^{i\alpha}),\qquad
 F(z)=\int \exp[(a z+\bar a/z)/2]\,d\nu(a).
$$
Projection to period $\pi$ replaces $F$ by its symmetrization under $z\mapsto-z$, another such mixture. The normalized densities vary continuously in the uniform norm on the compact parameter disk. Integrating them against probability measures on that disk gives compact hulls, by uniform approximation with finite partitions of unity. If two projected densities agreed, analytic continuation on $z\ne0$ would give $F_0(z)=\exp(\lambda z^2+\bar\lambda z^{-2})F_1(z)$ for two nonzero mixtures and some $\lambda\ne0$. Indeed $\lambda$ is a signed multiple of $c(e^{2i\delta}-1)/2$.

On $|z|=R\ge1$, both log moduli are bounded above by $C+10b_+(R+R^{-1})$. Taking also the bound for $F_0$ in the proposed identity bounds the circular mean of $\log|F_1|$ above by $O(1+R)-|\lambda|R^2/\pi$. Here the mean positive part of $\operatorname{Re}(\lambda R^2 e^{2i\alpha})$ is $|\lambda|R^2/\pi$. That mean log modulus is bounded **below** by its value at $R=1$. In fact its derivative in $\log R$ on a circle without zeros is the winding number of $F_1$ there, by integrating $zF_1'/F_1$. At radius one the function is real and positive and has winding number zero. The argument principle adds only zeros in successive annuli. To check continuity through a zero circle, factor off the finitely many nearby zeros. For each zero, use that the mean of $\log|Re^{i\alpha}-z_0|$ is $\log\max(R,|z_0|)$. This last identity follows by expanding $\log(1-w)$ on the smaller radius and taking the integrable logarithmic limit. This contradiction proves disjointness.

**Size of the separating test.** The same argument gives a rate. Write $B=10b_+$, $c_-=b_-/32$, $c_+=b_+$. Use the constants

$$
 K=16(1+B+c_+),\quad R_*=\frac{K}{c_-|\sin\delta|},\quad
 H_0=1+c_++3B+5K,\quad L_0=c_++H_0 R_*\frac{\log(2R_*)}{\log2},
 \quad U=e^{2(c_++B)},\quad D_1=1+2U(2c_++B).
$$

For a measured amplitude $c$ take $R=K/(c|\sin\delta|)\le R_*$. For densities $P_i=e^{a_i(z)}F_i(z)$ in the two symmetrized hulls, $a_i$ is the respective second harmonic extended to $z\ne0$. Divide out the *same* known magnetic harmonic before comparing them. The analytic function
$$
 G=F_0-e^{a_1-a_0}F_1=e^{-a_0}(P_0-P_1)
$$
has $\max_{|z|=R}|G|>1$. Indeed the first-harmonic mixing masses lie between $e^{-(c_++B)}$ and $e^{c_++B}$ by their normalizers. At radius $r\ge1$, $\log|F_i|\le s_r=c_++B+Br$. If $\max_{|z|=R}|G|\le1$, using $F_1=e^{a_0-a_1}(F_0-G)$ together with its own upper bound gives
$\log|F_1|\le s_R+\log2-\max(0,\operatorname{Re}(a_1-a_0))$. The mean positive part is $|\lambda|(R^2+R^{-2})/\pi$, with $|\lambda|=c|\sin\delta|$. By the choice of $R$ and $\pi<4$, it exceeds $s_R+\log2+c_++2B$. The mean log modulus would then be smaller than $-c_+-2B$, its lower bound at radius one. This contradicts the winding argument.

At radius $2R$, $|\operatorname{Re}(a_1-a_0)|\le5c|\sin\delta|R^2=5K R$. The first-harmonic bound gives $\log\max|G|\le H_0R$ there. The log maximum of a holomorphic function on an annulus is convex in the log radius. To see this, subtract from its log modulus the interpolation in $\log|z|$ of its two boundary maxima in log units, and apply the maximum principle. Interpolating between $1$ and $2R$, with the maximum greater than one at $R$, gives $\log\max_{|z|=1}|G|\ge-H_0R\log R/\log2$. On the unit circle $|e^{a_0}|\ge e^{-c_+}$. Thus $\max_{|z|=1}|P_0-P_1|\ge e^{-L_0}$. On the unit circle each normalized density is at most $U$, and its derivative has magnitude at most $U(2c_++B)$. The difference keeps at least half its maximum on an arc of length $e^{-L_0}/D_1$. Thus the squared $L^2(d\alpha/(2\pi))$ distance is at least $e^{-3L_0}/(8\pi D_1)$.

Take closest points of the two compact convex hulls in this $L^2$ space. Their difference as a test separates expectations by at least their squared distance, by differentiating squared distance along segments in each set. Subtract the midpoint of the two bounding expectations and divide by $4U$. The test has absolute value at most one and is $\pi$-periodic. The two opposite margins persist at half size for $c'$ near $c$, by continuity uniformly over the field disk. A finite cover of $[c_-,c_+]$ therefore gives tests selected by the measured amplitude, with uniform expectations at least $\kappa$ and at most $-\kappa$, respectively, where
 $\kappa=e^{-3L_0}/(128\pi D_1 U)$. The argument needs the existence and size of these tests. It does not use a numerical minimization.

**Many measured pairs.** Use disjoint $5$-by-$5$ transverse squares and the two plaquettes about each square's center as in (C1). Let $m'$ be the number of squares. Electric pairs selected in different squares share no plaquette. Call a pair good when its transverse commutator passes the test and $|D^\perp|\ge1/2$. Both conditions survive a common electric rotation. Each square is good with probability at least
 $p=e^{-118b_+}\omega(1/32)^8\omega(1/4)>0$, conditional on the parent, by the local proof above. The count is at most $m'$, so with probability at least $p/2$ there are at least $p m'/2$ good pairs.

On these pairs measure the tests just constructed. The measured sine and cosine coefficients of the single magnetic trace determine $c$ and its phase $2\alpha$. Under a common rotation by $\delta$ each $\alpha$ shifts by $\delta$ modulo $\pi$. Conditional on all microscopic variables outside the selected pairs and on each pair's orbit under its own rotation, the pair angles are independent. To see this, insert an independent uniform rotation on each pair in the product Haar integral. Every plaquette term reads at most one pair. On an orbit its only two-link term is the specified magnetic plaquette, and all other terms give one bounded first harmonic. The good count is fixed by this conditioning. The exterior and orbit variables retain their full correlated law.

Write $P$ for the full child law conditional on the parent at zero source. Compare it with the push-forward $P_\delta$ by the common rotation at $(t,s)$. Use the event that the good count is at least $pm'/2$ and the mean test over those pairs is positive. Under $P$, on the count event, the conditional test mean has expectation at least $\kappa$ and variance at most $2/(pm')$. For the rotated test read on the **same** samples the expectation is at most $-\kappa$ with the same variance bound. Chebyshev's inequality on each side therefore gives
 $\|P-P_\delta\|_{\rm TV}\ge p/4$ once $m'\ge 8/(p\kappa^2)$. The test uses only the observed full face. Conditioning on the microscopic exterior justified the variance bound. The test itself only uses the measured face.

For the Haar-preserving section flow, integrate the derivative of its transported density from $0$ to $\delta$. Its $L^1$ speed is $E_P|J_{t,s}|$ at every angle, by translation. Hence $\|P-P_\delta\|_{\rm TV}\le\delta\sqrt{E_P J_{t,s}^2}/2$. Choose $0<\delta<\pi$ with $p^2/(4\delta^2)\ge J$, then the corresponding tests and threshold $m_J=\lceil8/(p\kappa^2)\rceil$. All choices precede the spatial size and the exterior. This proves (C2).

In particular one can take $\delta=p/(4\sqrt{1+J})$ for $J\ge0$. Since $\sin\delta\ge 2\delta/\pi$, $R_*\le C_1\sqrt{1+J}$, with $C_1$ fixed by $b_-,b_+$. Substitution in $L_0,\kappa,m_J$ yields $\log m_J\le C_2\sqrt{1+J}\log(2+J)$ for the same fixed strength interval. The formulas above give an explicit sufficient size without an asymptotic convention.

### A size test when the microscopic strength grows

**PROVED.** For homogeneous $b\ge1$ one can use the good-pair probability $p_*=1/864$ and the magnetic amplitude floor $c_*=1/(512\cdot256^2)$ in the proof of (C2), both independent of $b$. Then, with a fixed numerical $C$, a sufficient number of squares for information $J\ge0$ has
$$
 \log m_J(b)\le C(1+b)^2\sqrt{1+J}\log(2+b+J).
 \tag{C3}
$$
The upper bounds for both harmonic strengths and for the angular normalizers still depend on $b$.

Here is a local rotation estimate that keeps the cost independent of $b$. Put $\epsilon=1/(256\sqrt{1+b})$ and $u=\sin\epsilon$. Work on the microscopic Haar fiber at a parent that releases this plane. Rotate one or two distinct raw links at unit speed on the left or right about fixed unit axes. Let $D$ be this flow derivative and $\rho$ the conditional Wilson density. In a plaquette with $k$ rotating occurrences, the product rule bounds its second trace derivative by $k^2$. Each link belongs to six plaquettes and $k\le2$. Thus $|D^2\log\rho|\le24b$. Integrating $D(\rho\,D\log\rho)$ over Haar gives $E(D\log\rho)^2=-E D^2\log\rho\le24b$. The total variation between the original law and its rotation by $\epsilon$ is at most $\epsilon\sqrt{24b}/2<1/72$, by the same $L^1$ path estimate as in (C2). This estimate also holds for a single electric link after fixing its transverse frames and the rest of the microscopic links.

For $q=(r,v)$ a unit quaternion, left-multiply by $\cos\epsilon+u e$, where $e$ is uniform on the six signed imaginary basis elements. The new imaginary vector $v'$ has second moment
$$
 E(v'v'^{\,T})=\cos^2\epsilon\, vv^T+(u^2/3)(I-vv^T).
$$
Indeed $v'=\cos\epsilon\,v+u(re+e\times v)$, $Ee=0$, and $E(ee^T)=I/3$. The matrix for the last summand has product with its transpose $(r^2+|v|^2)I-vv^T$. Every eigenvalue of the displayed second moment is at least $u^2/3$ since $\cos^2\epsilon\ge u^2/3$. Its trace is at least both $u^2$ and $\cos^2\epsilon\,|v|^2$.

Use the two raw plaquettes at the center of one square. In each product, one can left-multiply its first oriented edge by any of these six rotations. These are two distinct link moves. For an edge read in reverse, right-multiply the raw link by the inverse rotation. Of the two initial imaginary holonomies call the longer $v$ and the other $w$. One choice on the first gives $|v'|\ge\max(u,|v|/2)$ by the trace bound. Some choice on the second has perpendicular component to $v'$ of length at least $u/2$, by the trace of the second moment on the two-dimensional plane normal to $v'$. Also $|w'|\le |w|+u\le3|v'|$. Hence $|v'\times w'|\ge u|v'|/2$. For any unit axis $e_0$ the same cross product is bounded by $(|v'|+|w'|)\max(|v'_{\perp e_0}|,|w'_{\perp e_0}|)$. It follows that, for every common axis, at least one of the two holonomies has perpendicular component at least $u/8$.

Call this last, frame-invariant condition the transverse event. At least one of the 36 pairs of link moves puts each configuration in that event. Average the 36 push-forwards of the actual conditional law. Their mean probability of the event is at least $1/36$. Each differs from the unrotated probability by at most $1/72$. Thus the event has conditional Wilson probability at least $1/72$. In the corrected frame choose the first of the eight edges with $|U_e^\perp|\ge u/32$. Such an edge exists by telescoping the four factors of the holonomy with larger perpendicular component. The axis is $H$.

Now rotate just $G_1$ of the selected electric pair in its fixed corrected frame. This sends $D=G_1U'_eG_2^{-1}$ to the left-rotated quaternion. The projected second moment again gives at least one of six choices with $|D^\perp|\ge u/2$. The single-link variation bound gives conditional probability at least $1/6-1/72\ge1/12$ before the rotation. Thus the square has a good observed pair with probability at least $p_*$. Both defining events survive the common rotation of the electric section. The magnetic amplitude obeys $c\ge b u^2/64\ge c_*$, using $\sin\epsilon\ge2\epsilon/\pi$, $\pi<4$ and $b/(1+b)\ge1/2$.

Use the same separated squares, tests and conditional variance proof as in (C2). Take $p=p_*$, $c_-=c_*$, $c_+=b$, $B=10b$ and $\delta=p_*/(4\sqrt{1+J})$. Then $H_0\le C_1(1+b)$ and $R_*\le C_2(1+b)\sqrt{1+J}$, with numerical constants. Also $\log(D_1 U)\le C_3(1+b)$. Substitution in $L_0,\kappa,m_J$ proves (C3). It uses rotations of finitely many links under the full conditional law and takes no limit in $b$.

## Carrying the discount through the band

**PROVED.** The subtraction for hidden coordinates can be avoided for a ceiling propagated from a full start. Keep **all** coordinates on the surviving planes in an auxiliary induction. Denote its normalized Hessian by $h_j^F$. Use the original Wilson measure, volume, planes, root frames, outer data, and velocities. Only the order of integration changes.

At any one level the marginal of this full-face density on the original disk coordinates is exactly $Z_j(E,w_j)$. The mean moves by the same amount in both integrals. The omitted coordinates have their original Haar volume, independent of $E$. The proof of (1) therefore gives $h_j(w)\le E[h_j^F\mid w]$ at every rough pin. In particular, a uniform full-face ceiling at level $j$ is an upper bound for the original consumer at **that same level**, with zero loss for projection. At $a$ and $2a$ the two classes coincide. No strengthened start or final observable is needed when starting there. An already propagated full-face ceiling can start the argument at any later level. A ceiling learned only **after** a partial projection at a later start has no such lifting property.

Take a fixed stack of $N_t$ time links, centered at $N_t/2$. At a doubling from $d=h/a$ let $M_d=N_t/(2d)$ be an integer. There are $M_d$ released full faces at indices $(2i+1)d$. For any running full-face ceiling $x$, (A) yields

$$
 \sup h^F_{\rm parent}\le x-G_d,\qquad
 G_d=\frac{c_A(b)d}{6A}(M_d^2-1).
 \tag{D}
$$

Indeed the squared speeds sum to $a^4d^2M_d(M_d^2-1)/3$. Expanding the square uses the sums of $i$ and $i^2$ for $0\le i<M_d$, obtained by summing $(i+1)^2-i^2$ and $(i+1)^3-i^3$. Insert $V=N_t n A a^4$ in (A). This is an inequality on the actual sharp suprema if $x=\sup h^F_{\rm child}$. It gives a fresh strictly positive discount at **every nonterminal doubling**, for every $b>0$ and every ordinary spatial regulator.

For consecutive aligned doublings $d_j=2^j d_0$, start with any valid full-face $x_0$, including $x_0<b$. For every $k$ reached within the stack,

$$
 h_k(w)\le \sup h_k^F\le x_0-\sum_{j<k}G_{d_j}
 \quad\text{at every pin of the prescribed disk}. \tag{E}
$$

Here the levels are counted from $d_0$. Each application uses the preceding lowered ceiling. The strength $b$ specifies the microscopic plaquettes. Each parent uses the exact induced law, including its correlations and all rough faces. This is the iterable full-Hessian result of this row. The stronger premise at a later partially observed start is explicit. With a new pin-dependent P2 normalization, the same projection would also require control of its conditional mean. Equation (E) is proved for $N=V$.

**PROVED, arbitrary disk-only running start.** Even at a partially observed starting level $i$, no bound on the supremum of the hidden curvatures is needed. Starting with $h_i\le x$ on the actual disk, for any later original pin $y$,

$$
 h_k(y)\le x-\left[
 \sum_{i\le j<k}G_{d_j}
 -\frac{E[\,\operatorname{Var}(S_i^F\mid w_i)\mid y\,]
        -\operatorname{Var}(S_k^F\mid y)}{V}\right]_+ .
 \tag{E1}
$$

The expectations use the inherited zero-source Wilson law at that very parent. In the proof of (A) keep the conditional **mean** of the incoming full-face curvature in (1), in place of its upper bound. Iterate by the tower property, then project the last full face to $y$. This gives $E[h_i^F\mid y]-\sum G_{d_j}-\operatorname{Var}(S_k^F\mid y)/V$. Projecting at the initial level gives $E[h_i^F\mid y]=E[h_i\mid y]+E[\operatorname{Var}(S_i^F\mid w_i)\mid y]/V$. Use the given ceiling and the independent bound $h_k\le x$ from (1). This proves (E1). Thus an arbitrary scalar ceiling on a partial disk incurs **one initial hidden-score price for the entire interval**. It is at most $L_1^2/V$ with the elementary speed bound in (12) applied at the full starting face, since an integrated score is a conditional mean of the microscopic score. This crude price can exceed the saving. No such price occurs at the two common starting resolutions.

For $M_d\ge2$ one has $G_d\ge c_A(b)N_t/(8A)$ since $M_d-1/M_d\ge3/2$. Thus if this last bound exceeds $(3/4)g_1\log2$, all the nonterminal steps beat the proposed threshold with $\eta=1/12$. This is a geometric sufficient condition with an explicit local constant, independent of any stiffness estimate. A large time height also increases the speeds in the input ceiling. The condition does not initialize that ceiling below $b$ or allow a new time origin between steps. On a cubic stack $A$ grows quadratically in its side. Equation (D) at $M_d=2$ falls short of a mesh-uniform positive constant there even if $c_A$ is replaced by one. A different estimate is needed for that band.

In particular, on a cube with $n=p_1=p_2=N_t\ge3$, substitute (C1) into (D). Since $d\le N_t/4$ at each nonterminal step,

$$
 G_d=c(b)\left(\frac{1}{24d}-\frac{d}{6N_t^2}\right)
       \ \ge\ \frac{c(b)}{32d}. \tag{F}
$$

This is a positive, side-independent decrement on **ordinary cubic stacks**, from the running full-face ceiling, with projection back to every original parent. Its scale variable $d=h/a$ is in microscopic units. At fixed $b$ the guaranteed sum over doublings from $d_0$ by this bound alone is bounded by a constant times $1/d_0$. P4 needs a positive constant at each of those doublings. This difference persists even before matching to the calibrated $b_K$.

**PROVED, an order-one prefix with margin.** Fix $0<b_-\le b_+<\infty$. Let $\Delta=(2/3+1/12)g_1\log2$. For largest microscopic child height $D$, take $J=32D\Delta$ in (C2). For every aligned cubic side $N_t\ge4D$ with $\lfloor N_t/5\rfloor^2\ge m_J$, every $b\in[b_-,b_+]$, every nonterminal doubling with $d\le D$, and every reached full-face pin, (D)–(F) now give a decrement of at least $\Delta$. Thus an arbitrary valid full-face running ceiling, including one below $b$, steps down by $\Delta$ at each of these doublings. From a common start (E) supplies the resulting ceilings on **all** pins of the actual disk. The margin above the target fraction is $1/12$.

This covers any fixed finite microscopic prefix and a growing one. For fixed strength interval it suffices that $\sqrt{1+D}\log(2+D)\le c_*\log N_t$ for a sufficiently small constant $c_*>0$ and sufficiently large $N_t$. Indeed $J=32\Delta D$, the bound on $\log m_J$ is at most a fixed multiple of $\sqrt{1+D}\log(2+D)$, and $\lfloor N_t/5\rfloor^2\ge N_t$ for all sufficiently large $N_t$. One may for example take $D$ a sufficiently small fixed multiple of $(\log N_t/\log\log N_t)^2$. This bound is on height $h/a$. The number of doublings up to height $D$ grows as $\log_2 D$. The argument gives no rate of this size on a fixed positive fraction of the cubic side.

**PROVED, integer dilation.** Row 2064 allows any fixed integer $L\ge2$. Write $M=N_t/(Ld)$ for the number of parent intervals. With a lower bound $I$ for one section's Fisher information from (C), (C1) or (C2), the uniform discount in (E) and (E1) for this step is

$$
 G_{d,L}=\frac{I d(L-1)(L M^2-2)}{12A}.
 \tag{F1}
$$

To see this, index the released planes by $Lq+r$ in units of $d$, with $0\le q<M$ and $1\le r<L$. Their centered indices are $L(q-(M-1)/2)+(r-L/2)$. The cross term sums to zero. The sum of squares of $m$ consecutive centered integers is $m(m^2-1)/12$, from the two telescoping sums used in (D). The two terms therefore give $M(L-1)L(L M^2-2)/12$. Multiply by $nId^2a^4/V$ to obtain (F1). At $L\ge3$ even the last release contains moving planes and has a positive discount.

On a cube this is $I(L-1)(1-2/(L M^2))/(12Ld)$. For $M\ge2$ it is at least $I(L-1)/(16Ld)$. Set $\Delta_L=(3/4)g_1\log L$ and $J=16LD\Delta_L/(L-1)$. For aligned nonterminal steps of height $d\le D$, the size test $\lfloor N_t/5\rfloor^2\ge m_J$ gives $G_{d,L}\ge\Delta_L$ on the same compact strength interval. For each fixed $L$ the same growing prefix of microscopic heights follows. For $M=1$ and $L\ge3$ the exact sufficient Fisher value to get this discount by (F1) is $12 L^2 d\Delta_L/[(L-1)(L-2)]$.

For $b\ge1$, (C3) extends this prefix beyond compact strength intervals. For fixed $L$ and sufficiently large aligned cubes it suffices that
$$
 (1+b)^2\sqrt{1+D}\log(2+b+D)\le c_L\log N_t,\qquad 2LD\le N_t .
 \tag{F3}
$$
Choose $c_L>0$ small enough that (C3) with the stated $J$ gives $m_J(b)\le N_t$. For large $N_t$ this fits in $\lfloor N_t/5\rfloor^2$ squares. For example, fix $0<\alpha<1/2$ and let $1\le b\le(\log N_t)^\alpha$. Heights up to a sufficiently small constant times $(\log N_t)^{2-4\alpha}/(\log\log N_t)^2$ satisfy (F3) for large $N_t$. This follows by substitution and $\log(2+b+D)=O(\log\log N_t)$. This example is a range of allowed inputs to an inequality. Matching the prescribed calibrated sides and strengths to that range remains open.

**PROVED, a loss budget and a change of units.** For $N=V$, any known uniform budget $0\le\ell_{\rm step}\le\Lambda$ on the prefix can be paid in advance. Replace $J$ in (F1)'s size test by $16LD(\Delta_L+\Lambda)/(L-1)$. The gross discount then pays $\Lambda$ at each nonterminal step and leaves $\Delta_L$. For fixed $\Lambda$ the power of the growing prefix is the same.

For a single full-face step write $P(\,\cdot\,|y)$ for its actual child law and let $N_c,N_p$ be positive child and parent units. Before dividing by $V$, (1) and (A) give $H_p\le P H_c - VG_{d,L}$. Thus a child bound $H_c\le xN_c$ gives
$$
 \frac{H_p(y)}{N_p(y)}
 \le x-\frac{VG_{d,L}-x\{P N_c(y)-N_p(y)\}}{N_p(y)} .
 \tag{F2}
$$
For example, certified comparisons $N_p\le C V$ and $|P N_c/N_p-1|\le\epsilon$, together with $|x|\le X$, suffice if $G_{d,L}\ge C(\Delta_L+\Lambda+X\epsilon)$. Under exact conditional matching the second term in the numerator vanishes. At the final projection the same formula holds with zero guaranteed Fisher discount, using the full and projected units. These are explicit sufficient comparisons for a proposed P2 family. Its actual constants still require proof.

For a supplied $x_0$ at common full height $d_0$ and a chosen exit level $x_{\rm exit}$, the prefix contains $s=1+\lfloor\log_L(D/d_0)\rfloor$ eligible steps if $D\ge d_0$ and the alignment permits all $s$. Under the size and loss tests above, $s\Delta_L\ge x_0-x_{\rm exit}$ suffices to reach that stiffness level. Thus for a given bounded strength interval and a given bounded starting cost, the prefix can cover any fixed number of required steps on sufficiently wide cubes. Neither the admissible exit side nor a bound for the cubic defect is supplied by this count.

## Transport of a running one-wall ceiling

**PROVED.** Take the ordinary SU(2) spatial torus of periods $n,p_1,p_2\ge2$. The electric period is $n$. Put $A=p_1p_2$. Keep every Wilson interaction at strength $b>0$. The same proof allows time-independent plaquette strengths between zero and $b$, with the same reflected strengths in both halves when reflection is used. The angle $\theta$ is the angle **per electric link** of one flat physical wall. Its electric links are $e^{\theta H}$, its other links are one, and its spatial plaquettes stay flat. Denote this wall by $U_\theta$.

Use shifted plaquette weights $e^{-\beta_p(1-\operatorname{Re}U_p)}$. Let $M(U)$ be the square root of the product of spatial weights on one slice. The one-layer kernel, with half the spatial action at each end, is

$$
 T(U,W)=M(U)C(U,W)M(W),\qquad m\le C(U,W)\le1,\qquad
 m=e^{-2B_e}.
 \tag{3}
$$

Here $B_e$ is the sum of the temporal plaquette strengths in one layer. It is $3bnA$ for equal strengths. Integrate the product of temporal weights over the temporal links to obtain $C$. Each factor lies between $e^{-2\beta_p}$ and one. Time reversal interchanges the two end fields and inverts the temporal links, so $T$ is symmetric. Independent gauge changes at its ends preserve the kernel by Haar translation of the temporal links. These are the transfer and positivity facts used in $\mathrm{GL3}$, $\mathrm{GL8}$ and the repository's $\texttt{gap-transfer.md}$. No infinite-volume spectral bound enters.

Write $k_d(\theta,z)=T^d(U_\theta,z)$ for $d\ge1$ microscopic time spacings. At zero abbreviate it to $k_d(z)$. Define $u_d(z)=-k_d''(0,z)/k_d(z)$. It equals the one-wall Hessian of $-\log k_d$. Indeed, conjugation at that wall alone takes $H$ to $-H$. For $H=i$ conjugate by $j$, and rotate the quaternion basis for other $H$. This leaves **each** opposite pin fixed. Thus the first derivative vanishes before any average over that pin.

For a fixed next slice $v$ set

$$
 P_d^v(dz)=\frac{k_d(z)T(z,v)\,dz}{k_{d+1}(v)},\qquad
 \nu_d(dz)=\frac{k_d(z)M(z)\,dz}{\int k_d M}.
$$

Then $u_{d+1}(v)=P_d^v u_d$ and $P_d^v\ge m\nu_d$. The first statement follows by differentiating the kernel product. For the second, bound its numerator from below and its normalizer from above by (3). Hence any function transported by $P_d$ loses at least a fraction $m$ of its oscillation (supremum minus infimum) at each time layer. Subtract the common measure $m\nu_d$ to see this.

There is also a contraction **of an upper ceiling**, with an explicit reference value. Fix a horizon $D$ and a positive terminal weight $f$ of finite mass for this argument. Set $\psi_d=T^{D-d}f$, $1\le d<D$. Let $u_*=-\partial_\theta^2 (T^D f)(U_\theta)|_0/(T^D f)(U_0)$. The law $\mu_d$ proportional to $k_d\psi_d$ has mean $u_*$ for $u_d$, by sewing. Since $\psi_d=T\psi_{d+1}$, its ratio to $M$ lies between $m c_d$ and $c_d$ for $c_d=\int M\psi_{d+1}>0$. Thus $\mu_d\le m^{-1}\nu_d$ and $P_d^v\ge m^2\mu_d$. If $u_d\le X$ and $d+r\le D$, repeated substitution gives

$$
 u_{d+r}(v)\ \le\ u_*+(1-m^2)^r(X-u_*).
 \tag{4}
$$

This holds for every full $v$, and after averaging over $v$ with any positive density from the rest of the stack. At each layer use the positive remainder of $P_d^v-m^2\mu_d$. The same $u_*$ occurs at every layer up to $D$. A ceiling already lowered by (4) is valid input for its next application. The factor is raised to the **total** number of added layers. It is independent of the time depth at fixed spatial regulator.

The bound controls a component of the original Hessian even when other retained planes are rough and move. Give the outer angle and those other moves separate source parameters. The integrand after integrating the first temporal layer is even in the outer angle for every value of the other sources, by the wall gauge change above. The mixed derivatives at zero between this angle and every other source vanish. Both outer contributions therefore add to the remaining interior Hessian when both walls are flat. For a wall speed $v_t$, its contribution in the card units is $v_t^2 u/V$, with the appropriate conditional average of $u_d$ at the first unobstructed cut. The wall coefficient in (4) uses a full cut as an upper bound for this average. The next result accepts a ceiling on the **observed** midpoint itself.

## A reflected step from the actual running ceiling

**PROVED.** Take one parent of height $2da$, $d\ge1$, with the two flat physical walls of row 2067. Write $w$ for any of its child's retained midpoint coordinate sets, including the prescribed disk. All three spatial periods are ordinary. The half-wall speed is $da^2$. The volume is $2dnAa^4$. Thus $\gamma_d=2(da^2)^2/V=d/(nA)$.

Set $B_m=\sum_{\rm spatial\ plaquettes}\beta_p$ on one slice and $B_s=\sum_{\rm wall\ time\!-\!electric}\beta_p$ at one wall. Set

$$
 q_0=1-m,\quad D_u=2B_s+B_s^2,\quad
 D_R=e^{2(B_m+B_e)}-1,\quad
 \lambda_d=(1+D_R q_0^{d-1})^{-1}.
$$

Let $u_{\rm f}(d)$ be the single-wall angular curvature for $2d-1$ layers with terminal weight $M^{-1}$, in the angle $\theta$ per link. Define $e_d=D_uD_R q_0^{2(d-1)}/4$. Use $e_d=0$ whenever the full gauge-invariant midpoint data are observed. If the incoming bound on the observed child is $h_{\rm child}(w)\le x$ at every pin, then

$$
 h_{\rm parent}\ \le\
 x-\lambda_d\,\big[x-\gamma_d\{u_{\rm f}(d)+e_d\}\big]_+ .
 \tag{5}
$$

There is a microscopic upper bound for $u_{\rm f}(d)$ below. Formula (5) does not ask for a lower bound on a matched child-parent difference. In particular, on **every ordinary elementary doubling**, for every $b>0$ and every $x\ge0$ satisfying that child premise,

$$
 h_{\rm parent}\le (1-e^{-2(B_m+B_e)})x. \tag{6}
$$

This discounts the supplied running ceiling itself. It applies when $x$ is smaller than the right side of row 2067's (5c). The fraction in (6) can be very close to one.

**Proof.** Let $P(dz)$ be proportional to $k_d(z)^2\,dz$. By reflection and the wall symmetry, the child stiffness is $\gamma_d E_P[u_d\mid w]$, and the parent stiffness is $\gamma_d E_P u_d$. This uses equation (4) of row 2067 with its full normalization. Set $l_1=M^{-1}$, $l_{d+1}=T l_d$ and $R_d=l_d/k_d$. A second law $Q$ has density $R_d/E_P R_d$ relative to $P$. Its mean for $u_d$ is exactly $u_{\rm f}(d)$, by differentiation of $T^d l_d=T^{2d-1}M^{-1}$.

Both $R_d$ and $u_d$ advance by the *same* backward probability $P_d^v$. At one layer $k_1(z)=M(z)C(U_0,z)$ and $M^2\ge e^{-2B_m}$. Thus $1\le R_1\le1+D_R$. In $k_1(\theta,z)$ only the time–electric plaquettes at the wall change. The first and second derivatives of their summed exponent have absolute value at most $B_s$. The negative log Hessian is minus the mean second derivative minus the score variance. Thus $-B_s-B_s^2\le u_1\le B_s$. The oscillation bound after (3) gives

$$
 R_d\ge1,\quad \operatorname{osc} R_d\le D_R q_0^{d-1},\qquad
 \operatorname{osc} u_d\le D_u q_0^{d-1}.
$$

Hence $P\ge\lambda_d Q$, also on projection to $w$. Put $g(w)=E_P[u_d\mid w]$. Its $Q$-mean differs from $u_{\rm f}(d)$ by

$$
 E_Qg-E_Q u_d
 =-\frac{E_P[\operatorname{Cov}_P(R_d,u_d\mid w)]}{E_P R_d}.
$$

The absolute value is at most $e_d$. For each variable the squared distance from the midpoint of its range is at most one quarter of the squared range. Apply conditional Cauchy–Schwarz. For a full observation, $u_d$ is already measurable and the price is zero. This **product** of two oscillations pays for the hidden midpoint modes. Dropping the covariance would incorrectly give the full-pin price at a partial pin.

Apply the child ceiling on the positive measure $P-\lambda_d Q$ and the preceding estimate on $\lambda_d Q$, both projected to $w$. Also $h_{\rm parent}\le x$ by (1). These two bounds give (5).

At $d=1$, the disk of radius $2\pi/a$ retains all physical transverse frequencies. Their squared difference frequencies are at most $8/a^2$, and $2\pi>2\sqrt2$. Gauge variables omitted at the midpoint do not affect $u_1$. Also $T M^{-1}(U_\theta)$ is constant in $\theta$. In (3) integrate all upper spatial links after canceling $M(z)$. For fixed temporal links each upper link occurs in just its own temporal plaquette. Its Haar integral is independent of the lower link and of both temporal links. The lower magnetic factor is one along the flat move. Thus $u_{\rm f}(1)=0$, proving (6). This argument uses all ordinary plaquettes at the actual Wilson strength. Only the auxiliary test law cancels the upper magnetic weight.

### A strict terminal discount at every finite regulator

**PROVED.** For homogeneous $b>0$ and flat outer walls, the auxiliary induction (E) also has a strictly positive discount at its last, stationary midpoint. It can be bounded by data from one and two time layers alone. Let $f=k_1$, $g=-k_1''$, as real gauge-invariant functions on one full spatial slice with product Haar. Define

$$
 s_0^2=\min_{c\in\mathbb R}\|g-cf\|_2^2,\qquad
 \tau_0=\min_{\substack{v\in{\rm span}(f,g)\\\|v\|_2=1}}\langle v,Tv\rangle.
$$

Both numbers are positive. If the full-midpoint child has ceiling $x$, then

$$
 h_{\rm parent}\le x-\frac{d}{nA}\frac{\tau_0^{\,2d-2}s_0^2}{D_u}.
 \tag{13}
$$

The same conclusion follows from the original child alone at $d=2$, since its disk still keeps the whole face. Thus strictness on the *second* reflected doubling needs neither a long electric circle nor a bare-ceiling input.

First $g$ cannot be a multiple of $f$. Testing with $M^{-1}$ would force that multiple to be zero, by the elementary free-end integral just proved. Test next with $M^{-1}(z)\operatorname{Re}\prod_{\ell\in C} z_\ell$, with $C$ a straight once-winding electric line of $n$ distinct oriented links. The same upper-link integral gives a positive constant times
 $\rho^n\cos(n\theta)$, where $\rho=\int\operatorname{Re}(q)e^{b\operatorname{Re}(q)}dq/\int e^{b\operatorname{Re}(q)}dq>0$. Indeed a translated one-link mean is the transporter times this scalar by conjugation symmetry. Temporal transports cancel in the closed product. Pair $q$ with $-q$ to prove strict positivity of $\rho$. The test has nonzero second derivative. This proves $s_0^2>0$.

For the second number GL3 gives strictly positive one-bond character multipliers. One can also prove the needed strictness directly. In $\langle v,Tv\rangle$ time-link integration averages vertex gauges in the product convolution. The gauge average fixes $F=Mv$. On the finite product of unit quaternion spheres the remaining kernel is a positive constant times $\prod_e\exp(b\,x_e\cdot y_e)$. Expanding each exponential in scalar coordinates gives its quadratic form on real $F$ as a sum of squared Haar monomial moments with strictly positive coefficients. Absolute convergence on the compact product justifies integration. If all moments vanished, the integral of $F$ against every polynomial would vanish. At any fixed configuration $z$, take the polynomial $\prod_e[(1+x_e\cdot z_e)/2]^k$, normalized to have integral one. For each link, outside any ball around $z_e$ its base is bounded by $a<1$. A smaller ball has positive Haar mass and base at least $a'>a$. Hence the normalized mass outside the first ball is at most a constant times $(a/a')^k$. Products of these probabilities concentrate at $z$. Continuity gives limit $F(z)$ for the normalized integral. Since $Mv$ is nonzero for $v\ne0$, some moment must be nonzero and the quadratic form is strictly positive. On the compact unit circle of the displayed span its minimum $\tau_0$ is positive.

For $v$ in that span, $\|Tv\|_2\ge \tau_0\|v\|_2$ by Cauchy–Schwarz. Self-adjointness also gives $\|T^jv\|_2^2\le\|T^{j-1}v\|_2\,\|T^{j+1}v\|_2$. The successive norm ratios cannot decrease. Hence $\|T^{d-1}v\|_2\ge \tau_0^{d-1}\|v\|_2$, without invariance of the span under $T$. For $P\propto k_d^2$, this yields

$$
 \operatorname{Var}_P(u_d)
 =\frac{\min_c\|T^{d-1}(g-cf)\|_2^2}{\|k_d\|_2^2}
 \ge \tau_0^{2d-2}s_0^2,
$$

since the shifted kernel gives $0<k_d\le1$. A variable $U$ in $[l,h]$ satisfies $\operatorname{Var}(U)\le(h-EU)(EU-l)$, by averaging $(h-U)(U-l)\ge0$. Use $\operatorname{osc}u_d\le D_u$. Comparing the full child supremum with the parent mean proves (13). The two constants can depend on the entire spatial regulator. Positivity of these constants supplies no uniform rate as the cutoff changes.

## A microscopic bound on the reference curvature

**PROVED.** Let $r_\partial=\exp[-n/(4(1+bA))]$ and set

$$
 B_1(r)=\frac{2r}{(1-r)(1-3r)},\qquad
 B_2(r)=\frac{2r(1+r)}{(1-r)^2(1-3r)}\qquad(0<r<1/3).
$$

For a flat physical wall with any fixed opposite data, at any positive time depth, its angular curvature has absolute value at most $n^2B_2(r_\partial)$ when $r_\partial<1/3$. This also holds after any source-independent weighting of the opposite data. For $u_{\rm f}(d)$ one can use the smaller bound $4n^2 B_2(r_\partial^2)$ whenever $r_\partial^2<1/3$. At every aspect ratio the direct upper bound $B_s$ also holds. The following proof gives a version with measured column strengths as well.

Fix the spatial field just inside the wall. The temporal links incident to the wall are group spins $\tau_{s,y}$, where $s$ runs around the electric circle and $y$ runs over its $A$ transverse sites. A temporal plaquette contributes the real trace of a wall link, a temporal spin at its head, the inverse inner spatial link, and the inverse temporal spin at its tail, in that order. Multiply all spins in column $s$ on the left by $e^{\phi_s H}$. Their Haar volume stays fixed. Each transverse bond stays fixed in real trace since the transverse wall link is one. In every electric bond the change replaces the wall angle by $\theta+\phi_{s+1}-\phi_s$. Consequently for fixed unrotated spins and interior fields, the entire angular factor after averaging the auxiliary $\phi_s$ over uniform circles is

$$
 W(n\theta)=\int\prod_s f_s(\theta+\phi_{s+1}-\phi_s)\prod_s\frac{d\phi_s}{2\pi},
 \qquad f_s(t)=\exp(c_s+\operatorname{Re}(\alpha_s e^{it})),\quad
 |\alpha_s|\le bA. \tag{7}
$$

Each of the $A$ real plaquette traces is a projection of a unit quaternion onto $\cos t,\sin t$. Its amplitude is at most one. Every remaining factor is a positive source-independent weight. This integrates the true rough interior.

Write $\widehat f_s(k)=\int f_s(t)e^{-ikt}dt/(2\pi)$. The circle integrals force the same integer $k$ in every column. Thus the coefficient of $e^{ikn\theta}$ is $\prod_s\widehat f_s(k)$. To bound one coefficient, shift the integration line by $-i\,\mathrm{sgn}(k)\tau$. The exponential of the trigonometric polynomial is entire, and the two vertical sides of the period rectangle cancel. Its log modulus increases by at most $J(\cosh\tau-1)$ when $|\alpha_s|\le J$. For $0\le t\le1$, $\cosh t-1\le t^2$, by its series and $(2j)!\ge2^{2j-1}$. Take $\tau=1/[2(1+J)]$. For $|k|\ge1$,

$$
 |\widehat f_s(k)|/\widehat f_s(0)
 \le e^{-|k|\tau+J\tau^2}\le e^{-|k|/[4(1+J)]}.
 \tag{8}
$$

These bounds justify the Fourier expansion and two differentiations by absolute convergence. In units of its constant coefficient, $W(0)\ge1-2r/(1-r)$ with $r=r_\partial$. The absolute first and second derivatives in the **total** angle are at most $2r/(1-r)^2$ and $2r(1+r)/(1-r)^3$. These sums follow by differentiating the geometric series inside its radius of convergence. Dividing by the lower bound gives $B_1,B_2$. The physical integral is even at the flat wall, so its log Hessian uses the second derivative alone. This proves the first bound. The direct upper bound follows by differentiating the $nA$ moving plaquettes and subtracting a variance.

The free terminal weight $M^{-1}$ is invariant under multiplying every spatial electric link across a fixed $s$-seam by $-1$. Do this at **all** time slices. Each plaquette receives an even number of signs, so its real trace stays fixed. At the flat initial wall the one minus sign along each electric circle is gauge equivalent to the constant increment $\pi/n$ per link. To see this, take successive root phases with differences $\pi/n$ on $n-1$ bonds. The difference on the last bond is $\pi/n-\pi$, canceled by its minus sign. This preserves the transverse links. Thus the integrated function of $n\theta$ has period $\pi$. Its odd coefficients vanish. Summing only $k=2j$ in the preceding bound gives $4n^2 B_2(r_\partial^2)$. The ordinary wall estimate did not use a center symmetry.

**PROVED, with the conditional weights retained.** In (7) let $J_s=|\alpha_s|$, and put $\zeta=\exp[-\sum_s1/(4(1+J_s))]$. Average the free variables with their source-independent weight multiplied by $\prod_s\widehat f_s(0)$, then normalize to mass one. Denote this positive expectation by $E_0$. For any single flat wall and any fixed pins outside the first temporal layer,

$$
 |u|\le n^2\,\frac{2E_0[\zeta(1+\zeta)/(1-\zeta)^3]}
                       {1-2E_0[\zeta/(1-\zeta)]}
 \quad\text{if the denominator is positive}. \tag{9}
$$

Apply (8) separately in each column, then integrate the coefficient bound. The common constant coefficient cancels. No configurations or negative coefficients have been dropped from the definition of the partition function. The inequality takes absolute values to give an upper bound. In particular it can miss cancellations between phases. The estimates (7)–(9) come from the Wilson integrand and require no hypothesis about a stiffness.

## A full-Hessian estimate inside the original filter

**PROVED.** Use row 2067's compact coordinates. Suppose all the prescribed coordinates on each moving plane commute with $H$, in its chosen root frames. This includes the classical trace, abelian rough traces on those planes, and arbitrary data on a plane of zero speed. Require at least two time links between moving planes. The transverse modes outside the pass band are still integrated at their Wilson weights. Set $r=\exp[-n/(4(1+10bA))]$. At any such parent with $r<1/3$, its **full** normalized Hessian obeys

$$
 h_j(w)\le C_j=
 \frac{n^2}{V}\sum_{t\ {\rm moving}}v_t^2\,[B_2(r)+B_1(r)^2].
 \tag{10}
$$

For a reflected parent with only two flat outer walls, the sharper bound is $h_{\rm parent}\le d n B_2(r_\partial)/A$. It holds even when the child's released midpoint was only partly observed.

**Proof.** Choose independent root phases $g_{t,s}=e^{\phi_{t,s}H}$ on each moving plane. In row 2067 the mean $b_{t,s}$ is a link between two roots. The other electric coordinates transform by conjugation at the far root. The transverse coordinates transform by conjugation at their own root. Therefore the gauge change preserves all the latter prescribed coordinates. It replaces the angular increment of the mean by $v_t E+\phi_{t,s}-\phi_{t,s+1}$, since its base value also commutes with $H$. The same conclusion holds for a full physical wall whose tangential links commute with $H$, by using a common phase at all transverse sites in each column. This change preserves the value of the integral at every source. The phase sign convention can be reversed.

With the remaining integration variables held fixed, changing just this angle rotates each reconstructed electric link in the section on the left in its corrected frame. All other links stay fixed because the endpoint frames depend only on transverse links. At most $2A$ temporal plaquettes read one rotated link. Their exponent has only a first harmonic with total amplitude at most $2bA$. At most $2A$ spatial plaquettes read two rotated links at the same $s$. Expanding each rotation as $\cos t+H\sin t$ gives a constant and a second harmonic. The amplitude is at most one per unit-strength trace because its range lies in $[-1,1]$. No plaquette reads two different pairs $(t,s)$ of moving sections. This is where the separation of moving planes is used.

After averaging independent phases, the angular weight is a product of one $W_t(nv_tE)$ per plane. Its single-column factors satisfy (8) with the coefficient $J=10bA$ in the quadratic bound. Indeed for $\tau\le1/2$ the log-modulus increase is at most $2bA[(\cosh\tau-1)+(\cosh(2\tau)-1)]\le10bA\tau^2$. For each $W_t$, $-(\log W_t)''\le B_2+B_1^2$. On integrating the remaining variables, the variance of the summed first derivatives enters the negative log Hessian with a minus sign. This proves (10). For the physical wall pair each wall is even with the other angle fixed. The mixed derivative vanishes and the single-wall bound gives the sharper expression. No unobserved face has been forced to commute.

**An explicit margin on long ordinary tori.** For the reflected doubling take any $x\ge1/2$ with the incoming child bound, including $x<b$. If $r_\partial<1/3$ and

$$
 (dn/A)\, B_2(r_\partial)\le1/4,
 \tag{11}
$$

then $h_{\rm parent}\le x-(2/3+1/12)g_1\log2$. The same conclusion holds for any parent covered by (10) if $C_j\le1/4$. Indeed $x-h_{\rm parent}\ge1/4$, while $(3/4)g_1\log2<7/32$ by row 2067, (1). All losses within this estimate are included and the normalization is $V$.

This gives simultaneous estimates through an arbitrarily long *prescribed finite* stack. For fixed $b,A$ and number of temporal links $N_t$, first choose all aligned levels. Since $v_t=a^2(k-N_t/2)$ at time index $k$, each $C_j$ is at most

$$
 \frac{n(N_t+1)N_t}{4A}\,[B_2(r)+B_1(r)^2].
$$

It can be made strictly below $1/4$ by increasing the electric period. In fact $n e^{-cn}\to0$ for each $c>0$, by $e^{cn}\ge (cn)^2/2$. Both transverse periods and $N_t$ may grow from one regulator to the next if the electric period is then chosen by this test. All plaquette strengths may equal $b$. This condition changes only the aspect ratio. On a cubic sequence with $p_1=p_2=n$ and $b\ge1$, the value $r_\partial\to1$ lies outside the range of (11) for large sides. The simultaneous cap is an absolute comparison. Counting it as a fresh discount on every compatible trace would ignore the noncommuting child pins.

**PROVED, paying for the pin restriction under iteration.** A compatible trace alone can have zero Haar mass. The following bound inserts (10) into (2) on sets of positive mass and keeps every other trace in the conditional law. At a fixed level use the same free Haar variables $z$ at a pin $w$ and at a compatible pin $\bar w$. Let $A_E$ be the log microscopic Wilson weight, including all pin terms. For $i=0,1,2$, let $d_i$ bound uniformly in $z$ the absolute difference of its $i$-th jets at $E=0$ for these two pins. Let $L_i$ bound both absolute $i$-th jets for $i=1,2$. One can take $L_i=\sum_p\beta_p a_p^i$ with $a_p$ the sum of the absolute link speeds in plaquette $p$, counting occurrences. This follows from the product rule and unit quaternion norms. The variables $d_i$ refer only to finite products of links before integration.

$$
 h_j(w)\le C_j+
 \frac{d_2+4L_1d_1+(2L_2+4L_1^2)\min(1,e^{2d_0}-1)}{V}.
 \tag{12}
$$

Indeed the two normalized zero-source measures have density ratio between $e^{-2d_0}$ and $e^{2d_0}$. Their total variation is at most the displayed minimum. The mean second jet costs $d_2+2L_2\,\mathrm{TV}$. Use $\operatorname{Var}X=\min_{|c|\le L_1} E(X-c)^2$ on the scores. The pointwise change of this test is at most $4L_1d_1$ and its range is at most $4L_1^2$. This proves (12). Compactness and smoothness of the reconstruction at all pins imply $d_i\to0$ as $w\to\bar w$, uniformly in the free variables at this finite regulator.

For example, fix a later pin $y$ with a compatible extension at level $i$ where $C_i<x$. Set $D=(x-C_i)/2$. Choose a product neighborhood of the deleted coordinates on that fiber on which the error in (12) is at most $D$. Its product Haar mass $v>0$ follows from positive volume of open balls in $S^3$. The conditional Wilson mass is at least $v e^{-2\sum_p\beta_p}$, since the microscopic shifted density lies in $[e^{-2\sum_p\beta_p},1]$ and all free Haar measures have mass one. Thus (2) saves at least $D v e^{-2\sum_p\beta_p}$ from the incoming $x$ at this later pin. It charges that probability **once across the entire interval**. More generally, one may propagate the lesser of the estimate (12) and the running conditional bound (1) at each reached pin. Where no useful comparison pin is available, (1) still applies. This is a bound on the original Wilson class. The compatible subset by itself would not be closed under sewing.

**A realized below-bare starting ceiling.** Fix $b\ge1$, the transverse periods, flat physical walls and $d=2$. Choose the ordinary electric period large enough for (11). At **every** child midpoint the integral is even in each wall angle separately, so its first and mixed derivatives vanish at zero. The one-wall bound above holds with the full midpoint fixed on each half. Thus the sharp child ceiling $x_{\rm sharp}=\sup_w h_{\rm child}(w)$ satisfies $x_{\rm sharp}\le dnB_2(r_\partial)/A\le1/4<b$. Here the child uses the prescribed disk, since it keeps the whole midpoint. Equation (13) gives a strictly positive further reduction from this very $x_{\rm sharp}$. Its size can depend on the regulator. In (11) the larger margin was proved from a supplied $x\ge1/2$. This example establishes strict improvement from the actual smaller supremum.

## What is still required on the calibrated trajectory

**GUESSED, open.** Fix the calibrated Wilson trajectory, an allowed $L>1$, the common pin move, the P1 class and positive additive P2 normalizations. The following is the missing lemma, row 2067's (7). There must exist $\eta>0$ and $K_0$, independent of the mesh, such that for every required calibrated $K\ge K_0$, every aligned step $R\mapsto LR$ from the P3 start through first exit, every running ceiling $x$ before exit and every parent reached from that start by P1,
$$
 \left[H_{\rm child}\le xN_{\rm child}\ \text{on the required child class}\right]
 \quad\Longrightarrow\quad
 \frac{H_{\rm parent}}{N_{\rm parent}}+\ell_{\rm step}
 \le x-(2/3+\eta)g_1\log L .
 \tag{P4}
$$
Here $H$ includes the entire negative-log Hessian. The nonnegative $\ell_{\rm step}$ includes every extra cost of changing class, normalization, or geometry and of removing events. An annealed version must use the conditional Wilson weights and pay for the mass and response removed. A P6 formulation requiring strengths in $[0,b_K]$ must cover every strength it calls for. Stating (P4) supplies no evidence for it.

**ARGUED.** The shortfall can be put in units of one measured section. On an ordinary cube at $L=2,\ M=2,\ N_t=4d$, (D) pays exactly $I/(32d)$ when one uses the same lower bound $I$ in (A) for each released section. With $N=V$, to obtain a net discount $\Delta+\ell_{\rm step}$ by this sufficient estimate alone would need $I\ge32d(\Delta+\ell_{\rm step})$. At fixed positive microscopic strengths (C2) certifies information of order at least $(\log N_t/\log\log N_t)^2$ for large sides. The last nonterminal cubic step in this example needs an estimate proportional to $N_t$. The analytic test pays heavily to distinguish small rotations in the presence of a bounded but unknown first harmonic. For growing $b$, (C3) and (F3) give a two-parameter size test. Even at fixed $D$ that sufficient test allows growth only while $(1+b)^2\log(2+b+D)$ fits within a constant times $\log N_t$. The late-scale rate and its uniformity along the prescribed sequence of $b_K$ remain open. Other pieces of the Hessian may pay the discount. Equation (13) is an example on a cut with zero released speed. A section Fisher lower bound of this size is sufficient for this route and has not been shown necessary for (P4).

**CITED, conditional consumer.** P3 must supply the initial ceiling and the class actually reached by P1. In (E) the initial full observation agrees with the disk at $a,2a$. Later starts with only the disk bound cost (E1). P2 must justify the actual normalization at all steps. A reference ceiling for a family of rough pins can grow with the number of time planes and their speeds. A P3 starting bound of $b_K+O(1)$ on the calibrated cubes still needs proof. The prefix implication accepts a lower ceiling whenever one is already available. In the SU(2) Wilson units $g_1=11/(3\pi^2)$ by row 2067. If the start costs $b_K+O(1)$ and the net rate is $c>(2/3)g_1$, the number of steps to a fixed exit would be at most $\lceil(b_K+O(1)-x_{\rm exit})/(c\log L)\rceil$. A separate M4 theorem must convert the exit to a bound on the actual untwisted defect $\Phi=q^4\log Z(N_*^4)-\log Z((qN_*)^4)$, at the same coupling in both boxes. C12 fixes $q\ge256$, the tolerance $\delta<(q-1)/81$ with strict room for the carry, and the admissible side $N_*=n_0 L^{K_*}$ with $n_0>0$ even before finer cutoffs are chosen. M2b and Theorem T (rows 1332 and 1335) must carry the seed across cutoffs. Theorem CUB needs good indices frequently on its chosen sequence. For other compact simple groups the same-trajectory match and the group-specific continuum and gap inputs remain open. See row 2048, §0a corrections C6, C12 and C15, §§3.8, 4.5, 4.6 and 8 in `library/gap-crux-skeleton-combined.md`.

## Verification

The analytic inequalities above are hand proofs. The arithmetic in (D), (F), (F1) and the quaternion rotation also follows from the displayed identities. The exact integer and rational cross-check in `ym4d-p4-iter/check.py` passed. The optional `ym4d-p4-iter/IterP4.lean` checks finite quaternion coefficient, centered-index and rational identities. Its intended trusted base is the Lean 4.36.0 kernel and Init. It uses kernel reduction and prints the axioms of its three theorems. The local shell has no Lean 4.36.0 executable. Kernel replay remains pending. The replay command is `sh ym4d-p4-iter/replay.sh`. The local log is `ym4d-p4-iter/replay.txt`. No computation is used to discharge an analytic estimate.

## Summary

**PROVED by hand in the stated scope.** On genuine finite SU(2) Wilson slabs, releasing full moving time planes loses a strictly positive amount of the observed score variance at every rough parent. The local magnetic term distinguishes a section rotation even after integration over the temporal links. Widely separated pairs on the observed face give the quantitative bound (C2). Carry the full remaining faces together and project to the prescribed disk after each step. Equations (E) and (F1) then carry a lowered ceiling through the stack. On ordinary cubes at fixed positive microscopic strength in a compact interval the net discount is at least $(3/4)g_1\log L$ per step on a growing prefix, with the volume normalization and zero extra class loss. The explicit size test (F3) also covers some increasing strengths. A later disk-only start has the explicit initial price (E1). The stationary reflected doubling has its own finite-volume strict discount (13).

RESULT: Row 2071, partial. A running full-face ceiling gives the original disk a gain of at least three quarters of the one-loop rate per aligned step up to microscopic heights of order (log(side)/loglog(side))², for fixed integer dilation and a fixed compact interval of positive SU(2) Wilson strengths. A separate size test covers slowly increasing strengths. A regulator-dependent discount survives later full-face steps. The calibrated whole-band estimate (P4), its cubic exit, and the Clay existence and mass-gap claim remain open.
