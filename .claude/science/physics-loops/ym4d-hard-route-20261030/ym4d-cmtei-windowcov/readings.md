
### 6.4 Readings under the fixed rules (CHECKED by the author against analyze.py output only)

- G-M, (M) itself: all 20 (beta, m, pin) sequences at lambda = 1 are bounded-compatible; none shows GROWTH. All
  values are small. Two n = 4 values exceed three errors (+0.0204 +- 0.0064, pin T, beta = 1, m = 9;
  -0.0116 +- 0.0036, pin T, beta = 1.1, m = 2); neither persists at n = 6, 8, 12. The largest |qhat| is 0.0338 +- 0.0121 (beta = 1, m = 9, pin Z, n = 8, 2.8 errors), and it
  falls to -0.0065 +- 0.0092 at n = 12. Every Mhat at n = 8 is unresolved in sign at three errors. The lambda
  shape at m = 2, n = 6 is flat at noise level for pins F and Z. So the guide finds no pin, among flat, Haar,
  fully frustrated, equilibrium-cut and holonomy -1, for which the curvature inside (M) is visibly nonzero or
  growing, at either end of [1, 1.1], at thickness 9 or 2. G-M2 (n = 12) agrees: 20 of 20 bounded-compatible.
- G-S: on [1, 1.1] only height 1 is in the window. All 9 in-window pairs (d = 1 -> 2) are favourable, with
  R from 0.159 to 0.324. H(1, n) is 0.17-0.34 and falls slowly with n; H(2, n) and H(4, n) are zero within
  0.0042 at all 18 points, so all 9 parents at d = 2 are outside the window. On [1, 1.1] the windowed (S) is
  thus, in the guide, the statement "the height-1 O(4) parent is ordered and every thicker slab is disordered",
  which is (W_m) at m = 2.
- G-P: the height-2 slab reads DISORDERED-compatible at beta = 1.2 and 1.4. At 1.6 H(2, n) = 0.081, 0.020, 0.010
  for n = 8, 12, 16 (unresolved by the rule; falling with n). At 1.8 H(2, n) = 0.509, 0.477, 0.453 (unresolved by
  the rule, because H(2,16) is below H(2,8) by more than three errors; large and slowly falling). Reading, guide
  only: the height-2 slab orders between beta = 1.6 and 1.8. Above that coupling (2), (2h) and (W_2) are false
  (q_2 = n H(2,n)/2 grows), so any fixed-thickness route needs m to grow with beta. On [1, 1.1] there is a margin.
- G-U (T1 control): see the table. Compact U(1) at beta = 1.1, 1.5, 2.0 has H(2, n) and H(4, n) of order one and
  stable in n; on every (2, 4) pair the reading is "no decrement". At beta = 1.1 the (1, 2) pairs show a small
  decrement (R = 0.037 +- 0.007), which is a height-one effect and does not persist at (2, 4). So in U(1) (W_m)
  fails at every m tested, on the same interval [1, 1.1] where SU(2) reads H = 0 at heights 2 and 4. The guide
  thus confirms that any proof of (W_m) on [1, 1.1] must use the non-Abelian structure at that very coupling.

Raw data: gm.jsonl, gm2.jsonl, gs.jsonl, gp.jsonl, gu.jsonl in the scratch folder cmtei-windowcov-opus/, with
pslab.c, uslab.c, run_guide.py, run_u1.sh, analyze.py. Each chain ran under nice with one thread; peak memory
was not recorded (largest lattice 9 x 12^3 sites, about 57,000 links, under 10 MB by allocation size).
