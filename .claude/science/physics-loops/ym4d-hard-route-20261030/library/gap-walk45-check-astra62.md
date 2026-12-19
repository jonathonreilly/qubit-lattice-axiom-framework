# Repo search

Row 2173, laptop Codex (assigned gpt-6.2-astra, max), pinned checkout `5d14540c9`. Cross-provider research check of Claude Fable 5.2's `library/gap-walk45-repair-fable.md`. Source paths are lane-relative unless a repository or the Sussman–Alpoge source tree is named.

- On `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`), the targeted searches for `gap-walk45`, `80361/100000`, `3971/20000`, the depth-10/11 collision totals, prescribed nonzero marks, cyclically nonbacktracking words, two-colour walks and per-arc Cauchy bounds returned no hits.
- The broader `walk majorant` and KP searches found four nearby statements. At repository-root `docs/GAUGE_WILSON_SPATIAL_LOOP_AREA_SUPPRESSION_BOUNDED_THEOREM_NOTE_2026-09-07.md:64–73`, $ce\varepsilon\le1/4$ bounds the incompatible sum by $|\gamma_0|/3$ for a small-activity gas. On PR 10133, `MASS_GAP_CW_CROSSOVER_ATTACK.md:209–229` in `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/` gives $I_{2j+1}/I_1$ and candidate thresholds 0.00776 and 0.01088 with the counting condition open. In that directory `CODEX_REVIEW_STEP.md:137` on PRs 10114/10133 derives invertibility from a row/column bound $\varepsilon_R<1$ on a compression-walk remainder. At `research/ym4d/library/out-pi.md:326–336` on main, the tile-walk sum is at most $4/3$ at fixed block size. None supplies this bare Wilson forest-gauge price. The broad search also matched hopping expansions and short walks in other models.
- In this checkout Carbon and Neon supply the colouring, used in `library/gap-sfsheet-repair-astra62.md`. `library/gap-forest-astra62.md` gives the forest bounds, power rootings and cube mass. `library/gap-inner-astra62.md` and `library/gap-inner-check-opus.md` give the six-step norm, block price and depth-eight collision sum 4809158. `library/gap-sheet-astra62.md` and `library/gap-sheet-check-opus.md` give the previous full-KP endpoint 790988/1000000 and separate per-mark mass caps 464, 3952, 30912 at lengths 10, 12, 14. At $4/5$ those rows bound the rooted sum with charge $1/2000$ by $9/1000$, leaving full KP open there. The November 8 prior digest treats other RG inputs. The target-specific prior file is absent. The registry has no second owner of this check.
- The SA index (chunks 01, 02, 05, 07, 18, `obligations.md` and the CA-I index) leads to Sussman and Alpoge with Claude and Codex, revision `31a47c543775`. `YM4_sketch_500.tex:1271–1284,1302–1318` assumes KP to bound rooted trees. Lines 2206–2239 give the Bessel normalization and ratio bound, 5468–5479 assume a common activity majorant for the relative logarithm, 7660–7681 give tree Haar disintegration, and 19747–19755 assume uniform KP. `theorem_0_complete_account_raw_I.tex:22645–22663` assumes the single-polymer RG activity bounds to obtain logarithmic tree decay. The numerical walk tables are specific to this lane. No Balaban estimate enters this replacement of caps.

## Verdict

**Both claimed couplings pass the exact count and price checks.** Section 1 reverses the cube-only estimate, and all four displayed exponential lower bounds round upward. The fraction comparisons retain strict positive margins. Under `GOAL.md`, “Computation only as a formal proof,” the finite enumeration remains a formal proof obligation. The reported yardstick at this pin is 790988/1000000, with the weak endpoint existential.

