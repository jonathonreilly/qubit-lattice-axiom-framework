# Repo search

Row 2122, research at `ac3d37556`. I searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134` and `pr/10141` at `8b11ae2bb95e`, `f76f6c649cff`, `89faef229ff6`, `1e70c7211a2c` and `c73ad7b177d9`. Terms included `cubicDefect`, cubic seed or defect, centre parity, the walk and decimation row names, Schur gluing, O-KP, eight spokes, squared vertex amplitude, intertwiner, MacWilliams and Pfeiffer–Oeckl. The dedicated eight-spoke queue and squared-vertex search returned no hit. The “proper-cubic” hits concern a covariance repair and a radius-three orbit. On PRs 10114 and 10133, `checks/review_mixed_cap_chart_source_first_findings.md`, line 156, uses a cubic vertex insertion to pay a Gaussian moment. The target-specific prior note is absent.

**CITED.** On `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md`, lines 209–233 and 320, gives $b_k=(k+1)I_{k+1}/I_1$ and tests an animal count for link-connected plaquettes with its counting constant open. Its `MASS_GAP_CROSSOVER_REDUCTION.md` and `checks/cw/README.md` classify O-KP as numerical. On `origin/main`, `research/mass-gap/library/prior/gap-seed-lit.md`, lines 51–53, 92 and 112, and `gap-math-lit.md`, line 96, record Pfeiffer and Oeckl’s exact representation/intertwiner sum and its signed vertex contractions. I use that representation. The massive staggered-Wilson Dobrushin intake lists chessboard estimates as an open alternative. The November 8 digest covers RG suppliers. A separate search outside this lane in the sparse checkout yielded no supplier. The seed entries of `library/open-registry.md`, lines 1010–1032, have different inputs. Paths beginning with `library/` or `ym4d-` are lane-relative.

## Prior results

**CITED.** Row 1341, `library/gap-blockstep-astra62.md` (13), gives the eight-spoke integral at fixed boundary transport. Neon (agy), row 1872, `library/gap-band-mid-neon.md`, Proposition 1.1, gives the even-site queue and weights each binary Eulerian completion by a power of the face activity. A fully arrived triangle there costs one, forcing $M\ge1$. Check 1898, F18, accepts its MacWilliams necessary condition. Here the squared tensor norm of the same triangle is $1/2$, which permits a smaller $M$. Carbon (agy), row 2016, and Neon, row 2105, give the four-colouring. Rows 2097/2101 supply the link projector. Rows 2116–2119 give full KP through $7/10$, checked by Claude Opus. Check 2119, item 6, gives the fixed-coupling cubic application as ARGUED for $q=256$ and even $n\ge63126$. Row 2120 obtains growth five for the separate signed first-harmonic series. Carbon's row 2121 retains the corresponding uniform first stage. The neutral spectator in `library/gap-crux-skeleton-combined.md`, section 0b S2, defeats an exit from wall stiffness alone.

**CITED.** Ethan Sussman and Levent Alpoge, with Claude and Codex, give the one-bond spectrum in `YM4_sketch_500.tex`, lines 2195–2239 at `31a47c543775`. Their abstract KP theorem, lines 1271–1280 and 1310–1326, assumes the incompatible-activity sum. Lines 1357–1373 require a separate verification for the field theory. See `library/sa-index/chunk-01.md`, rows 129–145, `chunk-02.md`, rows 87–93, and `obligations.md`, lines 36–44. CA-I, `theorem_0_complete_account_raw_I.tex`, lines 22645–22662, assumes its island, interaction and coupling estimates for its RG logarithm. Balaban's UV-stability result and its coupling hypothesis are quoted in `library/lit-balaban.md`, §3.

## Test fixed before computation

The target in `ym4d-term/GapChain/CubicSeed.lean`, line 154, is
$$
 q^4\log Z(n^4)-\log Z((qn)^4)\le(q-1)/81
$$
at $\beta=1$ for some integer $q\ge256$ and even $n\ge4$. The alternative target is full KP at that coupling.

**GUESSED mechanism.** Integrate the Haar projector on every physical link at fixed plaquette representations. Apply Cauchy–Schwarz to the resulting vertex tensors across the even and odd lattice sites. The squared norm of one tensor retains the joint SU(2) contraction of all the incident plaquettes. An arriving fundamental face must close locally on the graph of eight spokes. On a simple cycle the exact dimension factor decreases with its length. This gives a way to sum directly over occupied faces of the full neutral partition function. Its first test involves finitely many cycles of at most eight spokes, without a background field or an infinite first-harmonic walk series.

Use the untwisted torus of side four, the smallest even side in the cubic target. The comparison uses the same star on every even rectangular torus of periods at least four. At a site the eight oriented coordinate spokes form $K=K_{2,2,2,2}$, with the two signs of each axis in one part. Each unordered pair of perpendicular spokes determines a face and its unique opposite corner. These opposite corners are distinct at periods at least four. At period two, opposite signs have the same endpoint, so this simple diagonal-neighbour construction first applies at $4^4$. Fix a corner edge $f$. Let $N_j$ count undirected simple $j$-cycles containing $f$. The fundamental has dimension two. A fundamental face carries $2r$, where $r=I_2(\beta)/I_1(\beta)$, and a simple cycle has squared site norm $J_j=2^{2-j}$.

**Decision.** Use a positive factor $M$ per arrived fundamental face. A fully arrived triangle can terminate, so $M^3\ge J_3$. At a site with only $f$ arrived, retain every completion which is one simple fundamental cycle. The cost, including newly issued face factors, must satisfy
$$
 \sum_{j=3}^{8} N_j J_j (2rM)^{j-1} < M .
$$
The strict inequality asks for room for positive link charges and further completions. The ratio of the left side to $M$ increases in $M$ at positive coupling. Evaluate its minimum over $M^3\ge J_3$ at $7/10,4/5,1$. It must be less than one at $7/10$. If the minimum is at least one at unit coupling, stop with K3 and locate the supremum of couplings passing these two rows. A pass at one requires continuing to the other vertex patterns and the full rooted sum.

## Normalizations

**PROVED by hand.** Write $x=\operatorname{tr}(g)/2$ for a Haar unit quaternion. Its first-coordinate density is $2\sqrt{1-x^2}/\pi$ on $[-1,1]$. Integrating the derivative of $x^{2s-1}(1-x^2)^{3/2}$ gives $m_{2s}/m_{2s-2}=(2s-1)/(2s+2)$. Starting at $m_0=1$ gives $m_2=1/4$ and $m_{10}=21/512$. The fundamental character $\chi=2x$ has dimension two and squared Haar norm one. Its coefficient in the normalized Wilson weight is $2\,\partial_\beta\log\int e^{\beta x}dg=2r$ by GL3. Its linear coefficient is $2m_2=1/2$, as required. The factor per face $e^{-\beta}\int e^{\beta x}dg$ cancels in the cubic defect by the exact ratio of plaquette counts.

With independent Haar spokes $g_i$, the cycle norm is the integral of $\prod_{ij\in C}\chi(g_i g_j^{-1})$. Schur orthogonality convolves two successive characters to $\chi/2$. The last two integrate to one, so $J_j=2^{2-j}$. For a separate normalization, on a triangle $\chi(g_i g_j^{-1})=2 x_i\cdot x_j$ for independent uniform $x_i\in S^3$. Rotational invariance gives $\mathbb E[x_i x_i^t]=I_4/4$. The triangle integral is $2^3\operatorname{Tr}[(I_4/4)^3]=1/2$. A marked corner belongs to four triangles, since their third spoke can point in either sign of either unused axis. This fixes the orientation multiplicity in the cycle count.

## First evaluation

**PROVED by hand below.** The test passes at $7/10$ and $4/5$. At one, the least cost of the simple cycles alone exceeds the available incoming weight. The registered kill rule ends the attack on this queue.

### How the two tests enter the Wilson sum

**CITED and applied.** Use the exact site tensor of Pfeiffer and Oeckl as given in row 1418, `library/gap-rg-step-sizing-astra62.md`, lines 35–41. Orient each link from its even to its odd endpoint. For fixed face labels $k=(k_p)$, denote the Haar integral of the product of characters by $I(k)$. Pull the character coefficients $b_{k_p}$ outside the tensors. On each link the Haar projector is the sum of outer products of an orthonormal invariant basis. Denote its basis index by $\alpha_e$. The fixed-label integral is the sum over all $\alpha_e$ of the product of the corner contractions $A_v(\alpha_{\star v})$.

**PROVED by hand.** For either parity, the eight sets of indices at a site belong to distinct links, and different sites of that parity share no index. Cauchy–Schwarz on the full index sum gives
$$
 |I(k)|\le
 \left(\prod_{v\ {\rm even}}J_v(k)\prod_{v\ {\rm odd}}J_v(k)\right)^{1/2},
 \qquad J_v(k)=\sum_{\alpha_{\star v}}|A_v(\alpha_{\star v})|^2 .
$$
To evaluate $J_v$, expand the square and sum each common basis index. Its outer products reconstruct its Haar projector. Give the eight projectors independent Haar variables $g_i$. For a corner between spokes $i,j$, the two corner contractions identify the representation indices in the tensor and its conjugate. Their trace is $\chi_{k_p}(g_i g_j^{-1})$ because one spoke is traversed inward and the other outward. Reversing the corner leaves its SU(2) character unchanged. Thus $J_v$ is the integral of the product of these 24 corner characters. This use of an identity relative transport follows from summing squared tensor entries. No complementary link is fixed at the identity in the Wilson measure.

For any nonnegative common weight $w(k)$, another Cauchy–Schwarz bounds $\sum_k w(k)|I(k)|$ by the geometric mean of the two sums $\sum_k w(k)\prod_{v\in s}J_v(k)$, $s$ even or odd. Take $w$ to include the face coefficients, the physical link charge and the restriction to connected supports through a fixed root link. Reflection through the midpoint of the root link exchanges the two parity sums and preserves $w$. One may first sum over a finite spin cutoff and then increase it in this nonnegative bound. A physical link shared by two faces gives a common corner site of each parity. In the even sum each face joins its two even corners.

The queue pays $b_k$ when a face is first chosen, and charges its label as an arrival at its other even corner. The proof style tested here demands a local inequality for each set of arrived faces. With one arrival of label 1, a simple cycle through that face costs $J_j(2rM)^{j-1}$. With all three faces of a triangle arrived, its completion with no new faces costs $J_3$. All these costs are nonnegative. Dropping every other completion and dropping nonnegative exponential *charges* (setting their factors to one) can only lower the required budget. These are necessary tests for this scalar queue. The original Wilson activity can retain cancellations across the discarded site boundaries.

### Cycle count and decision by hand

**PROVED.** Fix the direction of the marked edge $a\to b$. An undirected cycle has exactly one reading in this direction. The return from $b$ to $a$ uses $k=j-2$ distinct intermediate spokes from a set of six. It cannot start at the spoke opposite $b$ or end at the spoke opposite $a$. Inside the word there are just two forbidden adjacent pairs, the two unused axes with both signs present.

For $s$ specified opposite pairs required to be consecutive, fix their internal orders. For $i$ specified bad endpoints, fix those positions too. Choose the remaining spokes and permute the resulting singletons and blocks. After excluding the two bad endpoints the count is
$$
 B_s(k)=\sum_{0\le i\le2,\ i+2s\le k}
 (-1)^i {2\choose i}{6-i-2s\choose k-i-2s}(k-i-s)! .
$$
Inclusion–exclusion on the two opposite pairs, allowing either order in each block, gives $N_{k+2}=B_0(k)-4B_1(k)+4B_2(k)$.

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| $B_0$ | 4 | 21 | 84 | 252 | 504 | 504 |
| $B_1$ | 0 | 1 | 6 | 25 | 64 | 78 |
| $B_2$ | 0 | 0 | 0 | 2 | 8 | 14 |
| $N_{k+2}$ | 4 | 17 | 60 | 160 | 280 | 248 |

Put $m=2^{-1/3}$, $z=r m$, and
$$
 P(z)=4+17z+60z^2+160z^3+280z^4+248z^5 .
$$
The simple-cycle sum divided by $M$ equals $2\sum_j N_j r^{j-1}M^{j-2}$. Every exponent of $M$ is positive, and the triangle requires $M\ge m$. The exact minimum is therefore $T(\beta)=2r zP(z)$. Both tests are feasible precisely when $T<1$. If strict slack is also required on the triangle, choose $M$ just above $m$ by continuity.

For $\beta\le4/5$, GL4 gives $r<\beta/4\le1/5$ at positive coupling, and $m<4/5$, so $z<4/25<1/6$. Horner evaluation of $P(1/6)$ uses successive upper bounds $322,214,96,33,19/2$, starting with $280+248/6$. Hence $T<(1/15)(19/2)=19/30<1$. This covers both lower test couplings.

At $\beta=1$, put $R_i=I_{i+1}/I_i$. The recurrence in GL4 gives $r=1/(4+R_2)>6/25$ from $R_2<1/6$. Also $m>50/63$ since $2(50)^3=250000<250047=63^3$. Thus $z>4/21$. A small rational certificate suffices even with these relaxations. Starting with the highest coefficients of $P$ gives
$$
 280+248(4/21)>327,\qquad 160+327(4/21)>222,\qquad
 60+222(4/21)>102 .
$$
The last two Horner steps give $P(z)>4+(4/21)(17+102(4/21))=536/49$. Consequently
$$
 T(1)>\frac{16}{175}\frac{536}{49}
       =\frac{8576}{8575}>1.
$$
The failure follows from the written count and these integer comparisons alone.

### Supremum of passing couplings

**PROVED by hand.** The exact passing set of the registered test is $[0,\beta_\star)$ on $4^4$ and on each even rectangular four-torus with periods at least four. Its supremum is the unique root
$$
 2m\,r(\beta_\star)^2 P\!\left(mr(\beta_\star)\right)=1 .
$$
Indeed $r(0)=0$ by continuity, and $r'(\beta)$ is the variance of $x$ in the probability measure proportional to $e^{\beta x}dg$. This variance is positive for finite real $\beta$. Every coefficient of $P$ is positive. Existence follows from the three decisions, and equality exhausts the required strict reserve.

A hand enclosure is $0.998<\beta_\star<0.999$. All terminating decimals in this paragraph are rationals. Write $b$ for the coupling. The recurrence $R_i=b/(2i+2+bR_{i+1})$ gives
$$
 \frac{b(480+16b^2)}{1920+144b^2+b^4}<r(b)<
 \frac{b(48+b^2)}{192+12b^2}
$$
by starting at $0<R_4<b/10$. At $b=0.998$ one has $bR_2>b^2/(6+b^2/8)>13/80$, using $b^2>249/250$ and $6+b^2/8<49/8$. Thus $r<0.2398$. At $b=0.999$ one has $bR_3>b^2/(8+b^2/10)>3/25$, so $bR_2<25b/153$ using $b^2<b$. Hence $r>152847/636975>0.23995$. Cubing gives $50/63<m<127/160$. These bounds give respectively $z<0.19035$ and $z>0.19043$.

For the next table start at 248. Multiply each running bound by the indicated $z$ bound, add the next coefficient of $P$, and round outward to a thousandth. For example the first upper step is $280+248(0.19035)=327.2068<327.207$.

| $b$ | Direction | Five successive Horner bounds | Consequence for $2rzP(z)$ |
|---|---|---|---|
| $0.998$ | upper | 327.207, 222.284, 102.312, 36.476, 10.944 | $2(0.2398)(0.19035)(10.944)=780545403/781250000<1$ |
| $0.999$ | lower | 327.226, 222.313, 102.335, 36.487, 10.948 | $2(0.23995)(0.19043)(10.948)=250127196109/250000000000>1$ |

### Replay and scope

The following tighter hand bounds use the same positive polynomial. At $7/10$, $6b/(24+b^2)<r<b/4$ gives $17/100<r<7/40$, hence $2/15<z<7/50$. At $4/5$ the lower bound is $15/77>7/36$, and $2/13<z<4/25$. The first four terms give $P(2/15)>15/2$ and $P(2/13)>42/5$. Upper Horner bounds at $7/50$ are $315,205,89,29.5,8.15$. At $4/25$ they are $320,212,94,32.1,9.2$. At one, $r<49/204<1201/5000$ and $z<0.191$. The upper Horner bounds at $0.191$ are $328,223,102.6,36.6,11$. Multiplication by $2rz$ gives the rational intervals in the second column.

| Coupling on $4^4$ | Written rational bound for $T$ | Exact-fraction program interval, endpoints in millionths | Decision |
|---|---|---:|---|
| $7/10$ | $1/3<T<2/5$ | $(370769,370770)$ | pass |
| $4/5$ | $1/2<T<3/5$ | $(532822,532823)$ | pass |
| $1$ | $8576/8575<T<101/100$ | $(1003965,1003966)$ | fail |

`ym4d-seed1d/star_test.py` constructs the 24 corners from plaquettes on $4^4$ and $6^4$, reads the marked cycles by fixing the first directed edge, and separately evaluates the inclusion–exclusion formula. For the finer bounds it starts at $0<R_7<b/16$ and applies the six decreasing maps down to $R_1$. It brackets $m$ between $793700525/10^9$ and $793700526/10^9$ by cubing. Exact rational substitution in $T$ gives the table and the program bracket $0.998644<\beta_\star<0.998645$. The aggregate output is in `ym4d-seed1d/results.txt`.

`ym4d-seed1d/StarBounds.lean` contains the finite arithmetic for Lean 4.36.0 with `Init` only and ordinary `by decide`. The statements cover the six combinatorial evaluations, the moment products, cube comparisons and cross-multiplied rational interval tests. The trusted base on replay is the ordinary Lean kernel and its `Init` definitions. Replay with `lean -j1 -M 1024 ym4d-seed1d/StarBounds.lean`. The compiler was unavailable on this runner, so the fine program bounds await kernel replay. The written proof above supplies the three decisions, the exact supremum and its coarser hand enclosure independently. This research result awaits a cross-provider check.

**K3.** A single scalar factor per arrived fundamental face cannot pay even the simple-cycle completions of one site and the termination of a triangle at unit coupling. This test leaves open a sum that keeps correlations between neighbouring sites. The weak endpoint remains existential. The lane records no gap lemma inside the band.

RESULT: KILLED by the rule at beta = 1 on the untwisted 4^4 torus (K3, scalar even-site completion bound). The named cubic inequality remains open. The registered finite test passes precisely for 0 <= beta < beta_star on even rectangular four-tori of periods >= 4, with 0.998 < beta_star < 0.999 proved by hand. Full KP remains certified through 7/10 on all even rectangular four-tori of periods >= 6, for all plaquette signs (rows 2116–2119).
