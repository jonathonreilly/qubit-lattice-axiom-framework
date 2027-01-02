# Repo search

Row 2145, Codex, at `0dba573ba`. Research text, author only. A search of `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`) for spectral coherence, the delimited identifier `SC_1`, transported adjacency, reflection double of a block or Q, and flat O(4) versus Wilson free energy returned no hits. A broader search for complementary marginal also found unrelated quantum-memory documents, including `docs/CORRELATED_MEMORY_DELIVERY_AND_READINESS_BOUNDED_THEOREM_NOTE_2026-10-15.md`. That marginal concerns a memory channel. The YM4D construction appears in the pinned working lane.

**CITED.** A second search for chessboard estimates, bounds, domination and disseminated products found `research/ym4d/library/lg1.md`, Lemma 11 and clause 3, and `pr/10114`'s `.claude/science/toe-ruleset-20261021/agents/ym4d-existence/EXISTENCE.md` §13.4. Both bound a mixed product by roots of fully reflected products. They leave the numerical value of each root to be estimated. The prior survey `library/prior/repo-search-2026-11-08.md` indexes earlier RG obligations. Neither the task-specific prior file nor a competing spectral-coherence entry in `library/open-registry.md` was found. The item has no separate repo-prior-work lines.

**CITED.** On main, `research/ym4d/library/sr1.md` (12)–(13) gives one root per cell, and `research/ym4d/library/out-lsc.md` §6.5 obtains a per-cell cost $t\ell^4$ after a normalized pressure bound for a copied source. On `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_RECORD_RG_HYBRID_SKETCH.md` §“Record + RP + chessboard estimates” considers simultaneous large-field plaquettes. The event here concerns the spectrum of a doubled block. A five-ref search for plaquette forests or hypertrees, independent temporal plaquettes with Hölder, and axial pressure bounds returned no matches. The outline gives temporal-gauge coordinates for an open stack in GL13, lines 2456–2473.

**CITED.** Carbon (agy) and Neon (agy) supplied the colour constructions in rows 2016 and 2105. Row 2116, `library/gap-sfsheet-repair-astra62.md` §“Two link colours”, gives the degree-six graph and its two oriented index paths. Rows 2116–2119 give the strong endpoint. Row 2128, Lemma L, uses Rayleigh vectors supported on nearly flat boxes to bound a long-walk rate. Rows 2130 and 2132 give the constant-flux example with an eigenvalue $2+2\sqrt3>5$ and check the scope of the earlier roughness test. Claude Opus's row 2143 changes the event to an eigenvalue test and proposes O4. Its spectrum code in `ym4d-panel-opus/transported_spectrum.py` draws links on an ordinary periodic torus. Section 3 of that row identifies the leading four-edge coefficient of an effective interaction and leaves its longer clusters open.

**Outcome.** A corner of side two suffices to make a reflected block bad. It forces the pressure allowance in the proposed comparison below $4/25$ per site. The available flat-spin estimates charge more than $61/250$ per site already at $7/10$, even with the exact Wilson denominator. This is a K3 failure of the estimates. The Wilson event probability remains unresolved.

## Registered test before calculation

The proposed estimate at each of β = 7/10 and β = 1 is an upper bound of $1/(81e)$ on the chessboard norm of the event that the largest transported-adjacency eigenvalue of the reflection double of a $6^4$ block is at least 5. Test the smallest compatible geometry first. A certified lower bound strictly above the target at 1 refutes it. If the available free-energy estimate provably exceeds the allowance, that kills only that estimate (K3), and its passing range must be determined. The test at 7/10 must pass for a proposed positive proof. Record a failure there if the evidence forces one. No inference from sampled eigenvalues.

## Which field is doubled

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, specify the tile algebra and the chessboard root in `theorem_0_complete_account_raw_II.tex`, 108696–108766, Lemma 8.7. The outline gives the slab version in `YM4_sketch_500.tex`, 2885–2906 and 2936–2942, indexed in `library/sa-index/chunk-03.md` and `library/sa-index/obligations.md`. Both TeX files are at `31a47c543775`. Bałaban's RG estimates as quoted in `library/lit-balaban.md` §3 concern background fields. This calculation uses the finite-torus Wilson measure.