**First false line, section 1, lines 33–34.** “So the certified lower bound available against the method is x exp(-48 kappa x^6).” From $P\ge48x^6$ one gets $xe^{-\kappa P}\le xe^{-48\kappa x^6}$. The inequality is strict for the displayed prices at any positive admissible $x$, since $Z$ also contains $8x^8$. At $x=1/5$ the cube ceiling exceeds $0.19805>r(4/5)$. That test leaves the method undecided. Sections 4–5 use the full price.

## 1. HOLDS for the integer tables and both maximal vectors

The checker uses doubled physical midpoints on $\mathbb Z^4$. A link has one odd coordinate, a face centre has two, and moving by one unit along each odd axis in either direction recovers the four side midpoints. The two selected sides are the ends of a graph edge and the other two are its mark. In particular, the two selected colours bipartition the graph on every allowed torus. All odd closed counts vanish.

Class coverage is by explicit isometries. For each signed coordinate permutation followed by a translation by $2t$ in doubled coordinates, $t\in\{0,1\}^4$, test the selected indicator on all 64 link residues modulo 4. Periodicity extends each passing test to the full lattice. There are 512 selection-preserving maps. After recentering by $4\mathbb Z^4$, the checker exhibits an actual map from a representative to **each** directed arc or unselected link. Arc classes 0 and 4 represent orbits of sizes 128 (adjacent selected sides) and 64 (parallel selected sides). This geometric test selects the appropriate row for every arc. Unselected-link class 0 represents all 32. An isometry transports the entire parity set and all its length counts together. The six possible selected pairs also occur as images. This use of axis permutations occurs on the covering lattice.

Here is the independent join. For length $2r$ rooted at $a$, grow $r-1$ further edges from each end of $a$, excluding $a$ on the first step. The forward half includes $m(a)$ in its mark, and the backward half starts with the empty mark. Store the terminal vertex, the forbidden return edge and the sorted set of links of odd parity. A single middle edge $b$ from the forward to the backward terminal vertex completes the cyclic word precisely when it is allowed at both ends. Its total mark is $M_F\mathbin{\triangle} m(b)\mathbin{\triangle} M_B$. This gives each word once, including powers. The zero test is equality of full link sets. For $R$, the checker groups the full symmetric differences from **both directions of all six faces** through the unselected anchor. It includes marks omitting the anchor as the author did.

For $D_0(a,r)$, take forward prefixes consisting of $a$ and $r-1$ more edges. At one terminal vertex and one exact mark, let $f_i$ count prefixes forbidding exit $i$, and $s=\sum_i f_i$. Their contribution is

$$
\sum_{i=1}^{6}(s-f_i)^2=4s^2+\sum_i f_i^2 .
$$

The last exit is the common end arc, so equality of the prefix marks is exactly the collision test. Dropping the mark gives the ordinary calculation by six-slot integer recurrence. Thus neither collision total is derived from the author's prefix/suffix identity. No mark is hashed. The prefix multiplicities are bounded by $5^{10}$ in the marked calculation. Even the ordinary depth-12 square sum is at most $5^{24}<2^{64}$.

The complete per-orbit rows and all-file comparisons are in [counts.out](../ym4d-walk45-check/counts.out). Here are the common per-selected-node sums. The $n=22$ zero row checks the extra entries in `marked11.out`.

| $n$ | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $C$ | 4 | 168 | 1428 | 29440 | 536620 | 10214792 | 201791412 | 4074316800 | 83958339444 | 1759190873352 |
| $N_0$ | 0 | 24 | 4 | 360 | 2808 | 22008 | 184724 | 1622976 | 14039440 | 123469456 |

The ordinary depth-12 collision sum is **48833590184422**. The marked sums at $r=8,9,10,11$ are **4809158, 31845214, 224190806, 1670408750**. At depth 11 the two per-arc values are 277767469 and 279669437. All 192 rows agree entrywise with `ord.out`, `marked10.out` and `marked11.out`. At every one of the 32 unselected anchors, $R(l,0,n)$ at $n=4,6,\ldots,14$ is $0,48,8,720,5616,44016$.

