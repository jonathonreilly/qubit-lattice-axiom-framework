# Repo search

Row 1806. Laptop Codex cross-provider research check of Fable 5.2 row 1801, assigned `gpt-6.2-astra/xhigh`, at checkout `1367128ec`. No status is granted. Line numbers without a path refer to `library/gap-su2-sheets-fable.md`.

- Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` in the supplied full repository, in Markdown and TeX. The search for `gap-su2-sheets`, mixed-board chessboards, every sign pattern of plaquette couplings, thin frustrated sheets, `19^19/20^20` and `CHIMNEY-WELL` returned no matches on those refs. The method search used “chessboard inequality”, “chessboard estimate”, “family chessboard”, “staggered coboundary” and “vortex free energy”.
- The direct supplier on main is `research/ym4d/library/lg1.md`, Lemmas 3–4, lines 89–146. The positive Wilson law has site- and bond-mirror positivity on split tori. For a family of slab factors, its mixed product is bounded by the product of its disseminated norms. Main's `ym4-assembly.md` cites the same result. In `research/mass-gap/library/gap-skeleton-max.md`, the centre flux is one prescribed topological twist. Neither result states the partition comparison for arbitrary sets of plaquettes. Other broad hits include the vacancy law, compact rotor, clock and staggered models. The November 8 prior-search digest concerns earlier obligations. The target-specific prior file is absent. The registry's H-TREE row concerns Balaban's anchored polymer sum with a decay reserve. SW-e concerns necessity of frustration. Neither owns this check.
- Sussman and Alpoge, with Claude and Codex, supply the crossing kernel and finite folding proof. See the outline index, chunk 03, rows for AM2–AM7 and the neighbouring hypotheses in `obligations.md`. The source at the supplied revision is `YM4_sketch_500.tex`, lines 2773–2942. CA-II, `8.7:lem-chessboard-torus`, lines 108696–108930, gives the Wilson half-algebra positivity for compact matrix groups, with arbitrary allowed mirror offsets. Part (b) states a single-factor estimate. Its proof contains the family inequality in one direction. Taking tile width one and integer or half-integer walls gives precisely the two site sets used here. Credit Osterwalder–Seiler for reflection positivity and Fröhlich–Israel–Lieb–Simon for chessboards. No new Balaban input enters the estimate.
- In this checkout, `gap-s1-opus.md` §§3.1–3.2 proves the run-length argument. Row 1734, `gap-largen-vort-fable.md` §§3.3–3.5, proves equality for centre coboundaries and the one-plaquette tail. Row 1794, `gap-su2-wells-fable.md` §§5–6, obtains power \(n\) within one orientation and \(n/6\) for a mixed set. Check 1800, `gap-su2-wells-fable-check-astra62.md`, verifies those scopes and distinguishes a periodic cap probability from an activity norm. The SU2 ladder assigns the mixed-set estimate and its constants to this check. The reduced target is a fixed set of distinct, link-connected fine plaquettes under the bare periodic law.

## Reflection and sign patterns

**RP-L and CBG, lines 100–118 — HOLDS, CITED for the crossing kernel and run-length lemma, PROVED for these boards.** All folds take expectation in the same positive, homogeneous Wilson law. At a link mirror each crossing factor has the form \(\exp(\beta u\cdot v)\), after transport by the crossing bonds. Its tensor-power expansion has positive coefficients. Simultaneous boundary gauge invariance turns the one-sided Haar average into an average of both Gram arguments separately, as in AM4. The two disjoint cuts multiply the two positive kernels. Interior weights multiply the test and its reflected test. At a site mirror the shared bonds are conditioned on once. Thus the closed cells may share bonds. In a link direction the cells stop at the layer before the cut and contain no crossing bond.

The sign changes in POS are positive **test factors** \(\exp(-a\,c_q)\) in that law. An arbitrary signed law need not even have mirror symmetry. For example, change just one interior plaquette coupling and leave its mirror unchanged. At zero coupling the first derivatives of the two mean traces then differ, since each has positive Haar variance and distinct plaquette traces have zero Haar covariance. Also the unaveraged negative crossing kernel evaluated at \(1,-1\) has diagonal \(e^{-\beta}\) and off-diagonal \(e^\beta\), hence a negative eigenvalue. This last test concerns the kernel before projection. RP-L claims no positivity for that kernel. The separately normalized signed law enters TE only after the last fold.

In CBG the mirror permutes the transported cell labels. In a site direction it sends \(t\) to \(2j-1-t\), in a link direction to \(2j+1-t\). The even translations and odd reflected copies in line 112 have the stated parities. Normalize each profile by its full-board norm. Reflection Cauchy–Schwarz makes both copies of a maximizing half-filling maximizers. Cutting at a run endpoint doubles the run or fills the circle. Subsequent directions preserve equality of the preceding columns. Constants have normalized value one. Add a positive constant and pass to zero for a vanishing norm. This gives exponent \(1/L^4\) for all even \(L\ge4\), including non-powers of two. No post-flip chessboard estimate is used.


**POS, lines 120–152 — HOLDS, PROVED.** Write \(P(T)\) for the parity classes of the faces of the unit 4-cube indexed by \(T\). A reflected face keeps its two transverse parities. Its four occurrences in the closed-cube board account for the factor \(1/4\). A lifted edge selects links by their three transverse parities. Of the two parallel links of any incident plaquette, precisely one has the required parity when the other two transverse coordinates match. Thus taking the coboundary commutes with the lift. Haar translation by the central sign identifies the partition functions of patterns differing by such a coboundary. P3 is ordinary cubical cohomology over \(\mathbb F_2\). The cube is contractible. Its eight 3-face parities have one relation since the dual incidence graph of the eight facets is connected. Rank seven gives kernel dimension seventeen.

1. For one orientation, use the one-face board and TW1 on its dissemination. The staggered link set is periodic on each even side. Its coboundary is exactly that full orientation. Reflections can reverse a plaquette and preserve its real trace.
2. In three active directions, every even face subset of the 3-cube is a coboundary. In fact the edge coboundaries join pairs of adjacent faces, and the face adjacency graph is connected. An odd set differs from a singleton by such a coboundary. Lift the edge flips in every slice identically. Both parallel links of a mixed plaquette then change together. The singleton is covered by step 1.
3. For faces transverse to \(\sigma\), apply CBG on the board with a link cut in \(\sigma\). Every selected face occurs twice. A profile of strength \(-\beta\) on each copy therefore gives \(-2\beta\). Disseminating either slice profile gives precisely the three-direction pattern of step 2. Half the cells have each slice parity.
4. For each selected face containing \(\sigma\), mark its bottom tangential edge. This changes precisely that vertical face among the vertical faces of the unit cube, together with some bottom faces. The lifted flip leaves \(Z\) invariant. Step 3 handles the residue.
5. For an arbitrary set of torus plaquettes, assign its local faces to every containing closed cube, each with strength \(-\beta/2\). There are four copies of each selected plaquette, before and after dissemination. Each disseminated partition ratio is at most one by step 4. CBG gives \(Z(\beta^\Gamma)/Z(\beta)\le1\). Equality holds for every coboundary; “lowers” means a non-strict inequality. The theorem's domain is the bare cubic torus of even side \(L\ge4\) with one common magnitude \(\beta\). The argument also permits rectangular even sides at least four. A two-site convention that identifies parallel bonds would require a different statement.

**T, lines 154–176 — HOLDS, PROVED.** On the event, \(-\sum_{\Gamma}c_q\ge(1-\delta)n\). Markov and POS give the full \(n\) for any set, including sets with holes or boundary. Jensen gives the stated common-\(\tau\) bound. Line 168 understates the consequence. For independent Bernoulli selectors with means \(\tau_p/(2\beta)\), convexity bounds the exponential at the mean by the mixture of POS exponentials. Thus every \(\tau_p\in[0,2\beta]\) is allowed. An odd cap-face count refers to the *whole realized* bad set on that cube. Declaring a prescribed subset bad leaves the other faces free. An open prescribed set alone does not specify a monopole. Upper bounds in T need no Bianchi penalty. Lines 170–176 are historical diagnostics. The five steps above supersede the enumeration.

**D-MON, CAP and E, lines 73–98 — HOLDS, PROVED.** Write \(z(x)=\int e^{xt}dH\), where \(t\) is one quaternion coordinate. Then \(z\ge1\), \(z'\ge0\) by symmetry, and \((\log D)'=1-\mathbb E_x t>0\). A chosen free link sees its tested staple of norm one and a remaining sum \(g\) of norm at most \(2d-3\). On the cap its numerator is at most \(e^{\beta(\delta+|g|-1)}\). Use \(z(\beta|f|)\ge z(\beta(|g|-1))\) for \(|g|\ge1\), and \(z\ge1\) otherwise. This proves CAP with \(D((2d-4)\beta)\). Each chosen direction meets on average \(2n/d\) marked plaquettes. For a maximizing direction, the lower transverse link is private **among remaining tests** in increasing level order. The tower property removes the indicator, leaving the original marginal of the other tests at every step. On a torus remove the least occupied level first, at most a \(1/L\) fraction. When \(n<L\) an empty level exists. Take the minimum of one and the cap bound before weakening an exponent. All counted pivots must be free. A plaquette fixed bad by the exterior would otherwise have conditional probability one. The half-power in lines 43 and 319 needs the no-wrap qualification in E(i).

**SWAP, CAP′ and TE, lines 178–196 — HOLDS, PROVED.** The exact density ratio on the event is \(Z(\beta^\Gamma)/Z(\beta)\) times \(e^{2\beta\sum_\Gamma c_q}\) inside the signed expectation. POS bounds the former, and the cap event bounds the latter. Under the signed probability law a free link has signed staple norm at most \(2(d-1)\). Its density is at most \(D(2(d-1)\beta)\). Apply the same ordered deletion. In 4D, \(m\ge(n/2)(1-1/L)\ge3n/8\). This proves the product of the energy and entropy factors, without an independence assumption.

**COUNT, lines 37–45 and 57–71 — HOLDS, PROVED.** Four links per plaquette, six incident plaquettes per link in 4D, and removal of the original face give degree at most \(4(6-1)=20\). For \(L\ge4\) all twenty neighbours are distinct. Connected means shared link. A fixed order on actual neighbours makes breadth-first search inject into rooted trees with twenty numbered child slots. A labelled path decodes by following the prescribed neighbours from the actual root, including across a periodic seam. With \(A=1/19\), \(y_{20}(1+A)^{20}=A\). Induction on the size truncation, then a monotone limit, includes the endpoint. The coefficient \(\binom{\Delta n}{n-1}/n\) and the looser \((e\Delta)^{n-1}\) bound also hold (use \(\log n!\ge\int_1^n\log t\,dt\)). The component bound follows configuration by configuration by taking its own connected set as one term.


## The fine sum and its constants

**PE and SHEET, lines 198–236 — HOLDS AFTER CORRECTION, PROVED for all five displayed choices.** Put \(Y=y_{20}\), \(a=\mathrm{cap}(\delta)\) and
\[
 W=e^{\kappa-2\beta(1-\delta)}\min(1,D(6\beta)a)^{3/8}.
\]
TE and COUNT give \(1/19\) whenever \(W\le Y\). The author checked \(\beta=2\) by a float and asserted it was worst on the whole interval. The following argument supplies the missing uniform step and hand comparisons.

With \(s=1-t\), Haar measure gives
\[
 D(x)^{-1}=\frac{2}{\pi x^{3/2}}\int_0^{2x}e^{-u}\sqrt{u}\sqrt{2-u/x}\,du .
\]
The integral increases with \(x\). Thus \(D(x_2)/D(x_1)\le (x_2/x_1)^{3/2}\) for \(0<x_1\le x_2\). The clipped entropy factor increases at most by \((\beta_2/\beta_1)^{9/16}\). At \(\delta=1/20,\ \beta_1\ge2\), its log increase is at most \(9(\beta_2-\beta_1)/32\). Energy decreases the log by \(19(\beta_2-\beta_1)/10\). The worst endpoint is two. The energy-only lines decrease directly in \(\beta\).

For explicit hand bounds, \(\sqrt{1-s/2}\ge1-s/2\) on \([0,2]\), with the linear lower bound negative past 2. The two gamma integrals then give
\[
 D(x)\le\frac{\sqrt{\pi/2}\,x^{3/2}}{1-3/(4x)}\quad (x>3/4),\qquad
 \mathrm{cap}(\delta)\le\frac{4\sqrt2}{3\pi}\delta^{3/2}.
\]
Using \(3.14<\pi<22/7\) gives \(D(12)<56\), \(D(32)<233\), and \(a(1/20)<7/1000\). At two, \(D(12)a<2/5\). The first ten terms of the exponential at \(37/10\) sum to more than 40. Hence
\[
 W<\frac1{40}(2/5)^{3/8}<\frac1{56}<Y .
\]
The middle inequality reduces to \(8\cdot7^8<125\cdot5^8\). For the last comparison, \(Y^{-1}=20(1+1/19)^{19}<20e<56\). For the other four choices the smallest value of \(2\beta(1-\delta)-\kappa\) is respectively \(3.986,\ 3.98,\ 3.98,\ 3.98\). Each exceeds \(-\log Y\). Indeed \(\log20<3\) by the first ten exponential terms. The cubic upper bound for \(\log(1+1/19)\) gives \(19\log(1+1/19)<0.975\). This proves all four comparisons. The more precise sufficient constant 3.9704 in line 231 also works, as the rational bounds below show. The activity is uniform in \(p,L\). The law fixes the lattice spacing and integrates the exterior.

**PE-E, lines 216–219 and 232 — HOLDS AFTER CORRECTION, PROVED.** The upper bounds below apply at eight, by D-MON. The coefficient in the cap bound is below \(601/1000\) (square using \(\pi>3.14\)). For the frozen box at \(\delta=10^{-4}\), use \(e^{8\delta}<1001/1000\), \(D(32)<233\) to get \(\epsilon_E<(12/1000)^2\). Since \(e^{2/5}<3/2\), \(W<18/1000<Y\). For a wrapping torus at \(\delta=2/10^5\), the same bounds and \(\sqrt{2/10^5}<448/10^5\) give \(\epsilon_E<126/10^7\). Now \(e^{1/4}<9/7\) and
\[
 (9/7)^8(126/10^7)^3<(4/213)^8,\qquad
 20^{20}\cdot4<213\cdot19^{19}.
\]
The last comparison gives \(4/213<Y\), as required. All small exponential upper comparisons here follow by summing through degree four and bounding the remainder by the degree-five term divided by \(1-x/6\). Line 217's printed upper bound 0.01852 is too small; the conclusion survives.

### Exact rational checks of the printed numbers

Each finite decimal endpoint below is a rational. The notation \((a,b)\) gives strict bounds. The enclosures check the reported precision and margins. The proof above uses elementary inequalities. No new Lean kernel run was made. Where a decimal endpoint depends on the interval calculation alone, its formal status under GOAL is **gap (computation specified, kernel check pending)**. Python, floating-point libraries and a compiled evaluator are outside the proof's trusted base. The interval calculation used `python3 -I` with integer and Fraction arithmetic.

For reproduction, the positive series for \(z(x)=2I_1(x)/x\) starts at 1. The ratio at step \(k\) is \(x^2/(4k(k+1))\). For \(I_0\) replace \(k(k+1)\) by \(k^2\). Sum through \(k=90\) and bound the omitted tail by the last term times \(r/(1-r)\), using the next ratio \(r\). For \(e^x,\ 0\le x\le64\), sum through degree 32 at \(x/64\), bound the tail by twice the next term and square six times. Take reciprocals for negative arguments. For the cap, integrate the degree-40 binomial series for \(\sqrt{1-s/2}\) against \((2\sqrt2/\pi)\sqrt{s}\,ds\) from \(0\) to \(\delta\). All terms beyond the constant are negative. Bound the remaining tail by a geometric series with ratio \(\delta/2\). On the circle use \(2\arcsin\sqrt{\delta/2}/\pi\) and the positive arcsine series through index 40 with the same geometric bound. Use Machin's identity \( \pi=16\arctan(1/5)-4\arctan(1/239)\) with 26 alternating terms and the first omitted term. Enclose roots by integer powers and rational bisection. Arithmetic bounds rounded outwards to multiples of \(10^{-32}\) suffice. Thresholds below are bracketed by comparisons at both endpoints of the increasing function \(W(\delta)\). No search over simulated fields enters these numbers.

| Quantity | Rational enclosure |
|---|---|
| \(Y,\ Y^{-1},\ -\log Y\) | \((.018867680126,.018867680127)\), \((53.000686,53.000687)\), \((3.97030486,3.97030487)\). Thus \(1/54<Y<1/53\). |
| \(D(8),D(12),D(16)\) | \((29.819037,29.819038)\), \((53.828894,53.828895)\), \((82.178034,82.178035)\) |
| \(D(24),D(32),D(48)\) | \((149.730224,149.730225)\), \((229.591646,229.591647)\), \((420.098107,420.098108)\) |
| \(\mathrm{cap}(1/20),\ e^{-3.8}\) | \((.00666000550507,.00666000550508)\), \((.0223707718,.0223707719)\). Replace .00668 in line 194. |
| \(\mathrm{cap}(10^{-4}),\ \mathrm{cap}(2\cdot10^{-5})\) | \((.00000060020187,.00000060020188)\), \((.00000005368433,.00000005368434)\) |
| Width where \(D(6\beta)\,\mathrm{cap}(\delta)=1\) at \(\beta=2,8\) | \((.09958281,.09958282)\), \((.02511842,.02511843)\) |
| Line 45, largest \(\delta+\kappa/4\) paid by energy at two | \((.0074237832,.0074237833)\). At \(1/200\) a positive \(\kappa\le.00969\) works in line 51. The choice \(\kappa=.1\) needs TE there if using the author's count. |
| Line 194, \(w=W e^{-\kappa}\) at \((2,1/20)\) | \((.0152270136,.0152270137)\) |
| PE-E (a), \(\epsilon_E,\ W\) | \((.00001232744639,.00001232744640)\), \((.018520428963,.018520428964)\). Headroom \(1-W/Y\) lies in \((.01840455,.01840456)\). |
| PE-E (b), \(\epsilon_E,\ W\) | \((.00013791162187,.00013791162188)\), \((.017519359548,.017519359549)\). Headroom \((.07146191,.07146192)\). |
| Superseded count in line 332 | \(8+20e\in(62.365636,62.365637)\). |

The threshold comparison is \(W/Y\le1\). Only the first row of this table uses entropy. The last three ratios are equal.

| Starting \(\beta\) | \(\delta,\kappa\) | \(W\) | \(W/Y\) | First sufficient \(\beta\) by energy alone for this line |
|---:|---|---|---|---|
| 2 | \(1/20,1/10\) | \((.0168284526,.0168284527)\) | \((.8919195436,.8919195437)\) | TE used at 2 |
| 2.27 | \(1/10,1/10\) | \((.0185738611,.0185738612)\) | \((.9844273936,.9844273937)\) | \((2.261280481,2.261280482)\) |
| 2.72 | \(1/4,1/10\) | \((.0186856393,.0186856394)\) | \((.9903517132,.9903517133)\) | \((2.713536577,2.713536578)\) |
| 4.08 | \(1/2,1/10\) | same | same | \((4.070304866,4.070304867)\) |
| 3.32 | \(1/4,1\) | same | same | \((3.313536577,3.313536578)\) |

All five margins survive. The “at least 1 percent” claim in lines 328 and 362 **FAILS**. The first margin is between \(10.8080\%\) and \(10.8081\%\). The last three are between \(0.9648\%\) and \(0.9649\%\).


### Fine and coarse widths, lines 208–215, 238–258 and 337–359

These are cutoffs of the **specified test** with \(\kappa=1/10\). Each interval encloses the largest width admitted by that test. “Pass” means that the author's printed decimal, taken literally, is below the true root.

| \(\beta\) | 4D fine cutoff | Printed width |
|---:|---:|---|
| 2 | (0.057952453585, 0.057952453586) | .058 fails |
| 2.1 | (0.070446489970, 0.070446489971) | .070 passes |
| 2.2 | (0.084223208488, 0.084223208489) | .084 passes |
| 2.27 | (0.103457077771, 0.103457077772) | .100 passes and understates the cutoff |
| 2.5 | (0.185939026616, 0.185939026617) | .186 fails |
| 3 | (0.321615855513, 0.321615855514) | .322 fails |
| 4 | (0.491211891635, 0.491211891636) | .491 passes |
| 5 | (0.592969513308, 0.592969513309) | .593 fails |
| 6 | (0.660807927756, 0.660807927757) | .661 fails |
| 8 | (0.745605945817, 0.745605945818) | .746 fails |

**Coarse union bound and (6.1), lines 238–252 — HOLDS. Its use as a \(1/8\) bound for face neighbours — HOLDS AFTER CORRECTION.** Base-point assignment gives \(6\cdot4^4=1536\) possible choices in each cell (\(6\cdot2^4=96\) at side two). The selected plaquettes are distinct. Independence is unnecessary. The two degrees are at most \(8\) and \(3^4-1=80\). Formula (6.1) itself gives \(1/7\) and \(1/79\). Only the second meets the consumer's \(1/8\). This matters even if the printed decimal is rounded down.

| \(\beta\) | Face cutoff | Printed face width | Corner cutoff | Printed corner width |
|---:|---:|---|---:|---|
| 2 | (0.000001030447, 0.000001030448) | \(10^{-6}\) passes | (0.000000015477, 0.000000015478) | \(1.5\cdot10^{-8}\) passes |
| 3 | (0.000024223252, 0.000024223253) | \(2.4\cdot10^{-5}\) passes | (0.000000363922, 0.000000363923) | \(3.6\cdot10^{-7}\) passes |
| 4 | (0.000632802751, 0.000632802752) | \(6.3\cdot10^{-4}\) passes | (0.000009588641, 0.000009588642) | \(9.6\cdot10^{-6}\) fails |
| 5 | (0.013992983575, 0.013992983576) | .014 fails | (0.000267884693, 0.000267884694) | .00027 fails |
| 5.5 | (0.049900163294, 0.049900163295) | .050 fails | (0.001409677952, 0.001409677953) | .0014 passes |
| 6 | (0.129075149686, 0.129075149687) | .129 passes | (0.006805323389, 0.006805323390) | .0068 passes |
| 7 | (0.253492985445, 0.253492985446) | .254 fails | (0.084808046948, 0.084808046949) | .085 fails |
| 8 | (0.346806362265, 0.346806362266) | .347 fails | (0.199207041079, 0.199207041080) | .199 passes |

Here \(y_8\in(.049086987972,.049086987973)\), \(y_8^{-1}\in(20.371997,20.371998)\), \(y_{80}\in(.004627444861,.004627444862)\), \(y_{80}^{-1}\in(216.101980,216.101981)\). The two logarithms \(\log(1536/y_\Delta)\) are in \((10.35109820,10.35109821)\) and \((12.71268734,12.71268735)\). For the original face criterion, widths .012, .014 and .05 first pass at \(\beta\) in \((4.942996561,4.942996562)\), \((5.000189063,5.000189064)\) and \((5.500578001,5.500578002)\). In particular .012 already passes at 4.95. Failing a sufficient upper bound cannot show that a physical cell is too expensive.

**A counting repair, PROVED.** Below the root of the search tree one edge leads to the parent. Reindex the remaining neighbours in their fixed order. Each nonroot vertex has at most \(\Delta-1\) child slots. If \(x(1+a)^{\Delta-1}\le a\), induction bounds each branch sum by \(a\) and the root sum by \(x(1+a)^\Delta\le a(1+a)\). At \(\Delta=8\) choose \(a=1/9\). Then \(x\le 9^6/10^7=.0531441\) suffices for a total at most \(10/81<1/8\). This covers all the face entries that passed the original criterion. It also pays the advertised widths .014 at 5, .05 at 5.5, .13 at 6 and .35 at 8. For those four pairs \(x=1536W\) lies respectively in \((.04910425,.04910426)\), \((.04914092,.04914093)\), \((.04963479,.04963480)\), \((.05166043,.05166044)\). The decimal comparisons use the rational procedure above. These are bounds on joint coarse-cell **probabilities**.

The same repair checks the interpretation of O1 in line 338. In 4D take \(a=1/20\). The upper bound on the fine sum is \(21/400<1/19\) as soon as \(W\le20^{18}/21^{19}\), which lies in \((.019786697850,.019786697851)\). At two its width cutoff lies in \((.061511637533,.061511637534)\). In particular **\(\delta_0=3/50\) works on the whole window** by hand. The preceding gamma bound gives \(D(12)<55.6\) by squaring. Use \(\sqrt{.06}<.245\), the Haar coefficient \(<.601\), and \(e^{3.66}>38.8\) by summing through degree thirteen. The required rational comparison is
\[
 (55.6\cdot.601\cdot.06\cdot.245)^3
 < (38.8\cdot20^{18}/21^{19})^8 .
\]
The same monotonicity proof applies since \(2(1-.06)>9/32\). Thus the literal .058 misses row 1801's test but even .060 meets its target. None of these widths is a physical upper limit.

**One-plaquette model in line 257 — HOLDS AFTER CORRECTION as a GUESSED scale only.** In the model actually printed, the normalized tail is
\[
 p_b(\delta)=\frac{2e^{-b}}{\pi z(b)}\int_0^\delta e^{bs}\sqrt{2s-s^2}\,ds .
\]
It decreases in \(b\) by monotone likelihood ratio. At \(b=2,5/2\), \(p_b(1/2)\) lies in \((.03103041,.03103042)\), \((.01755202,.01755203)\). Multiplication by 1536 gives \((47.6627,47.6628)\), \((26.9599,26.9600)\) marks. The coefficient of \(\delta^{3/2}\) varies from \((.051067412,.051067413)\) down to \((.024470532,.024470533)\). The widths at \(p_b=1/1536\) are respectively in \((.05259280,.05259281)\) and \((.08267541,.08267542)\). At \(p_b=y_8/1536\) they are in \((.00727902,.00727903)\) and \((.01182119,.01182120)\). For these four comparisons expand \(e^{bs}\) and \(\sqrt{1-s/2}\) each through degree 32 and integrate their product termwise. On \(0\le s\le\delta\le1/2\) the uniform error in the product is at most \(4(\delta/2)^{33}/(1-\delta/2)+2(b\delta)^{33}/33!\). The reported mean plaquette near \(1/2\) is a recollection. Neither the model density nor the mean count bounds the joint cell events in the 4D law from below. The inference of a ceiling for repair 7.3(4) **FAILS**.

## Circle and five dimensions

**Proposition U1 and the twins, lines 96, 149–152, 196, 260–275 and 342 — HOLDS AFTER CORRECTION.** The positive-coupling U(1) factor has absolutely summable Fourier coefficients \(I_n(b)\ge0\). Changing the sign gives \((-1)^n I_n(|b|)\). Integrating each free link enforces zero oriented incidence, so triangle inequality gives \(Z(b)\le Z(|b|)\) on any finite plaquette complex with *all* bond variables integrated. This proof is independent of folding and works with unequal magnitudes. Prescribed boundary holonomies can insert phases. The SU(2) result used here concerns even tori.

**5D POS and T — HOLDS, PROVED.** Here is the missing induction in line 151. Call \(I\) the active directions. A pattern from the unit \(I\)-cube contains plaquettes with both directions in \(I\). Its transverse parities in \(I\) select the classes. It is repeated in every coordinate outside \(I\). For \(|I|=2\), the only nonempty pattern is a full orientation, an exact staggered coboundary. For \(|I|=k>2\), choose \(\sigma\in I\) and flip the lifted bottom edges in step 4. Repeat them independently of every coordinate outside \(I\), so the flip creates no plaquette in an inactive direction. The remaining pattern consists of two slice profiles in \(I\setminus\{\sigma\}\), chosen by \(\sigma\)-parity. Use site walls in \(I\setminus\{\sigma\}\) and link walls in its complement. Each selected face occurs \(2^{k-3}\) times. Divide its \(-2\beta\) coefficient by this multiplicity. CBG bounds the ratio by the geometric mean of the two fully repeated \(k-1\) ratios, each at most one by induction. Finally assign arbitrary plaquettes to all \(2^{d-2}\) closed \(d\)-cubes containing them and divide the coefficient by \(2^{d-2}\). Each dissemination is one of the patterns just treated. This proves POS in five dimensions and T with the full power. It also explains why the group operation in the argument is the same for SU(2) and U(1).

**The numerical “verbatim” reading — FAILS.** The cap uses Haar geometry. On \(S^1\) its leading power is \(\delta^{1/2}\), on \(S^3\) it is \(\delta^{3/2}\). The circle uses \(D=e^x/I_0(x)\). At \(\delta=10^{-4}\) its \(\epsilon_E\) lies in \((.031391365,.031391366)\) at two and \((.063629311,.063629312)\) at eight. At \((2,1/20,.1)\) the circle gives \(W\in(.023447419,.023447420)>y_{20}\). At two the circle's PE cutoff is in \((.0261837979,.0261837980)\). Energy-only lines in four dimensions keep their constants.

In 5D the star has eight plaquettes. CAP, CAP′ use \(D(6\beta)\), \(D(8\beta)\) respectively. The box exponent is at least \(2n/5\), and the cyclic exponent is at least \((2n/5)(1-1/L)\), hence \(3n/10\) for \(L\ge4\). There are at most 28 neighbours, giving \(1/27\) at \(y_{28}\in(.013378171366,.013378171367)\), with reciprocal in \((74.748631,74.748632)\). Its negative log is in \((4.31413090,4.31413091)\). Round **up** to 4.3142 for the sufficient log condition in line 273. The energy line for \((\delta,\kappa)=(.1,.1)\) starts in \((2.4522949459,2.4522949460)\), so 2.46 works. Its ratio to \(y_{28}\) lies in \((.9862266356,.9862266357)\). At \((2,1/20,.1)\) the 5D \(W\) lies in \((.020633814,.020633815)>y_{28}\); its PE width at two is in \((.0239909673,.0239909674)\). These failures concern sufficient tests. They leave the actual probabilities at those parameter choices undecided. The bounds depend on group and dimension through explicit constants, but provide no signed, SU(2)-specific estimate on the calibrated trajectory required by the crux card §3.


## The chimney radius

**Fixed exterior, lines 279–287 — HOLDS, CITED.** The kernel statement is `ChimneyCert.CHIMNEY_WELL`, lines 839–849 of `lean/well/ChimneyCert.lean`. It gives a strict local maximum of the twelve-link action and a point of higher value for the same staples. Its certified margin exceeds \(218/10000\). A compactness argument gives at least one global maximum distinct from this local maximum. The second printed point \(U^{**}\) is a competitor. Its stationarity is not part of the certificate. Row 1789's receipt (`gap-chimney-lean-astra62.md`) records the Lean kernel, the matching core and Mathlib, and the reported axioms `propext`, `Classical.choice`, `Quot.sound`. The kernel checks the proposed integer tables. The receipt reports no `native_decide`. This check cites that run.

**Numerical starting point — HOLDS as a guide.** As a separate arithmetic check, square the two printed quaternion seeds, divide by their squared norms, and evaluate the nine signed face words in row 1783 §3.1. For each link, polarize those words against the four coordinate unit vectors to obtain its internal field. Subtract that field from the printed strength times \(U_l^*\). This gives the same staples at both test points.

| Fixed-exterior quantity | Rational enclosure |
|---|---|
| \(F(U^*)\), \(F(U^{**})\) | \((12.4498334525,12.4498334526)\), \((12.4717008593,12.4717008594)\) |
| Competitor minus local maximum | \((.0218674067,.0218674068)\) |
| Largest A/B and middle staple norms | \((1.8008037794,1.8008037795)\), \((.0261365663,.0261365664)\). Doubling the staples gives a largest norm between 3.6016075588 and 3.6016075590. |
| Five smallest eigenvalues of \(-H(U^*)\) | One each in \((.00996,.00998),(.0135,.0145),(.0355,.0365),(.0495,.0505),(.0645,.0655)\), with no intervening eigenvalues. |

For the last line use unit-speed right exponential coordinates. The diagonal block of \(-H\) is the link strength times the identity. An off-diagonal entry is minus the sum of the mixed face words, with \(U_i^*e_a,U_j^*e_b\) in the two differentiated slots and the original inversions applied to those slots. Symmetric elimination of \(-H-tI\) with outward rational interval endpoints on the \(10^{-32}\) grid gave negative pivot counts \(0,1;\ 1,2;\ 2,3;\ 3,4;\ 4,5\) at the successive endpoint pairs. All pivot intervals exclude zero. This computes the inertia by congruence. As with the other numerical diagnostics, the enclosures themselves have no new kernel receipt. The vanishing gradient at the lower well is exact by the cited theorem. The reported upper-well height 12.47681, its soft mode and its separation of about .027 from the lower maximum concern a subsequent numerical optimization.

**Continuation, lines 289–309 — HOLDS AFTER CORRECTION as a GUESSED directional scale. The claimed outer bound and family containment FAIL as deductions.** E1 follows the first reported loss of one tracked solution on 40 rays at fixed staples. The input values, the soft modes above, and the conversion from rotation angle to cap width agree with this use as a guide. In E1, .011, .033 and .109 radians map to widths between .0000604993 and .0000604994, .0005444505 and .0005444506, and .0059346207 and .0059346208, respectively. A width of .006 corresponds to \((.109599357,.109599358)\) radians. The fine width \(1/20\) corresponds to \((.317560429,.317560430)\) radians. These are comparisons of closed forms at the **printed** angles. Rounding of the input is separate.

| Printed E5 angle | Rational enclosure of \(1-\cos\theta\) |
|---:|---|
| .021 | \((.0002204918,.0002204919)\) |
| .043 | \((.0009243575,.0009243576)\) |
| .065 | \((.0021117563,.0021117564)\) |
| .109 | \((.0059346207,.0059346208)\) |
| .111 | \((.0061541773,.0061541774)\) |
| .120 | \((.0071913641,.0071913642)\) |
| .138 | \((.0095068981,.0095068982)\) |
| .157 | \((.0122992052,.0122992053)\) |

Alternating cosine terms through degrees 12 and 14 bound these entries. At the first three scales the quotient by \(\lambda^2\) lies between .00352 and .00376 for the printed angles. Ratios of the fine threshold to the E1 and E5 sampled maximum widths are between 8.4 and 8.5, and between 4.0 and 4.1, respectively. The scaled experiment itself reaches angles above .11. E2 uses the joint exterior metric; E3 and E4 vary only one class of inputs. The observed minimum .0024 in E2 could at best bound a uniform inner radius **from above** if the losses were genuine. An observed surviving point bounds a possible outer reach **from below**. Neither statistic supplies the missing direction of inequality. Sampling a few values of \(\lambda\) also leaves intervals between samples.

A strict, nondegenerate critical point persists locally by the implicit function theorem. The positive height difference to a competitor persists by continuity. This proves existence of some open neighbourhood and yields no numerical ball here. A failed Newton step or an eigenvalue near zero does not diagnose a fold by itself. That requires control of the stationary solution and a bifurcation test or a continuation through the turning point. The author’s scratch scripts and ray-by-ray residuals are outside the supplied source trees. I did not replay E1–E5. The reported 29/11 split, medians, first-loss angles, upper branch and disappearance at \(\lambda=2.09\) remain sampled observations. A first loss on a ray does not exclude another two-well branch farther out.

**Tilt in line 304 — HOLDS AFTER CORRECTION, ARGUED for the mechanism.** At fixed \(Q=\exp(\phi n)\) and bottom holonomy \(\exp((\pi-\theta)m)\), the cosine of their distance is \(-\cos\phi\cos\theta+\sin\phi\sin\theta\,n\cdot m\). Differentiation at zero gives the distance change \(-\theta\,n\cdot m+O(\theta^2)\). Equalizing the four bottom increments gives \(4\cos(\mathrm{dist}/4)\), as in CHIM-RED. For top holonomy one, the optimized top term depends only on \(\phi\). Thus the first-order coefficient is \(\sin((\pi-\phi_*)/4)\) in this reduced energy. In the **full** zero-staple variables there are also free gauge and frame coordinates. The sphere labels flux axes after the reduction. The value of \(\phi_*\) lies in \((.5070610987,.5070610988)\), from bisection on \(\sin\phi+\sin(\phi/4)-\sin((\pi-\phi)/4)\), strictly increasing near the supplied bracket. Alternating sine bounds through degrees 15 and 17 suffice. The tilt coefficient lies in \((.6120362720,.6120362721)\) and twice it lies in \((1.2240725441,1.2240725442)\). Substituting this coefficient \(s\) into the heuristic \(\theta_c=h_b/s\) gives \(1/(2s^2)\in(1.334798414,1.334798415)\). A pole-to-pole tilt, a difference of peak heights, a barrier to a saddle and the location of a fold are four different quantities. No estimate identifies them here. The certified bottom plaquette belongs to the cap at the base point. The continuation data suggest widths to test and leave global coverage open.


## Remaining line checks and ladder disposition

- **Hypercube count, lines 130, 170–176 — HOLDS, PROVED by counting.** The parity of each 3-face is the boundary at the corresponding vertex of the dual facet graph. A horizontal face relative to \(\sigma\) joins one of the two \(\sigma\)-facets to one of the six other facets. The two rows of six such faces give \(2^{12}\) choices per direction. For the restricted run each row permits \(32+6=38\) choices. For two allowed directions there are 16 joint choices (the four plaquettes of the remaining orientation); for three or four there is just the empty set. Inclusion–exclusion gives \(4\cdot2^{12}-6\cdot16+4-1=16291\) and \(4\cdot38^2-6\cdot16+4-1=5683\). In the restricted run two odd \(\sigma\)-facets force one edge in each row, yielding at most two odd facets outside them. This excludes the all-eight-odd parity. For any other even syndrome choose an even \(\sigma\)-facet. If the opposite facet must be odd, assign it one edge. Use the even row to match the remaining six parities; their required total is even. This accounts for \(127\) of \(128\) syndromes. The full flip space has \(2^{17}=131072\) elements and \(2^7\) cosets. Step 4 covers all \(2^{24}\) face sets. The old \(3n/4\) and \(n/3\) estimates have no role.
- **Domain of “every even torus”, lines 102, 136, 156, 221 and 362.** As printed the hypotheses are \(L\ge4\). If side two is intended, POS and T also work on the usual *labelled cubical quotient*. A closed unit interval then contains its designated edge, with its distinct parallel edge in the other interval. Define the site half-algebra with bonds actually in the closed half-arcs. The site proof can condition on both bounding layers; reflection interchanges the remaining normal bonds. At link cuts the two independent crossing-bond integrations can involve the same tangential test variables; their pointwise kernel product stays positive. The copies of a labelled face and its multiplicities are counted as before. The endpoint-only cell convention in line 112 does not distinguish those parallel edges at side two. The uniform exponent \(3n/8\) in TE still uses \(L\ge4\).
- **Conclusions, lines 1–53, 311–346 and 348–362 — HOLDS AFTER CORRECTION.** One-plaquette TW2 and one-orientation TW3 are credited inputs. The fresh part is the removal of the orientation loss for arbitrary sets, followed by a signed-law entropy estimate. The fine mark sum, including \(\delta=1/20\) uniformly and the larger listed widths on their stated windows, is established by the hand arguments. PE-E requires its free pivots. The improved count also pays \(\delta=3/50\) throughout the window. A numerical threshold where a particular sufficient comparison stops working supplies no converse, whether for fine plaquettes or coarse cells.
- **Consumer.** No row here constructs \(K_\Gamma(U)\) or bounds \(\sup_U|K_\Gamma(U)|\). Rung S2 also needs control after blocking. SW-e asks which exteriors can produce any second well. Those questions, and the quantitative uniform chimney radius, remain open. The group and dimension change the constants. The qualitative sheet mechanism survives both twin tests and supplies no signed purity gain.
- **Reproducibility.** The five searched ref tips, in the order given above, were `8b11ae2bb`, `f76f6c649`, `89faef229`, `1e70c7211` and `c73ad7b17`. The exact scripts and bounded outputs for this check are in `/tmp/ym4d-row1806.VFdbmrYz/` (`enclose.py`, `extras.py`, `chim.py`; outputs `bounds.txt`, `extras.txt`, `chim.txt`). The analytical argument and the interval recipes above stand independently of retention of that scratch directory.

RESULT: HOLDS for CBG in the positive Wilson law, POS for arbitrary sign sets, T with the full power, TE, E with free pivots, and COUNT. SHEET HOLDS AFTER CORRECTION with every stated 4D parameter choice. A sharper count also pays width 3/50 on the full window. Numerical constants depend on the group and dimension. The 0.11-radian chimney scale remains GUESSED for sampled directions; a uniform persistence or containment claim does not follow.
