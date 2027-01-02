# Check of rows 1880 and 1883: enclosure of the bare Gaussian decrement b^0

Checker: Claude (Opus 5.5), laptop, 2026-11-29. Status: complete. Not committed.

Sources checked:
- library/gap-weak-charged-astra62.md (row 1880, gpt-6.2-astra)
- library/gap-weak-charged2-astra62.md (row 1883, gpt-6.2-astra)
- code in ym4d-weak-charged/
- definition of b^0: library/gap-weak-gauss-astra62.md (row 1868), check gap-weak-gauss-astra62-check-opus.md
- design interval: library/gap-weak-design-fable.md

## Plan

1. Read the definition of b^0 (row 1868) and its check.
2. Check the hand quadrature bound of row 1883 line by line.
3. Check the strip bound (1) of row 1880 line by line.
4. Check the integer/interval method and the code: directed rounding,
   Machin pi, cosine/sine remainders, residual inverse series, Frobenius
   error propagation.
5. Rerun the certificate with guard.py, python3 -I, nice, one thread, if it
   fits 30 min and 2 GB. Otherwise run a smaller grid and compare.
6. Recompute b^0 by a different route (float guide, labelled).
7. Compare with c + 1/16 and with c + 100/243 +- 1/16.

## Findings

Check scripts and outputs are in `weak-charged-check-opus/`. Lane HEAD
`f9315a7a7` (branch tracks `origin/claude/ym4d-hard-route`). The SHA-256 of
every source file and of `row1883-midpoint48.tsv` match the run record
`ym4d-weak-charged/row1883-midpoint48.txt`.

### F1. Rerun of the small certificates (item 3, part 1)

**PROVED as a replay of the external check (not Lean).** I ran the code
under its own `guard.py`, with `nice`, one BLAS thread
(`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1`).
Output: `weak-charged-check-opus/rerun_small.txt`.

- `certify.py 4` (pure Python limb path): sums 814719152 878477745
  379095948 379342879. Same as `run.txt`.
- `certify.py 8` (pure Python limb path, 20.5 s, peak RSS 102 MB): sums
  13234656792 14285981244 6063724448 6067803314. Same as
  `row1883-midpoint8.txt`.
- `row1883_grid.py` with the C library, N=8, fresh checkpoint (5.2 s): the
  same four sums. So the C product path and the Python limb path agree at
  N=8 on all 256 folded nodes.

Deviations from the requested setup, all minor:
- `python3 -I` removes the script folder and the user site-packages from
  `sys.path`. NumPy, SciPy and SymPy are installed in the user site here. I
  used a wrapper `weak-charged-check-opus/run_mod.py` that adds back only
  the code folder and the user site-packages, then runs the target as
  `__main__`.
- The sparse clone has no `scripts/lab_ops.py`, so I did not take the
  FINISH numeric lock. I checked first that no other numeric job ran. Load
  was about 2. Only one numeric job ran at a time.

Cost of the full 48-point run: the driver does about 50 nodes per second
here. The folded grid has 331776 nodes, so a full rerun needs about 1.8 h.
This is above the 30-minute limit. See F2 for the partial replay.

### F3. Arithmetic of the endpoints and the comparisons (item 3, part 2)

**PROVED (exact rational arithmetic, script `resum48.py`, `exact_arith.py`).**

- The 2592 rows of `row1883-midpoint48.tsv` are contiguous, cover
  [0, 331776), and have low <= high. Their column sums are 17153852442666,
  18514391278139, 7858582381347, 7863869217186, divisor 33177600000000.
  These equal the table in row 1883.
- With the tail 1/625 the full interval is exactly
  [8319783554671/11059200000000, 1057253786213/1327104000000], inside
  [0.752295, 0.796663]. This matches row 1883.
- With Machin (five terms each) and eight terms of the log 3 series I get
  0.40814611 < c < 0.40814658. The note's tail bound 4/(51*4^8) for log 3
  is valid (the true tail is below (4/3)/(17*4^8)).
