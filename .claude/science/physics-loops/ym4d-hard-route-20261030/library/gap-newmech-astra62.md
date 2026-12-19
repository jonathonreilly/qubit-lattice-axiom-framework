# Repo search

Row 2096. Research text at `28d1d486f`. The target-specific prior file was absent at this revision. The three criteria were saved before the run. The results below grant no status.

**CITED.** I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Terms included random spin or Fourier cutoff, electric two-core, electric circuit deletion, cycle rank with spin-network projector, singlet bypass, and shared link with singlet or triplet. The target-specific queries found no matching estimate. The only exact “Fourier ceiling” hit was PR 8136's clock-smoothing review, which uses $|\exp(ik)-1|\le|k|$. “Surface book” matched “plaquette bookkeeping” in the YM4 soft-route `HIST.md` on PRs 10114 and 10133, concerning a multiscale product. Neither supplies a cut estimate.

- `origin/main:docs/GAUGE_VACUUM_PLAQUETTE_WINDOW_INTERTWINER_BASIS_DISPLACEMENT_BOUNDED_NOTE_2026-06-12.md`, lines 81–96, gives two pairings with Gram entries $9,9,3$ and determinant $72$. It concerns a different color space. The `ROUTE_PORTFOLIO.md` in `.claude/science/physics-loops/gauge-plaquette-spatial-env-character-20260710/` lists spin-foam recoupling as a deferred calculation.
- `origin/main:research/mass-gap/library/prior/gap-fullread-1.md`, line 43, records Kazakov and Zheng's SU(2) identity $\operatorname{tr}U\operatorname{tr}V=\operatorname{tr}(UV)+\operatorname{tr}(UV^\dagger)$ and positive Wilson-line moment matrices. The fusion test uses the corresponding color algebra and computes the Wilson-weighted channel probabilities.

**CITED.** Rows 733, 1886 and 1892 give smooth-surface weights, cancellation across forest joins, and bounds on branched *plaquette* supports. Row 833, `library/gap-rtailsos-opus.md`, Corollary C5, gives the prefix-code bound $\sum_n N_2(n)5^{1-n}\le1$ for rooted degree-two sheets. Row 1650, `library/gap-k2-step-astra62.md`, (5)–(6), sews annuli at their boundary circles. I use the coding principle for spatial edge cycles and the disk sewing identity. Row 867, `library/gap-sep-opus.md`, Corollary QS-2, bounds the ratio to the all-zero event by $\prod_e d_j^2r_j(\beta)r_j(5\beta)^4$ when distinct endpoints from different selected edges are at distance at least two. Connected low-spin components fall outside that hypothesis.

Row 2017, `library/gap-crux-carbon3-check-a-astra62.md`, “Meaning of the band”, gives the wide-family endpoint $123/250$ and the restricted 12-square endpoint $1/2$. The frozen wall restrictions are rows 2074, 2076, 2082 and 2091. Rows 2080, 2090, 2092 and 2095 concern a cubic defect, a wall variation, a block influence certificate, and influence averaged over boundary fields. This row concerns representation labels on a reflection cut. I found no assignment for it in `library/open-registry.md` or `library/prior/repo-search-2026-11-08.md`.

**CITED.** The bare convention is that of Ethan Sussman and Levent Alpoge, with Claude and Codex, `YM4_sketch_500.tex` 238–271, 2197–2243, 2245–2257, 2315–2335 at the supplied revision `31a47c543775`. The source index is `library/sa-index/chunk-01.md`, `library/sa-index/chunk-02.md` and `library/sa-index/obligations.md`. The account explicitly leaves the mass gap out in `theorem_0_complete_account_raw_I.tex` 2705–2710. Balaban's papers supply the ultraviolet background described in `library/lit-balaban.md`.

## The three tests, fixed before the run

