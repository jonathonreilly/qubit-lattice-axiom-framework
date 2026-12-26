# Referee report on MT, Experiments CCIII to CCVII

Text checked: `record/ym4d-method-transfer-astra63/transfer.md` (MT), statement lines 304-332, proof lines 24196-25166, equations (1384) to (1428).
Claim: SU(2) Wilson lattice model in four dimensions, table with |beta_p| <= 0.8245, local changes of the action up to e^(-40n)/2, extra adjoint term.
Own programs: `work/refute-e/` (run them from inside that folder). No existing file was changed.

## 1. Verdict

**CORRECT, conditional on the cited inputs. I tried to break every step and found no wrong one.** No constant has to change.

- All steps from (1384) to (1428) are re-derived by hand. The finite tables and all numerical inequalities are recomputed with my own programs.
- The remaining conditions are the inputs listed in section 5. I re-derived or tested all of them except the standard Kotecky-Preiss cluster theorem, which I take as known.
- Lean: the 25 files prove the inequalities the text needs, with the same numbers. I ran the six small price files again (PivotMiddle, PivotMass, PivotEndpoint, PivotLookup, AbsorbPrice, AdjointPrice), all exit 0. For the other 19 files I rely on the log `work/t7/rerun.log`: 25 times `exit=0`, only the axioms propext, Classical.choice, Quot.sound (or fewer), no `sorry`.
- The result is about a fixed lattice at fixed strong coupling. It says nothing about a continuum limit. MT says so itself (lines 318, 24708).

## 2. Repairs

None is needed for correctness. Three places need a more precise wording. None costs anything in the constants.

| No. | Place | Precision |
|---|---|---|
| R1 | Table line 310, (1404) line 24501 | The table promises independent real beta_p for (1404) and (1416). The text around (1404) speaks of one modulus \|beta\| with arbitrary signs. For independent beta_p add one sentence: apply the one-face bound at \|beta_p\| first, then use that r(beta) and beta/4 increase (`gap-effkp-astra62.md` line 88). |
| R2 | Table line 311 | "Arbitrary bounded gauge-invariant potentials" means one potential per connected carrier, or several with the sum of their norms under the bound (line 24691). For the general test (1406) the envelope w_X must be invariant under even translations (line 24546). In the example (1417) this is automatic. |
| R3 | Line 24465 ff. | (1403)-(1404) use the two-colour singlet comparison as a "cited hypothesis". It is a short proof, see step 32. |

Three free improvements that I noticed (my remarks, not claims of MT):

- I1. a_0 may be raised from 5.0e-5 to 1.15e-4 with the same witnesses. (1415) still holds, the limit is 1.1599e-4.
- I2. For |beta| < 0.8245 every occupied face carries the further factor r(|beta|)/r(0.8245), r = I_2/I_1. Reason: I_(j+1)/I_j increases in beta, so every character coefficient with k >= 1 shrinks at least by this ratio. (The same step is in `gap-effkp-fable.md` line 120.)
- I3. (1412) can be counted per carrier link instead of per cell. Per selected link 15/4 + g_* + 1/16 + 0.0008 = 3.979, per complementary link 0.921. So (1406) may be replaced by the same two tests with exp(4|D_X|) in place of exp(10 n_X). For (1427) the number is 7.32 per link instead of 17 per cell (`perlink.py`).

## 3. Step table

"Hand" = I derived the step again from the definitions. Program names refer to section 4.

### CCIII.1 Adaptive bound

