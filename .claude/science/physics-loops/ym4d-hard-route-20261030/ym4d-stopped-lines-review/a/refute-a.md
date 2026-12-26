# Hostile referee report on the beta <= 17/20 proof (transfer.md 34126-35640)

Labels: VERIFIED (I re-derived it myself; where a test program is named, I also tested it), WRONG, NOT VERIFIED (what is missing).
"By hand" means re-derived on paper by me, no numerical test. Programs are in `work/refute-a/`, written from the text and not from the Lean files.
MC = my own Monte Carlo (statistical, not a proof). All line numbers refer to `record/ym4d-method-transfer-astra63/transfer.md`.

## Verdict

**Correct after two named repairs. The full range 0 <= beta <= 17/20 and all printed constants survive.**

* **R1.** The reflection inequality (1965), lines 34313-34320, is false. Replace it by (1965') of `work/t4/fix-1965.md`. I re-derived (1965') and tested it.
* **R2.** `fix-1965.md` says that two uses of (1965) need checking. There is a **third use, which the note does not repair**: the pointwise
  polynomial majorant U_i in (1991), lines 34865-34884, used for (1989), and its version for smaller beta at line 35427.
  (1965') does not give a bound of that form. Replacing U_i by its average over the eight corner types gives (1989) with the same constants. Proof below.
* I found no other wrong step in 34126-35640. No displayed equation (1957)-(2020) is left unverified.
* I did not re-run Lean. I relied on `work/t4/lean-rerun.log` for "the files compile"; I compared the statements with the text myself.

There is almost no room in the constants: the last line of (2012) gives 0.0081243 (0.00812 if the rounding 0.0915 is skipped). The printed routes need a seed
<= 0.0081386 for (16,32) and <= 0.0081423 for the rate route. So nothing beyond 17/20 follows without better estimates.
The true quantities have a lot of room (see the MC values), so I see no sign that the statement itself is false.

## The two repairs

**R1, proof of (1965') as I checked it.** One axis: site layers with horizontal weights H_0,H_1,H_2, bond layers with crossing weights V_01,V_12,V_20.
Fix the configuration on layer 0. The rest is <phi, K_12 psi> with K_12 a positive kernel, and the weight H_0 is >= 0, so by Schwarz twice
log Z <= log Z[keep site 1 and bond 01, copy them on site 2 and bond 20] + the mirror term. Choose the layer and the side at random.
After the first move the state is H=(a,b,b), V=(v,v; v') with a=H_0, b=H_1, v=V_01, v'=V_12. The next move that changes anything makes V constant = v with
H having two a and one b (probability 1/2), or H constant = b with V having two v' and one v (probability 1/2). After that the expected multiplicities are
conserved, so the final constant pairs are (a,v), (b,v), (b,v'), each with probability 1/3. Averaged over the six first moves, each of the
six incident (site, bond) pairs has probability 1/6. Three axes give the average over 27 cubes and 8 corners. The hypotheses (nonnegative, central,
inversion invariant, positive type) hold for all weights used: C, pD, k_{2b}, 1. Use in (1966): each plaquette lies in 2 cubes and at 4 corners of each,
so sum j = 8|X| and the bound is L z^{2|X|}. Use in (1975): Hoelder with eight exponents 1/8.

**R2.** For a corner type k let U_i^(k) be the polynomial of line 34865 built on the partition of the 81 plaquettes into the 27 triples (c,k), c = cube.
(1965') and the arithmetic-geometric mean give pointwise R <= prod_k (U_1^(k))^{1/8} <= V_1 := (1/8) sum_k U_1^(k). By convexity
V_1^2 <= (1/8) sum_k (U_1^(k))^2 <= (1/8) sum_k U_2^(k). The text's estimates use only that the 27 triples are a partition, so they hold for every k:
E V_1 <= C_1(1+e_1) < 2.31, E V_1^2 <= C_2(1+e_2) < 71.7, constant coefficient of V_1 >= C_1 > 2.28, coefficient at each square boundary
>= C_1 alpha_{1,1} > 0.40, and the same bound for E[V_1(t+s)^2]. Then line 34873 (2R = V_1 + (2R-V_1)) and line 34875 go through word for word.
For beta < 17/20 the coefficientwise comparison of line 35427 is applied to each U_1^(k) and averaged.

## Step table

### CCLXXXVI, from one small trace to large boxes
| Item | Lines | Status | How checked |
|---|---|---|---|
| (1957) | 34139-34145 | VERIFIED | Re-derived: b F(a;H) <= h F(a;B) by power norms in the changed direction, F(b;H)=F(h;B) >= h e(B). `grow.c`: exact 2D Ising tori, 770 cases, 0 violations. |
| (1958) | 34146-34149 | VERIFIED | Left side of (1957) increasing on [0,1); (1958) at X<1 forces x<1 because h g < (b-a) log 2. |
| Route table | 34151-34165 | VERIFIED | `chain.py`: 0.004961, 0.004962, 0.004131, 0.004481, all <= 1/200. Lean routes (a,b,h) and (a,t) compared with the text. |
| (1959) | 34167-34172 | VERIFIED | Volume terms cancel; >= 0 from S(2t) <= S(t)^2; <= 2 log(1+1/200). |
| Period two, positivity | 34236-34241 | VERIFIED | Two different temporal plaquettes per spatial link, two independent transitions; the gauge average is a compression by a projection. No one-layer identification is used. |
| (1960) and compression | 34243-34254 | VERIFIED | S(2) <= (Tr W^2 - M^2)/M^2 since lambda_0 >= M. |
| Mean lower bound | 34256-34260 | VERIFIED | Haar blocks have nonnegative mean. By hand. |

### CCLXXXVII, parity classes and the reflection
| Item | Lines | Status | How checked |
|---|---|---|---|
| (1961) | 34269-34281 | VERIFIED | Block expansion of K^2; only the parity part c = n+m of f contributes. |
| (1962) | 34282-34286 | VERIFIED | Bessel; also in the summed form used at (1994). |
| Forest case | 34288 | VERIFIED | Conditional inner product is gauge invariant on a forest, hence constant. |
| Z_* >= 1 | 34292 | VERIFIED | Nonnegative character expansion with constant term 1. |
| (1963) | 34293-34297 | VERIFIED | Expansion of the signs. |
| (1964), sinh^2 t <= t^2 cosh t | 34299-34309 | VERIFIED | Schwarz; scalar bound also on a grid (`vertex.py`). |
| **(1965)** | 34313-34320 | **WRONG** | Counterexample checked by hand: weight 1+x on the six faces of one cube, 1 elsewhere. Z = 1+2^-10, right side (1+2^-18)^(2/3). Failing sentence at 34318: "This operation copies whole reindexed layers". Repair R1. |
| (1965') (replacement) | fix-1965.md | VERIFIED | Derivation above. `refl.c`, `refl2.c`, `refl3.c`: exact Z2 gauge sums, hill climb (2340 evaluations) and 1500 perturbations of the equality case, 0 violations. |
| (1966) | 34322-34326 | VERIFIED with R1 | Count becomes 8|X| over cubes and corners. The printed sentence about 27 sites refers to the false lemma. |
| (1967) | 34353-34359 | VERIFIED with R1 | Never used later (searched the whole file). |
| One-face bound | 34361-34371 | VERIFIED | Series, and grid (min slack 1.7e-4). |
| (1968) | 34373-34380 | VERIFIED | Tr Q^3 <= HS norm cubed, 2 f f' <= f^2 + f'^2, positive blocks by trace. |
| (1969) | 34382-34390 | VERIFIED | Torus formula sum a_n^9 re-derived; D^2 coefficients. |
| Vertex price table | 34392-34406 | VERIFIED | `vertex.py`: 13538 label configurations, 0 violations of this table and of 34535-34547. |
| (1970) | 34408-34418 | VERIFIED | `torus2.c`: 0.140099 < 0.141, 0.033561 < 0.034. |
| Short supports 6, 9, 36 | 34422 | VERIFIED | `torus2.c`: exactly 6 triangles, 9 squares, 36 pentagons, nothing else up to 5 edges. |
| (1971) | 34424-34430 | VERIFIED | Cylinder and punctured torus densities re-derived. |
| Conclusion for Z_j | 34432-34441 | VERIFIED | Arithmetic redone. |

### CCLXXXVIII, all parity prices together
| Item | Lines | Status | How checked |
|---|---|---|---|
| (1972) | 34484-34488 | VERIFIED with R1 | From (1975), (1978); `sums.py`: 2.614 and 109.2. `hjoint2.c` (MC): sum H_c^2 = 37.1 <= 110, H_0 = 1.86 <= 2.62. |
| (1973) | 34492-34499 | VERIFIED | Parseval on the sign group; R >= 0. |
| (1974) | 34501-34504 | VERIFIED | See 34516-34573. MC integration (`mc3.c`): Y_3 about 1.44 <= 5.2. |
| (1975) | 34505-34514 | proof as printed WRONG, statement VERIFIED with R1 | It uses (1965). With (1965') and Hoelder the constants are the same. |
| (1976) | 34518-34533 | VERIFIED | `scal.py`; second moment at 4b recomputed. |
| Label price table | 34535-34547 | VERIFIED | `vertex.py`. |
| (1977) | 34549-34556 | VERIFIED | `torus2.c`: 0.001094, 0.001875, 0.001875, 0.000897; full nonempty sum 0.129883 <= 0.130. |
| Last layer trace | 34558-34573 | VERIFIED | `torus2.c`: 18 and 42 six-cycles, 6 parallel and 9 perpendicular pairs, no other support. MC (`mc2.c`): 0.763 < 0.765, 1.307 <= 1.31, 1.031 <= 1.04. |
| (1978) | 34580-34592 | VERIFIED | `surf.c`, exact list of all 2^29 closed surfaces: T_0.415 = 1.16942 < 1.188, T_0.26 = 1.00854 < 1.012. |

### CCLXXXIX, higher spins and the random forest
| Item | Lines | Status | How checked |
|---|---|---|---|
| (1979) | 34649-34655 | VERIFIED | Norm of the product map block by block. |
| (1980) | 34657-34662 | VERIFIED | Separate copies on R, common variable on the forest T, orthonormality from gauge invariance on T, then the adjoint. |
| (1981) | 34666-34682 | VERIFIED | Peeling, inclusion probability >= 24^-k 2^-l, r_2 < 1/24. `theta.py`: exact SU(2) 9j test on the theta graph at 0.85 and 3.4, below the bound. `forest2.c`: exact U(1) version of the lemma (same proof, r_2 up to 1/24) on K4, K5 and the 3x3 torus, 7776 parity pairs, 0 violations, close to saturation. |

### CCXC, the short circuits
| Item | Lines | Status | How checked |
|---|---|---|---|
| Walk bound with y, z | 34715-34720 | VERIFIED | (1430) and `cmtex-slice.md` 71-78 re-derived. `twonode.c`: near saturation, 1.361(7) against 1.392 (2D), 1.075(5) against 1.078 (3D). |
| (1984) | 34722-34729 | VERIFIED | Determinant identity; `dk.py`, `tail.py` rebuild the traces 27, 81, 324, 2295/2, 5508, ... from the matrices. |
| (1983) | 34706-34711, 34731 | VERIFIED | Label classes at degrees 6 and 8; evenness allows f_0 on both variables. Also the bound 2.62*0.000082 for equal parities. |
| (1985) | 34735-34758 | VERIFIED | Each entry recomputed (`sums.py`): 0.03607, 0.01078, 0.00782, 0.02630. |
| (1986) | 34743-34747, 34760 | VERIFIED | 0.0475 < 0.048, 0.0180 < 0.019; incidences 1, 2, 10 per edge. |
| (1987) | 34765-34770 | VERIFIED | All 1 + 3 + 3 + 1 terms written out. |
| (1988) | 34771-34783 | VERIFIED | Coplanar, parallel and perpendicular pairs covered. MC (`mc3.c`): 0.414, 1.087, 0.178, 1.000, 0.013 against 0.395-0.431, 1.125, 0.207, 1.02, 0.044. |
| Pentagon bounds | 34785-34792 | VERIFIED | `pent.py`: 18 per plane and direction, at most two others at area 1. MC (`mc2.c`): 0.206, 0.042, 0.002; pairs 0.207 <= 0.43, 0.044 <= 0.18. |
| (1982) | 34702-34705, 34796-34802 | VERIFIED | Four pieces re-derived; `sums.py`: 0.0033161 < 0.003317. MC: Var(K_L) = 0.00254, E K_L = 0.0252 > 0.0228. |

### CCXCI, constant mode
| Item | Lines | Status | How checked |
|---|---|---|---|
| (1989) | 34829-34836 | VERIFIED only with R2 | `sums.py`: 2.3014, 0.4477, 7.895. MC: H_0 = 1.86 < 2.31, H at a square 0.32 < 0.45, norm off these positions 5.0 < 7.9. |
| (1990) | 34840-34861 | VERIFIED | Expansion and operator bounds re-derived; `sums.py` gives 2.8524 < 2.9 (2.8935 with the rounded caps of the Lean file). |
| **(1991)** | 34865-34884 | **WRONG as printed**, repaired by R2 | R <= U_1 with "disjoint triples" is taken from (1965). I have no example where it fails; its proof fails. Everything after it holds with V_1. |

### CCXCII, high labels at short parities
| Item | Lines | Status | How checked |
|---|---|---|---|
| (1992) | 34917-34922 | VERIFIED | Both parities nonempty after removing K_E; k even; trivial winding of c. |
| (1993) | 34926-34942 | VERIFIED | Hoelder and one-link norms re-derived; costs below the caps. MC (`lstar.c`) at trivial and random background: 5, 8, 13, 41 against 41, 78, 195, 1600. |
| (1994) | 34944-34950 | VERIFIED | Three label classes. |
| (1995) | 34952-34957 | VERIFIED | Label classes checked; `sums.py`: 0.0002186. |
| (1996) | 34961-34970 | VERIFIED | Conditional law of the three collinear links; both cases. MC: 0.418 against 0.509. |
| (1997) | 34972-34976 | VERIFIED | Counts 4 + 19 lines and 4 paths (`pent.py`); `sums.py`: 0.0003108, brackets 0.00118, 0.1200, 0.0715. |

### CCXCIII and CCXCIV, counting and prices
| Item | Lines | Status | How checked |
|---|---|---|---|
| (1998) | 34990-34997 | VERIFIED | Two ways: `codes.c` lists all graphs, `surf.c` uses MacWilliams. Same five numbers, none at odd sizes. |
| (1999), (2000) | 35001-35017 | VERIFIED | Re-derived; result as above. |
| (2001) | 35046-35051, 35171 | VERIFIED | `codes.c` on **all** graphs, independent of the orbit lists: 1.4283e-7 < 1.44e-7; square cap 2.444492e-5, total 0.000891. |
| (2002) | 35055-35060 | VERIFIED | `scal.py`: 4.0026 <= 4.01, 0.0890 <= 0.09, 0.00747 <= 0.0076. |
| (2003) | 35062-35075 | VERIFIED | `j2003.c`: 120 random (c,B) on the 3x3 torus, 3 price pairs, 0 violations, worst ratio 0.9996. |
| (2004) | 35077-35086 | VERIFIED | Recomputed; tight but true (1.001707 against 1.00171, 1.48036 against 1.48109). |
| Splits, pairings, exponential | 35090-35102 | VERIFIED | `orders2.c`: brute force over all B with at most 5 edges, compared order by order in the size of B, for one graph c of every symmetry class with k <= 10 (1, 5, 23, 172 classes). 0 violations, worst ratio 0.998. |
| (2005) | 35102-35107 | VERIFIED | Counts from `dk.py`, `tail.py`. |
| (2006), end correction, subtraction | 35111-35135 | VERIFIED | Schwarz at both ends re-derived; `orders2.c` tests the subtraction through size 5. |
| (2007) and W_4, W_6, W_8, G_10 | 35137-35158 | VERIFIED | All D < 10 cases listed; r <= 2 at k = 6, 8 confirmed; `orders2.c`. |
| Primal lists | 35160-35171 | VERIFIED | `lists.py` reads all 201 listed classes and recomputes class identity, orbit size, the ten statistics and the price: 0 discrepancies, every cap above my price. `codes.c` finds the same totals without the lists. |

### CCXCV, the seed
| Item | Lines | Status | How checked |
|---|---|---|---|
| (2009) | 35301-35305 | VERIFIED | 6.13e-8 + tail < 6.7e-8 (`tail.py`). |
| (2010) | 35306-35315 | VERIFIED | `codes.c`: exponent not exceeded for any of the 1804734 graphs at k = 12. `orders.c`: 1542 sampled graphs at k = 12 with different path counts, B up to 4 edges, 0 violations. |
| Signed average | 35317-35327 | VERIFIED | `pairings.c`: pairing sums <= d_k for k <= 12. |
| (2011) | 35329-35337 | VERIFIED | All five d_k reproduced; B_k = 19.9, 36.9, 88.9, 277, 515. |
| k >= 22 | 35339-35344 | VERIFIED | By hand. |
| (2012) | 35348-35358 | VERIFIED | `sums.py`: 0.0083688 < 0.0083723. I listed all pairs of parities: c = 0; 4 edges with 2, 3 or more common edges; 6 to 10; 12 and more. They exhaust (1992). |
| Route, (2008) | 35291-35297, 35360-35365 | VERIFIED | `chain.py`: 0.0048863 and 0.0041310. |

### CCXCVI, all smaller couplings
| Item | Lines | Status | How checked |
|---|---|---|---|
| (2013), uniform prices | 35416-35430 | VERIFIED, item 35427 with R2 | Every monotonicity claim re-derived and checked on 201 couplings (`mono.py`). |
| (2014) | 35434-35438 | VERIFIED | r_n/r_1 increasing, at least three links. |
| (2015) | 35440-35446 | VERIFIED | Affine against convex at the end points; min slack 1.3e-4 on the grid. |
| Final monotone bound | 35448-35453 | VERIFIED | Largest value 0.0081212, at beta = 17/20. |

### CCXCVII and CCXCVIII, all boxes and the limit
| Item | Lines | Status | How checked |
|---|---|---|---|
| (2016), (2017) | 35484-35495 | VERIFIED | Consequence of the next three rows. |
| Clipping | 35499 | VERIFIED | Changed side goes from b to min(L,h) <= h; other sides arbitrary in (1957). So very unequal sides, all >= 3, are covered. |
| Finite route to (90,114) | 35501-35513 | VERIFIED | `chain.py`: all rate tests hold, end value 2.3941e-9. Every integer time in each step is covered. |
| Infinite step | 35515-35522 | VERIFIED | Factor 2.1 suffices; numerically <= 2.015. |
| General boxes and norm | 35524 | VERIFIED | Factor L/(h-t) <= 4L/t; norm from t to infinity. |
| (2018) | 35566-35571 | VERIFIED | By hand from (2016). |
| (2019) | 35575-35579 | VERIFIED | By hand. |
| (2020) and limit | 35581-35592 | VERIFIED | By hand: n >= 5(M+1) is exactly what (2017) needs; four changes cost 8/5; geometric sum. |
| (2021) (outside the requested range) | 35596-35626 | VERIFIED | By hand only, no numerical test. |

## Test programs (in `work/refute-a/`, C files: `clang -O3 -o x x.c -lm`; Python: `python3 -I x.py`)
* Scalars, assembly sums and routes: `scal.py`, `sums.py`, `mono.py`, `tail.py`, `chain.py`. Enlargement inequality on an exact model: `grow.c`.
* Repaired reflection: `refl.c`, `refl2.c`, `refl3.c`. Closed surfaces: `surf.c`.
* Layer supports and prices: `torus2.c`, `vertex.py`. Pentagon geometry: `pent.py`.
* Random forest and product norm: `theta.py`, `forest.c`, `forest2.c`. Sum over J in (2003): `j2003.c`.
* Graph lists: `codes.c`, `lists.py`. Pairings: `orders.c`, `orders2.c` (run with arguments `10`, or `12 300` for `orders`), `pairings.c`, `dk.py`. Walk bound: `twonode.c`.
* Monte Carlo: `mc3.c` (3^3 slice), `mc2.c` (3x3 layer), `hjoint.c`, `hjoint2.c` (parity norms), `lstar.c` (1993).

## Lean statements against the text
Read and compared, definitions and statements: SeedOne, SeedTotal, SeedShort, SeedShortB, SeedChain, SeedChainB (steps 0-2, 10-11 and all route
parameters), LatticeRate, LatticeRateTail, OddBoard, SmallCylinderB, NineSweep, CubicWalk, PlanePriceB, AmplifyPrice, BinaryBits, BinaryEnvelope,
LayerBoost, PriceDropB, Extensions, ForestPrice, EndpointSquare, Crowding, SignedWalk, UniformBandC, OrbitSummary, DualWeightB, EvenSweep, OddSweep,
SquareOrbitB, HexOrbits, OctOrbits, and the case lists of DecOrbitsA-G. **No mismatch with the text found.** The log shows a placeholder axiom only in the two unused drafts.
Lean does not touch (1965): OddBoard checks only dimensions and scalars.

## Not read, not done
* Not read: PriceDrop (superseded), DualWeight and SquareOrbit (failed drafts),
  Nonzero.lean (not in the folder; it concerns (2019)-(2021)), the scratch guides and logs, and the rest of transfer.md and of `record/`.
* I saw other reports in `work/` (for example `refute-b.md`) and did not read them.
* Not done: Lean was not re-run by me. The Monte Carlo values are plausibility tests of the bounds, not proofs. Claims about priority and about
  other experiments were not examined.
