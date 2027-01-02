# Repo search

Row 1857, research text at `edfd87b42`. The row-specific prior-work file was absent. The lane prefix for `library/` and `lean/` is `.claude/science/physics-loops/ym4d-hard-route-20261030/`.

- **CITED.** Searched `origin/main` (`8b11ae2bb95e`), `pr/10114` (`f76f6c649cff`), `pr/10133` (`89faef229ff6`), `pr/10134` (`1e70c7211a2c`) and `pr/10141` (`c73ad7b177d9`). Terms included `88/201`, `0.43781`, `StripEdge438`, `strong-lean438`, `335925`, `999945`, two-row Wilson strips, gauge-fixed walk sums, weighted block tests and OL-S1. The sole text hit for the numerical search was the unrelated cos2 entry at `docs/ai_methodology/raw/prompts_session_049708ba_jonreilly.md:1711`, on all five refs. The Lean search returned no hits. The endpoint search outside this lane in the pinned checkout also returned no hits.
- **CITED.** On main, Theorem W gives uniqueness and covariance decay at rate $\log(1/\delta)/(2(R+2))$ with a polynomial prefactor if the weighted cube test (W) holds with $\delta<1$. Line 212 leaves its Wilson input beyond the single-link regime open. Condition (33) for a soft coarse kernel gives exponentially weighted response below one if $q+8s_L\lambda^2<1$. Both results take different numerical inputs. See `research/mass-gap/library/gap-ds-gauge.md:91` and `docs/SU2_TWO_REGION_BOUNDARY_RESPONSE_BOUNDED_THEOREM_NOTE_2026-11-08.md:497`.
- **CITED.** On `pr/10133`, Proposition S gives $C_{ij}\le\beta/2$ and $q\le9\beta<1$ for $0<\beta<1/9$, conditional on OL-S1. It uses single links. See `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md:173` and its summary in `MASS_GAP_CROSSOVER_REDUCTION.md:188` in the same directory.
- **CITED.** In the pinned lane, row 1843 gives the hand proof at $88/201$. Check 1853 upholds it and reports a separate finite-circle check at periods 512 and 513. The ledger and SU(2) ladder point back to these two sources. Carbon's square uses different forests. Row 1852's Lean receipt covers the fixed $3\times3$ square up to $23563772/56507365$, with peak footprint 1.21 GB. The reusable method is to let the kernel check small integer statements. See `library/gap-strong-edge-astra62.md`, §3, `library/gap-strong-edge-astra62-check-opus.md`, (a)–(b), `library/gap-band-ledger-opus.md:211`, `library/ladders/SU2.md:42` and `lean/strongedge/RECEIPT-Square3x3Edge.md`.
- **CITED.** The 8 November inventory covers RG geometry, including history strips. The registry assigns TWO-PER to row 1520 for a purity inequality along a trajectory. The search found no other owner for this finite certificate. See `library/prior/repo-search-2026-11-08.md`, §6, and `library/open-registry.md:1020`.
- **CITED.** The outline index returned no entry for the strip or the endpoint. Neighbouring entries identify the inverse-square component bound and the example with density $E e^{-E}$ and correlations $(1+t)^{-2}$ down to energy zero. The account asserts $H\ge0$ and excludes a mass gap from its conclusions. These are distinct statements. See `library/sa-index/chunk-01.md`, `chunk-06.md` and `obligations.md` in that directory, then Sussman and Alpoge with Claude and Codex, `YM4_sketch_500.tex:588–599,7027–7037` and `theorem_0_complete_account_raw_I.tex:2698–2712` at the supplied revision `31a47c543775`.

## Plan

1. Check the registry, the common prior-work record and the specified repository refs for the statement and the method. Use the outline index to locate the relevant source passages.
2. Match each numerical claim in rows 1843 and 1853 to its exact inputs. Check the existing Lean encoding in row 1852.
3. Write one standalone Lean certificate for the rational bounds at β = 88/201. Check the arithmetic by a separate exact calculation and inspect the proof dependencies.
4. Record the trusted base, the hand-analysis boundary and the pending Mac mini run. This is research text and grants no status.

## Series and square bounds

The unpinned Green matrix counts walks that return to their starting section. Let $T$ be a section block, $R=(I-xT)^{-1}$ and $x=22/201$. A walk with $2n$ axial steps can return in $\binom{2n}{n}$ axial step orders. It has $2n+1$ runs within sections, including the runs at both ends. Summing over these runs gives $\binom{2n}{n}x^{2n}R^{2n+1}$. The ordinary-strip bound $8x<1$ permits this grouping. The same formula holds on each scalar mode.

The file sums $0\le n<32$ with exact integers. In the rational basis $T=\left(\begin{smallmatrix}h&j\\1&0\end{smallmatrix}\right)$ it uses $T^2=hT+jI$. With weight $w=(4,1)$ it tests $Rw\le3w$ and $\lVert 2xR\rVert_w^2\le1/3$. For a scalar mode the same bounds hold. Since $\binom{2n}{n}\le4^n$, term $n$ costs at most $3/3^n$ in this norm. The omitted diagonal tail is at most $9/(2\cdot3^{32})$. The weight ratio for the lower-left entry is $1/4$, so this tail bound covers $e$ as well. Both endpoints must fit strictly inside each printed $10^{-7}$ cell.

