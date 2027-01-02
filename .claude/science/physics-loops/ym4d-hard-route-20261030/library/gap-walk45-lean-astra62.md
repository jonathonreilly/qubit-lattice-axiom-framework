# Repo search

Row 2174, pinned at `6e8ce9ca8`. Research on the finite-volume SU(2) Wilson gas, with no change of scientific status. The target-specific prior file is absent. The November 8 repository digest covers other RG obligations. Row 2173 records the lead's five-ref search and the two independently computed sets of walk tables. In the registry I found no other owner for this kernel check.

The lead's search on main and PRs 10114, 10133, 10134 and 10141 found no instance of these marked counts, collision depths or endpoint price. I checked the four nearby hits identified in row 2173. On main at `8b11ae2bb95e`, `docs/GAUGE_WILSON_SPATIAL_LOOP_AREA_SUPPRESSION_BOUNDED_THEOREM_NOTE_2026-09-07.md` lines 64–73 gives small-activity KP and `research/ym4d/library/out-pi.md` lines 326–336 bounds fixed-size tile walks. On PR 10133, in `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/`, `MASS_GAP_CW_CROSSOVER_ATTACK.md` lines 209–229 gives Bessel ratios with an open counting condition, and `CODEX_REVIEW_STEP.md` lines 134–139 bounds a resolvent walk. The sources for the present proof are Carbon and Neon's colouring, rows 2159/2164 for forest gauges, rows 2165/2166 for weighted walks and blocks, and rows 2172/2173 for the per-arc tails and the lifting of marks. Claude Fable 5.2 wrote row 2172. Codex independently enumerated the same tables in row 2173. Row 2169 supplies a side-six integer Fourier certificate for ordinary returns.

The outline of Ethan Sussman and Levent Alpoge, authored with Claude and Codex, gives the rooted-tree consequence of a KP hypothesis at lines 1271–1284 and 1302–1318, the Bessel formulas at 2206–2239, a relative-log estimate at 5468–5479, Haar tree disintegration at 7660–7681 and a uniform KP hypothesis at 19747–19755. Their CA-I 22645–22663 imports single-polymer RG bounds. These passages, at revision `31a47c543775`, concern mathematical inputs or uses of KP. The specific marked-walk majorant and its finite tables come from this lane.

## Rooted bound

