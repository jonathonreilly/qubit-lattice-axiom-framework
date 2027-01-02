# Repo search

Row 2102. Research text at `78b410a3d`. Paths below use the lane root unless they name a source on another ref.

**CITED.** I searched Markdown and TeX on `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Searches for whole electric components, nonzero labels connecting supports, two-cut erasure, conditional component estimates and per-strand prices returned no matching estimate. A broader search for electric support and the local-block witness found these results.

- `origin/main:docs/SIGNED_FOREST_FIXED_ORDER_REMAINDERS_AND_RESTRICTED_LOOP_SUMS_BOUNDED_THEOREM_NOTE_2026-09-15.md`, 1544–1557, bounds the pairing of a conserved integer current of mass $m$ by $C_f\min(am,a^2m^2)$. The Wilson cut uses SU(2) representations.
- `pr/10114:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_LOCAL_BLOCK_ASTRA.md`, (5)–(11), gives $K_B W_C=r_f^{|C|}W_C$ for a simple fundamental loop. It bounds the one-step centered plaquette correlation below by $e^{-68\beta}/[16(1+1/(4r_f^4))]$. Section 11 of `library/prior/repo-search-2026-11-08.md` points to this source on PRs 10114 and 10133. The conditional upper bound across cuts needs more. The row-specific prior note is absent. The registry has no matching assignment.
- `origin/main:docs/SU2_TWO_REGION_BOUNDARY_RESPONSE_BOUNDED_THEOREM_NOTE_2026-11-08.md`, (18)–(20), evaluates the shared-edge singlet term for two plaquettes conditional on the fine field. Row 1145, `library/gap-solve2-astra62.md`, (16), bounds a temporal holonomy matrix by $\exp[-T\sum_x(d_x-1)/(7(1+6\beta))]$ after fixing the spatial link variables. Both condition on fields. The present test fixes electric representation labels.
- Row 1351, `library/gap-blockstep4-astra62.md`, (25), gives the adjoint multiplier $r_2(4\beta)^2r_2(\beta)>1/35$ on a specified eliminated column for $2\le\beta\le7/3$. Its adjacent-time test fixes exterior link fields at a different coupling.
- Rows 2096 and 2099, `library/gap-newmech-astra62.md` and `library/gap-newmech-check-opus.md`, give the one-cut erasure ratio, disk sewing and the failed bond-ceiling test. Row 2097, `library/gap-ecut-rank-astra62.md`, gives the one-cut marked sum below $31/200$ by its author's argument. Row 2101 owns its check. Row 2098, `library/gap-ecut-time-astra62.md`, (3)–(4), isolates a neutral return in the periodic seed. Row 2100 owns that return.
- Ethan Sussman and Levent Alpoge, with Claude and Codex, give the Wilson action and the positive convolution multipliers in `YM4_sketch_500.tex`, 32530–32538 and 2197–2257. Lines 2315–2345 distinguish the positive transfer from the pointwise positivity required of an inserted kernel. Lines 32487–32490 leave the mass-gap estimate separate. The account lists the gap among the conclusions outside its theorem in `theorem_0_complete_account_raw_I.tex`, 2705–2711. The source revision supplied is `31a47c543775`. I used `library/sa-index/README.md`, chunks 02 and 30, and `obligations.md`. The search there for conditional electric components and their strand price had no hit. Balaban's regular-background estimates are recorded in `library/lit-balaban.md`, 17–35.

## Two-cut test fixed before the run

**GUESSED (claim under test).** Fix bare $\beta=4/5$ and the mark $z=101/100$. Use all Wilson plaquettes of the free box $X_1\times[0,2]$, with $X_1=\{0,1\}^3$. This is the first cubic spatial box with a cycle and the first time interval with two cuts. Let $H$ be the hexagon separating the three faces at one corner from the three at the opposite corner. Fix any one of its edges as root. On cut two fix representation degree $J=256$ on $H$ and zero elsewhere. Degree $k$ means spin $k/2$. The conditional estimate is uniform in these exact labels. Use the same loop on cut one.

Measure the probability $p$ of a charged component $H$ on cut one given the specified neighbor and the zero boundary of $H$ on cut one. This is the boundary already present in both weights of (E). No edge remains outside $H\cup\partial H$. Given the boundary, the only possibilities are the empty cut and one constant positive degree around $H$. Thus the contribution of $H$ to the proposed conditional (E) is exactly $z^6p/(1-p)$. Reject conditional (E) if a certified lower bound on $p$ exceeds $1/(1+z^6)$. An interval meeting both sides is inconclusive.

Also isolate degree one on $H$. Write $R_1$ for its weight divided by the empty weight, at the same fixed neighbor. There is exactly one unoriented strand of length six. Row 2097 would give $z^6R_1\le4u^6$. A lower bound above $4(9/50)^6$ kills every such price with $u\exp((2/3)S(9/50))<9/50$. A small value on this test would decide only this example. Check that the tested outcomes have positive weights. For the middle-cut convention of row 2097, check the same conditional comparison in the first odd-length free slab with neighboring cuts.

## First run

**ARGUED (integer interval replay).** The occupied probability lies in $[0.994182450,\,0.994182451]$. The required upper threshold lies in $[0.485078935,\,0.485078936]$. The degree-one term alone has $R_1\in[54.153670688,\,54.153670689]$. Its marked weight exceeds $57$. The single-walk budget $4(9/50)^6$ is less than $1/7000$. The program uses integer endpoints and analytic bounds for both infinite tails. The decision also has the short hand proof below. [Program](../ym4d-ecut-multicut/two_cut.py) and [run output](../ym4d-ecut-multicut/results.txt).

## Exact weights on two cuts

For other-cut data $\gamma$, the conditional estimate in the brief is
$$
 \sum_{A\ni e\ {\rm connected}} z^{|A|}
 \frac{Z_+(A\mid\gamma)}{Z_0(A\mid\gamma)}<1 .
$$
Both weights set the incident edge boundary of $A$ to zero. All other edges of the target cut keep their Wilson kernels. A single term can therefore decide the test.

**PROVED (hand argument).** Use normalized Haar measure. Write $w$ for the one-plaquette Wilson density of Haar mean one. Let $K$ be the product of the twelve temporal convolutions and $M$ the product of the six spatial plaquette densities on a slice. Common normalization factors cancel. For the SU(2) character $\chi_k$ of degree $k$, put
$$
r_k=I_{k+1}(4/5)/I_1(4/5),\qquad t=r_1,\qquad d_k=k+1 .
$$
Take the corners $000$ and $111$. The loop visits $100,110,010,011,001,101$, in that order. The unused edges are two disjoint three-edge stars centered at the two corners. Each unused edge meets the loop.

Let $g$ be the oriented loop holonomy and $\phi_k=\chi_k(g)$. A spin assignment supported on the loop must be constant there. At each loop vertex, the two edge representations must pair to a singlet. That singlet space has dimension one for equal degrees. Thus the invariant projector of this assignment is $|\phi_k\rangle\langle\phi_k|$. The six Haar links make $g$ Haar, so $\|\phi_k\|_2=1$. The transfer multiplier of the sector is $r_k^6$. The same formulas hold at $k=0$, where $\phi_0=1$.

The loop bounds a disk of three faces on each side of the cube. Sewing as in row 2096 gives $f=w*w*w$ on either boundary. In each cap, fix one spoke by the gauge at the corner. Integrate the other two shared links by character orthogonality. Each join of equal degrees gives $1/d_k$. The cap then has coefficient $a_k=d_k r_k^3$. The two caps share only the boundary. Reversal of its orientation leaves the characters unchanged. Thus, with all six Wilson faces present,
$$
m_l:=\langle 1,M\phi_l\rangle=\int\chi_l(g) f(g)^2\,dg
 =\sum_{p,q:\ |p-q|\le l\le p+q,\ p+q-l\ {\rm even}} a_p a_q .
$$
Indeed $\chi_p\chi_q=\chi_{|p-q|}+\chi_{|p-q|+2}+\cdots+\chi_{p+q}$, by multiplication of the diagonal weight strings. The same rule gives
$$
m_{k,J}:=\langle\phi_k,M\phi_J\rangle
 =\sum_{l=|J-k|,\ |J-k|+2,\ldots,J+k}m_l .
$$
All $m_l$ are positive, since the pair $(l,0)$ contributes. The bounds on $r_k$ below give absolute convergence.

In temporal gauge the three-slice integral is $\langle M,K M K M\rangle$, with the middle $M$ acting by multiplication. Insert the two rank-one projectors. The weight with degrees $k,J$ is
$$
W_{k,J}=r_k^6 r_J^6\,m_k m_{k,J} m_J .
$$
In particular $W_{0,J}=r_J^6 m_0 m_J^2>0$. The tested conditioning event has positive weight. All its possible outcomes have the positive weights displayed here. Normalizing them gives the exact probability
$$
 p=\frac{\sum_{k\ge1} W_{k,J}}{W_{0,J}+\sum_{k\ge1}W_{k,J}},
 \qquad
 R_1=\frac{W_{1,J}}{W_{0,J}}
    =t^6\frac{m_1}{m_0}\frac{m_{J-1}+m_{J+1}}{m_J}.                 \tag{1}
$$
In (E) conditioned on the other cut alone, the other cut's total weight cancels between $Z_+(H)$ and $Z_0(H)$. Their ratio is exactly $p/(1-p)$. Thus any positive joint law with these Wilson insertion weights must give the tested conditional. The reflected box below also gives a positive conditional law on the entire target cut.

## Hand certificate and the failed price

**PROVED.** The positive Bessel series gives $I_j/I_{j-1}\le (2/5)/j$ at this coupling. The adjacent-order recurrence gives $t=2/(10+2 I_3/I_2)\ge15/77>3/16$. Hence $r_p\le5^{-p}$. Since $(p+1)^2\le4^p$,
$$
 m_0=\sum_{p\ge0}a_p^2\le\sum_{p\ge0}(4/5^6)^p<2,
 \qquad m_1\ge2a_1a_0=4t^3 .
$$

For even $J\ge2$ set $D=J/2$. A pair $(p,q)$ that contributes to $m_J$ has a larger entry $d=\max(p,q)\ge D$. Decrease that entry by one, choosing the first on a tie. The sum stays at least $J-1$ and has its parity. The absolute difference decreases by one if the entries differ. On a tie it becomes $1\le J-1$. The new pair thus contributes to $m_{J-1}$. Each image has at most two preimages. The price of restoring its larger entry satisfies
$$
 \frac{a_d}{a_{d-1}}
 =\frac{d+1}{d}\left(\frac{I_{d+1}}{I_d}\right)^3
 \le \frac{8}{125d(d+1)^2}.
$$
Summing positive terms gives $m_{J-1}/m_J\ge125D(D+1)^2/16$. At $J=256$ the lower bound is $16\,641\,000$. Substitution in (1), even with $(D+1)^2$ decreased to $D^2$, gives
$$
 R_1>2(3/16)^9(125/16)128^3
     =\frac{2\,460\,375}{262\,144}>9 .
$$
Every other allowed charged degree adds positive weight. Thus $p>9/10$, while $1/(1+z^6)<1/2$. One component already exceeds the full conditional (E) budget.

The term that changes is $m_{J-1}/m_J$ on the shared magnetic slice. With one cut, row 2097 averages a single representation matrix against a positive staple density on each side. Fixing the neighbor inserts a second matrix on a shared link. The product of the fundamental with degree $J$ contains degree $J-1$. Its six-edge contribution in (1) has positive sign. The small neighbor multiplier $r_J^6$ cancels in the odds.

There is one degree-one strand on this hexagon. Row 2097 gives its unbranched weight allowance $4u^6$. The actual marked weight $z^6R_1>9$ forces $u>(9/4)^{1/6}>1$. Row 2097 needs $u\exp((2/3)S(9/50))<9/50$ and uses $u=4/25$. The price fails even before summing any trees.

## Middle cut of a reflected free box

**PROVED.** Take $X_1\times[0,3]$. Fix degree $J$ on $H$ and zero off $H$ on both cuts next to the middle cut. This checks the middle-cut convention using only labels on other cuts. After removing the common factor $r_J^{12}m_J^2$, the two half-box vectors are both $v=M\phi_J$. A complete middle label $\mathbf k$ has weight $(\prod_e r_{k_e})\|\Pi_{\mathbf k}v\|^2$. The weights sum to $\langle v,Kv\rangle>0$. This gives a positive conditional law on the entire middle cut, including every exterior sector.

The empty weight is $m_J^2$. The ratio of the isolated fundamental hexagon to that empty weight is
$$
 R_{\rm mid}=t^6(m_{1,J}/m_J)^2 .
$$
Here $m_{1,J}/m_J\ge16\,641\,000>6^5$ and $t>1/6$. Hence $R_{\rm mid}>6^4>99$. Again this one term violates conditional (E). Even with **all** middle labels free, the probability of a nonempty middle cut is at least $R_{\rm mid}/(1+R_{\rm mid})>99/100$. Any nonempty component uses an edge of $H$, since the other edges form a forest. The union bound gives an edge of $H$ whose conditional occupation probability exceeds $99/600>31/200$. Cube symmetry gives the same bound on each of the six edges. More generally, the lower bound $125D(D+1)^2/16$ tends to infinity. With these two equal neighboring labels the probability that a middle component meets $H$ tends to one. This last comparison imposes no condition on the middle boundary.

## Replay and scope

**ARGUED (fine interval).** The program evaluates (1) with integer endpoints in units of $2^{-8192}$. It encloses each adjacent Bessel ratio by the decreasing recurrence $I_j/I_{j-1}=2/(5j+2I_{j+1}/I_j)$, starting with $[0,1]$ at order 326. It multiplies the ratios to get $r_k$. It includes cap degrees through $P=300$ and target degrees through $K_*=160$. Every fusion adds its product to each allowed degree of the same parity. The program sums these contributions before rounding out. For charge $A$ and empty weight $B$ it uses $A_{\rm lo}/(A_{\rm lo}+B_{\rm hi})$ and $A_{\rm hi}/(A_{\rm hi}+B_{\rm lo})$.

**PROVED (tail bounds by hand).** Put $b_j=(2/5)^j/(j+1)!$, so $r_j\le b_j$. For $s=3,6$ the ratio of successive $d_j^2 b_j^s$ is at most $4/5^s<1/2$. The omitted part of $f$ has sup norm at most $2(P+2)^2b_{P+1}^3$. Both $f$ and its truncation have sup norm below $\sum_{j\ge0}(4/125)^j<2$. Since $\int|\chi_l|\le1$ by Cauchy–Schwarz, the error in any $m_l$ is at most $8(P+2)^2 b_{P+1}^3$. The truncated fusion sum is a lower bound term by term. After canceling $r_J^6m_J$, the omitted target terms in the charge sum total at most $8(J+1)(K_*+2)^2b_{K_*+1}^6$. Indeed $m_k\le d_k m_0$, $m_{k,J}\le d_k d_J m_0$ and $m_0<2$. These estimates cover every omitted spin.

The one-thread Python replay took 2.16 seconds. The shell denied the first run's request for lower scheduling priority. Both runs completed. The Lean file supplies the cleared integer comparisons in the hand proof for replay with Lean 4.36.0. Its trusted base on replay is Init and the ordinary Lean kernel, using `decide`. This laptop had no available Lean executable or running local container engine. **Kernel replay is pending.** A kernel check of the fine decimal intervals is also open. The hand inequalities $p>9/10$ and $u>1$ decide the test independently. [Arithmetic replay](../ym4d-ecut-multicut/TwoCutBounds.lean)

**CITED (consumer).** The trace around $H$ gives a bounded local gauge-invariant observable on each end slice. The calculation tests the Wilson weights in (E) at fixed bare coupling. Its scope is free boxes and exact neighboring labels. The consumer `ExpClusters` in `lean/gapchain/GapChain/Stage0.lean`, 225–238, asks for decay in physical time along infinite-volume cutoff states. The two-cut conditional removes the small probability of the prescribed large label. It therefore gives no counterexample to an *unconditioned* $C\theta^T$ bound. The periodic Theorem S seed, a ceiling-only conditional estimate, and the Clay mass gap stay open. The recorded wide-family strong endpoint is $123/250$. This research text grants no status.

RESULT: KILLED by the stated rule at $\beta=4/5$. The exact-label conditional (E) is refuted on a free unit spatial cube. Its fundamental strand requires $u>1$ where the tree sum requires $u<9/50$. The unconditioned charged time-decay inequality remains unproved.