| Maximal profile | $n=4$ | $6$ | $8$ | $10$ | $12$ | $14$ |
|---|---:|---:|---:|---:|---:|---:|
| Flat four-cycle | 2 | 0 | 32 | 144 | 1210 | 10288 |
| Six-step profile | 0 | 16 | 16 | 232 | 1976 | 15456 |

Through length 14, one anchor gives **21,564,904 rooted words, 1,429,051 realized nonempty marks and 946 distinct realized nonempty-mark profiles**. Through length 12 the corresponding word and profile totals are 1,135,320 and 178. Those two vectors, truncated at 12 where appropriate, are the only coordinatewise maxima. An unrealized nonempty mark has the all-zero vector. Line 93's maxima 232 and 1976 require $h\ne0$. If its printed $\max_h$ includes zero, the maxima are 720 and 5616. The price $H$ uses the nonempty-mark restriction. The `marks` column of the author's logs counts distinct profiles plus one for the empty mark. The [profile table](../ym4d-walk45-check/mark-profiles.tsv) includes the multiplicity of every profile. The replay also writes a searchable record per actual mark, with an exact inverse class map in [lookup.py](../ym4d-walk45-check/lookup.py).

**FAILS as a collision diagnostic, section 2, line 92.** “A hash collision would break the equality, so none occurred.” For a counterexample to that inference, send every mark to zero and keep the end arc exact. Both sides become the ordinary prefix/suffix identity and still agree, including on four-cycles of nonzero mark. The new exact-set comparison establishes the values used here independently of that inference.

## 2. HOLDS for lifting, including fixed marks across different words

A projected edge joins two side midpoints of a unit square and changes $\ell^1$ distance by at most 1. A closed torus word lifts from its fixed starting node to a node displaced by a period vector of norm at most $n$. For $n\le24<26$ this displacement is zero. Local lifting also preserves the closing nonbacktracking condition.

For two $r$-transition paths from one arc, their end heads are within $2r\le24$ of one another in each coordinate. Equal projected end arcs force identical lifted heads, and the incident oriented plaquette has a unique lift there. Including the initial and terminal plaquettes, every complementary side of either path is within $r+1\le12$ of the starting head for $r\le11$. Two same-direction complementary links in that box can project equally only if their displacement, coordinatewise at most 24, is zero. Different directions remain distinguishable.

There is also a common lift for the **whole short count vector** at a fixed unselected anchor $l$. In a closed even $n$-word, either end of a given face can be used. The nearer end is at graph distance at most $n/2-1$ from the chosen starting vertex along the cycle. Add 1 to reach its complementary side and at most 1 from $l$ to the starting vertex. Thus every possible mark link of every anchored word with $n\le22$ belongs to the **same** box of radius $n/2+1\le12$ about the fixed lift of $l$. Projection is injective on the union. Equal torus marks correspond to one lifted mark even when the lengths and initial faces differ.

## 3. HOLDS for the weighted per-arc tail

In the source-arc convention the transition $e\to f$ takes place at $\operatorname{head}(e)$ and adds $m(e)$. Write $e_n=e_0=a$. Transition indices $[0,r),[r,r+k),[r+k,n)$ partition the cyclic junctions, with the closing transition in the last part. For each vertex, $g(i+j)\le g(i)g(j)$ and $0<g(i)\le1$. First allocate the inherited between-block factors as in row 2166 item 4. Within each walk split the local counts among these three pieces. Drop both exterior products by bounding each by 1. For the norm estimate keep the middle product and split its junctions into consecutive sixes and a last shorter piece. The product over six-step pieces bounds the original middle product from above. This accounts also for a vertex visited in two pieces.