For every real \(|\beta|\le 800053/10^6\), every assignment of plaquette signs and every even rectangular four-torus with all periods at least 26, let \(E'(S)\) be the retained links of a plaquette support in any row 2159 forest gauge, including its translates and maximal-tree extensions. With row 2165's majorant \(M_\beta(S)\), the constants below give, at every retained link \(e\),
\[
 \sum_{\substack{S\ \mathrm{retained\text{-}connected}\\ e\in E'(S)}}
       M_\beta(S)\,\exp\bigl((a+b)|E'(S)|\bigr)<a,\qquad
 b=x^{14},\quad a=c-b>0 .
\]
This gives full rooted Kotecký–Preiss with \(a(X)=a|E'(X)|\) and the extra exponential weight \(b|E'(X)|\). The primary endpoint \(4/5\) has its own price witness. Rows 2169/2171 supplied the previous formal-computation yardstick \(790988/10^6\). Rows 2172/2173 reached \(80361/100000\) conditional on their finite tables. The proof here uses upper bounds on four smaller sets of counts.

## Falsifier first and computational cost

I first tested the three strict price inequalities with exact fractions. The first passing design used a 257-cell ordinary quotient, a 29-cell marked quotient with nine parity bits, and half-depths 12 and 10. At \(x=991/5000,\ c=13309/2500000\) its margin in \(x(1-y+y^2/2-y^3/6)-38/195\), \(y=\kappa c\), exceeded \(2031/10^9\). A Lean trial checking two character components through only four steps reached the memory guard at 4.393 GB. I switched to moving unsigned counts directly between parity bins. This removes both character inversion and a separate signed certificate for each character.

For the direct calculation, [screen.py](../ym4d-walk45-lean/screen.py) compares 76 pairs of spatial modulus and parity width, each at marked half-depths 8, 9, 10 and 11. It holds the ordinary half-depth at 12, its spatial modulus at 257, and tests \(x=j/10^4,\ 1974\le j\le1990\). It rounds \(c\) up to the next multiple of \(10^{-7}\) above \(P+x^{14}\). The fraction \(38/195\) bounds the Bessel ratio in this design test by two decreasing substitutions starting at \(q_3\le(4/5)/8\). The table gives lower bounds in units of \(10^{-9}\), obtained by rounding each best signed margin down. Here the cost is the number \(q2^d(2r-1)\) of stored marked coefficients per oriented arc and seed.

| Spatial cells \(q\) | Parity bits \(d\) | Half-depth \(r\) | Coefficients per arc | Best signed margin, rounded down |
|---:|---:|---:|---:|---:|
| 41 | 8 | 8 | 157440 | −1790948 |
| 41 | 8 | 9 | 178432 | −575425 |
| 41 | 8 | 10 | 199424 | −141427 |
| 41 | 8 | 11 | 220416 | 11571 |
| 27 | 9 | 10 | 262656 | 3517 |

The 41-cell, eight-bit, depth-11 choice is the least expensive passing member of this search. The 27-cell alternative passes at \(x=991/5000,\ c=13303/2500000\). These comparisons describe a specified family and objective, without a global minimality claim over other quotients or proof methods.

For the selected two quotients there is a stronger depth test, valid for **every** \(x,c\) with these prices. It considers all 72 pairs of half-depths \(4\le r_{\rm ord}\le12,\ 4\le r_{\rm mark}\le11\). The lower limit includes the explicit four/six-step term in the short part. Exactly the pair \((12,11)\) can pass at \(4/5\) in this rectangle. From \(q_2\le\beta/6\) we have \(r(4/5)\ge15/77\). The interval \(x\le194000/10^6\) therefore fails the fugacity test. For every ordinary depth at \(x=1/5\) already \(2U\ge1\). Each \(U\) increases up to the pole of \(T\), after which the tail series fails to converge. On the remaining 33 rational subintervals \([l,h]\), write \(J=P+x^{14}\) for each proposed price. The coefficients of \(U\) after cube removal, and of \(Z,H\), are nonnegative. Thus wherever the denominator is positive, \(J\) increases and
\[
 x e^{-\kappa c}\le h/(1+\kappa J(l)).
\]
The kernel checks either failure at the left endpoint or that this upper bound is strictly less than \(15/77\) on each interval. This is the interval version of the price monotonicity argument in row 2173 §6. [Falsifier.lean](../ym4d-walk45-lean/Falsifier.lean)

| Certificate per seed | Arc × cell × bin states | Time slices | Radix digits | Work checked |
|---|---:|---:|---:|---|
| Ordinary, \(q=257\) | 49,344 | 23 | 1,134,912 | 192 rotations and 32 six-slot sums |
| Marked, \(q=41,\ d=8\) | 2,015,232 | 21 | 42,319,872 | 1,536 bit-swap stages, 192 rotations and 32 six-slot sums |

Each row is needed for two seeds. Each six-slot sum checks six recurrence equations. On a four-step, three-cell pilot, one four-arc batch took 0.441 seconds with zero parity bits (576 states in the whole graph) and 0.446 seconds with two bits (2,304 states). On the full marked instance the same batch takes about six seconds. Changing one bit in a witness while keeping its claimed transported value made the kernel reject the equation. These measurements guided the build. The successful proof depends on the emitted Lean theorems.

## Covering graph, classes and folded counts

Use the graph of the two selected link colours from row 2172 §2 and row 2173 §§1–2. A vertex is a selected link midpoint. A directed arc specifies an incident plaquette and goes to its other selected link. Its mark is the symmetric difference of its two complementary links, viewed in the binary vector space on all unselected links. From an arc there are five legal successors, including a closing transition when the word is cyclic. Assign a transition the mark of its **source** arc.

Here is the finite representation of the covering lattice. In doubled midpoint coordinates a link \(p\) has one odd coordinate, say \(i\). Its colour is
\[
 i\mathbin{\mathrm{xor}}
   \bigoplus_{j=0}^3
   \left[(\lfloor p_j/2\rfloor\bmod2)\,J(i\mathbin{\mathrm{xor}}j)\right],
 \qquad J=(0,2,3,1).
\]
Write \(p=4t+s,\ s_j\in\{0,1,2,3\}\). Retain \(s\) and one cell
\[
 j=(t_0+7t_1+19t_2+43t_3)\bmod q .
\]
A translation by \(4t\) in doubled coordinates preserves the labelled six incident slots. Each path starting at a fixed lift is determined by its sequence of slots, so projection is injective on these rooted **words**, even when it identifies endpoints. A closed word on the lattice gives a closed word in the quotient. For the marked quotient give every complementary link of type \(l\) and cell \(j\) a vector in \(\mathbb F_2^8\). Its bit \(k\) is bit \(j\) of `linkPlanes[l][k]`. This defines a linear map on parity marks. Every zero mark lands in bin zero. Every word with a particular mark \(h\) lands in the bin of \(h\), including when a nonzero \(h\) lands in bin zero. Hence the zero-bin count and the largest-bin bound majorize the required two counts. No injectivity or statistical independence of the parity labels is assumed.

The geometry checker constructs the 64 link residues, partitions them into 32 selected and 32 unselected, and checks all 192 oriented arc slots against the four sides of their actual plaquettes. It checks reversal, displacement of the target cell, and types and cell offsets of both complementary links. It verifies the signed axis permutation and integral translation for every proposed class map on all residues. An even translation in doubled coordinates preserves the lattice of links and plaquettes. The residue test proves the asserted colour-pair mapping on every lift. From each nonrepresentative arc a parent of strictly smaller rank and a checked isometry give reduction to seed \(A=0\) or \(B=4\). Translations by whole cells align the chosen lift. The analogous check reduces each unselected anchor to link 0. Further checks give all six selected colour pairs, reversal preserving the arc class, four \(A\) and two \(B\) out-arcs at every selected vertex, and eight \(A\) and four \(B\) through-arcs at every unselected anchor, counting both directions. A class map is applied to the lifted word **before** projection into the quotient attached to its seed. It need not preserve the parity labels, the linear form defining the cells, or the unequal physical periods. [Geometry.lean](../ym4d-walk45-lean/Geometry.lean) and [Basis.lean](../ym4d-walk45-lean/Basis.lean)

The physical lift is row 2173 §2. A step moves a midpoint by at most 1 in ordinary lattice \(\ell^1\) distance. A closed word of length at most 24 has displacement zero since each nonzero period vector has length at least 26. Equal ends of a pair of paths from one arc lift equally for \(2r\le24\). For marked pairs at \(r\le11\), every complementary link is within \(r+1\le12\) of the starting head, and projection is injective on the common box of sides. For closed words rooted through a fixed \(l\), the marks of all lengths used here lie in the same box of radius \(n/2+1\le12\) about a fixed lift of \(l\). Consequently a fixed physical mark has one lifted meaning also when different roots or lengths are compared. The long middle segment below is estimated on the physical torus itself.

For a seed \(a\), the certificate starts its time-zero mass on \((a,0,0)\). Transport a source arc's histogram by adding its face mark, shifting its spatial cell and passing it to its reverse slot. Write \(d_{b,n}\) for arrivals at slot \(b\). At each of the six out-slots \(b\) of node \(v\), the defining equation in each cell and bin is
\[
     w_{b,n+1}+d_{b,n}=\sum_{i=0}^{5}d_{6v+i,n}.
\]
This removes just the forbidden reverse. With the initial data the equations uniquely determine every coefficient, by induction on \(n\). At the seed, cell zero, the height-\(n\) coefficients count cyclic words through that seed, including the closing nonbacktracking condition and its source mark. The recorded pair at each positive even height consists of the exact zero-bin value and an upper bound on **all** bins. The four emitted family theorems verify two ordinary seeds through length 22 and two marked seeds through length 20. [Tables.lean](../ym4d-walk45-lean/Tables.lean)

The checker packs coefficient \((j,h,n)\) in radix \(2^{64}\) at digit \((j2^d+h)(N+1)+n\), where \(N\) is the last time. Each family theorem exhibits one pair of functions `history` and `sent` for every transport, recurrence and output equation. The following details explain how the checked integer equalities imply the coefficient equations.

- `tile` repeats a bit pattern by concatenation, splitting the copy count at its integer half. At each step of `spread` a group of \(2g\) source bits starts at a multiple of \(2g\) times the stride. The lower \(g\) stay in place, and the upper \(g\) shift by \(g(\mathrm{stride}-1)\). At the last step source bit \(j\) occupies position \(j\,\mathrm{stride}\). If `tag` is this sparse selector, \((\mathrm{tag}\ll\mathrm{cell})-\mathrm{tag}\) fills exactly the selected cell blocks, including adjacent selections.
- In each selected cell the \(k\)-th parity update swaps sibling bin groups at bit distance \(s=64(N+1)2^k\). XOR the difference of the two groups into both positions, masking to the lower sibling and the selected cells. The bit comes from the stored vectors of the two complementary links at their checked offsets. One cyclic rotation then adds the source arc's spatial displacement to every bin. This permutes the time lanes together.
- `allowedWord` checks length and the top three bits in every digit. Each digit is below \(2^{61}\) and its transports obey the same bound. Six summands and the two summands on the left are below \(2^{64}\). No interdigit carry affects a recurrence. A one-digit shift aligns successive heights. The mask discards the last digit at every spatial/mark location. `rowEq` checks time zero separately at every location.
- `returnBound` selects one time at cell zero in every bin, tests the bottom bin against its stated value, and checks each upper bound with a guard bit \(2^{63}\) per selected digit. The guard exceeds each value, so no subtraction can borrow from the next digit. The surviving guard bits express all the inequalities simultaneously.

Thus an error in the proposed histories or the numerical bounds either leaves the stated upper bound true or fails a kernel equation. The Python writer, NumPy, the choice of labels and the binary numeral reader supply witnesses. The reader returns only Lean natural-number literals. [Direct.lean](../ym4d-walk45-lean/Direct.lean), [Packed.lean](../ym4d-walk45-lean/Packed.lean) and [Witness.lean](../ym4d-walk45-lean/Witness.lean)

## The prescribed mark at lengths four and six

A separate small calculation saves one price term. Fix the lifted unselected anchor \(l=0\). For a starting face through \(l\), offset its starting cell so that the complementary side \(l\) has cell zero. Encode its prescribed mark in the 257-cell quotient by toggling bit \((32j+l')\bmod127\) for every complementary link with cell \(j\) and type \(l'\). This linear projection of marks is common to all 12 starting arcs. The value of one fixed physical \(h\) can therefore be compared across different words.

`shortWords` contains eight labelled words of length 4 and 336 of length 6. The checker reads the successor slots as base-six digits, rejects immediate reversals, requires the final state to be the initial arc and cell, and checks strict ordering of the codes within their length and starting arc. A word returning to the same arc residue after at most six transitions has ordinary displacement \(2z\), \(\|z\|_1\le3\). The checked finite implication \(z\cdot(1,7,19,43)=0\bmod257\Rightarrow z=0\) on that ball proves that the listed words really close on the lift. For completeness the ordinary seed bounds give at most \(8\cdot1+4\cdot0=8\) at length 4 and \(8\cdot28+4\cdot28=336\) at length 6. Thus all actual words appear. [Short.lean](../ym4d-walk45-lean/Short.lean)

Every four-word has a projected mark in `flatMarks`, of multiplicity at most two for each mark value. No six-word has a projected mark in that set. Outside the set the main marked check at length 6 bounds a particular mark by \(8\cdot4+4\cdot4=48\) words. By the incidence factor 2 of row 2173 §4, the whole price through these two lengths is at most \(\max(4x^4,96x^6)=4x^4\). Both price certificates check \(96x^2\le4\). This short separation and later lengthwise bin maxima replace all the original per-mark profile and maximal-element tables.

## Collision bounds and the three walk prices

For \(n=2i\) let \(o_A,o_B\) be ordinary zero-bin counts, \(z_A,z_B\) marked zero-bin counts, and \(m_A,m_B\) the all-bin upper bounds. Define
\[
 O_i=4o_A+2o_B,\qquad B_i=4z_A+2z_B,\qquad G_i=4m_A+2m_B .
\]
These bound the six selected-root counts. The twelve through-arc bounds are twice these numbers. For example at length 12 the ordinary bound is \(536764\) and the zero-mark bound is \(4876\). These are quotient bounds on the covering-lattice counts.

For either \(V=O\) or \(B\), the sum of the squared \(r\)-step row norms over the six out-arcs at a node is bounded by
\[
 {\cal D}_r(V)=6\,5^r+16\sum_{i=2}^{r-1}(r-i)5^{r-i-1}V_i .
\]
Use row 2159, “Ordinary returns and the two rooted prices,” and row 2165, “Keeping visit factors through the rooted exploration,” checked structurally in row 2166 §§3,6 and row 2173 §§2–3. Identical path pairs contribute \(6\,5^r\). For two different paths with the same endpoints, delete the longest common initial and terminal pieces to obtain a cyclically nonbacktracking core of length \(2i\). For equal full marks its core has zero mark. Each placement has at most four choices at the split, four at the join, and five per additional common step. The \(r-i\) placements give the displayed coefficient. Re-root on a sufficiently large equal-sided auxiliary torus and divide by the number of nodes (and sheets in the parity cover). All selected vertices have the same short sums by the verified isometries. The same types in the same proportions give twice this bound at the twelve through-arcs. Reversed arcs have the same class. This uses the quotient only for the core bounds. The collision counts themselves refer to actual lifted paths. The kernel obtains
\[
     {\cal D}_{12}(O)=52213455096838,\qquad
     {\cal D}_{11}(B)=17928105998 .
\]

At a chosen upper coupling \(\beta_0\), put
\[
 t_0=1+\beta_0^2/24,\quad \rho=2t_0/3,\quad
 \alpha=1-3(1-\rho)/625,\quad \kappa=2+(7/10)(1+\rho),
 \quad w=25x^2,\quad T=(1+w+w^2)/(1-\alpha w^3).
\]
For \(n=2r+k\), split at \(r\) transitions from either end. Apply the between-block visit factors first. Drop the remaining factors on the exterior portions by bounding them by one. Among the five-way continuations there are at least three allowed square laps of length four from each junction and five choices at each of the next two steps. Those 75 six-step segments have a repeat and cost at most \(g(2)=\rho\). The row and column sum estimate bounds the middle norm by \(5^k\alpha^{\lfloor k/6\rfloor}\), also in physical mark space. Reversal translates the terminal mark by a fixed value at each end arc and preserves the squared norm. Cauchy–Schwarz followed by arithmetic–geometric mean bounds the two exterior factors by the average of the forward and reversed collision norms squared. Only even \(k\) occur, and summing them gives \(T\), including \(k=0\). This is the written six-step and tail proof of row 2166 §3, row 2172 §3 and row 2173 §3. In particular it includes windings of every allowed period from length 26 onward.

The rooting of powers and the even-incidence division at an unselected root are row 2172 §3 and row 2173 §4. A \(j\)-fold power weighs \(4x^n/j\). Including all its visits costs \(2x^n\) per oriented rooted word. A zero-mark walk through an unselected anchor has even positive incidence. For a prescribed nonzero \(h\), choose \(l\in h\) and bound its mass by twice the through-count. Consequently ordinary selected visit mass is bounded by \(S\), unselected incidence mass by \(2S\), zero-mark mass at either root by \(Z\), and the mass for one prescribed nonzero mark by \(H\), where
\[
\begin{aligned}
 S&=2\sum_{i=2}^{11}O_i x^{2i}
       +2{\cal D}_{12}(O)x^{24}T,\\
 Z&=2\sum_{i=2}^{10}B_i x^{2i}
       +2{\cal D}_{11}(B)x^{22}T,\\
 H&=4x^4+4\sum_{i=4}^{10}G_i x^{2i}
       +4{\cal D}_{11}(B)x^{22}T .
\end{aligned}
\]
The length-two bounds are zero. In \(H\) a fixed \(h\) uses the common four/six-step price proved above. Each later length may use its own upper bound. No equality between the orbit of a mark and an orbit of its parity labels is used.

## From the prices to full rooted KP

Here \(M_\beta(S)=\sum_{\{k_p\}}\prod_p|b_{k_p}|\left|\int\prod_p\chi_{k_p}(U_p)\right|\), summed over positive face labels, using normalized Haar measure. Row 2159, “Choosing the cuts” and “Full KP in each gauge,” checked by row 2164 Q1, Q2 and Q5, gives the forest identity and \(E'_s\le7F/10,\ E'_u\le F\), with \(F\) occupied plaquettes. Row 2165, “Keeping visit factors through the rooted exploration,” and row 2166 §§1–2 give the fixed-colouring singlet majorant and merge ratio \(g(i+j)\le\rho g(i)g(j)\) for positive \(i,j\). They retain the slot multiplicity factorials and the \(4/j\) weights from rows 2116–2119. Taking absolute values after the fixed-colouring Haar integration makes this majorant uniform in the plaquette signs.

The twelve unit cubes through a link contribute exactly \(48x^6\) from the selected visit allowance and \(96x^6\) from the unselected incidence allowance. Their visit factors equal one and their marks vanish. Each nonsingleton minimal block consists of nonzero-mark walks. Set
\[
 U=S-48x^6,\qquad P=Z+\frac{UH}{1-2U}.
\]
A singleton costs \(Z\). The first walk of a longer block costs \(U\) after the incidence division, each intermediate one costs \(2U\) and the last costs \(H\) for its prescribed residual mark. Every block acquired at a selected pop shares a visit with the block that placed the link in the queue, allowing one factor \(\rho\) for the acquisition. These are row 2166 §4 and row 2173 §4, with the powers and identical copies counted there.

Take pop prices \(s=\rho c,\ v=c\). For \(K\ge F\) strands,
\[
 (c+s)E'_s+(c+v)E'_u
 \le [\,2+(7/10)(1+\rho)\,]cF\le\kappa cK .
\]
Thus \(r(\beta_0)e^{\kappa c}\le x\) pays the strand cost, \(2U<1\) sums the block series, and \(P+x^{14}<c\) makes the planted mass strictly less than \(a=c-x^{14}\). Summing the retained-root estimate over the retained links of each test polymer gives the inequality stated at the start. This is row 2165, “The full rooted price and its endpoint,” as checked in row 2166 §§7,9 and rows 2172 §4 and 2173 §§4–5.

## Rational endpoint checks

For \(z=\beta_0>0\), the positive Bessel series and recurrence of row 2173 §§5–6 give \(0<q_j=I_{j+1}(z)/I_j(z)\le z/(2(j+1))\) and \(q_j=z/(2(j+1)+zq_{j+1})\). Start with \(q_5\le z/12\) and make four decreasing substitutions. Their composition gives an upper bound \(r_{\rm hi}\) on \(r(z)=q_1\). For \(y=\kappa c\) the alternating exponential series gives \(E_{\rm lo}=1-y+y^2/2-y^3/6\le e^{-y}\). The kernel checks \(0<y<1\), \(E_{\rm lo}>0\), all positive denominators including \(1-\alpha w^3\), and the three endpoint inequalities after clearing the denominators. It also checks the strict, outward rational margins below. [Prices.lean](../ym4d-walk45-lean/Prices.lean)

| \(\beta_0\) | \(x\) | \(c\) | Upper \(2U\) | Lower \(c-x^{14}-P\) | Upper \(r_{\rm hi}\) | Lower \(E_{\rm lo}\) | Lower \(xE_{\rm lo}-r_{\rm hi}\) |
|---|---|---|---|---|---|---|---|
| \(4/5\) | \(991/5000\) | \(26541/5000000\) | \(2654052/10^7\) | \(6085368/10^{15}\) | \(194871275771/10^{12}\) | \(983266230292/10^{12}\) | \(12091073886/10^{15}\) |
| \(800053/10^6\) | \(4955413/25000000\) | \(2667067453/500000000000\) | \(2671694/10^7\) | \(987/10^{15}\) | \(194883532378/10^{12}\) | \(983185154671/10^{12}\) | \(7497265/10^{15}\) |

For each row the positive-series bound on \(y_{\rm Wilson}/r\), \(y_{\rm Wilson}=|\beta|/4\), permits \(t_0=1+\beta_0^2/24\) throughout the interval. The Bessel ratio increases with nonnegative \(|\beta|\) by the tilted Haar variance argument in row 2173 §5. At zero the activity of every nonempty support vanishes. This extends the endpoint proofs to all real \(|\beta|\le\beta_0\).

## Replay and trusted base

From the lane directory, with Lean 4.36.0 and Python with NumPy installed, run

```sh
scratch=$(mktemp -d /tmp/ym4d-walk45-proof.XXXXXX)
python3 -B ym4d-walk45-lean/replay.py "$scratch"
```

The replay uses the checkout’s existing `ym4d-walk45-check/geometry.py` to propose geometry data. It checks the Lean version, generates the witnesses and the Lean sources for their local identities, compares the small data files with the checked-in copies, and builds every module in the empty scratch directory. It checks for errors and omitted axiom receipts. Large binary witnesses and object files stay in scratch. Individual compiler logs are in `$scratch/logs/` and timings in `$scratch/timing.tsv`. The final theorem assembles geometry, short separation, the four recurrences and both exact budgets and fugacity tests. [Conclusion.lean](../ym4d-walk45-lean/Conclusion.lean) and [replay.py](../ym4d-walk45-lean/replay.py)

The complete run checked 339 Lean modules. The sum of measured subprocess times including witness generation was 725.778 seconds. The two ordinary families took 45.048 and 44.135 seconds, and the two marked families took 297.716 and 297.071 seconds. The geometry took 17.616 seconds, the short-word check 16.722 seconds, the endpoint arithmetic 0.654 seconds and the 71 depth exclusions 1.325 seconds. The highest sampled RSS for the successful run was 2,585,493,504 bytes in a four-arc marked transfer. A fresh run of the deliverable generator reproduced all 1,536 witness files and 331 generated Lean sources byte for byte. The 11 checked-in Lean files also matched the sources used for the replay.

The computational trusted base is the Lean 4.36.0 kernel at `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, including its built-in natural/integer numeral reduction and the ordinary logical axioms listed by the kernel. Every new theorem is immediately followed by `#print axioms`. The finite checks use kernel reduction of `decide` and equality, followed by ordinary proof-term assembly. All closed price and falsifier theorems report no axioms. The certificates use no compiled decision procedure, `native_decide`, `Lean.ofReduceBool`, or admitted proposition. The analytic KP implication is the written argument above from the cited checked rows.

The replay produced 397 axiom receipts, all reproduced verbatim in the ledger. Of these, 22 have no axioms, 359 use only `propext` and 16 list `propext, Classical.choice, Quot.sound`. [Complete axiom ledger](../ym4d-walk45-lean/axioms.txt)

```text
'Walk45.family0' depends on axioms: [propext]
'Walk45.family1' depends on axioms: [propext]
'Walk45.family2' depends on axioms: [propext]
'Walk45.family3' depends on axioms: [propext]
'Walk45.checkedBoard' depends on axioms: [propext, Classical.choice, Quot.sound]
'Walk45.checkedShort' depends on axioms: [propext, Classical.choice, Quot.sound]
'Walk45.finiteWalkCertificate' depends on axioms: [propext, Classical.choice, Quot.sound]
```

An exploratory replay of row 2169's existing `FourierChecks.lean` with `-j1 -M 5000` issued a kernel memory error on its later theorems. Its observed peak RSS was 5,434,032,128 bytes, exceeding the requested process cap despite those flags. That incomplete replay supplies no premise here. For the replacement certificate the sequential runner adds a sampled RSS watchdog at 4,200,000,000 bytes to the same Lean flags and fixes numerical-library threads at one.

RESULT: Full rooted KP for row 2165’s majorant is proved for every real |beta| <= 800053/1000000 on the specified tori, signs and forest gauges, including 4/5. All finite inputs and both price tests are checked by the Lean 4.36.0 kernel with aggregate axioms [propext, Classical.choice, Quot.sound], using the cited written KP argument. The stronger 80361/100000 endpoint still needs a kernel certificate. The continuum Yang–Mills mass gap remains open.
