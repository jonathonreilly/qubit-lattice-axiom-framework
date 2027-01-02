# Check of row 1889: gap-strong-planar-astra62.md (planar strong-coupling edge 0.52021)

Checker: Claude Opus 5.5 (this session). File checked: `library/gap-strong-planar-astra62.md`
(by gpt-6.2-astra), code `ym4d-strong-planar/`. Lane HEAD 57e909831.
Own scripts: `strong-planar-check-opus/`.

## Plan

1. Read the file in full. List each claim with its label.
2. Run `sh ym4d-strong-planar/replay.sh hand` from a scratch copy (nice, one thread).
   Say what it tests.
3. Recompute the decisive inequalities for 0.52021 with exact rationals and proved
   Bessel enclosures (own script).
4. Check the dual/root solve direction (the transpose bug of gap-band-carbon-check-opus finding 1).
5. Check the block criterion, the scope (periods, signs, twists), the 0.522704 table, and the 0.5466 obstruction.
6. Verdict per item: HOLDS, HOLDS WITH CORRECTION, FAILS, NOT CHECKABLE AS WRITTEN.

## Findings (written as I go)

### F1. Replay `sh replay.sh hand` - NOT RUN AS WRITTEN; the four scripts it calls PASS when run directly

- I copied `ym4d-strong-planar/` to a scratch folder under `strong-planar-check-opus/` (removed after the run) (inputs byte-identical by
  SHA-256). I changed only the hard-coded `/tmp` lock-clone path to a folder beside the copy.
- `replay.sh` first needs `scripts/lab_ops.py`. This checkout is sparse, so the script makes a
  `git clone --local --shared` of the clone. The clone is shallow with a promisor remote. The clone
  step failed (`fatal: could not fetch ... from promisor remote`, exit 128). So the lock was never taken
  and no script ran. This is a defect of the replay wrapper on a shallow checkout, not of the math.
- I then ran the same four scripts that `hand` mode runs (`local_certificate.py`,
  `curvature_certificate.py`, `short_certificate.py`, `split_certificate.py`), each with `nice -n 15`
  and all BLAS/OMP thread variables set to 1, without the numeric lease. Wall time 0.2 s in total,
  peak RSS 22 MB. All four exit 0. Log: `strong-planar-check-opus/replay-hand-direct.log (wrapper failure log: replay-hand.log)`.
- What `hand` mode tests: exact `Fraction` arithmetic for (a) the scalar tests (5), (6), (6b), (6c)
  and the path-floor obstruction numbers; (b) the section 2.3 crossing caps; (c) the 0.51718 table
  (section 7.4); (d) the 0.52021 table (section 7.4.2) and the 0.52 smaller square. It does not test
  the analytic lemmas (sections 2-6), the 0.522704 / 0.522696 window tables, or any Lean file.
- Every printed number matches the note: child slacks, first-visit slacks, root slacks, deficits,
  circuit counts, bulk `176085443407/176087500000`, finite `1021047/132808441856`, margin
  `2916853070295519/730809578291200000000`, and the 0.52 margin.
- Status: the arithmetic in the note equals the arithmetic in the code. PROVED (exact replay). This is
  not yet an independent check; see F4-F8.

### F2. Independent exact recheck of the 0.52021 tests - HOLDS

Script `strong-planar-check-opus/indep_0p52021.py` (mine; imports nothing from the author's code;
reads only `split_witness.json`). Log `strong-planar-check-opus/indep_0p52021.log`. Run with
`nice -n 15 python3 -I`, 21 s, 21 MB. Result: ALL CHECKS PASSED. Other data paths than the author's:

- Bessel. I enclose `S1, S2` and their derivatives from the raw `I_1, I_2` series with a
  two-times-first-omitted-term tail. I check the author's identity `M = sum R_j d_j u^j / sum d_j u^j`
  exactly for `j < 29`, and the `(48+24u)` coefficient comparison for `j < 29`. PROVED for those
  coefficients; the general-`j` step is the author's polynomial `j(j-1)(j^2+7j+18)`, which I did not
  redo symbolically. The second half of (1) I re-derived by hand from `I_1/I_2 = 4/r + I_3/I_2`,
  `I_3/I_2 = r/(6+rI_4/I_3)`, `I_4/I_3 <= r/8`: it gives exactly `(48+r^2)/(192+12r^2)`. PROVED.
- Leaf defect. I bound `25b^4 int_0^1 (1-v) M(sqrt((26-10v)b^2)) dv` by a 400-cell monotone upper sum
  (M decreases in t; the Stieltjes form of 2.1 proves this). Result `D <= 0.010198175` at 0.52021 and
  `<= 0.010478690` at 0.525. The second is below the 2.3 value 0.01051. PROVED (exact rationals;
  monotonicity of M is the 2.1 argument, which I checked by hand: `f''(0) = (1/2)(J^4)_{00} = 1/768`,
  row-sum bound `lambda^2 < 1/8`, sign `1 + lambda^2(s^2 - r^2) > 0` for `r <= 5b`).