| Lean statements | Numerical input in row 1843 |
|---|---|
| `z_checked` | Solves the three equations for $z_N,z_M,z_O$ in (4). The first 32 terms of the eliminated scalar equation plus its exact remainder equal $z_N$. The remainder lies between zero and $10^{-12}$. |
| `even_radical`, `odd_radical` | Checks $A,B,C_0,H_0^2$, all eight square remainders, the $10^{-5}$ cells for $H_0,J_0$, and both rational endpoints for each of $a,d,e$. |
| `even_walk`, `odd_walk` and the four scalar walk theorems | Gives the same six integers for $a,d,e$ by the return series. Gives the four integers for $g_0,g_1,g_{-1},g_{-3}$. `scalar_squares` tests the four square brackets separately. |
| `orbit_bound`, `return_term_bound`, `tail_gap`, `completion_in_cell` | Bounds every power on the weight vector, every term of the norm majorant and any finite number of omitted geometric terms. Any rational remainder from zero through the tail bound stays inside the same cell. |

## Pinning and rounding

The square checks use the positive remainders printed in §3. Each test has the form “larger square = smaller bound + positive remainder”. The projection uses the integers recovered from the walk sums. Subtraction pairs the lower endpoint with the upper endpoint of the subtracted term, and the upper endpoint with its lower endpoint. Products check nonnegativity. Quotients check that the lower divisor is positive. The file carries these checks through both pins.

An exact fraction replay gave $G'_X>144609075645/10^{12}$ using the signs of (7) as printed. This clears the required lower bound $144609/10^6$. The same replay put the upper endpoints for $p,k,o$ below $335923300967/10^{12}$, $342807618153/10^{12}$ and $328064732696/10^{12}$. The certificate also tests the coarser products made from the seven printed bounds. These checks preserve the rounding used in the hand proof.

`seven_bounds` checks $z'_N<0.394479$, $z'_O>0.420119$, $G'_{NN}<1.104010$, $G'_P>0.163875$, $G'_X>0.144609$, $G'_{OO}<1.109150$ and $G'_{NO}>0.175337$. Then `cost_bounds` and `strip_bounds` check $p<0.335925$, $k<0.342809$ and $o<0.328066$. Each terminating decimal here denotes an exact fraction.

## Finite circle

The hand proof matches walks through length 239. The arithmetic then adds $t=176/2^{40}$ per event to the printed cost caps. The table gives the resulting rational upper bounds. The two normal directions share the first row.

| Direction | Upper bound with the event tail | Lower bound on $q$ minus that upper bound |
|---|---:|---:|
| Normal | $1073651630202409/1073741824000000$ | $28999519/10^{12}$ |
| Short | $1072604731924009/1072668082176000$ | $4058578/10^{12}$ |
| Axial | $687194767415/1099511627776$ | $374944999949/10^{12}$ |

The short row has the smallest margin. The file also tests the common allowance $4t<10^{-8}$. It applies the sharper per-event tail bound $176(176/201)^{240}$ directly to the cost intervals from the series.

**PROVED (hand arithmetic).** For example, subtraction of the short upper bound from $q=999945/10^6$ gives $108837686783/26816702054400000>0$. The three bounds above include the circle tail.

## Hand analysis and trusted base

- **CITED.** Rows 836 and 841 supply the gauge-forest and single-link comparison, Lemmas F, GF and Remark GF′(1), with the corrected seminorm inequality. Theorem R(a,d) supplies the update and telescoping argument. Lemma M* supplies the folding argument. Corollary V1 gives the SU(2) link price $\beta/4$. See `library/gap-blockcrit-opus.md`, §§2–5, `library/gap-blockcrit-check-astra.md`, §§1, 5, 7, and `library/gap-vmf-lip.md:209`.
- **CITED.** Row 1843 builds the two-row periodic strip, chooses an admissible tree for each exterior event and counts the incidences. For every long period $r\ge512$ it matches the walk sums through length 239. It derives the mode projections (7) and the first-arrival identities (5)–(6). These steps identify the numerical inputs with the Wilson walk sums. Check 1853 also reports a separate plaquette construction on circles 512 and 513. See `library/gap-strong-edge-astra62.md`, §§1–3 and `library/gap-strong-edge-astra62-check-opus.md`, (a)–(b).
- **CITED.** Row 1843 then compresses by orientation, lifts a positive left vector and pairs response steps by time reflection. This gives the tilt estimate and rate $1/150$. The file includes the rational factors in those estimates. The comparison proof, the transfer argument and the seed and purity conclusions remain hand analysis for the untwisted Wilson law. See `library/gap-strong-edge-astra62.md`, §§4–5.
- **ARGUED (formal source, kernel run pending).** The public declaration is `StrongEdge.Strip438.stripEdge438` in `lean/strongedge/StripEdge438.lean`. A separate Python replay used integer square roots, rational linear elimination, full two-by-two matrix powers, binomial coefficients and all four corners of each interval operation. It reproduced the printed cells, strict bounds and row margins. This is an author check. The formal trusted base is the Lean kernel, the `Init` declarations used and any axioms reported for the full theorem. Closed comparisons use `decide +kernel`. The induction proofs also produce kernel terms. The file uses no native evaluator, proof placeholder or added axiom. Its final command is `#print axioms StrongEdge.Strip438.stripEdge438`.
- **GUESSED (resource use).** The small matrices and five levels of binary summation should fit the 4 GB budget. Peak memory, compilation and the axiom listing await the lead's run with Lean 4.36.0. From the lane directory the command is `lean -j1 -M 4000 lean/strongedge/StripEdge438.lean`. Per `GOAL.md`, the formal computation remains a gap until that run succeeds.

The Lean source for that run has SHA-256 `ed5c7c06eca0ecc0985081bb6174d09080a4543d5360d20790851654ca6aff89`.

RESULT: At β = 88/201 the exact rational replay clears q = 0.999945 in all three directions. The standalone Lean certificate covers the finite numerical core of row 1843. Kernel verification and peak memory are pending. Research text only.