On the torus use states (oriented arc, torus parity set). The forward unweighted count vector has squared norm $D_0(a,r)$. For a backward segment from $b$ into $a$, reversing arcs and order changes its source-mark sum by $m(a)\triangle m(b)$. For fixed $b$ this is a translation of the mark coordinate, as is the shift by the prescribed total $h$. Hence the backward squared norm is $D_0(\bar a,r)$. With $K$ the exact middle-weight kernel, the exterior-unweighted sum is $\langle u_B,Ku_F\rangle$.

At least three allowed four-step square laps return to the initial middle junction, with five choices for each of two more transitions. On these 75 paths the six-junction product is at most $g(2)=\rho$. The maximum row and column sums are at most $5^6-75(1-\rho)=5^6\alpha$, including in the mark cover because each path has one mark extension and reversal preserves the visited junctions. The short remainder costs $5^{k\bmod6}$. The row/column norm bound and Cauchy–Schwarz give

$$
\sqrt{D_0(a,r)D_0(\bar a,r)}\,5^k\alpha^{\lfloor k/6\rfloor}
\ \le\ \tfrac12[D_0(a,r)+D_0(\bar a,r)]\,5^k\alpha^{\lfloor k/6\rfloor}.
$$

Line 145 counts with the weights specified immediately above it. Forgetting the mark gives the ordinary version. Bipartiteness restricts $k$ to even values, whose series is $T=(1+w+w^2)/(1-\alpha w^3)$, $w=25x^2$. The middle kernel acts on the **physical torus for all $k$**. Thus the tails from $2r$ and 24 include every winding contribution, including lengths at and beyond 26. Only their short exterior collision counts used lifting. The six-step argument is row 2165 as checked in `library/gap-inner-check-opus.md`, item 3.

## 4. HOLDS for rootings, coefficients and full KP implication

For a $j$-fold power with $m$ selected visits or $i$ unselected incidences per primitive period, there are $2m$ or $2i$ rooted words. Reversal of a cyclically nonbacktracking word cannot fix an oriented primitive cycle up to rotation because an axis of reversal would fix an edge with reversed orientation or force immediate retracing at a fixed vertex. The weight $4x^n/j$ multiplied by the **full** $jm$ or $ji$ therefore costs $2x^n$ per rooted word. Zero mark at a covered unselected link gives even positive full incidence, hence the division by two, including when $j$ is even. For $h\ne0$ choose $l\in h$. Its odd positive incidence pays the walk with $2R(l,h,n)x^n$.

For a selected node take twice its six-out-arc sum, and for an unselected link take its twelve-through-arc sum, then maximize to obtain $S_n,Z_n$. In the tails take $D(a)+D(\bar a)$ at each selected out-arc. The unselected through-list is closed under reversal, so its half-sum of $D(a)+D(\bar a)$ equals its sum of $D(a)$. The prescribed-mark price has twice this through-list sum. For its short part fix $h$ first, then maximize the **polynomial of one profile**. Section 2's common box justifies this across lengths. Each later length can take its own upper bound.

| Coefficient | Independent value, in increasing even length |
|---|---|
| $S_4,\ldots,S_{22}$ | 8, 336, 2856, 58880, 1073240, 20429584, 403582824, 8148633600, 167916678888, 3518381746704 |
| $D_S$ | 97667180368844 |
| $Z_6,\ldots,Z_{18}$, then $Z_{20}$ for $r=11$ | 48, 8, 720, 5616, 44016, 369448, 3245952, then 28078880 |
| $r=10$, $D_Z,\ (HC_{14},HC_{16},HC_{18}),\ D_H$ | 448381612, (3072312, 19236632, 127380856), 896763224 |
| $r=11$, $D_Z,\ (HC_{16},HC_{18},HC_{20}),\ D_H$ | 3340817500, (19236632, 127380856, 896763224), 6681635000 |

The lower even coefficients of $S$ and $Z$ vanish. These are the list entries in sections 3 and 5. Use tails $D_S x^{24}T,D_Z x^{2r}T,D_H x^{2r}T$, and in $H$ the short term is twice the larger profile polynomial. The 12 cube walks have unit visit factors and zero mark. They pay $48x^6$ in the selected visit mass and $96x^6$ in the unselected incidence mass. Subtracting them from $S,2S$ gives $U,2U$, $U=S-48x^6$.