- Prices. With my defect: `x0 = b/4 <= x`, `x0 A_2 <= d_2`, `x0 A_4 <= d_4`, `x0^2 C_m <= c_m`, and
  the root prices `p_2, p_3, p_4` (and `p_1 <= p_2`) from (6a)/(14c). My own code for the 2.3 bracket
  gives caps `0.997429, 1.001035, 1.004663`, below `0.9975, 1.0011, 1.0047`. PROVED.
- Child rows (8). Explicit graph on `Z x Z/4` with explicit rungs and pinned `P_0`, explicit group
  convolution for `w`, window `|t| <= 12`. Both parity rows hold. First-visit lower tables are
  subsolutions of the explicit stopped equations, generated from the graph, not from the
  `D_1, D_2` formulas. `d_4 sum w n = 0.025764867`. PROVED.
- Root rows (14b). Explicit cylinder with pin, 132 sites `|t| <= 16` plus the far row, exact (not
  rounded) `S_kr, T_kj`, explicit deficits. All hold; min slack `2.7e-7`. PROVED.
- Credits (14a). I replaced the author's circuit counts by enumerated counts of non-backtracking,
  pin-avoiding walks whose first repeated vertex is at step `L = 4,5,6,7`. Example at `(0,1)`:
  author `(4,10,34)`, enumerated `(4,16,54)` plus 170 at `L = 7`. Every author count is below mine.
  Every credit lies below my `D_j`. PROVED.
- Outer test. `q_bulk = 176085443407/176087500000`, (7a) at `2^31` gives `1021047/132808441856`,
  margin `2916853070295519/730809578291200000000 ~ 3.99e-6 > 0`. `2^31` is the smallest power of two
  that passes. The 0.52 square at `2^24` has margin `7.56e-5`. PROVED (arithmetic).
- The upper child mass test is tight: type N gives `0.295650` against cap `0.295650` (exact pass).

### F3. Direction of the dual / root solves - HOLDS

This is the Carbon finding-1 risk. Two solves need a direction.
- Type matrix (7.3). From the explicit graph, the column-sum matrix by source type is exactly
  `C = [[12c4, 2d4+8c4],[d2+4c2, 2d2]]` with rows = targets and columns = sources, as the note says.
  The code takes the reward row times `(I-C)^{-1}` (`first*(1-bb)+second*ba` over `det` for column N).
  That is correct for "terminal mass of type nu from a unit source of type N or P". With the inverse
  transposed, the type-N test would read `0.326168 > 0.295650` and FAIL. So the direction matters and
  the note has it right.
- Root (7.2). I solved the primal two-edge system of 4.1 by hand: `h_j D_j = p_j s_j + sum_i a_j h_i /
  (1 - a_i a_j)`. The cost of an input at `k` is `(G^T g)_k`. This gives
  `z_v = (p_v/D_v)[g_v + sum_w a_w z_w / (p_w (1 - a_v a_w))]`, which is the note's `S_kr, T_kj`.
  Float guide (not a proof step): primal cost at `(0,1)` = `0.258888`, dual with `K^T` = `0.258888`,
  dual with `K` (wrong) = `0.259988`, table `z+d` = `0.258889`. At `(1,0)`: `0.259451 / 0.259451 /
  0.260599 / 0.259452`. The wrong direction would break both outer inputs. The note's direction
  is the correct one.

### F4. Analytic price lemmas (sections 2-2.3) - HOLDS (checked by hand, line by line)

- (3). I re-derived each step: `Z >= 1 - E - nD min(1, 1/4 + k^2/16)` from `E c^2 <= a(k) + k^2/16`;
  the two-sided variance comparison; polarization with `delta = (1-e^{-T})/2`; at `k = 0`,
  `(2/sqrt3 - 1)/2 = 0.07735 < 7/90`; for `k <= 2` the saving `(31/32)k^2/120 - (27/100)k^2/256 >
  0.007k^2`; for `k >= 2`, `(13/60 + 0.3/32)/(15/16) = 0.2411 < 0.242`. The `0.99` (k >= 3/4) and
  `0.986` (2.3) large-field factors follow. PROVED.
- (4a). The Taylor remainder of `g(c) = psi(sqrt(r^2+s^2+2rsc))` has `g'' = -(rs)^2 M`; the worst sign
  is `c = -1`; secant weights `5/24, 6/24, 1/24` are exact. My Riemann bound (F2) agrees. PROVED.
