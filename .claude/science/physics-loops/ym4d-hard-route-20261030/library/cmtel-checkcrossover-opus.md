# Row 2310 · Check of row 2298 (Wilson crossover probe)

Checker: Claude Opus 5.5 (laptop subagent), a different provider from the row-2298 author
(Codex gpt-6.2-astra max). Target note: LANE/library/cmtek-crossover-openai.md (306 lines,
read in full). LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030.
Status: COMPLETE (2026-12-06).

## 0. Falsifiers, with criteria fixed before running

All are GUIDEs (floating point or Monte Carlo), never proof steps. Scripts and logs are in
`<tmp>
Each ran with nice, OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1.

| id | step | test | kill criterion (fixed in advance) |
|---|---|---|---|
| F1a | C1 | Exact Wilson c(y)=I_2(y)/I_1(y) (mpmath, 40 digits): y·[B(W_y)-(y-1/2)] for y=50..3200 | the product grows without bound |
| F1b | C1 | One-step loss, m=4,9,16, Wilson and heat-kernel input, B=50..800 (heat kernel by image sum (2), Gauss–Legendre) | B·|loss-predicted| grows with B |
| F1c | C1 | d_{b^2}/log b against kappa and g_1, b in [1.05,50] | value above kappa for some b>=2, or kappa>=g_1 |
| F1d | C1 | Iterate the projected recursion (exact Wilson start at beta=g_1 k log L, worst-case heat-kernel resets), L=2,3, k up to 2000 | min_j B_j/k decreasing towards 0 as k grows |
| F2a | C2 | Carry identity d(x)+w(x+xi mod n)=d(x+1 mod n)+w(x), all x,xi, n<=40 | any failure |
| F2b | C2 | Normal rank of the six commutator constraints: twisted zero set (7 masks, random points), generic commuting tuple, central tuple | twisted rank != 9, generic untwisted rank != 6, central rank != 0 |
| F2c | C2 | 2D analogue of the power counting, exact character sums: log Z_+ + (3V-1)/2 log beta and log Z_- + (3V/2) log beta bounded as beta grows | either combination drifts like a multiple of log beta |
| F2d | C2 | Monte Carlo of J_+(v) v^3 and J_z(v) v^{9/2}, v=2..64 | J_+ v^3 falls by more than a factor 3 over the range, or J_z v^{9/2} drifts by more than a factor 3 |
| F3 | C3 | Arithmetic of the exponents; size of beta at which 2 n_beta^4 log(4 n_beta) <= eps log beta | any exponent mismatch (a threshold is reported, not a kill) |
| F4a | C4 | Noncompact U(1) Gaussian wall on s^3 x s, s=2..4: exact stiffness, periodic vs open spatial boundary | periodic H != beta (tree normalization fails) |
| F4b | C4 | Exact Fourier sum for the rooted variance at n=3..12 | mismatch with (1/3)(1-n^{-3}) |
| F5 | C5 | T2 circle mixture iteration; T5 photon pair weight n=512..10^6; T7 spectator gain | T2: matched width increases at some step; T5: weight <= 1/2; T7: gain not -> 15 log 2 |

### Falsifier results (GUIDE)

Logs: `f1.log`, `f2.log`, `f345.log`, `f5_t2.log` in the scratch folder above. Peak RSS: 89 MB (F1),
273 MB (F2), 58 MB (F3-F5).

| id | result | kill? |
|---|---|---|
| F1a | y·[B(W_y)-(y-1/2)] = 0.1328, 0.1288, ..., 0.1251 for y = 50..3200 (tends to 1/8). | no |
| F1b | B·(loss-d_m) = +0.0208 (m=4), +0.0110 (m=9), +0.0065 (m=16), constant over B = 50..800. Wilson: B·(loss+(1-1/m)/2) = 0.118-0.131, constant. | no |
| F1c | g_1 = 0.3715110, kappa = 0.3606738, g_1-kappa = 0.0108372. max over b>=2 of d_{b^2}/log b is kappa, at b=2. **Below b\* = 1.92568 the ratio exceeds g_1** (0.635 at b=1.05). | no (scope fact, see C1) |
| F1d | L=2: min_j B_j/k = 0.00543, 0.00707, 0.00734, 0.00743 at k = 100, 400, 1000, 2000; Delta = 0.00751. L=3: 0.1138 -> 0.11195; Delta = 0.11185. Worst-case resets. | no |
| F2a | 22,140 cases (n <= 40, all x, xi): 0 failures. | no |
| F2b | Untwisted generic commuting tuple: rank 6 (5/5). All 7 twisted masks: rank 9 (35/35). Central tuple: rank 0. | no |
| F2c | 2D exact sums, V = 4, 16, 64, beta = 1e2..1e5: log Z_+ + (3V-1)/2 log beta and log Z_- + (3V/2) log beta converge (e.g. V=64: -16.61 -> -16.31 and -15.07 -> -15.14); both are O(V). The I^M J power count gives the exact 2D exponents. | no |
| F2d | N = 4e7. J_+ v^3 = 0.0093, 0.0109, 0.0123, 0.0139, 0.0168, 0.0192 at v = 2..64 (grows, consistent with log). J_z v^{9/2} = 5.8e-4, 4.3e-4, 5.8e-4 at v = 2, 4, 8 (flat). At v >= 16 the J_z Monte Carlo is noise-dominated (relative error 50-100 percent). | no (weak test for J_z) |
| F3 | Twisted minus untwisted power = 3/2 at every V; Phi_2 log-beta coefficient = 45/2 = 15·(3/2). Volume terms cancel in the time doubling. **Threshold:** 2 n_beta^4 log(4 n_beta) <= log beta first holds near log beta = 1e25 (n_beta = 683,008); with eps = 0.01 near log beta = 1e29. t = n/512 >= 3 needs log beta > 256. p = floor(beta^{1/30}) = 1 for beta < 2^30 and p >= 3 needs beta >= 3^30. | no (threshold reported) |
| F4a | Noncompact U(1) slab s^3 x s, s = 2, 3, 4: periodic spatial torus gives H/beta = 1.000000000000 exactly; **open spatial cube gives H = 0** (residual 1e-28). | no (boundary precision, see C4) |
| F4b | Exact Fourier sum / (1-n^{-3}) = 0.333333333333333 for n = 3..12. | no |
| F5 | T2: float64 run is roundoff-limited (spurious "increases" of order 1e-14); rerun at 80 digits: matched widths strictly decrease from B0 = 0.3, 1, 3, 6; loss = 3.0e-17 (B=3), 6.1e-36 (B=6), 3.2e-61 (B=10). T5: min weight over 5,887 sides in [512, 1e6] = 0.975755 = e^{-4 pi/512}. T7: gain = 10.36823, 10.39718, 10.39720771 at k = 5, 10, 20 (15 log 2 = 10.39720771); excited level -> 1. | no |

No falsifier fired. They are guides only.

## 1. Step checks

Line numbers refer to LANE/library/cmtek-crossover-openai.md unless stated.

### C1. The width projection (lines 40-80, 263-280)

**Expansion of B(W_y).** CHECKED by me, by an independent derivation. For the weight e^{y cos theta}
with radial Haar density (2/pi) sin^2 theta, c = I_2(y)/I_1(y). The Hankel series of I_1, I_2 gives
1-c = 3/(2y) - 3/(8y^2) + O(y^-3). Then log c = -3/(2y) - 3/(4y^2) + O(y^-3) and B = y - 1/2 + O(1/y).
This matches line 57. F1a agrees (y·error -> 1/8).

**One-step loss (1).** CHECKED by me. Wilson: powering maps y to my exactly; m convolutions divide
B by m (c multiplies). So B_out = (my - 1/2)/m + O(1/y) and the loss is -(1/2)(1-1/m) + O(1/B).
Heat kernel: near theta=0, K_B^m ~ (theta/sin theta)^m e^{-mB theta^2/2}, and
(theta/sin theta)^{m-1} = e^{(m-1)theta^2/6}(1+O(theta^4)). So the powered shape is K_{B'} with
B' = mB-(m-1)/3, and the loss is d_m + O(1/B). The moment argument on line 69 is sound. F1b confirms
both lines with bounded B·error.

**kappa < g_1.** CHECKED by me. (1-b^{-2})/(3 log b) = (1-e^{-2s})/(3s), s = log b, decreases in s,
so the maximum over b >= 2 is at b = 2: (3/4)/3/log 2 = kappa. Strictness: 3 pi^2 < 44 log 2 follows
from pi < 22/7 and log 2 = 2 artanh(1/3) > 2(1/3+1/81) = 56/81, and the cleared integer inequality
3·22^2·81 = 117,612 < 120,736 = 4·11·56·7^2 (Lean `dyadicSlopeMargin`). g_1 - kappa = 0.0108372.

**Induction (3).** CHECKED by me. With Delta = g_1 log L - d_{L^2} > 0, choose the width W_0 above
which every error in (1) is at most Delta/3 (in absolute value). Each step then loses at most
d_{L^2} + Delta/3 (the Wilson reset gains). beta_k/(k log L) -> g_1 gives B_0 >= k(g_1 log L - Delta/3)
for late k. Induction gives B_j >= k Delta/3 > W_0 for all j <= k. The error sum is O(k/(k Delta)).
F1d shows min_j B_j/k -> Delta for L = 2, 3 under the worst-case reset. The margin at L = 2 is small
(Delta = 0.0075, 2.9 percent of the step), so "sufficiently late k" is large there (F1d: k ~ 1000).

**Terminal defect (12)-(13).** CHECKED by me at the level of the argument. (12) follows from the image
sum (2) and K_B = (K_{lB})^{*l}. Integrating (12) over 6V faces compares the model torus with Wilson
tori at couplings cB and CB at cost O(V) = O_r(1). Row 1143 (5) (checked by row 1144) then gives
Phi_2^model(r; B_k) = 15 A_{B_k} + O_r(1) -> +infinity.

**Scope (the question asked).** What is proved (lines 44, 71-80) uses exactly these hypotheses:
(i) start from the exact Wilson density at the SA coupling beta_k; (ii) blocking factor b = L, moving
power m = b^2 and m convolutions (the 4D Migdal-Kadanoff step); (iii) after each step, a reset to the
Wilson or the heat-kernel density with the same fundamental coefficient c, the choice free and
history-dependent; (iv) both terminal tori (sides r and 2r) on the same trajectory, with a one-plaquette
terminal weight and only local bulk normalizations. The K3 covers this class and nothing wider.
Inside it, the mechanism is a calibration mismatch: the projected recursion has one-loop rate
d_{b^2}/log b <= kappa per unit log length, below g_1, so on the SA trajectory it is still at inverse
width ~ k Delta at the SA physical scale. Precisely outside the K3:
- blocking factors b < b\* = 1.92568 (F1c): there the projected rate exceeds g_1, and the failure would
  be the opposite one (too fast). Integer b >= 2 other than L is covered by the same proof (ARGUED by
  me: the inequality holds for every b >= 2; side divisibility must be rechecked);
- the unprojected recursion (all characters kept): only an eight-step numerical GUIDE (lines 17-28);
- any other matching observable (adjoint coefficient, free energy) or any other reset family
  (Villain, Manton, multi-character);
- recalibrated model trajectories (a different start coupling or a different number of steps per
  physical scale);
- decimation schemes with interpolation parameters fixed by partition-function matching
  (Tomboulis-type upper-bound recursions), running loop couplings, or a size-dependent scalar
  normalization (the note says so on lines 80 and 278);
- every exact block-spin or multiscale treatment of the Wilson measure.
No partition-function comparison between the model and the Wilson measure is proved or assumed, so
the K3 says nothing about the Wilson measure itself.

**"No general obstruction to a Wilson crossover follows" (line 278).** CHECKED: this matches what is
proved. The Wilson results (4)-(11) live on boxes of physical size a_k n_{beta_k} -> 0, and line 278
correctly notes that the O(V log 2s) allowance swamps the defect at physical size. The note makes no
wider claim. **Verdict C1: HOLDS.**

### C2. The sheared tori (lines 110-175)

**Carry identity (lines 140-145).** CHECKED by me: with w(y) = floor((y+1)/n) for 0 <= y < n, the
identity is exactly Lean `shearCarry` with s = xi. F2a: 22,140 cases, no failure. The sign at h°
(h_0 moves past the arriving h_i) agrees with a centre flip on the arrival plane.

**Two-sided comparison (8).** CHECKED by me. Upper: each face word has at most 16 letters with zero
total exponents; at most 120 adjacent swaps; a swap costs d([h_mu,h_nu], z_munu) by bi-invariance,
also for inverse letters (since z = ±1 is central and real). The sign product equals the face value at
h°, which is z_p. Lower: each Y_e and each commutator is a closed lifted loop of O(s) unit steps;
sorting costs O(s^2) plaquette insertions, each within sqrt(2 S_z) of its sign; the sign product is 1
(resp. z_munu) by evaluation at h°. So each squared chord is <= C s^4 S_z, there are O(s^4) chords, and
K(s) = C(1+s)^8 suffices. The argument is complete for the purpose.

**Four-holonomy integrals (9).** CHECKED by me. I(v) is radial Gaussian. For J_+: the commutator
chord is 2|u x u'|; the central region scales as v^{-12/4} = v^{-3} and the generic commuting stratum
(codimension 6) also gives v^{-3}; the equal powers give the log, and the pivot argument (line 168)
makes this rigorous. For J_z: anticommuting unit quaternions are perpendicular imaginary units (I
derived: AB+BA=0 forces zero scalar parts and a·b = 0), so the zero set is a finite union of SO(3)
orbits of dimension 3, codimension 9. F2b confirms normal rank 9 on all 7 masks, 6 at generic
untwisted points, 0 at the centre. The same bounds are in row 1143 §2 (checked by row 1144).
F2c shows the same power count gives the exact 2D exponents. F2d agrees within its (weak) precision.

**(7) uniformly in xi.** CHECKED by me. With v = beta K^{±1}, M log I changes by O(V log 2s), and
log J changes by O(log 2s) plus O(1) between the two loglog terms when beta >= 2K^2. Powers:
-(9V-3)/2 periodic, -9V/2 twisted (Lean `windingPowers`, F3). Nothing depends on xi beyond the
reference words. **Verdict C2: HOLDS.**

### C3. Ultraviolet-box consequences (lines 88-108, 174-199)

**(4).** CHECKED by me. Each ratio Z_{eta,xi}/Z_{0,xi} lies in exp[-A_beta ± C V log 2s]; averaging
over xi keeps the bounds; (6) gives |8 Z_{0,e}/Z_{0,*} - 1| <= 7 exp(-A_beta + C V log 2s). At
n = n_beta, t <= 2n: V log(2s) <= 2 n^4 log(4n) = O((log beta)^{1/2} log log beta) = o(log beta).
The bound is beta^{-3/2+o(1)}, uniform in e, xi and the finite list of (n, t).

**(5).** CHECKED by me. 2 log Zbar_0(t) - log Zbar_0(2t): the volume terms cancel exactly
(2·(-9/2 n^3 t) + 9/2 n^3 (2t) = 0), leaving A_beta + O(n^4 log 2n); the -log 8 in each character is
absorbed.

**Vacuum normalization.** CHECKED by me. Positive semidefiniteness via the Gram expansion of
e^{beta u·v}, Perron-Frobenius uniqueness, and lambda_0^u <= Tr T^u <= lambda_0^{u-1} Tr T are
standard and correctly applied. The input is row 1143 (4) (lines 82-92 of gap-solve-astra62.md,
checked by row 1144): |log Z_+ + 9/2 V log beta - B(beta)| <= CV for every rectangle, uniform in shape.
For the n^3 x u rectangle the winding factor carries Q = nu; its cost O(log Q) <= O(V) is inside CV,
also when beta/Q < 1. Dividing by u -> infinity gives |log lambda_0 + 9/2 n^3 log beta| <= C n^3.

**(10).** CHECKED by me: (7) minus t log lambda_0 gives A_beta + O(V log 2s) + O(n^3 t). The
centre-even zero-momentum excited weight in vacuum units is beta^{3/2+o(1)} at t = n/512 and t = n.

**(11).** CHECKED; it is row 1143 (5) with rho = 2 (|Phi_2(n) - 15 B(beta)| <= 32 C n^4), not a new
result. The note's derivation ("the same rectangular estimate") is that citation.

**Corrections and scope for C3 (not failures).**
1. The o(1) is a genuine single-parameter limit, but non-effective in practice: with an absolute
   constant C = 1, V log(2s) <= log beta first holds near log beta = 10^25 (F3). Later provers must
   not read (4)-(5), (10) as statements at any accessible beta.
2. (7) needs n, t >= 3, so t = n_beta/512 >= 3 needs log beta > 256 (F3).
3. The sides n_beta have physical size a_k n_{beta_k} -> 0. Nothing here is a statement at a fixed
   physical side, and the sign of the change of the full defect from n to 2n is open (line 108).
**Verdict C3: HOLDS (with the scope notes above).**

### C4. Inequality (14) (lines 224-242, 255-261)

**Boundary condition.** HOLDS WITH CORRECTION. "Side-s spatial cube" must mean a periodic spatial
3-torus of side s. The temporal links are integrated with Haar measure, so Z^wall depends only on the
gauge class of the top field. On an open cube exp(i alpha sigma_3/s) on every direction-1 link is pure
gauge (g(x) = exp(-i alpha sigma_3 x_1/s)), and then H_beta(s) = 0 identically, which would make (14)
false. F4a confirms: H/beta = 1 on the periodic slab, 0 on the open one. The cited sources (row 2212,
"periodic one-wall slab"; row 2268) are periodic, so the intended object is clear. The correction is
to write "periodic" in (14).

**Tree normalization.** CHECKED by me and by F4a. The linear interpolation gives s·s^3 temporal
plaquettes of angle alpha/s^2, so the classical action is beta alpha^2/2 and H_tree = beta for every s.
With theta = alpha/s, -d^2/d alpha^2 = s^{-2}(-d^2/d theta^2) = (s/s^3)(-d^2/d theta^2), the
convention of row 2268 (cmtei-scalereach-astra62.md line 53, H = (r/N)(E K - E J^2)) at r = s, N = s^3.

**Gaussian background (sign, rate, bounded remainder).** CITED, NOT CHECKED BY ANY SECOND MODEL.
The claim rests on row 2212 (7): |F_h(n) + g_1 log h| <= C_W for n >= h >= 1 (cubes n = h allowed),
cmte-slabkernel-astra62.md line 112, with H_1w(h) = beta + F_h + O_{h,n}(1/beta) (line 44 of
that file), and on row 2268 (1) for the lower endpoint. FINISH records both rows 2212 and 2268 as "Not
checked by another model". I did not re-derive (7) of row 2212. It agrees with the general fact that
the one-loop log coefficient of a Schrodinger-functional-type coupling is universal (Lüscher,
Narayanan, Weisz, Wolff, hep-lat/9207009, which row 2212 also cites); that is consistency, not a
check. C_W is an existence constant.
Given these citations, the Gaussian part gives H(p) - H(q) = g_1 log(q/p) + O(C_W), and the margin
over (g_1+kappa)/2 is ((g_1-kappa)/2) log(q/p) = 0.005419 log(q/p), so the bounded remainder is
absorbed for large beta, as the note says (ARGUED; F3 shows the margin is 0.54 at beta = 1e4, 5.4 at
1e6).

**Endpoint condition.** CHECKED: p^7 log(2+beta)/beta^{1/3} <= beta^{-1/10} log(2+beta) -> 0. This is
exactly T -> 0 in row 2268 (1) (cmtei-scalereach-astra62.md lines 32-38) at r = n = p, so (if row 2268 holds) H(p) = beta + F_p(p) + o(1). Note
p = 1 until beta = 2^30, and p >= 3 only from beta = 3^30; harmless asymptotically.
**One-sidedness:** at the upper end only an upper bound H(q) <= beta + F_q(q) + o(sqrt beta) is
needed. This is slightly weaker than the "uniform error" on line 240.

**Failed whole-slab comparison (lines 255-261).** CHECKED (F4b exact). It is row 2268 (7) (cmtei-scalereach-astra62.md line 126) at
r = n = q; it is not new. It rules out total-variation control in that one chart only.

**Is (14) short of the seed, or equivalent to the seed or the gap?** CHECKED by me: strictly short,
and not equivalent to either. (a) Its range ends at q = e^{sqrt beta}. On the SA family the physical
scale is L^k = e^{beta/g_1 (1+o(1))}. At scale q the expected effective coupling is still
beta - g_1 sqrt(beta) + O(1), that is, weak. So (14) is a weak-regime running statement (one-loop
rate g_1 against the projected rate kappa), not a crossover statement. (b) T7: a spectator changes
Phi_2 by 15 log 2 without changing H, so (14) cannot imply the seed alone. (c) Conversely, the seed
concerns periodic tori at a fixed physical side and does not imply a bound on H at sides
<= e^{sqrt beta}. Proving (14) still needs real work: row 2268's single-box comparison reaches only side
~ beta^{1/21}, and side e^{sqrt beta} needs multiscale control (Balaban-type) of a pinned observable.
I GUESS (14) is true, since perturbative and non-perturbative corrections over this range are
O(beta^{-1/2}) and e^{4 sqrt beta - 2 pi^2 beta}.
**Verdict C4: HOLDS WITH CORRECTION** (periodic spatial boundary; the Gaussian background is CITED
from two unchecked rows).

### C5. Tests T2, T5, T7

**T2.** CHECKED by me. Completing the square for m images gives
sum (theta+2 pi v_i)^2 = m(theta + 2 pi vbar)^2 + 4 pi^2 sum (v_i - vbar)^2, so the m-th power is a
positive mixture over residues j = sum v_i mod m of width-mB kernels shifted by 2 pi j/m. Every residue
has positive weight, w_j = w_{-j}, so c_mix < e^{-1/(2mB)} strictly, and c_mix > 0 because the m-th
power of a function with positive Fourier coefficients has positive Fourier coefficients. Hence
B_out < B_in, continuous, no positive fixed point, B_j -> 0. F5 (80-digit arithmetic) confirms; the
note's float "within 2e-11 of zero" (line 26) is at roundoff level and says nothing about the sign.
**HOLDS.**

**T5.** CHECKED by me. The free lattice oscillator has 2(cosh omega - 1) = 4 sin^2(pi/n), so
omega = 2 arsinh(sin(pi/n)) <= 2 pi/n. The pair at period floor(n/512) weighs at least
e^{-4 pi/512} = 0.97576 > 1/2 (Lean `photonPairMargin` with pi < 4, log 2 > 1/2). For Gaussian
Maxwell H(s) = beta exactly at every s (F4a), so (14) fails there, as stated. **HOLDS.**

**T7.** CHECKED by me. A factor independent of the gauge field, translations, centre flips and the
wall source cancels in (4) and in H. With gamma = a^5, V = (r/a)^4, gamma V = r^4 a -> 0 and the gain
16 log(1+e^{-gamma V}) - log(1+e^{-16 gamma V}) -> 15 log 2 (F5). The excited level at period
floor(n/512) tends to 1. **HOLDS.**

### C6. Lean

File LANE/ym4d-cmtek-crossover-openai/R2298.lean, SHA-256 prefix 53872ebc6d2dab7d (matches the lead's
replay). Not rerun: no mismatch found. The four statements match the text:
- `dyadicSlopeMargin`: 3·22^2·81 < 4·11·56·7^2, the cleared form of 3 pi^2 < 44 log 2 after the hand
  bounds pi < 22/7, log 2 > 56/81 (line 76). Matches.
- `windingPowers`: 3(3v)+6+3 = 9(v+1) and 3(3v)+9 = 9(v+1), v = V-1, M = 3v: doubled untwisted power
  9V-3 plus 3 equals 9V, and doubled twisted power 9V (line 172). Matches.
- `photonPairMargin`: 2·4·4 < 512, giving 4 pi/512 < 1/32 < 1/2 < log 2 with pi < 4 (line 250). Matches.
- `shearCarry`: the carry identity for all x, s, n > 0, with w(y) = floor((y+1)/n) when y < n
  (line 142). Matches; it proves more than needed.
The Lean file holds only arithmetic. All analytic steps (1), (3), (7)-(13) are hand proofs, now
checked by me as above. **Verdict C6: HOLDS.**

## 2. Verdict table

| step | verdict | decisive evidence |
|---|---|---|
| C1 (1) one-step loss | HOLDS | lines 46-69; my Bessel-series derivation; F1a, F1b |
| C1 kappa < g_1 | HOLDS | line 76; Lean `dyadicSlopeMargin`; F1c |
| C1 induction (3) | HOLDS | lines 71-78; F1d (min_j B_j/k -> Delta) |
| C1 terminal (12)-(13) | HOLDS | lines 201-213; row 1143 (5), gap-solve-astra62.md lines 94-104 (checked by row 1144) |
| C1 scope of the K3 | HOLDS, exactly the stated class | lines 44, 80, 278; F1c (fails for b < 1.92568, outside the class) |
| C2 carry identity | HOLDS | lines 140-145; Lean `shearCarry`; F2a |
| C2 (8) | HOLDS | lines 147-158 (my re-derivation of both directions) |
| C2 (9) | HOLDS | lines 160-170; row 1143 §2 (checked); F2b ranks 6/9/0; F2d |
| C2 (7) uniform in xi | HOLDS | lines 124-132, 172; F3 exponents |
| C3 (4), (5) | HOLDS (non-effective threshold, log beta ~ 1e25 for C = 1) | lines 98-108, 174; F3 |
| C3 vacuum normalization | HOLDS | lines 178-189; row 1143 (4), gap-solve-astra62.md lines 84-92 |
| C3 (10) | HOLDS | lines 190-195 |
| C3 (11) | HOLDS (it is row 1143 (5), not new) | lines 195-197; gap-solve-astra62.md lines 94-104 |
| C4 boundary condition | HOLDS WITH CORRECTION: spatial directions periodic, else H = 0 | lines 226-230; F4a |
| C4 tree normalization | HOLDS | lines 230; F4a; cmtei-scalereach-astra62.md line 53 |
| C4 Gaussian background | CITED, unchecked by a second model (rows 2212, 2268) | cmte-slabkernel-astra62.md lines 44, 112; FINISH rows 2212, 2268 |
| C4 endpoint condition | HOLDS | line 240; cmtei-scalereach-astra62.md lines 32-38 |
| C4 failed slab comparison | HOLDS (restates row 2268 (7)) | lines 255-261; cmtei-scalereach-astra62.md line 126; F4b |
| C4 (14) vs seed/gap | HOLDS: strictly short of the seed, not equivalent to seed or gap | lines 236-242, 252; T7 |
| C5 T2 | HOLDS | line 247; F5 (80 digits) |
| C5 T5 | HOLDS | line 250; Lean `photonPairMargin`; F4a, F5 |
| C5 T7 | HOLDS | line 252; F5 |
| C6 Lean | HOLDS: statements match the text | R2298.lean; SHA-256 prefix 53872ebc6d2dab7d |

## 3. Scope paragraph

**What later briefs may list as a checked obstruction (K3, model only).** The fundamental-character
width-projected Migdal-Kadanoff recursion in four dimensions, with blocking factor b = L (moving power
b^2, b^2 convolutions), started from the exact Wilson density at the SA coupling beta_k, and reset
after every step to the Wilson or the heat-kernel density with the same fundamental coefficient (any
history-dependent choice), followed on one common trajectory for the tori of sides r L^k and 2r L^k,
stays weak at every fixed physical side: its minimum inverse width grows like c_L k, and its terminal
Phi_2 and its centre-even excited weight diverge. The cause is a one-loop rate d_{b^2}/log b <= kappa
= 1/(4 log 2) below g_1. The entry must not be widened to: other blocking factors below b\* = 1.926
(integer b >= 2 other than L is covered by the same proof, ARGUED), the unprojected recursion (GUIDE
only), other matching observables or reset shapes, recalibrated model trajectories, Tomboulis-type
decimation bounds with matching parameters, running loop couplings or size-dependent normalizations,
or any block-spin treatment of the Wilson measure itself. It is not an obstruction to a Wilson
crossover. T2 and T7 may be listed as checked negative tests: eventual broadening of a projected
width cannot certify a strong head (compact U(1)), and the electric fractions (4) and the wall stiffness
(14) are blind to a neutral spectator that adds 15 log 2 to the defect.

**What may be given to later provers as facts.** (4), (5), (10) and (11) for the exact SU(2) Wilson
measure on the ultraviolet boxes n_beta = 512 ceil[(log(2+beta))^{1/8}] (and 2 n_beta), as
asymptotic statements in beta -> infinity with non-explicit absolute constants. The threshold is
non-effective (V log 2s <= log beta needs log beta of order 1e25 at C = 1), the boxes have physical
size -> 0, and (11) is row 1143 (5). They must not be quoted at a fixed physical side.

**What (14) may be used for.** (14), with "periodic spatial 3-torus" made explicit, is a well-posed
GUESSED weak-regime inequality: the pinned one-wall stiffness runs at least at rate (g_1+kappa)/2 per
unit log length between beta^{1/30} and e^{sqrt beta}. It is strictly short of the seed and is
equivalent neither to the seed nor to the gap. A proof would show that the Wilson stiffness outruns
the projected recursion on a weak interval. By T7 it would not move any seed without a separate
comparison between the wall response and the periodic scalar normalizations. Its Gaussian input rests
on rows 2212 (7) and 2268 (1), which no second model has checked. Any brief that targets (14) should
say so and should require only the one-sided upper-end bound H(q) <= beta + F_q(q) + o(sqrt beta).

## Provenance and process

- Checked by Claude Opus 5.5 (laptop subagent, row 2310). The note's author is Codex gpt-6.2-astra
  max. Different provider; my derivations of (1), (3), (8), (9), T2, T5 are my own; the falsifiers are
  separate code paths (Bessel and Fourier/image quadrature, exact 2D character sums, Monte Carlo,
  least-squares Gaussian slabs).
- Not checked by me: row 2212 (7) and row 2268 (1) (cited inputs to C4); the eight-step unprojected
  GUIDE and the twist GUIDE of row 2298 (not rerun).
- Lean: no new Lean job. No step of this check uses a new exact finite computation; the row-2298
  file was not rerun (hash matches the lead's replay; statements match the text).
- No repository edited; nothing committed, pushed or posted.

RESULT: CHECKED row 2298. No step FAILS; first failing step: none. C1 (width projection and its K3),
C2 (sheared tori, (7)-(9)), C3 ((4), (5), (10), (11); (11) is row 1143 (5)), C5 (T2, T5, T7) and C6
(Lean statements) HOLD. C4 HOLDS WITH CORRECTION: (14) needs a periodic spatial 3-torus (on an open
cube H = 0 identically), and its Gaussian background rests on rows 2212 (7) and 2268 (1), which are
CITED and unchecked by a second model. The K3 covers exactly the fundamental-character projected
MK recursion (b = L, Wilson or heat-kernel resets, exact Wilson start at beta_k, one common trajectory).
It does not cover b < 1.926, unprojected or recalibrated recursions, or the Wilson measure. The UV-box
estimates are asymptotic with a non-effective threshold (log beta ~ 1e25) on boxes of vanishing
physical size. (14) is a weak-regime running inequality, strictly short of the seed and not equivalent
to the seed or the gap. The first unproved step remains (14), specifically the upper-end bound
H_beta(q) <= beta + F_q(q) + o(sqrt beta) at q = ceil(e^{sqrt beta}).