Use the free Wilson boxes $X_n\times[0,2h+1]$, with nearest-neighbor spatial graph $X_n=[0,n]^3\cap\mathbb Z^3$, integers $n\ge1$, $h\ge0$, and all plaquettes at $\beta=4/5$. Use half-trace in the action. Temporal gauge and reflection give the partition function, up to common scalar factors, as $\langle f_h,K f_h\rangle$. Here $f_0=M$ is the product of the spatial plaquette weights, $f_{h+1}=M K f_h$, and $K$ is the product of normalized one-link Wilson convolutions on the gauge-invariant slice. Each $f_h$ is positive. On spin $k/2$ the multiplier is $r_k=I_{k+1}(4/5)/I_1(4/5)$. Thus exact spin labels on the middle cut have nonnegative weights $\|\Pi_{\bf k}f_h\|_2^2\prod_e r_{k_e}$. The spatial dimension is $s=3$.

1. **Random Fourier ceilings (conditional bond bound). GUESSED.** Represent a one-link convolution by a random projection onto labels $0,\ldots,L$, with $\Pr(L\ge k)=r_k$. Tilt the independent ceilings by the squared norm of the projected $f_h$. For every choice of the other ceilings with positive weight, ask whether the conditional probability of $L_e\ge1$ is at most $99/[100(2s-1)]$. This would bound the total weight of paths of active bonds by a geometric series even after a partial reveal. Test the elementary spatial cube and one time step. Set ceiling one on the other three sides of a unit square and zero elsewhere. Reject if the lower bound exceeds $99/500$. For the controls test the untilted one-link floor against the corresponding path threshold.

2. **Singlet bypass at a shared link (fusion bound). GUESSED.** Fix two spatial squares with a shared edge. Condition the physical spins on their six outer edges to be fundamental and all remaining edges except the shared one to be zero. Ask whether the conditional probability of spin zero on the shared edge is at most $1/4$ on every such event of positive weight. This would price a move which joins the two faces and leaves only their outer rim. There are $2s-3$ further face choices at a specified edge of an entering face. A price of $1/4$ leaves a contracting single-move sum in three spatial dimensions. Interacting sequences would also need a conditional estimate with an occupied exterior. Test adjacent faces on the elementary spatial cube at one time step. Reject if the singlet fraction exceeds $1/4$. In the circle model the two opposite charges fuse to charge zero with certainty. In four spatial dimensions the proposed price gives $5/4$.

3. **Erase a whole electric component (component bound). GUESSED.** For a connected spatial edge set $H\ni e$, let $Z_+(H)$ keep every edge of $H$ in a nonzero spin and put spin zero on its edge boundary (all other edges meeting its vertices). Let $Z_0(H)$ set both $H$ and that boundary to zero. Keep the full Wilson convolution on every remaining edge, with the same two half-boxes. The named inequality is

   $$\sum_{H\ni e\ {\rm connected}} (101/100)^{|H|}\, Z_+(H)/Z_0(H)<1.\tag{E}$$

   It would give an exponentially small probability that $e$ lies in a large physical electric component on one cut, uniformly in the thickness of the two Wilson halves. Test **all** rooted components on the smallest box. Use gauge projection and exact upper bounds for their insertion kernels. Accept the small case only if a certified upper bound for the displayed sum is below one. An upper bound above one is inconclusive and calls for the actual weights. A certified lower bound at least one rejects (E). The intended counting test on long strings is $(2s-1)(101/100)r_1<1$. Check this price also for 4D U(1) and 5D SU(2). Their failure would limit this counting proof.

## First run

`ym4d-newmech/cut_tests.py` ran with exact fractions. The following decimal endpoints are rounded out. The elementary box is the full four-cube with 24 Wilson plaquettes. No fields were sampled.

| Test | Certified result on the elementary box | Decision |
|---|---:|---|
| Conditional ceiling | [0.218078557, 0.218078558], upper limit 0.198 | FAIL. Drop it. |
| Singlet bypass | [0.933114550, 0.933114551], upper limit 0.25 | FAIL. Drop it. |
| Whole-component erasure | The 123 connected rooted graphs of minimum degree two give a combined upper bound below 0.051528412, upper limit 1 | PASS on this box. The test bounds the full sum from above. |

The marked nonbacktracking price lies in [0.984099942, 0.984099943] for 4D SU(2), [1.377739919, 1.377739920] for 5D SU(2), and [1.873929951, 1.873929952] for 4D U(1). In the last two cases the supremum of $[(2s-1)zr_1]^m$ over cycle lengths is infinite, so the counting step in (3) gives no uniform bound. The decisions on the cube also have short hand certificates below.