- 2.1 bracket. I re-derived the linear part `s[a(k0)I - r^2 M ee^T]` (norm `<= s a(k0)` since
  `a - k0^2 M = psi'' >= 0`), the quadratic term, `eps <= r^2 s^2 c^2/384` from `f'' <= 1/768`, and the
  moment constants `E c^4 = 1/8`, `E c^4 (w.u)^2 <= 5/64`, `cosh y <= 1 + 0.6y^2` for `|y| <= 1.42`
  (my bound 0.590). `C_Y, C_R` are increasing in `k`, so the column split at `k = 0.5` is safe.
  The four cases (large centre field, large leaf field, small `s`, quadratic) cover all `s <= b`.
  PROVED, with the CITED inputs Theorem V and Lemma V-Var (check 1871).
- Remark. `C_2 = 0.9975 < 1`: the through-rung price is below `x^2`. This is real: the integrated
  leaf always carries field `>= s >= 0.515`, so `4a(k0) < 1`. It matters for F7.

### F5. Root and child comparisons (sections 3, 4.1, 6a, 7.2-7.4.1, 15, 14c) - HOLDS

- (6a), (14c), (15). The Schur-complement identity `G/G_JJ = (M_KK)^{-1}` gives (15) for any trial
  vector. The nearest-neighbour lower count `C(2j+1,j)^2` and the parity PSD bound `G(u,v) <= G - 1`
  are right. The four-step count `3d + d(d-1) - 2[d=4]` (22 at `d = 4`) is right. PROVED.
- Two-edge system of 4.1 and its transpose in 7.2: see F3. PROVED.
- (14a) credits. The five walk classes are disjoint by first-repeat time and position; my enumeration
  (F2) dominates every count. The suffix bound `(1+2x)/(1-6x^2)` uses degree `>= 3` at odd and `4` at
  even free sites. PROVED.
- Type matrix, rewards, pin saving `U - U(t) + f(t) phi_P` and the induction of (9)/(14): checked.
  The split-parity lower test of 7.4.1 is linear in the source and sums correctly. PROVED.
- The 0.52 rescaling (`H_1, B_1, u_1, a_1`): each history with two or more paid steps scales by
  `<= xi^2`; the only one-paid-step histories cost `d_4` (child) and `p_3` (root). PROVED.
- Section 5 / (7a). I rechecked the absolute bounds at `b' = 0.54` (slacks `10.616 <= 11`,
  `10.991 <= 11`, `17.023 <= 17.03`, `10.179 <= 10.2`, pinned entry `1.1734 <= 1.18`, unit costs
  `33.95 < 34`, `74.58 < 75`, event cost `30.375 < 31`) and the layer counts `48N, 16N`.
  `2976 + 496/(1-lambda)` is the correct sum. The boundary split (interior histories are a subset of
  the infinite comparison; side-seeing ones are dominated by ordinary walks) is ARGUED in the note
  and I accept it at reading level; it is the same scheme check 1865 accepted for row 1854.

### F6. Block criterion and scope (sections 1, 6) - HOLDS WITH CORRECTION (scope wording)

- Outer formula (12) is row 1854 (3) with the entry price moved into `z`. Check 1865 rederived it.
  The right test `C v <= q v` with terminal weights `v = (1, 2a/u)` gives left weights
  `1^T (I - C/theta)^{-1}` with `w^T C <= theta w^T`. That is the (BC-gen) column form of Theorem R
  as corrected in check 841 (weights on the event index). The direction is right. CITED + checked.
- Planar scope. Two periods `>= 2^31 + 2`, the other two `>= 6`, every fixed centre-sign assignment
  (prices are invariant under `O -> -O`). HOLDS.
- Mixed scope. If fewer than two periods are `>= N+2`, the three shorter ones are `<= N+1`, so
  `S <= (N+1)^3`; the slab test `48bS/p < l/2` with `l = 96 S_0 2^{7 S_0}` and `6b/log 2 <= 7` is
  right; otherwise one block. So the block test covers every rectangular four-torus with all
  periods `>= 6`, with fixed signs. HOLDS. Correction for the ladder line: state that the
  constants are vacuous in practice. Here `1 - q >= 3.99e-6`, so `1 - theta ~ 2.0e-6` and the planar
  transfer gap `-log(theta)/3 ~ 6.7e-7`. The all-box transfer rate `-log(theta_*)/D_N` has
  `D_N > l = 96 (2^31+1)^3 2^{7(2^31+1)^3}`. Transfer, seed and purity are untwisted only, and the
  seed/purity need spatial periods `>= 2^31 + 2` (so `a >= 2^30 + 1`) and a non-explicit larger
  threshold. These are CITED from rows 1843/1854; I did not recheck them.