In row 2166 item 4, a singleton zero-mark block costs $Z$. A longer minimal block starts at cost $U$ (at an unselected root divide total completed incidence by two), continues at $2U$ per intermediate choice and ends with the prescribed residual mark at cost $H$. Thus $P=Z+UH/(1-2U)$. A selected pop shares a visit with an acquired block. Row 2166 item 7 therefore allows $s=\rho c,v=c$ when $P\le c$. The forest bounds $E'_s\le7F/10,\ E'_u\le F$ give

$$
(c+s)E'_s+(c+v)E'_u\le[2+(7/10)(1+\rho)]cF\le\kappa c K .
$$

Here $K$ counts strands. If $r(\beta)e^{\kappa c}\le x$ and $P<c-x^{14}=a$, the planted mass is at most $P<a$ for KP exponent $c=a+b$, with $b=x^{14}$. This argument uses no spare length-14 planted subtraction from the older price. Summing over the retained links in a test polymer gives full rooted KP for row 2165's fully integrated fixed-colouring majorant $M(S)$. Sign blindness and the forest identity are the cited row 2166 item 1 and rows 2159/2164 inputs.

## 5. HOLDS for both choices of constants

Put $z=|\beta|>0$, $y=z/4$, $q_j=I_{j+1}(z)/I_j(z)$, and $r(z)=q_1$. The positive series gives $q_j\le z/[2(j+1)]$. The Bessel recurrence gives

$$
y/r=1+(z/4)q_2\le1+z^2/24\le t_0=1+\beta_0^2/24 .
$$

The maximum merge ratio $t_0(i+1)!(j+1)!/(i+j+1)!$ is at $i=j=1$, so $\rho=2t_0/3$. At $4/5$ this gives $154/225,\ 7153/2250$ for $\rho,\kappa$. At 80361/100000 it gives $82152630107/120000000000,\ 3815068410749/1200000000000$. The uniform choice $t_0=25/24$ through 1 gives $25/36,\ 1147/360$. Also $r$ is the tilted Haar mean of $\operatorname{tr}(U)/2$, with strictly positive variance as its derivative. This extends a positive endpoint test to the full interval in $|\beta|$. At zero every nonempty polymer has zero Wilson coefficient.

## 6. HOLDS for all four fraction tests. FAILS for the printed directed decimals

The comparisons below start from the independent coefficients. To enclose $r$, start with $0\le q_{16}\le z/34$ and apply the decreasing recurrence $q_j=z/[2(j+1)+zq_{j+1}]$ down to $j=1$, interchanging the endpoints each time. For $L=\kappa c<1$, put $A=\sum_{j=0}^{14}L^j/j!$, $B=A+(L^{15}/15!)/(1-L/16)$. Then $1/B\le e^{-L}\le1/A$. These fraction operations use a different analytic enclosure from the author's series quotient and alternating exponential. At all four choices $2U<323/1000$, and $5x<1,\alpha<1$ imply $1-\alpha w^3>0$.

All four rightmost columns are integers in units of $10^{-15}$, rounded in the indicated direction. The two $x$'s are $x_{10}=3971/20000,\ x_{11}=1987/10000$, and $b=x^{14}$.

| Source record | $\beta_0$ | $c$ | upper $r$ | lower $xe^{-\kappa c}$ | lower fugacity margin | lower $c-b-P$ |
|---|---:|---:|---:|---:|---:|---:|
| `cert_45_r10.out` | $4/5$ | $493/100000$ | 194871275759812 | 195462381672873 | 591105913061 | 417732589 |
| `cert_45_r10_row2165const.out` | $4/5$ | $494/100000$ | 194871275759812 | 195449409047930 | 578133288118 | 8546576871 |
| `cert_45_r11.out` | $4/5$ | $4773/10^6$ | 194871275759812 | 195707706391574 | 836430631762 | 365887638 |
| `cert_endpoint.out` | $80361/10^5$ | $4773/10^6$ | 195705830481693 | 195707601243641 | 1770761948 | 334809174 |