- L - (c + 1/16) > 0.28164. So, **given the enclosure**, b^0 lies above
  c + 1/16 by more than 0.28.
- Design interval c + 100/243 +- 1/16 lies inside [0.757168, 0.882170].
  L = 0.752295 is below its lower edge. H = 0.796662 is inside it. So the
  enclosure **overlaps** the design interval. It is not inside it and not
  outside it. The part [0.752295, 0.757168) of the enclosure is outside.
- The conditional sentences of row 1883 (`1/2-1/625+239/1296 > 5/12+1/4`,
  `3/10-1/625+239/1296 > 5/12+1/16`, `c < 5/12`, `pi > 25/8`) are true.

### F4. Quadrature bound of row 1883, arithmetic and assembly (item 1)

**PROVED (exact rational checks in `exact_arith.py`).**

- The bracket (17*1650+3840)^2 + 2*1650*4480 = 1031756100 < 1040000000.
- 124*66000 = 248*33000, so 66000 + 33000 = 99000 in the joint bound, and
  8/27 + 4/27 = 4/9.
- 8*[248(1040000000*M_X^2 + 99000*M_X) + 4/9]/(2^96 - 1) < 1/625 with
  M_X = 7800000. The ratio to 1/625 is 0.9903. The bound holds, but the
  margin is 1 percent. Any growth of M_X by more than about 0.5 percent
  breaks it at N = 48.
- The neutral tail 8(124*2^42 + 4/27)/(2^96 - 1) < 2^-44 holds.
- The assembly of the quadratic coefficient is right. The six terms with
  r+s+t = 2 give exactly M_X^2[(17*1650+3840)^2 + 2*1650*4480].
- Cauchy in p on the circle |p| = 1/17 with the internal contour at
  Im k_j = log 4 stays in the tube sum|Im k_i| < t_o = log(17/4), since
  log(17/16) > 1/17. This holds for j = 1 too (one coordinate only). The
  phrase "when the internal and external axes differ" should read "also
  when". No effect.
- The tube extension (Fourier coefficients bounded by
  M_X exp(-t_o max|m_i|), then log-convexity of the sup norm in the
  imaginary part over the open cross-polytope) is a standard argument. I
  checked it step by step. It holds.
- The midpoint tail 2M/(e^{aN}-1) per axis, four axes by telescoping, with
  a = log 4, N = 48, gives the factor 8/(4^48 - 1) = 8/(2^96 - 1). Right.
- The folding to 24^4 nodes uses the reflection symmetry proved in row
  1880. See F7 for a float test of the symmetry.

**Vertex norms.** The hand bounds ||A|| < 1650, ||D|| < 3840,
||E|| < 4480, ||C|| < 66000, ||N|| < 66000 on the strip are crude but
valid. An exact Schur test on the actual stencil (`schur_norms.py`, exact
fractions, factor 4 for any nonzero displacement) gives 11.33, 4.67, 1.43,
0.394 and 0.778. The maximum displacement in any coordinate is 1, as the
note says. The hand bounds exceed these by factors of 100 or more. The
note's derivation (112 occurrences, moments 11, 77, 539) is an upper count.
I did not re-derive each count. The exact Schur test supersedes it.

### F5. The inverse bound M_X and the strip t_* of row 1883 (item 1)

The quadrature bound rests on ||X|| < M_X = 7800000 on the one-coordinate
strip of width t_o = log(17/4). That rests on the pole-free strip
|Im k_j| < t_* = arcosh(19/8). I read both proofs line by line. I checked
each formula and constant that can be checked by algebra or exact
arithmetic (`exact_arith.py`, `alias_ids.py`). Results:

- **Alias identities.** The closed forms for sum w_j^2/(A+x_j) and
  sum w_j^4/(A+x_j), the second form of S_2, the relation
  A S_4 = 1 - 4g/27 - g S_2/9, x_j(3-x_j)^2 = g and
  sum (3-x_j)^4 = 81 - 12g hold (max relative residual 6e-14 at 2000
  random complex points). HOLDS.