### F7. The 0.5466 obstruction - HOLDS (restricted statement, as written)

Script `strong-planar-check-opus/obstruction_0p5466.py`, log `obstruction_0p5466.log`.
- I enumerated simple paths on the child wheel row (`P_0` pinned) and on the pinned root cylinder.
  Every coefficient the note uses is at most my count. Examples: normal-only lengths 0..6
  `1,4,12,36,98,274,702` (note uses `...,254,582`); rung terminals `0,0,2,12,44,148,500` (note
  `0,0,2,12,42,128,322`); root minimum over `|t| <= 6` `1,3,9,24,68,170,456` (note
  `1,3,9,24,62,116,76`). PROVED for these counts.
- Exact recursion at `x = 2733/20000` (iterates rounded down, monotone map): `H -> 0.293126`,
  `B -> 0.012925`, `V = 0.101077`, `M = 0.293893`, `U_1 = 0.227781`, `Z = 0.262991`, and (12)
  gives `q = 1.00068 > 1`. The note's `> 1.0004` holds. PROVED.
- Scope. It covers the two-weight outer test with these pins, a fresh row response after each
  child return, and a floor of `x` per visited spin (and `x^2` per two-step). The note itself says
  the 2.3 rule can price a crossing below `x^2`. The 0.52021 certificate uses `c_2 = 0.9975 x^2`
  (F4). So the obstruction does NOT apply to the very scheme that proves 0.52021; it applies to the
  source-first walks of 7.5-7.6 and floor-respecting alternating stars. It is not a bound on the
  planar family; CA-FAIL stays the only family obstruction. The note states this correctly. GUESSED
  label on "below 0.94 open" is right.

### F8. Items not checked here

- 0.522704 and 0.522696 tables (section 9): NOT RUN. The `python` mode needs about 800 s and
  470 MB; it was outside this brief. There is no Lean on this laptop. Status stays ARGUED, gap.
- Lean files (`SplitTests.lean` and others): NOT CHECKABLE here (no Lean). My exact Python check
  (F2) is the second data path for 0.52021.
- Sections 4.2 (0.513), 7.4 (0.51718), 7.5-7.6, 8 (U(1), 5D, K7) and the repo search: only the
  arithmetic replay of F1 touched 4.2/7.4. Section 8 and the repo search: not checked.
- `replay.sh`: fails on a shallow sparse clone (F1). Correction: fall back to the saved
  `lock-source/` copies when the shared clone fails, and do not hard-code `/tmp`.

### Summary table

| Item | Ruling | Label |
|---|---|---|
| Replay `hand` as a wrapper | NOT CHECKABLE AS WRITTEN (wrapper fails on shallow clone) | - |
| Same four scripts run directly | HOLDS | PROVED (exact) |
| Bessel bounds (1), (4a), defect | HOLDS | PROVED |
| (3), (4), 2.1, 2.3 caps | HOLDS | PROVED, CITED V / V-Var |
| Child rows, first visits, masses at 0.52021 | HOLDS (independent exact) | PROVED |
| Root rows, credits, prices at 0.52021 | HOLDS (independent exact) | PROVED |
| Dual / root solve direction | HOLDS (correct; wrong direction would fail) | PROVED |
| Outer test, (7a), side `2^31` | HOLDS, margin `3.99e-6` | PROVED (arith.), boundary split ARGUED |
| 0.52 at `2^24` | HOLDS, margin `7.56e-5` | PROVED |
| Block criterion (BC-gen) form | HOLDS | CITED (checks 841, 1865) |
| Scope: planar + mixed + fixed signs | HOLDS WITH CORRECTION (state vacuous constants) | PROVED / ARGUED |
| Transfer, seed, purity | CITED, not rechecked; untwisted only | CITED |
| 0.522704 / 0.522696 | NOT CHECKED (Lean pending, python mode not run) | ARGUED |
| 0.5466 obstruction | HOLDS as restricted; does not cover the 0.52021 scheme itself | PROVED |

VERDICT: 52021/100000 = 0.52021 HOLDS as the bare 4D SU(2) Wilson strong-coupling edge of the planar block criterion (square side 2^31; two periods >= 2^31+2, the other two >= 6; every fixed centre-sign assignment; the mixed slab/whole-torus choice extends the block test to every rectangular torus with periods >= 6, with vacuous constants, 1-theta ~ 2e-6); dual/root directions are correct; transfer, seed and purity are untwisted and CITED; 0.522704 stays ARGUED pending Lean; the 0.5466 obstruction holds only for the stated reset and path-floor rules and does not cover the 0.52021 scheme (c_2 < x^2).