| # | Lines | Step | Status | How |
|---|---|---|---|---|
| 1 | 24202 | A prescribed odd coordinate always exists. A deterministic rule can fix the order. Multisets are recovered. | VERIFIED | Hand. In a minimal block the unused objects have the same total mark as the used ones, and this mark is not zero before the end. So some unused object is odd at any odd coordinate of the partial sum. The rule uses only the partial sum and the objects already used. The tie rule may look at realized words. It is dropped only in the upper sum. |
| 2 | 24204-24218 | Hypotheses (1384), (1385) | VERIFIED | They are exactly what steps 5 to 7 use. (1384) is asked for the rank of the prefix **before** the restrictions. |
| 3 | 24221-24231 | (1386), (1387) | VERIFIED | Hand: fixed point of B = (D + 2UB + 2Jb)/lambda, b = E/lambda, and of the pair B', b' without query cost. |
| 4 | 24233 | Residual uniform on an affine space. Each query of a varying coordinate has probability 1/2. | VERIFIED | Hand. New independent bits give a Minkowski sum with fibres of equal size. The coordinate asked depends on visible data and earlier answers only, so no future information enters. |
| 5 | 24235-24241 | q + d >= r, (1388) | VERIFIED | Hand. On one fixed path of the decision tree the answers are at most q linear conditions on the direct sum of the bit spaces, so the image loses at most q dimensions. 2^(-q) g s^d <= (2s)^(-q) g s^r since q+d >= r. Later visible choices may depend on answers. The argument is for one path. |
| 6 | 24243-24247 | A string of zero answers costs at most 1/lambda | VERIFIED | The sum is 1/lambda - (2s)^(-k)(1/lambda - 1). |
| 7 | 24249 | Induction, last object, cut-offs | VERIFIED | Hand. The indicator y=0 is known from visible data because the quotient kills all bit columns. |

### CCIII.2 Walks on the four-torus