**Section 4, line 199 gives the first false directed decimal.** It reads “0.195462381673 <= x exp(-kappa P_0)”. The right-hand side is **below** $195462381672874/10^{15}$. In each of the other three rows the true value is also below the tabulated lower numerator **plus one**, in the same units. All four printed 12-place exponential lower bounds rounded upwards. At 0.80361 the logged decimal `r_lower(beta) = 0.19570583048169232` also exceeds the true value, which lies strictly between 0.19570583048169231191 and 0.19570583048169231193. The author's Boolean tests compare exact fractions before printing. The six displayed $T,S,Z,H,U,P$ columns of each log agree to their stated nearest-place precision. The [fraction results](../ym4d-walk45-check/certificates.out) give outward bounds.

### Global optimum of the stated prices

For the $r=11$ prices let $J_\epsilon=P+\epsilon x^{14}$. The scan in `ym4d-walk45/endpoint.py` uses $\epsilon=0$. Feasibility under the displayed strict test $P+x^{14}<c$ uses the supremum with $\epsilon=1$, by letting $c$ decrease to $P+x^{14}$ from above. I bracketed both.

Throughout the admissible domain $x<1/4$, since $\alpha(25/16)^3>1$. The flat profile dominates because the difference of the polynomials, after removing the common factor $2x^4$, is $2-16x^2+16x^4-88x^6-766x^8-5168x^{10}>0$ there. For a direct lower bound drop $16x^4$ and substitute $1/4$ in the negative terms. Thus $P$ has a positive-coefficient expansion, including $U$ after the cube subtraction. $U$ increases to $1/2$ before the pole of $T$. At that first point $P$ diverges. With $E=x\,d/dx$, $\kappa E J_\epsilon$ increases strictly from zero to infinity. Its unique crossing of 1 maximizes $xe^{-\kappa J_\epsilon}$ globally. Increasing $\beta$ raises $r,\rho,\kappa,\alpha$ and the prices and shrinks the admissible domain. This gives an upper endpoint test for all $x$ and all larger couplings.

For reproducibility, $ET=(2w+4w^2+6\alpha w^3T)/(1-\alpha w^3)$ and $EP=EZ+(EU)H/(1-2U)^2+U(EH)/(1-2U)$. In each row below the optimum in $x$ lies in $[m,m+1]10^{-16}$, by exact signs of $\kappa E J_\epsilon-1$. Write $u=m10^{-16},v=(m+1)10^{-16}$. The lower witness is $u e^{-\kappa J_\epsilon(u)}$, and the global upper bound is $v e^{-\kappa J_\epsilon(u)}$. The bounds in the last column include subtraction of the Bessel ratio and are in units of $10^{-18}$.

| $\epsilon$ | $\beta$ | $m$ | lower, upper optimal margin |
|---:|---:|---:|---:|
| 0 | 0.8036186572 | 1986951484837155 | 22725242, 22725342 |
| 0 | 0.8036186573 | 1986951484837143 | −388085, −387985 |
| 1 | 0.8036186568 | 1986951484801680 | 22163975, 22164075 |
| 1 | 0.8036186569 | 1986951484801668 | −949352, −949252 |

The scan objective's endpoint is in **(0.8036186572, 0.8036186573)**. The supremum with the required reserve is in **(0.8036186568, 0.8036186569)**. All decimal endpoints here are exact rationals. The witness has strict positive margin at each lower endpoint, so a slightly larger rational $c$ also passes for the reserve test. The nominal $x,c$ of section 5 fail already at 0.80362.