Use the closed site-mirror tile $[0,6]^4$ as in row 2130. Its reflection group identifies each coordinate $t$ on the double with $\min(t,12-t)$. Reversing an oriented link uses its inverse. Neon's colouring is preserved by these integer mirrors. The chessboard lemma with $s=12$ requires each physical period to be divisible by 12. The first such torus with periods at least 26 is $36^4$. For example, $26^4$ has no stated tiling. A counterexample on the compatible subfamily would suffice.

**ARGUED (guide only).** Restrict a trial spin field to copies of its values on the closed tile, with link orientations transported. In its Rayleigh quotient each selected link $v$ has its orbit multiplicity $w_v$ in the denominator and each plaquette $p$ has $w_p$ in the numerator. In orthonormal coordinates the plaquette weight becomes $w_p/\sqrt{w_vw_{v'}}$. A flat double has top eigenvalue 6, exactly, since every node has six neighbours and a common parallel section exists. Three seeded Haar simulations on one tile gave folded trial quotients 5.099436, 5.079573 and 5.051417. Row 2143's ordinary periodic trials were around 4.65. These values describe the respective samples. The proof below uses a deterministic corner vector. [Folded guide](../ym4d-coherence/folded_guide.py)

## A corner that forces the bad event

**PROVED (hand argument).** Work at the origin corner. Keep only selected links with both endpoints in $[-2,2]^4$ of the double. Any plaquette joining two such links lies in this box. For adjacent links its fourth vertex is in the box coordinate by coordinate. A parallel pair already specifies all four vertices. Put $h(0)=h(\pm1)=1$, $h(\pm2)=1/2$, $g(\pm1/2)=1$ and $g(\pm3/2)=2/3$. Give the positive $i$-link at $x$ the scalar amplitude

$$
a(x,i)=g(x_i+1/2)\prod_{j\ne i}h(x_j)
$$

in the box and zero outside. First take a flat field. Put $S=\sum h^2=7/2$, $G=\sum g^2=26/9$, $H=\sum_{k=-2}^{1}h(k)h(k+1)=3$. The norm squared on the selected pair is $2GS^3$. Indeed permuting the axes by $i\mapsto i\mathbin{\mathrm{xor}}2$ exchanges the two colour pairs, by Neon's formula, and preserves the amplitudes. It also equates the two full plaquette sums. At a corner translated by $b$, an xor shift $k$ of the local axes shifts every colour by $k\oplus (|b|_1\bmod2)Jk$. The map on $k$ is either the identity or $J^2$, hence bijective, so one can again exchange the pairs. We may average the scalar plaquette product of the two pairs in each face.

The two planes of axis difference 3 have opposite selected links. The sum of the pair-averaged products in each such plane, including all translates, is $GHS^2$. The other four planes have adjacent selected links at opposite corners for the two pairs. Write $m_k=(h(k)+h(k+1))/2$, $d_k=|h(k)-h(k+1)|/2$. For either diagonal of the square, the average of its two endpoint products in the active coordinates is at least $m_km_l-d_kd_l$. Summing with the two factors $g$ gives at least $(T^2-D^2)S^2$ per plane, with $T=\sum g(k+1/2)m_k=3$ and $D=\sum g(k+1/2)d_k=1/3$. Each plaquette occurs twice in the adjacency quadratic form. The flat quotient of this corner vector is at least

$$
\frac{2GH+4(T^2-D^2)}{GS}=\frac{68}{13}.
\tag{1}
$$

Suppose a gauge in the unreflected corner $[0,2]^4$ puts each complementary bond within angle $1/7$ of the identity. Fold this gauge with the tile. Take each selected spin in that gauge to be $a(x,i)$ times the identity quaternion. Each contributing plaquette then has a real scalar factor at least $\cos(2/7)\ge47/49$, by the bi-invariant angle triangle inequality and $\cos t\ge1-t^2/2$. Thus its quotient is at least $(68/13)(47/49)>5$. This sufficient event involves a corner of side two, independently of the other links of the side-six tile.

**PROVED (price of this particular event).** The complementary graph on $[0,2]^4$ has 81 vertices and 108 edges by the same pair-exchange symmetry. On the unit cube each vertex has its two complementary axes, hence degree two. Its parity graph consists of two eight-cycles. For the lower pair the cycles start at $0000$ and $0001$ and flip axes in orders $02310231$ and $01320132$ respectively (row 2130, checked by Neon's displayed colour formula). Permuting axes by xor 2 gives the other pair. In particular each cycle meets both faces normal to every axis. Reflect the unit cube across the four faces at coordinate one. On every common three-face the same parity cycle has a vertex on both cubes. Each of the two parity components therefore stays connected throughout $[0,2]^4$. Fix a spanning tree in each component. This leaves $108-81+2=29$ chord bonds. Gauge the tree bonds to one. Conditional on the tree bonds under product Haar, the chord variables in these frames are independent Haar, by invariance under left and right translations.

For the normalization, Haar on $S^3$ gives angle density $2\sin^2 t/\pi$ on $[0,\pi]$ by polar area. It integrates to one and puts one half on each side of $\pi/2$. For $0\le t\le1/7$ we have $\sin t\ge t-t^3/6\ge(9/10)t$. Thus the Haar ball mass $p$ satisfies $p>1/4096$ using $\pi<4$. On any compatible torus, with $z_H$ the Haar chessboard norm, the chessboard inequality gives

$$
z_H\ \ge\ \Pr_H(\mathrm{Bad}_Q)\ \ge\ p^{29}\ >\ 2^{-348}.
\tag{2}
$$

The 16 corner boxes of the tile use disjoint link sets, so the Haar estimate improves to $z_H\ge h:=1-(1-p^{29})^{16}$. For the direct Wilson estimate let $M(t)$ denote the one-link Haar integral of $e^{t\operatorname{tr}U/2}$. Conditional on every other physical link, one chord quaternion $q$ has density $e^{\kappa q\cdot u}/M(\kappa)$ for some unit $u$ and $0\le\kappa\le6\beta$. Each of its six oriented plaquette traces is a unit linear functional of $q$. Hence the density is at least $e^{-6\beta}/M(6\beta)$ by evenness and monotonicity of $M$. Condition first on the tree frames. Successively integrating the chord indicators uses this uniform lower bound even when other chords and all selected spins are held fixed. The same argument bounds the probability of a corner success conditional on all earlier corner failures. With $q_\beta=[p e^{-6\beta}/M(6\beta)]^{29}$ the actual Gibbs norm on every compatible torus, including $36^4$, satisfies

$$
1-(1-q_\beta)^{16}\ \le\ z_{\mu_\beta}\ \le\ 1,\qquad \beta=7/10,\ 1.
\tag{2a}
$$

The lower endpoint is below the target even at $\beta=0$, where $q_0=p^{29}$. The proposed threshold lies inside the interval (2a) at both registered couplings.

## What the available pressure estimate costs

**PROVED.** Write $N$ for the number of physical sites, $n=N/6^4$ for the number of tiles, and $M(t)=\int\exp(t\operatorname{tr}U/2)\,dU$. Use unshifted Wilson weights throughout. The constant in the shifted action in `YM4_sketch_500.tex`, 2094–2110, cancels. In the tree gauge above and in what follows there is one normalized Haar measure per unoriented physical link. The one-link Haar coordinate $x=\operatorname{tr}U/2$ has density $2\sqrt{1-x^2}/\pi$. Integrating the derivative of $x^{2j-1}(1-x^2)^{3/2}$ yields $m_{2j}/m_{2j-2}=(2j-1)/(2j+2)$ with $m_0=1$. This gives the checks $m_2=1/4$ and $m_{10}=21/512$. Consequently

$$
M(t)=\sum_{j\ge0}\frac{(t^2/4)^j}{j!(j+1)!}\le e^{t^2/8}.
\tag{3}
$$

The inequality uses $(j+1)!\ge2^j$. By row 2130, $Z(U)\le Z_0$. Applied to the product of all tile indicators, then taking the $1/n$ power, this gives the proposed comparison

$$
z_{\mu_\beta}\le z_H \exp\{1296(f_0-f_W)\},\qquad f_i=N^{-1}\log Z_i.
\tag{4}
$$

The factor 1296 is essential. Equation (2) implies that a pressure upper estimate $d$ used in (4) must have $1296d\le-\log(81e)-29\log p$. We can test the more favourable situation in which the denominator in (4) is known exactly.

**PROVED (bound on the actual denominator).** On $36^4$ choose an axis uniformly and omit one uniformly chosen time seam perpendicular to it. Retain the plaquettes containing this axis except those in the omitted time step. Each plaquette is retained with probability $\alpha=35/72$. A retained stack has independent Haar plaquette holonomies under the reference law. To see this, condition on the time links and on the spatial links in the initial slice after the cut. In the next slice each spatial link appears for the first time in exactly one retained plaquette, with a left and a right multiplier from the known links and possibly an inverse. Thus its holonomy is fresh Haar, independently for every spatial bond. Iterate through the open stack. This also checks the normalization at a single plaquette, whose integral is $M(t)$.

Apply Hölder to the geometric mean over retained plaquette sets $F$ of $\exp[(\beta/\alpha)\sum_{p\in F}\operatorname{tr}U_p/2]$. Its integrand equals the full Wilson integrand. The resulting upper bound on the denominator is

$$
f_W\le 6\alpha\log M(\beta/\alpha).
\tag{5}
$$

For unequal compatible periods $L_j\ge36$, after removing one seam, thin the retained plaquettes in direction $j$ with probability of retention $(35/36)/(1-1/L_j)$. This gives the same $\alpha$ for each plaquette. A subset of a stack still has independent Haar plaquettes. Convexity of the log integral averages the log of its mask integrals, so only the expected mask size $6\alpha N$ is needed. Equation (5) holds on the whole compatible family.

**PROVED (failure of the flat-pressure estimates).** Row 2143 bounds $e^{f_0}$ by $M(6\beta)$. Row 2130 also gives a smaller upper estimate from Hölder on three spanning families of cycles with coupling $3\beta$. Both estimates are at least $M(3\beta)^2$. For the former use Cauchy–Schwarz. For the latter, each even cycle of length $l$ has partition integral $\operatorname{Tr}K^l\ge M(3\beta)^l$, since the self-adjoint convolution $K$ has the constant eigenvector with that eigenvalue and even powers have nonnegative spectrum. The three families span all $2N$ selected vertices. This lower bound concerns the right sides of the estimates. The exact flat pressure remains to be evaluated.

More generally, take Hölder factors with nonnegative edge couplings and with each connected component a tree or a graph with a single cycle. Each factor has at most $2N$ edges. Leaf integration gives the product of the single-edge factors on each tree and reduces a component with one cycle to its cycle integral. On a cycle with edge couplings $t_e\ge0$, the kernels $K_{t_e}$ are commuting positive operators. They are central convolutions on $\mathrm{SU}(2)$, and their positivity follows from the tensor-power series for $\exp(t\langle x,y\rangle)$. The trace of their product is at least its constant-mode contribution. For Hölder weights $w_i$ summing to one, suppose the weighted edge couplings reproduce $\beta$ on every edge. Pad the factors' lists of couplings with zeros to $2N$ entries each. The average of these lists, including the weights, is $6N\beta/(2N)=3\beta$. Convexity of $\log M$ gives $2N\log M(3\beta)$ as a lower bound on the log of this entire class of flat-pressure upper estimates.

By (5), even with the exact Wilson denominator these estimates insert at least

$$
D(\beta)=2\log M(3\beta)-\frac{35}{12}\log M(72\beta/35)
\tag{6}
$$

per site into (4). $D$ is strictly increasing on $\beta>0$, since $(\log M)''$ is the variance of the nonconstant $x$ under its positive tilt and $3>72/35$. At $\beta=7/10$ the first three terms of (3) give $M(21/10)>33/20>\sqrt e$. The latter inequality follows by bounding the exponential tail at 1 from degree five by $(1/120)/(1-1/6)$. The upper bound of (3) at $36/25$ now gives $D(7/10)>1-(35/12)(36/25)^2/8=61/250$. Since $\log 2<7/10$ by the first four terms of $e^{7/10}$, (2) gives

$$
\log\big[z_H\exp(1296D(\beta))\big]>
-348\,(7/10)+1296\,(61/250)>0,\qquad \beta\ge7/10.
\tag{7}
$$

Even the actual Haar chessboard norm and the actual Wilson denominator would therefore give an upper estimate exceeding one if combined with any of these flat-pressure prices. Truncating that estimate at one still misses $1/(81e)$. This K3 test fails at the calibration coupling as well as at one. Equation (7) bounds the price inserted by the estimates. The true pressure difference may be smaller.

**PROVED (smallest geometries).** The same failure occurs if the $12^4$ reflection torus is itself used as the Wilson parent, and if one uses the reflected-product root on the first tileable parent above 26, namely $30^4$. Under each parent law, disjoint copies of the positive-side corner $[0,2]^4$, one per side-six tile, give a Haar product-root lower bound $p^{29}$ and a Wilson product-root lower bound $q_\beta$. The latter follows by conditioning on all other links for each set of chords. Badness is invariant under the internal site mirrors $x_j\mapsto6-x_j$ of the tile, because reflecting the local field changes the doubled operator by an isometry. Thus the product of these indicators is unambiguous even on the five-tiles-per-side board at 30. This argument for the product needs no chessboard theorem on an odd board. In (5) use $\alpha=11/24$ by seam deletion and thinning for all tileable periods at least 12. Write $D_\alpha(b)=2\log M(3b)-6\alpha\log M(b/\alpha)$. The proof of (7) gives $D_{11/24}(7/10)>1-3(7/10)^2/(4\alpha)=109/550$. Its product with 1296 exceeds $348\,(7/10)$, and $D_{11/24}$ increases by the same variance argument. This proves price failure on both geometries at both registered couplings. The $36^4$ board is the first parent in the requested range to which CA-II(b) itself applies.

## Coupling range decided by the falsifier

**PROVED.** On the standard board with periods divisible by 12 and at least 36, let $b_c$ be the solution of

$$
1296D(b_c)=-\log(81e h),\qquad
p=\frac{2/7-\sin(2/7)}{2\pi},\qquad h=1-(1-p^{29})^{16}.
\tag{8}
$$

All quantities in (8) are one-variable functions given explicitly above. The necessary price test $h\exp[1296D(b)]\le1/(81e)$ passes exactly for $0\le b\le b_c$, with $49/100<b_c<1/2$. The test uses a lower bound on the upper estimate in (4). Passing it gives no upper bound on the event. In particular there is **no certified O4 coupling** to report, and every coupling from $1/2$ upward is excluded for the stated class of estimates.

Here are hand-checkable enclosures for (8). The polar integral, $t(1-1/294)\le\sin t\le t$ up to $t=1/7$, and $25/8<\pi<22/7$ give $1/1630<p<1/1600$. For the bounds on $\pi$ see row 2130, `library/gap-flatprice-astra62.md`, the arctangent and positive-integral proof following its cutoff table. The union bound and the first two inclusion-exclusion terms give $15p^{29}<h\le16p^{29}$. Consequently

$$
\frac{157}{1000}<
\frac{29\log1600-\log1296-1}{1296}<
\frac{-\log(81e h)}{1296}<
\frac{29\log1630-\log1215-1}{1296}<\frac4{25}.
$$

For these coarse log bounds one can use $1095<e^7<1100$, $e^{0.35}<1.42$, $e^{0.4}>1.49$ and $e^{0.2}>1.2$. They give $7.35<\log1600$, $\log1630<7.4$, $7<\log1215$ and $\log1296<7.2$. The degree-six sum for $e$ and the degree-five tail estimate used above give $2.718<e<2.719$. For $e^{0.35}$ bound the tail from degree two by $(0.35)^2/[2(1-0.35/3)]$. The lower bounds use positive terms of the exponential.

For the two endpoint tests the required one-spin comparisons are

| $b$ | First factor | Second factor | Consequence |
|---|---|---|---|
| $49/100$ | $\log M(1.47)<0.2591$ | $\log M(1.008)>0.124$ | $D(b)<0.157$ |
| $1/2$ | $\log M(1.5)>0.269$ | $\log M(36/35)<0.1295$ | $D(b)>0.160$ |

All terminating decimals in these enclosures denote rationals. To check a row by multiplication, put $a=t^2/4$, $P=1+a/2+a^2/12+a^3/144$ and $E=1+y+y^2/2+y^3/6+y^4/24$. For the arguments in the table, (3) puts $M(t)$ between $P$ and $P+(50/49)a^4/2880$. The positive exponential series puts $e^y$ between $E$ and $E+(20/19)y^5/120$. In the two “less than” cells the upper polynomial for $M$ is less than $E$. In the two “greater than” cells $P$ exceeds the upper polynomial for $e^y$. The displayed endpoint signs and strict monotonicity of $D$ prove existence and uniqueness in (8).

## Scope and verification

**PROVED (scope of the kill).** Equations (2)–(8) rule out using the row-2143 Finner estimate or the row-2130 cycle estimate in (4) to prove O4 at one. They also rule out the stated tree and single-cycle Hölder decompositions. The exact value of $f_0-f_W$ could be smaller. The joint integral $\int 1_{\rm all\ bad}Z(U)\,dU$ could be much smaller than its bound with $Z_0$ pulled outside the integral. Either improvement lies outside this obstruction.

**CITED / GUESSED.** The effective coupling $4r(\beta)^4$ in row 2143 describes its leading four-step term. A tail estimate for the doubled eigenvalue under the full complementary marginal remains open. In particular a corner can cause badness while the rest of the block is arbitrary. The registered $7/10$ calibration remains unmet for this fixed event. The walk test has a separate elementary margin there. The one-bond first harmonic is $r=M'/M$ by the tilted-coordinate mean, with $r'(0)=1/4$. Termwise in (3), $r(b)\le b/4$, so even the maximum forward degree gives $5r(7/10)\le7/8$. That contraction supplies no probability estimate for the fixed spectral event. O1, O2 and the neutral shell covariance of row 2139 remain open here. The strong endpoint is $7/10$, the weak endpoint is existential, and this row supplies no band lemma.

The proof above uses finite graph arguments, Haar invariance and explicit scalar inequalities. The exact diagnostic enumerates the corner independently of the product estimate in (1), giving the actual flat quotient $480/91$, and checks the 29 chords and all scalar margins. The floating-point guide uses one BLAS thread and saves only three quotients. Both scripts finished in under a minute. [Exact diagnostic](../ym4d-coherence/check.py) · [Diagnostic output](../ym4d-coherence/check.txt) · [Guide output](../ym4d-coherence/guide.txt)

`CoherenceBounds.lean` supplies five finite arithmetic statements for the lead's Lean 4.36.0 replay. They check the bounds for the corner, the registered pressure gap, four Taylor-polynomial comparisons and the arithmetic of the cutoff interval. Intended trusted base is `Init` and ordinary kernel reduction of `decide`. The local environment had no Lean executable. Kernel replay, theorem-memory measurement and cross-provider review are pending. All load-bearing inequalities have the written arguments above. [Lean replay source](../ym4d-coherence/CoherenceBounds.lean)

RESULT: KILLED by the registered pressure-estimate rule at β = 1, kind K3. The tested estimates already fail at β = 7/10 on the $12^4$ double and on every standard side-six chessboard with periods divisible by 12 and at least 36, including $36^4$. SC₁ itself remains open. No β or torus family is certified for O4. The necessary price test (8) cuts off strictly between 49/100 and 1/2.