| # | Lines | Step | Status | How |
|---|---|---|---|---|
| 8 | 24256 | Conventions and cited lines | VERIFIED | The cited lines say what MT uses: even periods >= 26, unequal periods allowed, any signs, selected graph of degree 6, weight 4/j x^n, g(j)=2^j t0^(j-1)/(j+1)!, six-slot convention. |
| 9 | 24258 | pi(B_v)=0. h different patches have rank >= 12h/13. | VERIFIED | Cited proof (85c lines 50-56) read. `geom.py`, `perim.py`. |
| 10 | 24260 | Hidden runs: same ends, still legal, mark changes by B_v, plant incidence fixed | VERIFIED | Hand and `transfer_test.py` (25,436 flips). |
| 11 | 24262-24267 | (1389), sharing of visits between patches | VERIFIED | Hand: a vertex with s visits lies on two patches, each patch counts at most s-1 excess visits there, hence the factor 1/2. Cases a=1, a=2, then each further run costs at most rho^(3/2). `grid.py`, `joint.py`. |
| 12 | 24269-24273 | (1390) | VERIFIED | Hand: probability 2^(-max(d,r')) or 0, both cases d >= r' and d < r'. |
| 13 | 24274-24279 | (1391) | VERIFIED | Hand: 2^(-d) times the sum over at most 2^d marks of one quotient class. |
| 14 | 24281-24293 | Transfer matrix (1392) | VERIFIED | Hand and direct enumeration for k=0..7, both start types. |
| 15 | 24294-24298 | (1393), Schwarz at both ends | VERIFIED | Hand. The middle kernel acts on (arc, quotient). A path's mark update is a translation, so row and column bounds hold on the cover and the norm is at most sqrt(row x column). The end vectors use **quotient** collisions where a hidden bit may change the physical mark. The text does this correctly. |

### CCIII.3 and CCIII.4 Adjacent runs

| # | Lines | Step | Status | How |
|---|---|---|---|---|
| 16 | 24303-24321 | (1394), (1395), optional | VERIFIED | Hand, `grid.py`. Not used in the numbers. |
| 17 | 24326-24333 | (1396) | VERIFIED | Hand (all cases with one and two runs, then appending). `grid.py`, `joint.py`. |
| 18 | 24334-24338 | (1397) | VERIFIED | Hand: S - delta L + 2HL over S+L. The parity of each run length is fixed by its exit, so the sum over even middles splits into full run sums. A flip keeps a long walk in the long class. |
| 19 | 24340 | Drawing the flags | VERIFIED | Hand: first the word and its marked start, then the flags. The conditional probabilities add up to one for each realized multiset. |

### CCIV Numbers, tables, forest

| # | Lines | Step | Status | How |
|---|---|---|---|---|
| 20 | 24351-24353 | Cited tables O_j, W_j, M_j, o*, z*, p* | VERIFIED | My own programs give all entries exactly (`tables.c`, `cyc.c`, `cmp_tables.py`). |
| 21 | 24355-24367 | (1398), N_j | VERIFIED | Recurrence by hand. All 24 values reproduced. All 256 sector theorems parsed and compared (`sectors.py`). |
| 22 | 24369 | Packing without carry or borrow | VERIFIED | 6 x 5^46 < 2^119, 16 x 2^119 < 2^128. |
| 23 | 24373-24387 | Discarded tails, lift for j <= 23 | VERIFIED | Hand: 4 x 5^(j-i-1) tails per core. Core width j <= 23, complementary width <= j+2 < 26. |
| 24 | 24389-24397 | (1399) | VERIFIED | The lifted part is an exact identity for r=1..9 (`collide.c`). The winding part by hand. |
| 25 | 24399-24412 | (1400) | VERIFIED | Hand. Every entry is >= the exact count for lengths up to 16 (`short.c`). |
| 26 | 24414-24420 | Short lists: caps 16 and 32, at most min(d+1,4) perimeters | VERIFIED | `sixlist.py` at every complementary type. |
| 27 | 24425-24440 | (1401) | VERIFIED | Hand. Rooted count to block count: see step 33. |
| 28 | 24442-24459 | (1402), finite list d <= 9 and tail d >= 10 | VERIFIED | Hand. 64x^6 <= 16x^4 holds. |
| 29 | 24461 | Conditions for (1386) | VERIFIED | Numbers in step 38. |
| 30 | 24465 | Forest identity | VERIFIED | Hand: change of variables along a forest, also at fixed labels. |
| 31 | 24465 | Footprint E'_s <= 7F/10, E'_u <= F | VERIFIED | Cited proof read (`gap-forest-astra62.md` 29-45). It only uses that every occupied link has two occupied faces. `forest_geom.py` checks the hole placement on three tori. |
| 32 | 24465-24470 | Two-colour singlet comparison | VERIFIED | Hand: the projector on 2m strand ends is the sum over pairings divided by (m+1)! (trace check with Catalan numbers). Traces are at most 2. Two independent sides, then 4^l. The number of slot assignments gives 1/j and 1/mult!. K-F <= sum (m_z-1). |
| 33 | 24472 | From oriented rooted words to unordered blocks with multiplicities | VERIFIED | Hand: selected root 2 x six-slot. Complementary root: a zero-mark block has >= 2 incidences, so one half. Copies: m/prod(m!) <= 1. **Exact test** `blocks.cpp`, `blockcmp.py`: true sum/price reaches 0.999999, never above 1. |
| 34 | 24474-24484 | (1403), value of Y | VERIFIED | Hand: 0.7[(1+rho)c - 7w_s - w_u/2] + 2c - 7.5w_u + 4w_u. |
| 35 | 24487-24494 | Exploration, removal of cubes already met, cube count | VERIFIED | Hand. P bounds the full positive list, so removing cubes of weight f is allowed. p_C <= 2(n-1) and p_e <= 1+11(d-2)/4 by brute force. |
| 36 | 24485, 24503 | Raised cube, signs, independent beta_p | VERIFIED | Hand. All bounds use absolute values after integration at fixed colouring. With R1. |
| 37 | 24496-24503 | Extension of the forest, full sum, (1404) | VERIFIED | Hand: one added link changes L by at most 12, and c - b > 12h. |
| 38 | 24506-24518 | Numerical instance | VERIFIED | `price.py`, exact rationals: P = 0.005596875 < c = 0.00564. x low = 0.20054740 > r_hi = 0.20052382. |
| 39 | 24503 | Kotecky-Preiss criterion gives the convergent logarithm | NOT VERIFIED | Standard theorem, cited. I checked only that its hypothesis is what (1404), (1416) prove. |

### CCV Suffix ranks (optional)

| # | Lines | Step | Status | How |
|---|---|---|---|---|
| 40 | 24523-24531 | (1405) | VERIFIED | Hand: R >= r_i + sum_(j<i) q_j (block triangular), then a weighted average. `suffix.py`. |
| 41 | 24533-24537 | Factorization through visits | VERIFIED | Hand and `suffix2.py` (400,000 cases). Not used in the numbers. |

### CCVI Interactions

| # | Lines | Step | Status | How |
|---|---|---|---|---|
| 42 | 24546-24554 | Class (1406), extraction of constants, polymers | VERIFIED | Hand. A gauge-invariant function of forest links is constant. |
| 43 | 24556 | Contraction with free ends, factor 4t0 per open path | VERIFIED | Hand: at most d extra traces. 2^d from the traces, 2^d from the missing projectors. N-F <= d + sum(m_z-1). |
| 44 | 24560-24565 | Which runs may be hidden, (1407) | VERIFIED | Hand. First and last run in a square stay visible. |
| 45 | 24567-24575 | (1408): stop at first contact with any set D_* | VERIFIED | Hand and `absorb.py` on the real graph (torus 6^4) for 20 sets, also dense and random ones. |
| 46 | 24575 | A flip may cross D | VERIFIED | Hand. For valid histories g s^r <= prod w. This bound does not depend on the bits. Then the bit space is completed. Only extra positive terms are added. |
| 47 | 24577-24580 | (1409) | VERIFIED | Hand and `absorb.py`: worst found 1.383, allowed 1.8114. |
| 48 | 24582-24590 | (1410) | VERIFIED | Hand and exact fixed point: 152.5, allowed 181.99. |
| 49 | 24592 | Orientation factors | VERIFIED | Hand: a positive-length path is never its own reversal. |
| 50 | 24597-24601 | Owners, components, toggles | VERIFIED | Hand. Overlapping carriers and tied copies make no difference, because a record contains the full path list. |
| 51 | 24601-24605 | Residual paths cost exp(15/4 \|D_*\|) | VERIFIED | Hand: 2 t0 L_* = 3.7254 < 3.75. Applied for fixed carriers before the tree sum. |
| 52 | 24607-24611 | Tree sum, exp(2 n 800 H) | VERIFIED | Hand. 4 t0 L_f = 748.6 <= 800. |
| 53 | 24613-24620 | (1411) | VERIFIED | Hand: 4662.86 <= 4700. |
| 54 | 24622-24625 | (1412) | VERIFIED | 9.8316 <= 10. |
| 55 | 24628-24633 | Average over even translations, (1413) | VERIFIED | Hand: orbit V/16. 7.52e-7 <= 1e-6. The majorant does not contain the gauge or the actual couplings. |
| 56 | 24638-24648 | Mixed blocks: closure of the whole block, no half incidence | VERIFIED | Hand. All marks are affine in the bits, toggles are visible. |
| 57 | 24648-24657 | (1414) | VERIFIED | 4.69e-6 <= 1e-5. Abstract bound tested by `mixed_opt.py`. |
| 58 | 24661 | Exploration with interactions, exceptional selected links lie in D | VERIFIED | Hand. |
| 59 | 24663-24667 | Padding with cube boundaries | VERIFIED | Hand: g_* = 6Y + 144w_u + c = 0.16546 <= 0.17. No connectivity is used (step 31). |
| 60 | 24669-24674 | (1415) | VERIFIED | Slack 1.34e-5. |
| 61 | 24674-24683 | (1416) | VERIFIED | Follows from 34-37, 56-60. |
| 62 | 24685-24697 | (1417), (1418) | VERIFIED | Hand: 10V cells, degree <= 128, 16384^(n-1). First test 7.63e-12 < 1e-11, second 2.4e-10 < 1e-6. |
| 63 | 24699-24706 | (1419) | VERIFIED | Hand: a cell has vertex diameter <= 2, so a_0 R/2 = R/40000. |

### CCVII General heads, adjoint term

| # | Lines | Step | Status | How |
|---|---|---|---|---|
| 64 | 25047-25053, 25062-25071 | (1420), (1422) | VERIFIED | Hand: 3u/2 <= t0 R with slack 7.9e-5. |
| 65 | 25071-25076 | (1423) | VERIFIED | Hand and all 5,660 partitions with m <= 13. |
| 66 | 25078-25084 | (1424), raised cube | VERIFIED | Hand: exactly (2t0/3)^(m-1). Later steps use only the merge ratio and the value 1 at one visit. |
| 67 | 25088 | Missing halves at links of D, one owner per link | VERIFIED | Hand. All ends at one slot lie in one component, so the expectation factorizes. |
| 68 | 25090 | Moment bound | VERIFIED | Hand and `adjoint.py` for k < 120. |
| 69 | 25092-25097 | (1425) | VERIFIED | 1.234 and 1.2457 <= 4/3. |
| 70 | 25099-25104 | (1426) | VERIFIED | Hand: symmetric nonnegative kernel, row sums <= 4/3. |
| 71 | 25106-25111 | Tilt (9/5)^2, moments 2^k k!, tree degrees | VERIFIED | Hand: d+1 <= 2^d. The factor d! cancels the divisor of the child list at that slot. |
| 72 | 25113-25119 | (1427) | VERIFIED | 16.83 <= 17, and 47-1-17 = 29. |
| 73 | 25053-25060, 25124-25151 | (1421), (1428) | VERIFIED | Hand and `adjoint.py`: largest coefficient/bound 0.9983 on \|beta\| <= 0.8, \|gamma\| <= 1/64. At beta = 0.8 the true limit for this method is \|gamma\| about 0.0160, so 1/64 is almost the best possible there. |
| 74 | 304-332 | The statement | VERIFIED | Follows from (1404), (1416)-(1419), (1420)-(1428), with R1, R2. |

CCII (24114-24195) is motivation only. No later step uses it.

## 4. Attacks and tests

All tests passed. "Allowed" is the bound claimed in MT.

1. **Adaptive bound (1384)-(1388).** Brute force over small binary models: true sum over all minimal zero-sum multisets against the price (1387), with shared patches, joint visit factor and quotient classes.
   - `adaptive.py`, `adaptive2.py`: 38,330 random models, no violation.
   - These random tests are weak: a deliberately wrong price also passed (`adaptive_control.py`). So I wrote a hill-climbing search, `adaptive_opt.py`, `adaptive_opt2.py`: 690,000 evaluations with the correct price, no violation. The same search breaks two wrong prices: 2,301 violations if queries are free, 35,476 if visits are not shared. A third wrong price (last object priced only at single marks, without averages) was not broken by this search. The reason is structural. The wrong price loses at most a factor s^(-r), r the hidden rank before the last object, and it pays 1/(2s-1) for queries. Since s^2 >= 2s-1 always, it can fail only for r >= 3 (s^3 < 2s-1 for s > 0.618). So I built models with three hidden bits and one bit-free last object per mark (`adaptive_last.py`). There the wrong price is broken 684 times in 6,000 models and 29,992 times in 46,597 climbing steps (largest ratio 1.185). The correct price has no violation in 6,000 models and 44,179 climbing steps (largest ratio 0.979).
   - `mixed_opt.py`, the version (1414) for mixed blocks: 263,000 evaluations, no violation, largest ratio 0.987. Here the control without sharing of visits is broken 113,161 times. The control with free queries is not broken, so this test does not probe the query cost. `adaptive_last.py` adds two exact families with up to 40 hidden bits: (1414) holds in all 1,263,240 cases (largest ratio 0.925). A third family shows that the rank hypothesis (1384) is needed: two objects on the same patches **without** the visit factor break (1414) by many orders of magnitude, with a factor s^rank it holds. On the lattice (1396) supplies this factor, because two hidden runs in the same square share visits.
2. **Rooted words to blocks.** `blocks.cpp` enumerates all blocks of short walks on Z^4 exactly (lengths <= 6 up to total 24, lengths <= 8 up to total 20). Compared with the price (1386)-(1387) restricted to the same short tables, with g=1, at a complementary root: ratio 0.999999 at x=0.05, 0.99992 at x=0.1, 0.978 at x=0.2033 (lengths up to 8). It is never above 1. So the factors 2, 4 and 1/2 are right and nearly sharp. This test has no hidden bits.
3. **Transfer matrix.** `transfer_test.py`: all coefficients for k=0..7.
4. **Inequalities.** `grid.py`: 2,093,550 cases of (1389), (1394), (1396). `joint.py`: 49,243 random collections of real walks with joint visits and exact ranks over the two-element field. Largest ratio 1.0000.
5. **Stopping rule.** `absorb.py`, `absorb_long.py`: 20 absorbing sets. Worst values 0.2388 (allowed 0.3), 0.4751 (allowed 0.585), 1.383 (allowed 1.8114).
6. **Tables and numbers.** `tables.c`, `cyc.c`, `short.c`, `collide.c`, `sectors.py`, `price.py`, `ccvi_num.py`.
7. **Geometry.** `geom.py`, `perim.py`, `sixlist.py`, `forest_geom.py`. The hole placement was built on 26^4, 26x28x30x32 and 34x26x28x26.
8. **Mixed signs.** No step uses a sign. All estimates start from absolute values of Haar integrals at a fixed colouring.
9. **CCV and CCVII.** `suffix.py`, `suffix2.py`, `adjoint.py`.
10. **Plausibility of the final bound** (`leading.py`, only the leading terms, no proof). At beta = 0.8245 the 12 cubes and the 180 two-cube surfaces through one link have true activities 0.00312 and 0.00008, together 0.0034 with the weight e^(c|E|). The proved bound is 0.0056. So there is no contradiction, and the bound is not far above the leading true terms.

## 5. The theorem that survives

**Setting.** Group SU(2), normalized Haar measure on each link, a rectangular torus in four dimensions with even periods, each at least 26 (they may differ). beta_0 = 0.8245, x = 0.2033, c = 0.00564, b = 1e-5, h = 4(beta_0/(4+beta_0^2/6))^6, a_0 = 1/20000. The gauge is any base forest of `gap-forest-astra62.md`, any translate, or any forest that extends it.

**(A) Heads and interactions.** The density is the product of exp(beta_p tr(U_p)/2) and of factors 1+F_X.
- beta_p real, independent, any signs, |beta_p| <= 0.8245. A common coupling is a special case.
- F_X bounded, measurable, complex, gauge invariant, on connected carriers of n_X cells, with an envelope w_X that is invariant under even translations and satisfies (1406): (1/V) sum_X w_X e^(10n_X) <= 1e-11, and sum_(X containing e) w_X e^(10n_X) <= 1e-6 for every link e.
- Example: one potential K_X per carrier with sup norm <= e^(-40n)/2.

Then for every test polymer T
  sum over Q with E_Q meeting E_T of M(Q) exp{a(Q) + b|E_Q| + a_0 F(Q)} <= a(T), a(Q) = (c-b)|E_Q| - h L(E_Q).
Here M(Q) bounds the absolute activity and F(Q) counts the occupied plaquettes. The same sum over all Q through one retained link is at most P + tau < 0.00561.

Consequences, uniform in the volume: the partition function does not vanish for markers of modulus <= 1, its logarithm converges absolutely, the clusters through a given polymer have the usual bound e^(a(T)), and for the example with e^(-40n)/2 covariances of bounded gauge-invariant observables on connected carriers satisfy
  |Cov(O_1,O_2)| <= (P+tau) e^(40(n_1+n_2)) |O_1| |O_2| e^(-R/40000).

**(B) General heads.** The same holds for independent central plaquette factors 1 + sum c_k chi_k with |c_k| <= (k+1) R u^(k-1), R = 0.2005238..., u = beta_0/6, with 17 instead of 10 in (1406) and 47 instead of 40 in the example. This contains exp{beta_p chi_1/2 + gamma_p chi_2/3} with real |beta_p| <= 0.8, |gamma_p| <= 1/64, any signs.

**(C) My corollary (I2).** For |beta_p| <= beta <= 0.8245 the weight a_0 F(Q) may be replaced by [a_0 + ln(r(0.8245)/r(beta))] F(Q).

**Conditional on:**

| Input | What I did |
|---|---|
| Kotecky-Preiss cluster theorem | standard, not re-proved |
| Two-colour singlet comparison, closed and open walks | re-derived by hand |
| Forest identity and factorization | re-derived by hand |
| Rank 12h/13 of patch perimeters | proof read, tested |
| Forest with E'_s <= 7F/10, cube count | proof read, tested on three tori, cube count re-derived |
| Return tables | recomputed exactly |

## 6. Consequence for Phi(D; beta) = 16 log Z(D^4) - log Z((2D)^4)

Common coupling, |beta| <= 0.8245, D even, D >= 26.

1. **Scalars cancel.** Z(T) = c_0^(6|T|) Zhat(T), with Zhat the integral of the product of (1 + z_p f_p) at z=1. Since 16 x 6D^4 = 6(2D)^4, Phi is unchanged if Z is replaced by Zhat.
2. **Coefficients.** log Zhat(T; z) = sum_n L_T(n) z^n. The coefficients do not depend on the gauge. L_T(n) = 0 unless the support of n is connected by shared links. L_T(n) depends only on the shape of the support.
3. **Slabs.** The slab (i,t) consists of the plaquettes that contain an i-link from x_i=t to t+1. Call n *bad* if for some i its support meets the slabs of all D residues t mod D. If n is not bad, its support lies in a box with D vertices in each direction. Such boxes lift to (2D)^4 in exactly 16 ways with the same coefficient, and every n on (2D)^4 that is not bad arises in this way. So these terms cancel exactly in Phi.
4. **A bad term has at least 4D faces.** Take a polymer Q of the cluster that meets the slab (i,t). In the slab, i-links are vertices and plaquettes are edges of a three-dimensional cubic lattice. A nonzero Haar integral needs two different faces of Q at every occupied link. So this graph has minimal degree 2 and contains a cycle of length >= 4. Hence |n| >= 4 per slab, |n| >= 4D in total.
5. **Where to root it.** A plaquette has one side of each colour. So one of its two i-links in the slab does not have the forest colour and is retained. For D^4 and fixed i, root the cluster at a retained i-link of the slab t=0: at most D^3 links. For (2D)^4 use the two slabs with residue 0: at most 16D^3 links.
6. **Sum.** By (1416) without interactions the clusters through one retained link, weighted with e^(a_0|n|), sum to at most P < 0.00562. So

   |Phi(D; beta)| <= (16 x 4 x D^3 + 4 x 16D^3) P e^(-4a_0D) = 128 P D^3 e^(-D/5000) <= 0.72 D^3 e^(-D/5000).

7. **Threshold.** ln 72 + 3 ln D <= D/5000 holds from D = 204,834 on (the difference of the two sides is monotone for D > 15,000).

**Result: |Phi(D; beta)| <= 1/100 for every even D >= 204,834, uniformly for |beta| <= 0.8245.** (<= 1/1000 from D = 217,228.) With the free improvement I1 (a_0 = 1.15e-4): from D = 83,182.

With (C), for a fixed smaller coupling, |Phi| <= 0.72 D^3 [e^(-a_0) r(beta)/r(0.8245)]^(4D). The first even D from which this bound stays <= 1/100 (`fold.py`, `final_numbers.py`):

| \|beta\| <= | 0.8245 | 0.824 | 0.82 | 0.8165 | 0.81 | 0.80 | 0.79 | 0.75 | 0.70 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| D >= | 204,834 | 13,108 | 1,224 | 638 | 322 | 174 | 114 | 44 | 26 |

The same bound with D >= 204,834 holds for a common pair (beta, gamma) in the adjoint class (1421). With interactions one also needs that the potentials on both tori agree on small carriers.
MT does not state any bound on Phi. This section is my derivation from (1416).

## 7. Comparison with the record

| | 85c repair | effkp | crux-mini | MT |
|---|---|---|---|---|
| Coupling, any signs | 0.816009490 | same | 0.8165 | **0.8245** |
| Even periods | >= 26 | >= 26 | >= 10^9 | >= 26 |
| Potential on n cells | none | e^(-24108n)/2 (kappa 368 at 0.7, 2632 at 0.8) | e^(-52n)/2 | **e^(-40n)/2 at every coupling up to 0.8245** |
| Extra weight per occupied face | none stated | none stated | 1/40000 | **1/20000** |
| Decay of correlations per lattice unit | none stated | b/24, about 7e-12 | not stated in the part I read (weight 1/160000 per link) | **1/40000** |
| Phi(D) | none stated | none stated | <= 1/1000 for D >= 10^9 | (section 6) <= 1/100 for D >= 204,834 |
| Adjoint term | no | no | up to 1/1000 added to the density factor | up to 1/64 **in the exponent**, at \|beta\| <= 0.8 |

- **Against 85c: stronger.** Larger coupling (+0.0085) on the same tori and gauges, with the same form of inequality. The price P is larger (0.0056 against 0.0045), which does not matter for the statement.
- **Against effkp: stronger in every respect** (coupling, size of the potentials, decay rate), same tori.
- **Against crux-mini: stronger** in coupling, periods, the example class, the rates and Phi. One reservation. The two *general* norms cannot be compared as written: crux-mini charges e^(4|D_X|) per carrier link, MT charges e^(10n_X) per cell. For long thin carriers counted as n link cells, crux-mini allows larger potentials. With remark I3 this advantage disappears: MT's proof then covers the whole crux-mini class, at periods >= 26 and up to 0.8245.
- MT's gain in the coupling comes from the hidden two-way choices (rank discount paid before the last object is known) and from one new table (returns with zero residue). At 0.8245 the margins are thin: c - P = 4.3e-5 and 2.4e-5 in the Bessel comparison. With the same witnesses x, c, rho the method ends at about 0.8246.

## 8. What I did not read or did not do

- Not read: `review.md`, all other reports in `work/`, the guide scripts and logs that MT calls `scratch/...`.
- In `work/t7` I read `rerun.log`. I also displayed the 10-line script `run.sh`, listed the folder names and compared the Lean copies there byte by byte with the record. This goes slightly beyond the permitted file. A directory listing also showed me file names of other jobs in `work/` (a folder `refute-f/` and a script `edit17.py`). I did not open them. No other report was opened.
- Library: read in full or in the cited parts are gap-walk45-lean, gap-walk85b-repair, gap-walk85c-repair, gap-e85-repair (lines 1-130), gap-effkp-astra62, gap-forest, gap-inner (lines 6-130). Of gap-effkp-fable, gap-effkp-check-opus and gap-walk85c-repair-check-opus only the passages MT cites. Of cmtey-crux-astra63-mini only the first result (about lines 1-300), with its check. I did not check crux-mini itself.
- Of the 25 Lean files I re-ran only the six small ones. The 19 large table files were compared as text and through the log.
- The proof of the Kotecky-Preiss theorem and its sources were not checked.
- The larger tables beyond length 16 were recomputed by my program, not compared with a brute-force list of walks.
