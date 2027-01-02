# Repo search

**CITED.** Row 1797, checkout `92d06eace`. There is no target-specific prior file. The lead's November 8 search covered main and PRs 10114, 10133, 10134 and 10141. I checked the closest hits against the fetched sources. PR 10114 gives a positive one-time-step loop correlation and a conditional count of rough regions. PR 10133 assumes entry into a contracting law. Main's `in1.md` leaves common domination open. PR 10134 discusses perimeter decay of bare loops. PR 10141 identifies its snapshot copies. These results use different observables or assume the needed comparison. In the registry, R10 concerns a posterior score, TWO-PER a coupling derivative, and WMIX-SLICE a whole spatial slice. Row 1794 treats integrated second wells at order-one Wilson coupling. This row treats the specified cell on the original calibrated tori. [Lead's search](prior/repo-search-2026-11-08.md) · [PR 10114, loop](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md#L106) · [PR 10114, rough sets](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/f76f6c649cff7dffbab664d8976e680e8f287fe9/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/ROUGH.md#L390) · [PR 10133, H′](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/89faef229ff6e6bde42baad15ed8270c2f4087d8/.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md#L260) · [Main](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/ym4d/library/in1.md#L175) · [PR 10134, bare loops](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/1e70c7211a2cdbc39001e619f1dd89db45e25851/.claude/science/physics-loops/ym4d-hard-route-20261030/parts/upper-chain.md#L478) · [Registry](open-registry.md) · [Row 1794](gap-su2-wells-fable.md)

**CITED.** Row 1151 (21) already disseminates any single-orientation subset on an untwisted rectangular torus. Row 1152 checked its pressure slope. Row 1155 gives a tilted transfer estimate with an electric cut. Rows 1779, 1784 and check 1790 give the cell, its finite-cutoff support, and the precise limits of its calibration. [Untwisted estimate](gap-solve5-astra62.md#L254) · [Pressure check](gap-solve5-check-opus.md#L359) · [Cut estimate](gap-solve7-astra62.md#L420) · [First lemma](gap-purity-direction2-astra62.md#L58) · [Previous cell result](gap-su2-cell-astra62.md) · [Check 1790](gap-su2-cell-astra62-check-opus.md)

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text, prove the finite-slab chessboard inequality AM6. Their neighbouring slabs may share boundary bonds. Their GL3 supplies the SU(2) one-link spectrum. Their CC2 integrates an embedded Wilson window with its actual boundary held fixed. Their CP8 uses separated scalar tests. CA-I 49495–49511 states separate admission conditions for a free-current operator theorem. Row 1779 defines the separate-box flowed square. [GL3](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2197) · [AM6](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L2885) · [CC2](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L24426) · [CP8](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L32102) · [CA-I](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L49495)

## Plan

1. Check the prior-work record, the SU(2) ladder, the earlier cell result and its check, and the index for each source used.
2. Test the reflection argument on the actual boundary faces and on finite periodic lattices.
3. Test the calibration at fixed physical mesh with all constants chosen before the cutoffs.
4. Enlarge the one-cell mark to read CHIMNEY-WELL and WELL. Test the change in the one-cell odds and period costs.
5. Apply the results to the two upper tests. Record the U(1) and five-dimensional readings, then update the ladder.

## The four Wilson tori

Use the bare Wilson weight $\exp[-\beta_K\sum_p(1-c(U_p))]$. Write $c=\operatorname{ReTr}/2$ for SU(2) and $c(e^{i\theta})=\cos\theta$ for the circle. Fix $L,M,g_0$ supplied by the release fixed-observable theorem, with its original least-root sequence $\beta_K$. Fix $r>0,\ v\ge8,\ j\ge1$ with $s=rL^K$ integral at late $K$, and $\ell=2048rv\in1024\mathbb N$. Here $v,j$ are integers. On mesh $2r$, the spatial side and time period are $(m,v),(m,2v),(2m,2v),(2m,4v)$, with $m=512v$. Both partner cubes use the same $\beta_K$. Set $V=m^{d-1}v,\ V'=2^d V,\ h=\log(625/457)$. Each neutral expectation divides the sum of its cut integrals by the sum of the unmarked cut masses. The following estimates are uniform over the four geometries at fixed $r,v$.

On an edge of length $s$, thicken the straight path by $s$ sites in each direction. In that free box use the negative gradient of the sum of $1-c$ over its internal plaquettes, with the unit-sphere product metric. The path product at time $s^2/8$ is its measured link $U_e$. Overlapping boxes start from the same fine field. Four such links form the unmarked plaquette in the calibration. Eight form $W_{\partial x}$ around the $2r$-square. This is row 1779's local version of Martin Lüscher's Wilson flow. [Flow definition and read](gap-purity-direction2-astra62.md#L62) · [Lüscher source reading](prior/gap-purity-readlist-c-luna.md#L19)

The original S1 test asks for arbitrarily late *original* cutoffs on which the same constants work for every cube and its aligned half. With $H_i,A$ as defined below, row 1779 requires

$$
 \tfrac14\le\mathbb E[1-c(U_p)]\le\tfrac34\ \text{on all four tori},\qquad
 |H_1(v)|\ge2^{-j}h,\qquad A(2v)\le A(v)/2,\qquad A(2v)\le h/8 . \tag{S1}
$$

The interval uses the four-link plaquette before adding any noise. Both twins use the same numerical $\beta_K$ and the same physical geometry as the 4D SU(2) measurement. The 5D torus has one additional spatial axis.

## The face estimate on the neutral torus

**PROVED, finite volume.** Let $\Lambda$ be any of the four fine tori. Write $n_\Lambda$ for its site count, $G=\mathrm{SU}(2)$ or $\mathrm U(1)$, $g=\dim G$, and $a_p=1-c(U_p)$. Use the signed plaquette transport if a seam crosses $p$. A local set embeds away from a moved seam. For a set $S$ of $N$ distinct faces of orientation $\alpha$, let $p_\alpha(u)=n_\Lambda^{-1}\log Z_{\rm per}(u)$. The periodic action has coupling $\beta(1-u)$ on every $\alpha$ face and $\beta$ elsewhere. For both signs of $u$, with $1-u>0$,

$$
 \mathbb E_{\rm neutral}\exp\!\left(u\beta\sum_{p\in S}a_p\right)
 \le 2^{d-1}\exp\{N[p_\alpha(u)-p_\alpha(0)]\}.                 \tag{1}
$$

The count on the right is the number of marked *faces*. A face shared by two facets of the $12s$-cube occurs once. The proof permits all side lengths for which the cube embeds.

Here is the cut step, including the version for mixed orientations used below. Work on the gauge-invariant $L^2$ space of one slice. In direction $j$, with period $n$, let $M_k$ multiply by the positive square root of the within-slice Boltzmann weight at slice $k$. Let $C_k$ be the product of the electric one-link convolutions from $k$ to $k+1$, each with its actual coupling. Integrating the time links averages the gauge at the next slice. On invariant functions the average is the identity. Closing with an electric cut inserts the unitary $R$ which multiplies links on the closing sheets by their centre signs. Use the **original time direction first**. The resulting partition integral is

$$
 Z_R=\operatorname{Tr}\left[R\prod_{k=0}^{n-1} M_k C_k M_{k+1}\right],
 \qquad M_n=M_0 .
$$

The cut acts on one spatial slice at the join and commutes with its magnetic multiplier. The within-slice plaquettes see a flat centre transformation. All $C_k$ are positive. Indeed $c$ is a normalized character or the average of the two circle characters of charge $\pm1$. Powers have nonnegative character coefficients. The exponential series gives a positive convolution with finite trace, since the sum of coefficients times dimensions at the identity is finite. This also justifies the Schatten norms below.

Split $C_k=C_k^{1/2}C_k^{1/2}$. Apply trace Hölder to the $2n$ factors with exponent $2n$, and to $R$ with exponent infinity. The identity $\|M C^{1/2}\|_{2n}^{2n}=\operatorname{Tr}(M C M)^n=\|C^{1/2}M\|_{2n}^{2n}$ gives

$$
 \log Z_R\ \le\ {1\over 2n}\sum_{k=0}^{n-1}\sum_{e=0}^1
      \log\operatorname{Tr}(M_{k+e} C_k M_{k+e})^n .             \tag{2}
$$

Each term is a positive **untwisted** partition integral on the same torus. It repeats electric couplings from layer $k$ and magnetic couplings from slice $k+e$. This proves the cut bound even when the two types of couplings both vary. Using an unproved comparison between a twisted and an untwisted inhomogeneous weight would miss this step.

Apply (2) in each remaining axis with $R=I$. Each repetition preserves constancy in the axes already treated. At the end each orientation is homogeneous. For a fixed orientation the source coordinate in the current axis is $k$ if that axis is in the plaquette and $k+e$ otherwise. With the weights $1/(2n)$ both are uniform. Choices in different axes are independent in this arithmetic average. Thus the fraction of final terms tilted in orientation $\alpha$ is $|S_\alpha|/n_\Lambda$. In (1) only one orientation is present. Subtract the unmarked periodic log partition function. Sum the resulting bound over the $2^{d-1}$ cuts, and divide by their total unmarked mass, which includes the full periodic mass. This proves (1). This argument extends row 1151's untwisted step and uses the trace form of finite-volume reflection positivity. In particular, the fractions in (1) do not involve the volume of a slab around $S$.

**PROVED, the pressure input and (14a).** For 4D SU(2), (22a) of row 1151 and its check 1152 give the slope $3/4+O(|u|+\beta^{-\eta})$, $0<\eta<1/24$. The rectangles here have fixed aspect ratios. The leftover-strip bound uses their shortest side. For clarity, the weaker pressure comparison needed for both twins can be justified as follows. This supplies the bulk detail flagged by check 1790. The comparison by open Gaussian boxes is due to Sourav Chatterjee. The comb gauge and the orientation projection are from rows 1151 and 1784.

Take $b=\lceil\log^2(2+\beta)\rceil$, $\rho=b^{-d-5}$, and weights $1-u\in[3/4,5/4]$. In an open $b$-vertex cube per side, fix the tree of coordinate-ordered paths from a corner. Each remaining edge closes a loop filled by at most $C_d b^2$ elementary interchanges of adjacent steps. The triangle inequality for conjugated face transports bounds every remaining link angle by $C_db^2\sqrt{S_0}$, where $S_0=\sum a_p$. For the linear curl $D$ the same exchanges give $|X_e|\le C_db^2\|DX\|_2$. Summing over edges gives $cb^{-d-4}I\le D^*D\le C I$. The upper bound counts the faces incident on an edge. The bounds also hold on coordinate subspaces.

In the chart $\max_e|X_e|\le\rho$, Taylor's formula for a four-link product in exponential coordinates bounds its log minus its oriented linear sum by $C\rho\sum_{\partial p}|X_e|$. Thus its weighted quadratic action has relative error at most $C\rho b^{d/2+2}$, using the last spectral bound and $1-\cos z=z^2/2+O(z^4)$. The log Haar density differs from its tangent value by $O(\rho^2)$ per edge. Outside the chart the absolute Wilson integral is at most $\exp(-c\beta\rho^2/b^4)$. The full Gaussian mass, with the Haar tangent constants, is at least $\exp(-C b^d\log\beta)$ by the upper precision bound. Its relative tail is at most $Cb^d\exp(-c\beta\rho^2/b^{d+4})$ by the lower precision bound and a union bound. Both tail errors vanish faster than any inverse power of $b$, also with a subset of the tree-gauged coordinates pinned to zero.

Write $G_b(u)$ for the log of that open Gaussian integral per site. Tile the torus by disjoint cubes and drop the remaining positive actions for the upper bound. For the lower bound fix the trees in all cubes first. Haar on the other links stays product by left and right invariance. Restrict joining links, boundary tangents and leftover links to angle $\le\beta^{-1}$. Their count per site is $O(b^{-1}+b/n_{\min})$, where $n_{\min}$ is the shortest side. The log Haar cost is at most this count times $C\log\beta$. Every crossing plaquette now has angle $O(\beta^{-1})$. In an internal plaquette, setting a restricted link to identity changes the chord by at most $4/\beta$. Squaring with $(x+y)^2\le(1+\beta^{-1/4})x^2+(1+\beta^{1/4})y^2$ costs a precision factor $1+\beta^{-1/4}$ and $O(1)$ per restricted edge in the exponent. Pinning the $O(b^{d-1})$ internal boundary coordinates costs at most $C b^{d-1}\log\beta$ in the Gaussian log. This follows by integrating those coordinates by their Schur complement, whose eigenvalues lie between the same two precision bounds by minimization. The precision factor costs $O(\beta^{-1/4})$ per site. The uncovered site fraction $O(b/n_{\min})$ multiplies $|G_b(u)|\le C\log\beta$. With $n_{\min}$ a fixed positive multiple of $L^K$, $\beta=\beta_K=O(K)$, these estimates give

$$
  |p_\alpha(u)-G_b(u)|\le C/\log(2+\beta).
$$

The constants are uniform on the displayed weight interval and the four rectangles.

For $P_\alpha$ the coordinate projection on $\alpha$ faces, put $H=(D^*D)^{-1/2}D^*P_\alpha D(D^*D)^{-1/2}$. Then $0\le H\le I$ and
$G_b(u)-G_b(0)=-g(2b^d)^{-1}\log\det(I-uH)$.
The image of the curl is unchanged by tree gauge. Cube symmetries therefore divide the trace of its orthogonal projection equally among the $\binom d2$ orientations. Its rank per colour is edges minus vertices plus one, or $(d-1)b^d-db^{d-1}+1$. The determinant formula gives $G'_b(0)=g/d+O(1/b)$ and $\sup_{|u|\le1/4}|G_b''(u)|\le C$. Consequently

$$
 p_\alpha(u)-p_\alpha(0)\le (g/d)u+C\{u^2+|u|/b+1/\log(2+\beta)\}.
$$

Choose a fixed small $t>0$ with $Ct^2<t/4$. Use $u=\pm t\varepsilon_K$, $\varepsilon_K=\log(2+\beta_K)^{-1/4}$, in (1). The last two errors are $o(\varepsilon_K^2)$. Exponential Markov and addition of the two tails give, with a fixed $c>0$, at all sufficiently late cutoffs,

$$
 \Pr_{\rm neutral}\!\left(\left|\frac{\beta_K}{N}\sum_Sa_p-\frac gd\right|
       \ge\varepsilon_K\right)\le 2^d e^{-cN\varepsilon_K^2}.       \tag{3}
$$

This proves row 1784 (14a) for every prescribed nonempty subset of one orientation, including the actual boundary faces. The centres for 4D SU(2), 4D U(1), and 5D SU(2) are respectively $3/4,1/4,3/5$. Each orientation occurs equally often on the full cubical boundary. The discard rule and the normalized fine-energy limit (14b) now follow by check 1790 C7, which uses (11) for uniform integrability. This calibrates that fine energy at every fixed physical length. The flowed $r$-plaquette in (4) is a separate observable.

## A mark which reads the chimney

**PROVED, an estimate for mixed fine faces.** Equation (2) keeps the full tilt on every orientation. The chimney count below needs that exponent. Write $S$ for *any* set of distinct fine faces. Then

$$
 \mathbb E_{\rm neutral}\exp\!\left(\tfrac34\beta\sum_{p\in S}a_p\right)
       \le 2^{d-1}\,4^{g|S|}.                                          \tag{4}
$$

To prove it, lower the couplings on $S$ to $\beta/4$ and apply (2) in all axes. In a final periodic term let $J$ be the set of orientations lowered everywhere. Bound its log partition increase by $n_\Lambda |J|g\log 4$ as follows. Lower one full orientation at a time. Use one axis of that orientation as time. All layers are identical. In this comparison the magnetic multiplier stays fixed. Let $z_b=\int_G e^{-b(1-c(h))}\,dh$. On lowering the coupling of an electric link, its normalized convolution decreases in positive-operator order. On circle charge $n$ its eigenvalue is $I_{|n|}(b)/I_0(b)$. On the SU(2) representation of dimension $n+1$ it is $I_{n+1}(b)/I_1(b)$. These are the one-link formulae used in row 1784 (11). Each ratio is a product of adjacent ratios. Differentiating the integral for $b^{-j}I_j(b)$ shows that $I_{j+1}/I_j$ is the mean of $x$ for density proportional to $e^{bx}(1-x^2)^{j-1/2}$ on $[-1,1]$. Its derivative is a variance. Tensor products on separate links, restriction to invariant functions and multiplication on both sides by $M$ preserve the order. The ordered positive transfers have ordered eigenvalues by the min-max principle. Taking the trace of the time power therefore costs at most $z_{\beta/4}/z_\beta$ per changed plaquette.

In class angle $0\le\theta\le\pi$ the Haar density is proportional to $\sin^{g-1}\theta$. We have $1-\cos(\theta/4)\le (1-\cos\theta)/4$, by the half-angle formula twice. Also $\sin\theta\le4\sin(\theta/4)$. Substitute $\theta/4$ to get $z_{\beta/4}\le4^g z_\beta$. In the final average of (2), $\mathbb E_{\rm choices}|J|=\sum_\alpha |S_\alpha|/n_\Lambda$, regardless of dependences between orientations. Summing over cuts proves (4). This bound uses the same law, group normalization and numerical $\beta$ for each twin.

**Definition.** Use row 1779's spatial $2r$-square. Its indicator $C_x$ requires the outer staple sum on each of its eight boundary links to have norm at most $(2d-3)/8$. Centre the $12s$-cube on the square. Inspect the smaller closed cube of sup radius $4s$. At each allowed position and coordinate orientation, take Neon's $1\times1\times2$ chimney, with its bottom and top squares and its eight vertical links. Include a position if all edges needed for this test fit in the smaller cube. Use the three inequalities below, with each staple in plaquette units.

$$
 c(H_{\rm bot})\le-1/2,\qquad c(H_{\rm top})\ge1/2,\qquad
 \|S_e^{\rm out}\|\le 15/8\quad\hbox{on all eight vertical links}.       \tag{5}
$$

Here $H$ is the oriented product around a square. $S_e^{\rm out}$ sums the three-link staples for the $k=2d-4$ outer faces through $e$. Omit the two internal chimney faces through $e$. Test both orientations of the stack and all coordinate embeddings. Let $D_a$ test (5) on the **original bare** field. Let $D_u$ test it on the **flowed mesh $u$**, made by the same free-box rule as at $r$, with flow time $(uL^K)^2/8$. Fix a set $\mathcal M$ of physical meshes before the cutoff. It always includes $r$. Include $r/2$ also when it is integral in fine links at all late cutoffs. For example $r=6$ admits both meshes for every $K$. Use the single-cell label

$$
       C^{\rm ph}=C_x\lor\bigvee_{u\in\mathcal M}D_u,\qquad C^+=C^{\rm ph}\lor D_a .          \tag{6}
$$

The $4r$ chimney parent can overlap the measured square. On the half mesh, a complete $L_c=4$ chimney fits *inside the $2r$ parent*. Both placements are inside the same conditioning cube. A certificate in any of the inspected input fields passes on that field.

**PROVED inclusion.** WELL passes $C_x$ by row 1779. The certified chimney has $H_{\rm bot}=-I$, $H_{\rm top}=I$, and $\|S_e^{\rm out}\|^2<325/100<(15/8)^2$ on all eight verticals. Thus (5) includes it and an open neighbourhood at the lattice on which the certificate is placed. The test is gauge invariant and closed under coordinate reflection. A bare certificate passes even if every flowed staple check misses it. A copy on mesh $r$ passes on that mesh. Taking an OR makes no assumption that a well survives the flow. The 4D circle chimney at zero outer staples has the same bottom and top and passes (5). In 5D SU(2) the same printed vertical vectors fit six outer staples per vertical. These claims concern coverage of the certified configurations, with no converse about wells at points which pass the test. Neon's theorem, check 1786 and the Lean replay all have frozen data. The cited Lean check used the kernel with $\mathtt{propext}$, $\mathtt{Classical.choice}$, and $\mathtt{Quot.sound}$. It used no native evaluator as a proof. [WELL](gap-cont-well-lean-astra62.md) · [Neon, geometry and certificate](gap-o1step-neon.md#L54) · [Geometry check](gap-o1step-neon-check-opus.md#L90) · [Kernel record](gap-chimney-lean-astra62.md) · [Staple cap](../lean/well/ChimneyCert.lean#L281)

**PROVED, cost of all bare placements in a fixed physical cell.** For either group take the inner product of a staple sum with its direct unit link. It is the sum of the normalized real traces of the outer faces. Hence on (5) their total loss at one vertical link is at least $k-15/8$. Each of these outer plaquettes contains exactly one free chimney link. The $8k$ faces charged over the eight links are distinct. Their total loss is at least $B_d=8k-15$, equal to 17 in 4D and 33 in 5D. The eight outer sums supply this action cost. There are at most $P_d(s)=2^d d!(8s+1)^d$ placed and oriented candidates. Apply (4) per candidate and take the union bound. At every one of the four periods and sizes,

$$
 \Pr(D_a)\le \Pi_K=\min\{1,\;2^{d-1}P_d(s)4^{8gk} e^{-3B_d\beta_K/4}\}.       \tag{7}
$$

This integrates the exterior with the original neutral Wilson weights.

For a fixed admissible release choice, $\beta_K/\log s\to11/(3\pi^2)$ for $s=rL^K$ at fixed $r>0$. The cited theorem supplies that limit on a subsequence of every infinite set of original cutoffs. Applying it to an infinite set of exceptions gives the full limit. In particular, $\beta_K\ge(4/11)\log s$ eventually since $\pi^2<10$. Substitution in (7) gives

$$
 \Pi_K\le C_d\,4^{8gk}
 \begin{cases}
    s^{-7/11}, & d=4,\\
    s^{-4}, & d=5 .
 \end{cases}                                                          \tag{8}
$$

Indeed the subtracted powers are $51/11$ and $99/11$ respectively. The two twins use the same numerical sequence as 4D SU(2). The $d=4$ coefficient $4^{8gk}$ is smaller on the circle. The bound applies at bare coupling $\beta_K$ to literal fine chimneys at every placement in the growing read region. A chimney at fixed mesh $r$ tests the interacting effective law. Substitution of $\beta_K$ as its plaquette coefficient would be an error. [Original-cutoff slope](../lean/gapchain/GapChain/PurIo.lean#L389)

**PROVED, why the bottom plaquette alone gives a different mark.** Suppose the test accepts a chimney wherever it finds just one bare $c(U_p)\le-1/2$ in the physical cell. Its acceptance probability tends to one on each of the four **actual** Wilson boxes. Select at least $c_d s^d$ plaquettes of orientation 12 at basepoints spaced four fine steps apart in the inner cube, with one pivot per face. Condition on all other links and the cut. The pivots are independent. The face trace at a pivot is $a\cdot U$ for a fixed unit vector $a$. The pivot density is proportional to $e^{b n\cdot U}$, $b\le k_f\beta_K$. There is a unit $u$ with $a\cdot u=-9/16$ and $n\cdot u\ge-9/16$. Choose its perpendicular component in the direction of the projection of $n$ on $a^\perp$, with either choice if that projection vanishes. On the chord cap of radius $1/32$ about $u$, $a\cdot U<-1/2$ and $n\cdot U\ge-19/32$. Its conditional mass is at least $c_g e^{-(51/32)k_f\beta_K}$, by the Haar cap volume and the upper bound $e^b$ for the normalizer.

Since $11/(3\pi^2)<3/8$, eventually $\beta_K\le(3/8)\log s$. Multiplying the conditional failure probabilities gives an upper bound $\exp(-c s^\zeta)$ for missing every negative face. Here $\zeta=53/128$ in 4D and $7/32$ in 5D. The 4D circle has the same exponent and its own cap volume. This extends the uniform single-link test of Neon's order-one hot-block argument to the specified logarithmic trajectory and threshold. The neighbourhood of the certified **full** bare chimney instead obeys (8). This difference matters when assigning a single-cell period cost. [Neon's conditional tail](gap-mech-k2-solve-neon.md#L294)

**PROVED, one-cell bounds.** Set $s_0=1/4,\ s_1=1/2$ on all four boxes. Write $J_1=C^+$, $J_0=1-C^+$, $Q=81/256$, and $F=(1-Qc(W_{\partial x}))/2$. The four distinct coarse-edge noises have mean $3I/4$, also on inversion. Condition on the fine field and the cut. This fixes the entire new mark. Integrating one noise at a time gives

$$
 b_i=\mathbb E[J_iF],\qquad q_-\Pr(J_i=1)\le b_i\le q_+\Pr(J_i=1),
 \qquad(q_-,q_+)=(175,337)/512 .                                      \tag{9}
$$

For one reweighted cell the marked-class odds multiplier lies in $[1374/1873,\,1698/1711]$ when both odds are defined. In fact the marked weight is in $[687,849]/1024$, the other weight in $[1711,1873]/2048$. This calculation allows correlations of the well test with the perimeter holonomy.

Let the short-minus-long contrast be $\delta_i=b_{i,S}-b_{i,L}$. In $H_i=2V\log[(1-s_i b_{i,L})/(1-s_i b_{i,S})]$, integrate the log derivative over this interval. With $\lambda_i=s_i/(1-s_iq_+)$ this gives

$$
       2V\sum_i s_i|\delta_i|\le A\le 2V\sum_i\lambda_i|\delta_i|,
       \qquad A=|H_0|+|H_1| .                                         \tag{10}
$$

If each $b_i$ at each period is estimated within $\epsilon$ and lies in $[0,q_+]$, the error in $A$ is at most $4V(\lambda_0+\lambda_1)\epsilon$. This follows by applying the derivative bound to the two logs for each class. Here $(\lambda_0,\lambda_1)=(512/1711,512/687)$. With only $[0,1]$ guaranteed one recovers $16V\epsilon/3$.

The one-plaquette inverse coupling test in row 1779 also keeps its meaning. Under a single-link Haar tilt let $f_g(a)=\mathbb E_a c$, and match $f_g(a)$ to the unmarked trace mean. If the demanded interval holds, then $1/4\le a\le6$. Row 1779 proves this for SU(2) in either spacetime dimension. For the circle fold the trace variable to $z=|c|$. Its mean trace is the expectation of the increasing function $z\tanh(az)$ under folded weight $(1-z^2)^{g/2-1}\cosh(az)\,dz$. The circle-to-SU(2) density ratio is proportional to the increasing function $1/(1-z^2)$, so $f_1(a)\ge f_3(a)$ for $a\ge0$. The SU(2) bound $a(1-f_3(a))\le3/2$ gives the same upper bound 6. The lower bound uses $f'_g(a)=\operatorname{Var}_a(c)\le1$. This is an implication from the plaquette interval.

For the doubled box use $V'=2^d V$. The marked detection threshold requires $\max_{t=v,2v}\Pr_t(C^+)\ge p_*=4(1-e^{-2^{-j}h/(2V)})/(1+Q)$, as follows by bounding each $b_1$ by (9). All new reads are inside the $12s$-cube. The per-edge flow boxes for all $D_u$ reach at most radius $5s$. Row 1779 encloses the original read in the same conditioning cube. Conditioning on tangential boundary links gives the *same* inside kernel at either period. Thus $2\delta_i=\int\mathbb E[J_i(1-Qc(W))\mid\xi]\,d(\pi_S-\pi_L)(\xi)$. Its absolute integrand is bounded by $1+Q$. The discard rule from (3) is valid for this read. Disjoint labels also give the same two-label logarithm at a site as in row 1784 (23), with $x+y\le337/1024$. Its proved bound $337 A(2v)/687$ and the exact expansion (5) of row 1779 carry over. In SU(2) the two-order quaternion identity of row 1779 (7) holds with the new $J_i$. On the circle its commutator term vanishes. Neither term has an established signed thermal mean in 4D or 5D.

The error caused by adding **all bare** chimneys admits a bound in the budget of (4) of row 1779. At a given period an amount $\eta=\mathbb E[(1-C^{\rm ph})D_a F]\in[0,q_+\Pi_K]$ moves from $b_0$ to $b_1$. At both periods the change in each individual log has the same direction and lies in an interval of length $\lambda_i q_+\Pi_K$. Subtract the logs. The triangle inequality then gives

$$
  |H_i^+-H_i^{\rm ph}|\le 2V\lambda_i q_+\Pi_K,\qquad
  |A^+-A^{\rm ph}|\le 2V(\lambda_0+\lambda_1)q_+\Pi_K .               \tag{11}
$$

The formula also compares $C_x\lor D_a$ with $C_x$ itself. At either fixed box size the error eventually falls below any preassigned positive fraction of $h$. A strict pass or strict failure with fixed slack for $C^{\rm ph}$ survives the addition of $D_a$. Equality requires separate control of the error sign. All these estimates hold for 4D U(1) and 5D SU(2), using $g=1$ or $d=5$ where specified.

## Fixed physical mesh and the actual flow time

**PROVED, a necessary spatial bound for the new class.** For $u\in\mathcal M$, collect all spatial mesh-$u$ faces in the physical tests, including the outer faces for $C_x$ at $u=r$. Their number $M_{d,u}$ depends only on the fixed read geometry in mesh units. Write $\mu_{u,t}=\mathbb E_t c(U_p^{(u)})$ for one spatial face at that mesh. For both signs,

$$
 \sum_{u\in\mathcal M}M_{d,u}(1\pm\mu_{u,t})\ \ge\ \tfrac18\,\Pr_t(C^{\rm ph})
             \ \ge\ \tfrac18\,(\Pr_t(C^+)-\Pi_K).                     \tag{12}
$$

Indeed all losses $1\pm c$ are nonnegative. On $C_x$, projecting the outer sums on one spatial perimeter link gives at least $7(2d-3)/8-4\ge1/8$ after removing its two time staples. On a chimney with spatial bottom plane the bottom and top tests in (5) each force at least $3/2$ for one of the two signs. If the bottom plane contains time, the vertical is spatial. At each corner exactly one of the two plaquettes in its vertical-time plane belongs to the internal chimney wall. At most one time face remains among the $k$ outer faces of this vertical. Project its staple sum and discard that one face. At least $k-15/8-2\ge1/8$ remains for *each* sign. Sum over those face sets and take expectation. Neutral averaging restores translations and spatial axis symmetry, so each summand has the given spatial mean. This also proves (12) for the circle. The last bound for a temporal bottom improves to $17/8$ in 5D. If the sum for one sign tends to zero at each smaller-box period, detection with (6) fails. With both meshes present the sum includes both spatial means. The lower bound from detection is far below the required interval.

**PROVED, rejection of a fixed-mesh calibration by finite time expansions.** Keep the precise free-box Wilson flow in row 1779. Let $w(t)$ be the normalized trace around its *unmarked* mesh-$r$ square when all four edge boxes flow for time $t$ in fine units. Define $P_J(t)=\sum_{n=0}^J w^{(n)}(0)t^n/n!$, configuration by configuration. There are constants $c_d,c'_d>0$, independent of $r,v,K$, such that at $t_s=s^2/8$

$$
 \left|\mathbb E_{\rm neutral}P_J(t_s)\right|
       \le \exp[-c'_d\,s/(1+2(d-1)\beta_K)]
 \quad\hbox{if}\quad
 0\le J\le \frac{c_d s}{(1+2(d-1)\beta_K)\log(2+s)}                  \tag{13}
$$

at all sufficiently late $K$. In particular the degree permitted here grows exponentially in $K$, up to powers of $K$. For every fixed admissible $r>0$ this scheme predicts loss tending to one on each of the four actual Wilson boxes. If the prescribed flowed square calibrates there, its **mean time-series remainder** is at least $1/4-o(1)$ on each. There is no exchange of an infinite Taylor series with a cutoff limit in this statement.

Here is a proof. Condition on a cut and on all fine links except the $s$ collinear links on one side. No plaquette contains two of them. Their conditional laws are independent sphere tilts with parameter $0\le b_e\le k_f\beta_K$, $k_f=2(d-1)$. Let $z$ be the coordinate on the tilt axis and $m=\mathbb E z$. On $S^g$, integrating the divergence of $e^{b_e z}\nabla z$ gives $g m=b_e\mathbb E(1-z^2)\le2b_e(1-m)$. The mean vector is on the axis, with $m\ge0$. Consequently

$$
 \|\mathbb E U_e\|\le 1-\frac{g}{g+2b_e}
             \le \exp[-1/(2(1+k_f\beta_K))].
$$

The bound holds also on inversion. This is the independent-link perimeter argument of Simon and Yaffe, in the form used in rows 1145 and 1460. The same calculation uses the circle $S^1$. [Conditional path integral](gap-solve2-astra62.md#L15) · [Perimeter comparison](gap-crux-direction-fable-check-astra62.md#L22)

Treat the four box flows as separate ODEs and identify common initial fine links after differentiation. In sphere coordinates each positive link has velocity equal to the sum over its plaquettes of $T-\langle T,U_e\rangle U_e$, where $T$ is a unit three-link staple. Negative orientation uses quaternion or circle conjugation. Each differentiation of a link occurrence replaces it by at most $2k_f$ terms, each with at most five unit-link occurrences. Multiplication, conjugation and a real-part operation are real multilinear in their separate slots, with norm at most the product of the input norms. The product rule thus makes at most $(2k_f)^n\prod_{j=0}^{n-1}(4s+4j)$ terms at derivative $n$. In any term at most $6n$ of the selected links have been differentiated or occur in a replacement. The others still appear exactly once. Integrate those independent occurrences conditionally, replacing each by its mean. Their factor in the absolute bound is at most $\exp[-(s-6n)/(2(1+k_f\beta_K))]$. Repetitions from overlapping boxes are included in the count of replacements.

For $n\le s/12$ this exponential is at most $\exp[-s/(4(1+k_f\beta_K))]$. After multiplication by $t_s^n/n!$ the count of terms is at most $(C_ds^3)^n$. Choose $D_d$ so $\log(C_ds^3)\le D_d\log(2+s)$, and then $c_d\le\min(1/24,1/(16D_d))$. The sum over $0\le n\le J$ costs at most $(J+1)e^{s/(16(1+k_f\beta_K))}$. Since $\beta_K=O(\log s)$, the extra $\log(J+1)$ is eventually below $s/(16(1+k_f\beta_K))$. This proves (13), for instance with $c'_d=1/8$. The argument uses $k_f=6$ in both 4D laws and $k_f=8$ in 5D SU(2). It prices a specific approximation at **fixed** $r$. The interacting large-order remainder can have either sign.

**CITED calibration on a different read.** The release least root fixes a covariance of two separated scalar bumps on its reference torus. The separation $r=3$ is admissible here, with $\ell=6144v$, and (3), (7) and (13) all apply at that particular fixed mesh. The release does not identify that covariance with $\mathbb E[1-w(t_s)]$. The slope and reference identity belong to 4D SU(2). The two twins use its numerical $\beta_K$ and physical sizes. [Release reading](prior/sa-ym4-lean-trajectory-opus.md#L45) · [Bump definition](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/3932084a9b82/YM4%20Lean/Formulation/FixedReferenceBump.lean#L127)

### A fixed-mesh calculation with the four free boxes

**PROVED for the linear read, including a bound in the actual circle law.** The other natural approximation linearizes the flow *and* replaces the fine curvature by its Lie-algebra component. It predicts loss tending to zero at fixed $r$. This estimate uses the four separate boxes in the question. Using a single periodic heat flow for all four edges would change its current near the free faces.

Use real lattice cochains with counting inner product. Write $d_j$ for coboundary and $\Delta_j=d_{j-1}d_{j-1}^*+d_j^*d_j$. Let $\Sigma$ be the oriented filling of the $s\times s$ square and $j_e$ its four oriented straight side currents. Their sum is $d_1^*\Sigma$. In each free box $B_e$ the linearized link equation is $\dot A=-d_{1,B_e}^*d_{1,B_e}A$. For $t=s^2/8$ its four measured phases sum to $\langle K_s,d_1 A(0)\rangle$, with

$$
 K_s=e^{-t\Delta_2}\Sigma+
 \sum_e\int_0^t
 \left(e^{-u\Delta_2}d_1j_e-i_{B_e}e^{-u\Delta_{2,B_e}}d_{1,B_e}j_e\right)du ,
 \qquad \|K_s\|_2^2\le C_{d,v}s^{4-d}.                              \tag{13a}
$$

Here $i_B$ extends by zero and unsubscripted operators are periodic. To check the identity, integrate the differential equation for the side current in each box. Its time derivative is $-d_1^* e^{-u\Delta_2}d_1j_e$ with that box's operators, since $d_2d_1=0$. Extension commutes with the chain boundary $d_1^*$. For the four global currents the divergence terms cancel since their sum bounds $\Sigma$. Their sum at time $t$ is $d_1^*e^{-t\Delta_2}\Sigma$. Subtracting the two current evolutions proves the formula.

Here are details for the norm bound. The infinite lattice heat kernel has bound
$C_N(1+u)^{-d/2}(1+|z|/\sqrt{1+u})^{-N}$. One lattice difference gains $(1+u)^{-1/2}$. In Fourier variables the kernel has multiplier $e^{-4u\sum_i\sin^2(k_i/2)}$. A difference inserts $e^{ik_j}-1$. Integrating by parts $N$ times in a coordinate of largest $|z_i|$ gives the stated tail. For $u\ge1$, the $L^1$ norm of $N$ multiplier derivatives is at most $C_N u^{(N-d)/2}$, or $C_N u^{(N-d-1)/2}$ with the difference. Indeed $4\sum\sin^2(k_i/2)\ge c|k|^2$ on the Fourier cube, its first derivatives are $O(|k|)$, and higher derivatives are bounded. The product rule and $q=\sqrt{u}\,k$ give those powers, including when a derivative hits the difference symbol. For $u\le1$ the derivative norms are bounded directly.

Periodize this kernel on the torus. On a rectangular free complex each $\Delta_2$ component is the sum of path Laplacians in the $d$ axes. This follows from the tensor product incidence matrices, whose mixed terms cancel. In a face direction the edge Laplacian has zero ghost values. In the other axes the vertex Laplacian repeats its endpoint value. Odd or even reflection in each axis therefore gives its free heat kernel by images, as is checked in the two endpoint difference equations and the initial delta. Each link of an interior side contributes pairs of opposite adjacent face sources to $d_1j_e$. The images of each pair have the same reflection sign and remain adjacent. In the kernel difference in (13a) the direct sources cancel inside $B_e$. Each reflected source lies at least $s-1$ from every observation point in the box. The nontrivial periodic copies obey the same bound. Outside the box the periodic side is likewise at least $s-1$ away. The periods and image spacings are bounded below by a constant times $s$. Summing the difference estimate over the images and the $s$ source links bounds the integrand pointwise by

$$
 C_N s(1+u)^{-(d+1)/2}(1+s/\sqrt{1+u})^{-N}.
$$

Use the infinite-lattice bound with exponent $N+d+2$ before summing. Integration to $s^2/8$ gives $C_ds^{2-d}$ for $N>d+1$. The first term in (13a) has this bound from $s^2$ faces and a kernel bounded by $C_ds^{-d}$. There are $O_{d,v}(s^d)$ faces on each torus. Squaring and summing proves (13a). For free Maxwell curvature, the precision $\beta d_1^*d_1$ on the complement of its kernel makes the variance $\|\operatorname{proj}_{\mathrm{im}\,d_1}K_s\|^2/\beta$. The periodic free curvature projection is also the one in the Sussman–Alpoge outline. [Free curvature symbol](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L1733)

For **compact Wilson U(1)** put $X_s=\sum_p K_s(p)\sin\theta_p$ using the true twist on each face. Then, in the neutral mixture itself,

$$
       \mathbb E X_s^2\le \beta_K^{-1}\|K_s\|_2^2.                    \tag{13b}
$$

Add arbitrary deterministic face phases $\varphi_p$ to the Wilson weight. The absolutely convergent character expansion has coefficients $I_{|n_p|}(\beta_K)\ge0$. Link Haar integration selects integer closed surfaces. The half-turn average retains only those with even pairing with the cut sheets. Each surviving term acquires the phase $e^{i\sum n_p\varphi_p}$. Thus the real partition function is at most its value at zero source. Differentiate twice there along $\varphi=t K_s$. This gives $\beta_K^2\mathbb E X_s^2\le\beta_K\sum_p K_s(p)^2\mathbb E\cos\theta_p$, which proves (13b).

For **SU(2)** the direct linear colour read places each $\operatorname{Im}U_p$ at its lower corner. Vectors based at distinct sites have zero expected dot product. Averaging a gauge at the first vertex rotates its vector to mean zero while leaving the other fixed. There are at most $\binom d2$ faces per basepoint, and $\mathbb E|\operatorname{Im}U_p|^2\le 2\mathbb E a_p\le C_d/\beta_K$ by Jensen in (4) for one face. Thus $X_s=\sum K_s(p)\operatorname{Im}U_p$ satisfies (13b) with $C_d$ multiplying its right side. Use $\cos|X_s|$ averaged over vertex gauges for an invariant scalar probe. In 5D the bound gains an additional $s^{-1}$ by (13a). Parallel transport of the colour vectors to a common root would remove the independent-gauge cancellation. This estimate gives no such transported bound.

In all three actual laws the mean loss of the stated sine or gauge-averaged colour probe is at most $C_{d,v}s^{4-d}/(2\beta_K)$, by $1-\cos z\le z^2/2$. A calibrating nonlinear Wilson square must differ from this probe in mean absolute trace by at least $1/4-o(1)$. Equations (13) and (13a–b) give two fixed-scale obstructions with different endpoint predictions. Neither estimates the missing nonlinear contribution by a small number.

## What decides the upper test

**PROVED, a necessary Wilson measurement.** Put $\mu_{\partial,t}=\mathbb E_t c(W_{\partial x})$ on the larger spatial box. In (9) the sum of the two class means is $(1-Q\mu_{\partial,t})/2$, for *every* widening. Since $s_0=\min_i s_i=1/4$, (10) gives

$$
 A(2v)\ge {V' Q\over4}|\mu_{\partial,2v}-\mu_{\partial,4v}|.
 \qquad
 A(2v)\le h/8\ \Longrightarrow\
 |\mu_{\partial,2v}-\mu_{\partial,4v}|\le {h\over 2QV'} .             \tag{14}
$$

The observable here is the eight-link perimeter on mesh $r$. The calibration measures a four-link plaquette on that mesh. Even perfect knowledge of the latter mean is insufficient to evaluate (14). In 4D $V'=16V$, for either group. In 5D $V'=32V$. A further signed quantity needed to reconstruct both contrasts is $\Delta\mathbb E[C^{\rm ph}F]$. Equation (11) bounds the error of this replacement for $C^+$. In particular, if the right side of (14) is exceeded on an actual larger box, that instance of the absolute upper test fails regardless of how the chimney is marked.

For the eight-link perimeter, the proof of (13) starts with $8s$ occurrences. The same collinear side still supplies $s$ independent pivots. Increasing $D_d$ once gives the same exponential bound. In (13a) the filling has $4s^2$ faces and there are eight side currents, so its bound also holds with a larger fixed constant. Thus the two-period difference of the Taylor read tends to zero exponentially in $s/(1+k_f\beta_K)$, and the two-period difference of the sine or direct colour probe is $O_{d,v}(s^{4-d}/\beta_K)$. At fixed $V'$ a violation via (14) must survive in the signed remainder after either subtraction. Positivity of each separate one-period loss gives no sign for that remainder.

**PROVED counterexample to an inference from (3), (7) and the plaquette interval.** The following comparison uses actual values of the nonlinear measurement map on fine fields. It shows that those inputs allow *both* verdicts on the absolute upper test, even with detection and a common positive two-state transfer for the period weights. The weights in this construction are prescribed comparison weights. Testing (4) of row 1779 on the Wilson trajectory still requires its Wilson weights.

Fix $r=6,\ v=12,\ j=6$ so that both physical mesh tests are present. For either group work in a circle subgroup. Choose fixed angles $\Theta_{\mu\nu}$ in multiples of $\pi/6$. Put $\theta_0=\arccos(1-g/(d\beta_K))$ at late $K$. Choose the integer $l_{\mu\nu,K}$ closest to $(s^2\theta_0-\Theta_{\mu\nu})/(2\pi)$. Give each positive $\mu\nu$ fine face the constant angle

$$
 \theta_{\mu\nu}=(2\pi l_{\mu\nu,K}+\Theta_{\mu\nu})/s^2 .
$$

Such fields exist on all four periodic grids. Indeed $n_\mu n_\nu\theta_{\mu\nu}\in2\pi\mathbb Z$, since $n_i/s$ is a multiple of 24. For one plane use the $\nu$-link phase $e^{i\theta x_\mu}$ and the seam factor $e^{-i\theta n_\mu x_\nu}$ on the last $\mu$-link. The corner square has the same flux by that integer condition. Multiply these commuting constructions for the different planes. Every face separately has $\beta_K a_p=g/d+O(\sqrt{\beta_K}/s^2+\beta_K/s^4)$. This is inside (3)'s retained band for every patch, deterministically. Every bare bottom has positive trace at late $K$.

Apply row 1784's midpoint reflection in each edge's own free box. Choose a gauge centred at the path midpoint with the linear potential for constant curvature. Inversion preserves this field and reverses the path. The flow respects inversion. The path product starts at $I$ and must remain a self-inverse group element, so it stays at $I$ in that gauge. Undo the gauge. Each measured edge then equals its initial transport, at the exact time $s^2/8$. The elementary mesh-$r$ angles are exactly $\Theta_{\mu\nu}$ modulo $2\pi$. Curvature is also constant on the half mesh, so the simultaneous bottom and top tests fail there. Taking all $\Theta=0$ or all $\Theta=\pi$ gives unmarked losses zero or two with indistinguishable orientation means at the precision of (3). In particular (3) cannot calibrate the specified flow by a pointwise estimate on its retained fields.

For the period comparison use two such fields and average each over spatial axis permutations. In field $B$ use $\pi/3$ in every spatial plane and zero in time planes. Its unmarked spatial loss is $1/2$, all outer staple sums have real projection at least $(2d-3)/2$, and no chimney passes. Thus $b_{1,B}=0$. In field $E$ take $\Theta_{12}=0$, $\Theta_{13}=\Theta_{23}=2\pi/3$, and $\Theta_{i\lambda}=\pi/2$ for $i=1,2,\ \lambda\ge4$, with other entries zero and antisymmetric completion. On the original 12 square the outer sums divided by the direct link are $1+2\cos(2\pi/3)+\sum_{\lambda\ge4}2\cos(\pi/2)=0$. There $W=I$. After the permutation average $b_{1,E}\ge a_*:=q_-/\binom{d-1}{2}$.

Use the same positive diagonal transfer with entries $1,x^{1/v}$ at both spatial sizes. Its thermal probability of $E$ is $p(y)=y/(1+y)$ at $y=x,x^2,x^4$, respectively. The permutation average can be realized by equal multiplicities of the states. For $0<x\le1/8$ every spatial plaquette mean loss lies between $(1-p)/2$ and $(1-p)/2+2p$. All four calibrate. In particular the exact nonlinear map and the calibration coexist in the comparison.

* Take $x=1/8$. The larger-box probability difference is $1/65-1/4097>1/100$. By (10), $A(2v)>V'a_*/100>h/8$. The smaller-box change $1/9-1/65$ gives detection.
* Take $x=1/V$. Now $p(x)-p(x^2)\ge x/4$, so $|H_1(v)|\ge a_*/4>2^{-6}h$. At the larger size $p(x^2)-p(x^4)\le x^2$. Each class contrast is at most $q_+x^2$. Hence $A(2v)<4\,2^d/V$, below both $h/8$ and $A(v)/2$. For these comparisons $V\ge2^{39}$ and $1/4<h<1/2$, from $y/(1+y)\le\log(1+y)\le y$ at $y=168/457$.

Both constructions use constants chosen before $K$. The same computations apply on the circle and in 5D SU(2), including the spatial permutation count. They reject a deduction from the listed fine-energy, calibration and one-cell data. They give no rejection of (4) for the interacting neutral law. In that law a marginal on the retained boundary data must be integrated against the actual common conditional read. The two-state weights do not do this.

## Ladder update

| S1 question | Result at the pin |
|---|---|
| (a) Boundary faces | **PROVED by hand.** Equations (1)–(3) give (14a) on the $12s$-cube for both signs of the tilt, both periods, and both spatial sizes. In particular the normalized fine boundary energy of (14b) has mean tending to $1/2$. |
| (b) Physical calibration | **GUESSED.** At every fixed admissible $r$, (13) rules out the indicated flow-time truncations as accurate calibrations. Equations (13a–b) rule out the specified linear curvature approximation. The actual four means and existence of a common calibrated mesh remain open. |
| (c) Coverage and price | **PROVED by hand.** The mark (6) covers WELL and the printed chimney at its measured resolution. Equations (9)–(12) give its one-cell bounds. All literal bare chimney placements together change each physical-size absolute cost by $o(1)$. The period cost of the physical chimney tests remains in $C^{\rm ph}$. |
| (d) Dyadic upper tests | **GUESSED for Wilson.** Equation (14) gives a quantitative rejection threshold. The comparison fields meet the energy and plaquette tests and give opposite upper-test verdicts. The remaining Wilson measurements are the signed perimeter and marked means at fixed physical sizes. Neither upper inequality has a proved Wilson verdict. |

**ARGUED disposition.** Keep S1 open. One can charge the literal bare-chimney correction to any fixed positive slack in the $h/8$ allowance at sufficiently late cutoffs. Check 1790's Lipschitz trace obstruction retains its method-specific scope. The U(1) and 5D estimates above give no group-selective gain for the thermal sign. At zero coupling row 1784 gives $H_i=0$ for a local read on the embedded patch. The same product Haar argument applies to (6). A neutral identity spectator still preserves every normalized one-cell moment. For the 3D compact circle comparison the exponent from the vertical collar is only $3B_3/4=3/4$, too small to pay a three-dimensional placement count on this trajectory. In (13a) the squared-current bound grows as $s$. The gapped Villain thermal sign requires its own law.

Codex wrote the new hand arguments. A separate reader has yet to check them. An isolated Python integer and rational check confirmed the distinct-face counts, the exponents in (8), the bottom-only exponents and the odds factors. The proofs use the displayed estimates. Earlier rows supply the cited kernel certificates. This research note grants no status.

RESULT: The boundary chessboard step holds and the wider mark covers both wells. Adding all bare chimney placements changes the one-cell cost by at most $O(s^{-7/11})$ in 4D and $O(s^{-4})$ in 5D at fixed physical size. The nonlinear Wilson plaquette calibration and both dyadic upper tests remain open.