## Why the first two tests fail

**PROVED (hand certificates).** Write $t=r_1$, $d_k=k+1$, and $\chi_k$ for the trace of spin $k/2$. Normalize the one-plaquette density $w$ to have Haar integral one. For $j\ge1$ set $R_j=I_j/I_{j-1}$ at $4/5$. The positive series in GL3 gives $R_j\le (2/5)/j$. Subtracting adjacent series gives $R_j=(4/5)/(2j+(4/5)R_{j+1})$. Thus $5/38<R_3<2/15$ and

$$
  19/100 < 15/77 < t < 38/195 <39/200.
$$

In particular $r_{k+1}/r_k\le 2/[5(k+2)]$, $r_k\le5^{-k}$ and $r_2<2/75$. The circle multiplier is $R_1=(4/5)/(2+(4/5)t)>1/3$. These estimates give the three string-price decisions by hand. For the ceiling test, fixing the other ceilings to zero leaves only the constant function even if the last edge is active. Its conditional activation probability then equals the untilted $r_1$. This already violates the proposed bond budget for the circle and in five dimensions.

On the spatial unit cube the six magnetic faces form a sphere. Haar sewing a disk of $j$ faces gives $w^{*j}$ on its boundary. To see the normalization, the integral over one shared edge sends $\chi_i(ax)\chi_j(x^{-1}b)$ to $\delta_{ij}\chi_i(ab)/d_i$. Merge faces along a dual tree. The edges left inside the disk can be fixed by vertex gauge changes along the complementary tree, with Haar Jacobian one. The coefficients of $w^{*j}$ are $d_k r_k^j$. Set $\epsilon_j=4/(5^j-4)$. Since $|\chi_k|\le d_k$ and $d_k^2\le4^k$ for $k\ge1$, $\|w^{*j}-1\|_\infty\le\epsilon_j$ for $j\ge1$ with $5^j>4$.

**Ceiling.** On the selected square only spin zero and the constant fundamental label around the cycle survive gauge projection. The fundamental unit vector is the trace of its loop holonomy. Write $a$ for the mean of this trace in the magnetic measure. The three prescribed ceilings on the square and the zero ceilings off it leave squared projection weights in ratio $1:a^2$ when the fourth ceiling is positive. Integrating the other five faces gives

$$
 a=\frac{\int\chi_1(g)w(g)w^{*5}(g)\,dg}{\int w(g)w^{*5}(g)\,dg},
 \qquad q_A=\frac{t(1+a^2)}{1+t a^2}.
$$

Here the zero state is present at every ceiling. The extra state is present for all $L_e\ge1$. This accounts for both terms of the denominator. In the joint expansion a physical spin can occupy only an active ceiling edge. Thus the proposed conditional bound would have controlled paths through the electric states on a cut. Since $\int \chi_1w=2t$, $\epsilon_5<1/500$ gives $a\ge(2t-2\epsilon_5)/(1+\epsilon_5)>3/8$. The expression for $q_A$ increases in $t$ and $a^2$. It exceeds $1387/6571>99/500$.

**Fusion.** Use face holonomies $U,V$ oriented so the outer rim has trace $c=\chi_1(UV)$. Put $b=\chi_1(U)\chi_1(V)$. Gauge fixing a tree of the two-face graph gives two independent Haar variables before the faces are inserted. The other four faces form a disk. Thus the unnormalized joint density on these variables is $F=w(U)w(V)w^{*4}(UV)$. Write $C=\int cF$, $D=\int bF$. The two physical unit vectors for the prescribed outer labels are $c$ and $(2b-c)/\sqrt3$. In fact $\|b\|=\|c\|=1$, and integrating the shared link in the product of the two face traces gives $c/2$. Two fundamental ends at each junction couple only to spin zero or spin one, each with multiplicity one. This proves both the normalization and completeness. The six common multipliers $t^6$ cancel. The singlet fraction is

$$
 q_B=\frac{C^2}{C^2+r_2(2D-C)^2/3}.
$$