- **Sign of M(g).** Im S_2 < 0 and Im(1/g) < 0 for Im g > 0. For real
  0 < g < 27/4 the positive split is valid, since 3(A+3)^2/(A+4) increases
  from 27/4. For real g = -nu, 0 < nu <= 11/4: A S_2 <= (1+5nu/48)/(1-nu/16)
  = 1.5535 < 8/5 (grid maximum 1.526). The null vector v' of K_{A_0}, the
  two cases A_0 >= 1/2 and A_0 < 1/2 (fractions 16/45 and 88/1125 against
  4/11 + 4/27), the bound 9u_0 >= (1-A_0/3)^2 >= 25/36, and the negative
  definite case (8/5)(11/25) < 36/11 all hold. The case A_0 < 11/36 follows
  from A_0(A_0+3)^2 < 11/4. HOLDS.
- **B_i nonzero and Re a_m > 0 in the t_* strip.** cosh(t_*/3) = 1.129 <
  3/2. w(q_0) = 0 needs cos q = -1/2, which no low alias reaches. HOLDS.
- **Pole location.** The constant-mode determinant is exactly 27 - 4g, zero
  at g = 2 + 2 cosh t_*, that is cosh t_* = 19/8. HOLDS.
- **Determinant identity** det(I + H_0 E) = omega_0^2 a_0^2 g det M /
  (81 prod B_i^2) and the axial-gauge equivalence: I read the argument. I
  did not re-derive it symbol by symbol. The float scan in F8 tests its
  conclusion. ARGUED here, not re-derived.
- **Axial form.** The interior bonds give |e - sqrt2 m|^2 + |o|^2, the
  outgoing bond |(z-1)e - (z+1)o|^2/2. With o = i tan(k_j/2) u,
  (z+1)o = (z-1)u, which gives g|e-u|^2/2 and g/(4-g)|u|^2. The imaginary
  part has the right sign for Im g > 0 and the kernel argument holds.
  HOLDS.
- **Herglotz expansion.** -R is a rational Nevanlinna matrix function, so
  R = K - gD + sum N/(g - lambda) with D, N >= 0. Delta = R(1) - R(3) >= 0
  for exterior poles and for lambda = 0. ||Delta_FF|| <= ||R_FF(1)|| <= 11
  since R_FF(3) >= 0. ||Delta_BB|| <= ||M(3)^{-1}|| <= 113. HOLDS.
- **3 x 3 matrix at g = 1.** det 1/3, diagonal cofactors 1, 5/3, 1, inverse
  trace 11, positive definite (SymPy). HOLDS.
- **D_i >= 121/13608 > 1/113** by the reciprocal-mean inequality; the
  sums 11/243, 56/11 and 12/11 check. HOLDS.
- **Contour constants.** |g - 2| <= 305/68 < 9/2 holds. The note writes
  "|g| >= 305/68 - 2 > 2". This step is wrong as written: 305/68 is the
  maximum of |z + 1/z|, not its minimum. The correct bound is
  |g| >= (17/4 - 4/17) - 2 = 137/68 > 2. The conclusion |g| > 2 holds.
  The bound is used only for lambda = 0 (needs |g| > 3/2). HOLDS WITH
  CORRECTION.
- The ratio bound 323/18 < 18 holds. |g - 2| * (323/18) / 2 = 40.24 <= 41.
  Block bounds 455.5, 1468.5, 4746 are below 456, 1500, 4800. The odd
  scaling factor max |(z-1)/(z+1)| = 21/13 holds. Unscaled bounds 1190,
  2423, 4800 are below 1200, 2450, 4800. HOLDS.