### Section 1 estimate and price breakdown

The initial zero counts have ratios $4/24=1/6$ and $360/4=90$, outside the quoted 8–9 range. The last three ratios in the list do lie between 8 and 9. At $x=0.1985$ the original section-3 price of row 2169 gives $Z=0.008053216\ldots,\ H=0.021505733\ldots$, while the depth-10 replacement gives $0.003316439\ldots,\ 0.007518866\ldots$. The new $Z=0.003331255\ldots$ is at $x=0.19855$, where the old $Z$ is $0.008243367\ldots$. At $x=0.1987$ the finite part called 0.060 at line 233 belongs to $S$. The finite part of $U$ is $0.057010087757\ldots$ and its ordinary tail is $0.104182750828\ldots$.

**NOT CHECKED as an endpoint for true walk prices.** Substituting the author's estimates $S=0.079,H=0.0066,Z=0.0032$ at $x=1/5$ gives $P$ about 0.0038, and $r(0.812)$ is about 0.19764. The extrapolated tails have no error bound. An estimate at one $x$ also supplies no upper bound on the maximum over $x$. The proposed 0.812 ceiling and the “at most about 0.008” consequence have guide status only.

## Replay and proof status

Run the following from the lane directory. The lock helper is the in-checkout copy of the repository numeric lease. The helper programs use only the standard libraries. The runs are sequential.

```sh
set -e
lock=ym4d-strong-planar/lock-source/lab_ops.py
holder="walk45-check-$$"
python3 -B "$lock" numeric-lock acquire --holder "$holder" --purpose "row 2173 replay" --ttl-hours 6
trap 'python3 -B "$lock" numeric-lock release --holder "$holder"' 0
scratch=$(mktemp -d /tmp/ym4d-walk45-check.XXXXXX)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -B ym4d-walk45-check/geometry.py "$scratch"
c++ -std=c++17 -O2 ym4d-walk45-check/enumerate.cpp -o "$scratch/enumerate"
"$scratch/enumerate" "$scratch" arcs > "$scratch/arcs.out"
"$scratch/enumerate" "$scratch" marks > "$scratch/marks.out"
python3 -B ym4d-walk45-check/compare.py "$scratch"
python3 -B ym4d-walk45-check/certificates.py "$scratch"
python3 -B ym4d-walk45-check/lookup.py "$scratch" '[0,0,1,0]' '[]'
```

The machine numeric lease was acquired. The arc and per-mark jobs peaked at 1,156,513,792 and 33,701,888 resident bytes. The system timing wrapper's clock query and the lower scheduling priority were unavailable in the sandbox. Direct runs returned success and measured RSS with `getrusage`. The binary, per-mark index and intermediate runs belong in scratch. The complete per-mark index is recoverable by the commands above. The source row's C++ and Python were read for comparison only.

**Formal proof gap.** The finite obligations are the per-arc $C,D_{\rm ord},N_0,D_0$ tables, the per-mark upper envelopes, their coverage of the classes, and the rational price comparisons. The specification and sizes are given above. This replay used compiled C++ integer arithmetic and Python integers and `Fraction`. These computations have no Lean kernel receipt. The pinned compiler from the lane's replay recipe was unavailable. There is no `native_decide` or compiled-evaluator axiom receipt. The analytic implications use the inherited rows 2159/2164 and 2165/2166. This report grants no status to a new endpoint or to the Clay existence and mass-gap problem.

RESULT: Full rooted KP for M(S) at every real |beta| <= 4/5 and <= 0.80361 on the stated even rectangular tori of periods >= 26, for every sign and row 2159 forest gauge, follows from the reproduced integer tables and strict rational inequalities. Both endpoints pass this research check conditionally. The owner-required Lean check of the new computation is open. The first false line is section 1's reversed cube bound (lines 33–34). The first false directed certificate decimal is line 199. Neither changes the endpoint tests.