The proposed $1/4$ is the fraction of the four color states in the singlet. The Wilson transfer weights that channel differently from the triplet. Under $w(U)w(V)$ alone the two integrals are $2t^2$ and $4t^2$. Adding the fourth convolution changes them by at most $2\epsilon_4$ and $4\epsilon_4$. Since $\epsilon_4<1/150$, we get $1/20<C<1/10$ and $|D|<1/5$. Therefore $9 C^2>9/400>(2/75)/4>r_2(2D-C)^2$, which proves $q_B>1/4$. Both conditioning events have positive probability.

**ARGUED (how to reproduce the tighter intervals).** The script keeps labels $0$ through $6$ in $w^{*j}$. The sup norm of its tail is at most $(4/5^j)^7/(1-4/5^j)$. For each Bessel series it keeps terms $0$ through $12$ and bounds its tail by the next term times $[1-(2/5)^2/(13(13+k))]^{-1}$ for order $k$. The fusion rule $\chi_1\chi_k=\chi_{k+1}+\chi_{k-1}$ omits the last summand at $k=0$. It gives the script's sums for $C,D$ by integrating the two Haar variables separately. All ratios divide by positive lower bounds. The printed intervals use only integer and rational operations.

## Proof attempt for (E)

**PROVED (erasing a component).** Let $m$ and $v$ be the edge and vertex counts of $H$. Let $g=m-v+1$ be its cycle rank. Fix a positive label $k_e$ on each edge of $H$. Write $D_{\bf k}(U,V)$ for the projection kernel on the gauge-invariant functions of $H$ with those exact labels. For any spanning tree $T$ of $H$,

$$
 |D_{\bf k}(U,V)|\le\prod_{a\in H\setminus T}(k_a+1)^2. \tag{1}
$$

Fix the tree links to the identity by successive vertex gauge transformations starting from a root. Haar invariance makes the remaining chord variables independent Haar variables in this change of integration coordinates. It gives an isometry on invariant functions. On a chord, left and right rotations preserve its specified representation space. The resulting functions thus belong to the tensor product of the specified chord spaces. This last assertion can also be seen by expanding in matrix entries on all edges and setting the tree matrices to the identity. On one chord the orthonormal entries are $\sqrt{d_k}\rho_k(u)_{ij}$. Their squared evaluations sum to $d_k^2$ by unitarity. A subspace can only reduce the squared norm of evaluation. Cauchy–Schwarz for the kernel at two evaluations proves (1).

To use (1), set every edge on the boundary of $H$ to label zero. Its kernel is the constant one. Average vertex gauges on $H$ in the two copies of the slice. Both half-box densities are invariant. All other nonconstant kernels outside $H$ have both endpoints outside it. The average on $H$ therefore gives exactly $D_{\bf k}$, multiplied by $\prod r_{k_a}$. In the denominator $Z_0(H)$ the kernel on $H$ is one. The exterior Wilson kernels and the two half-box densities are pointwise positive. Hence

$$
 \frac{Z_+(H)}{Z_0(H)}\le
 \sum_{{\bf k}\ {\rm admissible}}
       \prod_{a\in H}r_{k_a}\prod_{a\in H\setminus T}d_{k_a}^2 . \tag{2}
$$

All labels in (2) are positive. Admissibility requires a singlet at every vertex. A leaf therefore gives zero. Degree two forces the two labels to agree by Schur orthogonality. Absolute convergence follows from the factorial one-link tail at finite $m$. The vacuum term $(\int f_h)^2$ makes every $Z_0(H)$ strictly positive.

**PROVED (the whole elementary spatial cube).** Put $z=101/100$. A tree edge with its area mark costs at most $B=z\sum_{k\ge1}r_k<1/4$. A chord costs at most $J=z\sum_{k\ge1}d_k^2r_k<6/5$. For the first sum use $r_1<1/5$ and successive ratios at most $2/15$. For the second use first term at most $4/5$ and successive ratios at most $3/10$. Counting every positive label separately in (2) bounds the cost of a graph by $B^{v-1}J^{m-v+1}$.