- **Tree return.** sqrt(108) < 10.4, sqrt(24) < 4.9, gradient norms 4 and
  sqrt(12 + (21/4)^2) < 6.5, ||W|| < 62.2 and 100.45, ||P||^2 < 21.6.
  The block-norm matrix gives ||X|| < 7.7746e6 < 7.8e6. HOLDS. The margin
  is 0.3 percent.

Verdict for F4 + F5 (row 1883 quadrature bound): **HOLDS WITH
CORRECTION**. The correction is the |g| lower bound. One link, the
determinant identity, is read but not re-derived. Both margins (0.3
percent on M_X, 1 percent on 1/625) are thin. They are valid as rational
inequalities.

### F6. Strip bound (1) of row 1880 (item 1)

I checked each step. Results:

- Re a_m >= 1 - 2(cosh(t/3) - 1) > 3/4. The note says "at least one real
  component" has fine momentum at least pi/3. This is not always true: the
  only high component can be the complex one. The bound still holds in
  that case, since then Re a_m >= 2 - cosh(t/3). HOLDS WITH CORRECTION
  (wording).
- Re w(q_0j) >= 2/3, ||B^{-1}|| <= 729/32 < 32, ||L|| < 11,
  ||dL|| < 14, ||dZ|| < 0.5*11 + 3*14 = 47.5 < 48, ||Im Z|| <= 3/8, and
  (K + K*)/2 >= (3/4 - 9/64) I >= I/2. HOLDS.