Here is a hand check on the full sum. On four vertices there are just two squares through the fixed edge. A five-vertex support of minimum degree two would contain $K_{2,3}$, whereas two same-parity cube vertices share at most two neighbors. For six vertices there are at most $\binom64=15$ choices in addition to the fixed ends. The induced graph has at most seven edges, since two deleted vertices remove at least five. At least six edges are needed, leaving at most eight choices per vertex set. For seven vertices there are six choices, each with nine available edges and at least seven required. This gives at most $6(1+9+36)=276$ graphs. On all eight vertices the fixed root edge leaves at most $2^{11}$ choices. With $\bar B=1/4$, $\bar J=6/5$ the entire sum is bounded by

$$
 2\bar B^3\bar J+120\bar B^5\bar J^2
       +276\bar B^6\bar J^3+2048\bar B^7\bar J^5< 65/100 .
$$

The four terms are less than $4/100,17/100,12/100,32/100$. The script enumerates the connected supports of minimum degree two and uses the unrounded bounds on $B,J$, which explains the smaller bound in the table. Both arguments apply for **every** $h$ on this spatial cube. In particular they cover the finite family with time lengths $1,3,5$, with every spatial and temporal plaquette present.

**PROVED (uniform part of (E)).** On every $X_n$ and for every $h$, the terms with

$$
                 10000(g-1)\le m
$$

have total marked charge **less than $761/1000$** at each root edge. This includes every simple cycle, with all spins, and permits an unbounded number of branch vertices. Here is the proof.

*One cycle.* A connected graph of minimum degree two and $g=1$ is a simple cycle. Its spin is constant. Orient the root edge once. After that edge, each next edge has at most five choices. The code for a simple cycle ends on its first return to the starting vertex. Distinct codes are prefix-free. Giving each further choice weight $1/5$ thus gives $\sum_H5^{1-m}\le1$, even at a free boundary. Each cycle has $m\ge4$. Its single chord and (2) bound the sum by

$$
 \frac15\sum_{k\ge1} d_k^2(5z r_k)^4 < \frac{19}{25}. \tag{3}
$$

Indeed $\rho=5zt<197/200$. Ratios of successive summands are at most $(9/4)(2/15)^4<1/1000$. The first term including the prefactor is $4\rho^4/5$. Since $(197/200)^2<971/1000$, the geometric sum is below $19/25$.

*Additional cycles.* Let $g\ge2$. Suppress degree-two vertices to form chains between branch vertices. This permits chains that return to the same vertex and parallel chains. If there are $b$ branch vertices, then $\sum(\deg-2)=2(g-1)$ gives $b\le 2(g-1)$. There are $b+g-1\le3(g-1)$ chains. Take a spanning tree of the suppressed graph. Lift it to a spanning tree of $H$ by cutting one edge from each chain outside that tree. All labels on a chain of length $\ell$ agree. Its tree price divided by $t^\ell$ is at most $15/13$. A chain containing one cut has price at most $(40/7)t^\ell$ before the mark. These follow from the same two successive-ratio bounds used on the cube. Both prefactors are less than six. Thus one graph costs at most $(zt)^m6^{3(g-1)}$.

It remains to count the graphs at fixed $m,g,e$. List the vertices in a deterministic discovery order, starting with the two ends of $e$. At each vertex the decoder knows at least one occupied edge. Given the final degree and the already discovered incident edges, it knows exactly how many edges to add. Specify each new edge by one of at most five directions other than one fixed known edge. Keep a fixed order on directions, pending vertices and the two root ends. There are $m-1$ new edges over the whole decoding. The degree list has $v$ entries of the form $2+j$, with total excess $2(g-1)$. For $0<x<1$, the number of these lists is at most $x^{-2(g-1)}(1-x)^{-v}$ by the geometric series. Thus the charge for these $m,g$ is at most

$$
   \frac{\rho^m}{5}(1-x)^{-v}
      (216/x^2)^{g-1}. \tag{4}
$$

Set $x=1/1000$. The binomial terms through degree two give $(1003/1000)^{250}>2$. Hence $(1003/1000)^{10000}>2^{40}>216000000$. For $10000(g-1)\le m$ and $v\le m$, (4) is at most $(99/100)^m/5$, since $(197/200)(1003/999)<99/100$. Here $m\ge10000$ and at most $m$ values of $g$ occur. The remaining charge is at most

$$
 \frac15\sum_{m\ge10000}m(99/100)^m
 < \frac{1010000}{5\cdot 2^{100}} < \frac1{1000}.
$$

The derivative of the geometric series gives the first bound since $(100/99)^{100}>2$. Adding (3) proves the claimed $761/1000$.

## What reaches the reflected correlator, and where the proof stops

**PROVED (one cut of the actual correlator).** Take a bounded gauge-invariant insertion $F$ on the left half-box, including a centered plaquette observable. Let $f_{h,F}$ be the half-box integral with this insertion. The positive Wilson density gives $|f_{h,F}|\le\|F\|_\infty f_h$. Let $P_{e,L}$ project onto middle-cut labels for which the occupied component through $e$ has at least $L$ edges and $10000(g-1)\le m$. For $L\ge1$,

$$
 0\le\frac{\langle f_{h,F}, K P_{e,L}f_{h,F}\rangle}
                {\langle f_h,K f_h\rangle}
 <\frac{761}{1000}(100/101)^L\|F\|_\infty^2
 \qquad(F\ne0). \tag{5}
$$

For each $H$ in this event, use (1) inside the numerator with its two marked half-boxes. After taking absolute values, the positive exterior integral is at most $\|F\|_\infty^2 Z_0(H)$. Also $Z_0(H)\le\langle f_h,Kf_h\rangle$ by the nonnegative spin weights. The component events through the same edge are disjoint. Sum (2) with the size mark and remove $z^L$. Positivity on the left of (5) follows because $K$ and the orthogonal spin projections commute. When $F=0$ both sides are zero. With $F=1$ this also bounds the probability of the cut event.

Equation (5) bounds the error from omitting these electric states at one cut of a reflected scalar correlation. ExpClusters requires exponential decay in the **time separation** at the selected infinite-volume cutoffs. See `lean/gapchain/GapChain/Stage0.lean`, lines 225–231. The decay variable in (5) is the **size of a spatial component**. Passing between them would require control of successive cuts, including small components, and a volume and cutoff limit. All bounds here concern a fixed bare coupling and free boxes.

**GUESSED (first missing estimate at $4/5$).** The erasure proof would close (E) with a bound of $239/1000$ on the *marked sum* of insertion ratios for $10000(g-1)>m$, uniformly in $n,h,e$. Its unresolved step is to control the joint spin contractions at the branch vertices while summing over their geometries. Inequality (2) kept the exact label constraint along degree-two chains. Equation (4) discarded the vertex couplings where chains meet. For example, the shared-edge triplet in the fusion test occupies all seven edges and gives $g=2$. The singlet occupies just the six-edge rim. Before inserting $x$, the degree-list majorant at $(m,g)=(7,2)$ is $21\cdot216\,\rho^7/5>500$. This exhibits the loss in that estimate. Two-by-$k$ vertex ladders of squares have $3(k-1)+1$ edges and cycle rank $k-1$, so the unresolved class has unbounded size.

**Verification.** `ym4d-newmech/cut_tests.py` reproduces `ym4d-newmech/small-box-results.txt` using the Python standard library. The runs took less than a second with one BLAS thread. The first run completed after the sandbox denied the priority change requested by `nice`. `ym4d-newmech/CutArithmetic.lean` is an Init-only, Lean 4.36.0 replay file for the four named groups of integer comparisons. The intended trusted base is the ordinary Lean kernel with `decide`. The compiler was unavailable here, so local kernel verification is pending. The cube test and all proof decisions above have hand arguments independent of the printed decimal intervals and the enumerated count of 123.

**Yardstick.** The wide-family strong endpoint is $123/250=0.492$. The weak endpoint is existential above $2^{2800}$. The new bound (5) controls the stated subset of the reflected Wilson correlator at $4/5$. The full fixed-coupling decay estimate and the Clay mass gap remain open.

RESULT: At $\beta=4/5$ the conditional ceiling bound and singlet bypass bound are refuted. Whole-component inequality (E) is proved on the elementary spatial cube for every time thickness and on every stated box for $10000(g-1)\le m$. The unrestricted (E) survived its falsifier and remains unproved at the sum over components with $10000(g-1)>m$.