- The block inverse of [[K,E,0],[E',G,I],[0,I,0]] is
  [[K^-1,0,-K^-1 E],[0,0,I],[-E'K^-1,I,E'K^-1E - G]]. The norms give
  2^26, then 2^38, then 2^60. HOLDS.
- |f| <= 8 * 248 * (2^60 * 2^16)^4 < 2^315 < 2^320; on the real torus
  8 * 248 * 2^180 < 2^192. HOLDS.
- Midpoint tail and telescoping give (1). At N = 32768, e^256 > 2^341, so
  the error is below 2^-18, below 1/64 as stated. HOLDS.

Verdict for (1): **HOLDS WITH CORRECTION** (wording of the alias step).
Row 1883 does not use (1).

### F7. Integer and interval method, and whether the code implements it (item 2)

I read `certify.py`, `row1883_grid.py`, `row1883_fixed.c`, `stencil.py` and
`guard.py` in full. Findings:

- **Machin pi.** `atan_interval` sums 30 alternating terms. The last term
  (j = 29) is negative, so the partial sum is a lower bound. Adding the
  next term 1/(61 v^61) gives an upper bound. Then pi is in
  [16a - 4d, 16b - 4c]. Directed correctly. HOLDS.
- **Cosine and sine.** After quadrant reduction |x| <= pi/4 < 1 (asserted).
  The polynomials run through degree 20 and 21. The true remainders are at
  most |x|^22/22! and |x|^23/23!, so 1/21! is a valid (loose) bound. The
  angle error is |r|(pu - pl)/2, since cos and sin are 1-Lipschitz. The
  code asserts PHASE * err < 1/2 and rounds to nearest, so each component
  is within one unit of 2^-36. The quadrant rotation (co, si) -> (-si, co)
  is exact. HOLDS.
- **Stencil entries.** Each entry is an integer sum of coefficients times
  phase integers, then floor-divided by DEN * div. Per component the error
  is below sum|c|/div + 1 unit. The slot error
  2(l1s(raw) + div * l1s(counts))/(div * PHASE) bounds the operator norm by
  the Schur test (max of the row and column maxima, taken separately, which
  only enlarges it). HOLDS. Slots D and S1 carry the factor i through
  (-im, re). E carries the minus sign. The divisors 1, 3, 9, 54, 81, 81, 1,
  2 match the moment expansion (m0 + i p m1/3 - p^2 m2/18)/3 and
  (m1^2 - m0 m2)/81.
- **Products.** The Python path splits the witness into three base-2^18
  limbs and uses floor((floor(a/R) + b)/R) = floor((a + Rb)/R^2), so the
  result is the floor of the exact product. Range asserts precede each
  sparse product. The C path accumulates in signed 128 bits with caps
  |entry| < 2^48, |witness| < 2^59, at most 256 terms per row (< 2^116),
  and converts truncation to floor correctly, including negative exact
  multiples. Out-of-range values return an error code, which raises. Dot
  products: |operand| < 2^54, at most 2^16 terms, < 2^124. Both branches of
  the `transpose_y` read give y[i][j]. HOLDS.
- **Residual and inverse series.** e_j = ||residual_j||_F (exact integer
  sum, isqrt + 1) + (j+1) * 2n/W + sum err[slot] * ||Y||_F. From
  S(p)Y(p) = I + E(p) mod p^3, X(p) = Y(p)(I + E(p))^{-1}, with
  ||G0|| <= h, ||G1|| <= h^2 e1, ||G2|| <= h^2 e2 + h^3 e1^2. The code's
  `xerr` is exactly bn0 e0 h, bn1 e0 h + bn0 e1 h^2,
  bn2 e0 h + bn1 e1 h^2 + bn0 (e2 h^2 + e1^2 h^3). It checks e0 < 1. HOLDS.
- **Frobenius propagation.** For computed factors U', V' with errors
  dU, dV: |tr(UV) - tr(U'V')| <= ||U'||_F dV + ||V'||_F dU + dU dV. The
  code uses the computed norms. A single trace uses
  (isqrt(n)+1) * ||error||_F. The factor error is
  unit + err[slot] ||Y_j||_F + op[slot] * xerr_j, where op is the exact
  Schur norm at real k. HOLDS.
- **Trace formula.** The code sums Re[tr(A X0 A* X2) + 2 tr(D X0 A* X1) +
  tr(D X0 D* X0) + 2 tr(E X0 A* X0)] - Re tr(C X0) - 8/27. The six terms
  of [p^2] tr[X(k+p)B X(k) B*] reduce to these four, because X0 and X1 are
  Hermitian on real k, so the duplicated terms are complex conjugates. I
  checked this by algebra and by float (F8). It agrees with the row 1880
  formula when A* = -A. The constants -8/27 and -4/27 follow from the
  assertion length2 * 27 = 4 * DEN * 81 in `stencil.py`. HOLDS.
- **Driver.** The monkeypatches (identity limbs, C products, identity-keyed
  caches that keep their keys alive) do not change any value. The aligned
  CSR pattern is row-major and keeps explicit zeros. Node indices
  2 * unravel(i) + 1 and phase period 2N give k = pi(2j+1)/N in (0, pi).
  The N = 8 sums of the C path equal those of the pure Python path (F1).
  HOLDS.
- **Outward rounding** of node endpoints to 10^-8 (floor for low, ceiling
  for high) and integer summation. HOLDS.

Trusted base, as the note says: Python integers and fractions, NumPy and
SciPy int64 sparse products under the range asserts, Apple Clang int128.
LAPACK only proposes witnesses. No Lean kernel has checked any of it.

Verdict for item 2: **HOLDS**. The code implements the stated method.

### F2. Partial replay of the 48-point certificate (item 3)

The full rerun (about 1.8 h) does not fit in 30 minutes. I replayed a
random sample of chunks with the driver's own `--verify-chunk` mode, which
recomputes each 128-node chunk from scratch and stops on any difference.
Chunk starts come from `pick_chunks.py` (seed 20261129).

- Output: `weak-charged-check-opus/verify48.txt` and `verify48b.txt`.
- 151 chunks (19328 nodes, 5.8 percent of the folded grid, chunk starts
  from 0 to 134016) reproduced the recorded four endpoint sums exactly.
  No chunk differed.
- Both runs stopped early on the guard's load limit (one-minute load above
  8). Another session's numeric job started during my run. I did not
  override the guard.
- Not replayed: chunks above node 134016, including the middle and the
  last chunk. The resum of all 2592 rows (F3) matches the note's totals.

Verdict for item 3: **HOLDS** as far as replayed (N = 4 and N = 8 in full,
5.8 percent of N = 48). The remaining 94 percent of the 48-point grid
rests on the author's run record.

### F8. Float guides for the strip and the norm (supports F5; GUESSED level)

`strip_guide.py`, `pole_scan.py`, `pole_locate.py`. Floats, not proof.

- Along k_perp = 0, k_j = pi + i t, sigma_min(S) falls to 1e-14 exactly at
  t = 1.510548 = arcosh(19/8), on every axis. The sharp pole is real.
- The same first pole t_* also appears for k_perp = (x, 0, 0) with
  x = 0.3, pi/2, 3pi/4, pi. For k_perp = (pi, pi, 0) and (pi, pi, pi) the
  first pole is further out (1.5186, 1.5221). No sampled transverse
  momentum gave a pole closer than t_*. Minimum sigma_min over 1500 random
  points with |Im k_j| < 0.999 t_*: 0.0025 (nonzero).
- On |Im k_j| = t_o the largest sampled ||X|| is 1343 (corner
  k = (pi, pi, pi, pi + i t_o)). On |Im k_j| = log 4 it is 707 (random
  sample). On the real torus it is 94. The proved M_X = 7.8e6 is about
  5800 times the sampled maximum. So the thin margins in F4/F5 are margins
  of the proof, not of the function.

### F9. A second numerical route to b^0 (item 4; GUESSED, a guide)

`fd_guide.py`, `conv_guide.py`. This is a guide, labelled as such.

Route. I coded the integrand anew from the six trace terms of
[p^2] tr[X(k+p e_1) B X(k) B*], without the R/T/U/V algebra of row 1880 and
without the four-term reduction of `certify.py`. As a second route for the
inverse jets, I solved S at the actually shifted momenta k +- h e_1,
k +- 2h e_1 and took the p^2 coefficient by a five-point difference
(h = 0.02). Both routes use the stencil vertices of `stencil.py`.

- Finite differences against the series: max difference 4e-8 over 12
  random nodes (the h^4 error). The Taylor jets and the trace assembly of
  the certificate are therefore right.
- Reflection symmetry k_i -> -k_i: max asymmetry 3e-13 over 8 nodes and
  4 axes. Folding is supported.
- Ward identity at p = 0: the vertex A equals -2i dS/dk_2 (derivative
  along the link axis) to relative residual 3e-14 at 3 nodes, with no
  intra-cell commutator term. This is the gauge statement behind g(0) = 0
  in row 1868. It checks the m0 column of the stencil. It does not check
  the D, E, C, N columns.
- Folded midpoint averages with my coding:

  | N | charged | neutral | b^0 (guide) |
  |---|---:|---:|---:|
  | 8 | 0.5375124595 | 0.2369439011 | 0.7744563606 |
  | 12 | 0.5375349974 | 0.2369437746 | 0.7744787720 |
  | 16 | 0.5375350170 | 0.2369437744 | 0.7744787913 |

  The N = 8 values equal those of `guide.py` to all printed digits and lie
  inside the certified N = 8 intervals. The grid has converged to about
  1e-8 by N = 16.
- The neutral value 0.236944 lies inside the proved interval
  [239/1296, 20/81] = [0.18441, 0.24691] of row 1868 (13). This is the
  only check here that uses a different derivation (row 1868's sign
  argument), and it concerns only the neutral colour.

**GUESSED.** b^0 is about 0.774479. This is inside the certified
enclosure, above c + 1/16 = 0.470647, and inside the design interval
[0.757169, 0.882170], 0.0173 above its lower edge.

What this route does not test. The D, E, C and N columns of `stencil.py`
(the first and second path moments, the translation to the output cell,
the plaquette and raw-row second derivatives) are not re-derived from
row 1868 (8). Formula (8), the current cancellation in the bulk limit and
the replacement lift e^{ipx_1/3}/3 are the author's PROVED items of row
1868. The check of row 1868 (`gap-weak-gauss-astra62-check-opus.md`, line
135) read the current argument but did not check it line by line. These
links stand behind the integrand of both rows and are not checked here.

## Summary

| Item | Verdict | Label of the checked claim |
|---|---|---|
| (1) Row 1883 quadrature bound, error < 1/625 at N = 48 | HOLDS WITH CORRECTION: the step "|g| >= 305/68 - 2" must read |g| >= 273/68 - 2 = 137/68 > 2; "when the axes differ" should read "also when". The determinant identity is read, not re-derived. Margins 0.3 % (M_X) and 1 % (1/625). | PROVED by hand (author); arithmetic PROVED here by exact rationals |
| (1) Row 1880 strip bound (1) | HOLDS WITH CORRECTION: "at least one real component" is not always true; the bound Re a_m > 3/4 still holds. Not used by row 1883. | PROVED by hand (author) |
| (2) Directed rounding, Machin pi, cos/sin remainders, inverse series, Frobenius propagation; code implements it | HOLDS | ARGUED (external integer check, no Lean) |
| (3) Rerun with `guard.py`, nice, one thread | HOLDS as far as replayed: N = 4 and N = 8 reproduce exactly on both product paths; 151 random chunks of N = 48 (5.8 %) reproduce exactly; the rest was not replayed (load limit; 1.8 h needed) | ARGUED |
| (4) Second route to b^0 | Guide gives b^0 = 0.774479 (converged to 1e-8); finite-difference jets match the series to 4e-8; Ward identity for A holds; neutral value inside the proved (13) | GUESSED (floats) |

**b^0 against c + 1/16.** Given the enclosure [0.752295, 0.796663],
b^0 > c + 1/16 = 0.470647 with margin above 0.2816. The bare 1/16 test of
row 1868 therefore fails on the upper side. Status: ARGUED. The finite
node bounds are an external integer check without Lean. The integrand
rests on row 1868 (8), its current cancellation and the replacement lift,
and on the stencil of row 1880. None of these was re-derived here.

**Enclosure against c + 100/243 +- 1/16.** The design interval is
[0.757169, 0.882170]. The enclosure **overlaps** it: H = 0.796662 is
inside, L = 0.752295 is 0.0049 below the lower edge. It is neither inside
nor outside. The guide value 0.774479 is inside, 0.0173 above the lower
edge. To decide the design centring from the certificate, the enclosure
must be tightened by about 0.005 at the lower end. The quadrature tail
(1/625 = 0.0016) is not the limit: the node interval width (0.041 for the
charged pair) is. Tighter witnesses (for example a second Newton step, or
operator rather than Frobenius norms) would do it. This is a proposal, not
done.

**Repo files written:** this file only, plus check scripts and outputs in
`weak-charged-check-opus/` (`run_mod.py`, `run_guide.py`, `common_float.py`,
`resum48.py`, `exact_arith.py`, `alias_ids.py`, `schur_norms.py`,
`pick_chunks.py`, `strip_guide.py`, `pole_scan.py`, `pole_locate.py`,
`fd_guide.py`, `fd_guide_core.py`, `conv_guide.py`, the `.txt` outputs,
`mid8.tsv`, `chunks_args.txt`, `chunks_rest.txt` and the compiled
`fixed.dylib`). The `.dylib` is build output; do not commit it.

VERDICT: HOLDS WITH CORRECTION -- the hand quadrature bound and the integer interval method check (three small corrections, none changing a conclusion), the reruns reproduce exactly where run, and a float guide gives b^0 = 0.7745, so b^0 lies above c + 1/16 by more than 0.28 as an external integer check, while the enclosure only overlaps c + 100/243 +- 1/16 (its lower end 0.7523 is below 0.7572) and the integrand's derivation from row 1868 (8) and the Lean step remain unchecked.
