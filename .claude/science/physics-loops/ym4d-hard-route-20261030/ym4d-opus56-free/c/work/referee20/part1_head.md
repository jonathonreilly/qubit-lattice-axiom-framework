# Part 1: independent simulation of the g(x,y) model (written before attack.md was opened)

Date 2026-12-23, 14:12 to 16:00, at most two processes at a time, single threaded, < 200 MB.

## Model and conditional law
In each of the 16 factors containing g = g(x,y) one uses cyclicity and tr V = tr V^-1 (SU(2)) to get
tr U = tr[ g g(x',y)^-1 g(x',y') g(x,y')^-1 ], so the conditional density is exp(b (1/2) tr(g A^+)) with

  A = sum_{x'~x} sum_{y'~y} g(x,y') g(x',y')^-1 g(x',y)      (4 x 4 = 16 terms).

The neighbours used are (x',y), (x,y'), (x',y'); colouring by (parity of x, parity of y) gives 4 independent sets.
Symmetry: g(x,y) -> k(x) g(x,y) h(y) with arbitrary k(x), h(y) in SU(2) (a symmetry on 2-dimensional layers).

## Programs (all mine, in this folder)
* dface.c : heat bath (Kennedy-Pendleton / inversion for small argument) + 2 or 3 overrelaxation sweeps, float32 NEON.
  e is measured by a direct product of the four matrices, not through the staple.
* slow.c : second program, complex double 2x2 matrices, plain Metropolis with the action difference from full products,
  arbitrary graphs in x and y; also a mode without Markov chain (independent Haar matrices + reweighting).
* exact.py, freeen.py, fe_large.py, extrap.py, hist.py, table.py : exact reference values and analysis.

## Tests
1. Closed chain (x on a cycle of n sites, y on one bond) is solvable: Z = sum_d d^2 (2 I_d(b)/b)^n.
   slow.c: n=3,b=1: 0.29006(48) exact 0.28962; n=3,b=3: 0.67836(51) exact 0.67720; n=4,b=2.5: 0.56721(62) exact 0.56734;
   n=5 (roles of x,y exchanged), b=2: 0.45560(56) exact 0.45500.
2. 3-cycle x 3-cycle, b=1: independent Haar matrices + reweighting 0.3756(9), Metropolis 0.3753(7).
3. L=2 (double bonds): b=0.15: heat bath 0.154256(80), Haar+reweighting 0.15422(38), Metropolis 0.1542(7);
   b=0.25: 0.268941(91), 0.2685(29), 0.2692(10).
4. L=4, heat bath against plain Metropolis: b=0.7: 0.24956(20) / 0.2489(8), 0.2507(6); b=1.0: 0.61786(8) / 0.6179(12), 0.6171(13);
   b=1.4: 0.74302(5) / 0.7421(10), 0.7431(7).
5. L=8, b=0.95 (inside the hysteresis): Metropolis program hot 0.3343(16), cold 0.4895(16); heat bath hot 0.33386(12), cold 0.49041(9).
   So the coexistence of two states is seen by two independent programs with different updates.
6. Small b: e = u + 4u^3 + O(u^5), u = I_2(b)/I_1(b) (the 4 = two elementary squares in the x-torus and two in the y-torus):
   b=0.1: 0.025033(22) / 0.025052; b=0.2: 0.050437(29) / 0.050414; b=0.3: 0.076469(12) / 0.076389 (remainder = 34 u^5 there).
7. Large b: only (L^2-1)^2 matrices are not of the form k(x)h(y), so 1-e = (3/8)(1-1/L^2)^2/b + O(1/b^2).
   L=8, b=50: 1-e = 0.007285(1), formula 0.0072675.
8. Exact identity 3 <q.a> = b < |a|^2 - (q.a)^2 > (Schwinger-Dyson on S^3): "measured b" = 0.19976, 0.99957, 0.99969, 1.50069, 49.985
   for b = 0.2, 1, 1, 1.5, 50; and sum of q.a over sites = 4 x sum of factors in every configuration tested.

## Result in short
1. For every L >= 6 e(b) has two branches with hysteresis: a disordered one (small e) and an ordered one (large e). Between them there is
   a FIRST-ORDER transition. At L = 6 the two states tunnel into each other and the histogram has two separate maxima
   (b=0.880: 7.8% of the time in the upper state, 0.890: 98.7%, 158 and 32 passages in 200000 sweeps). At L=4 there is only a broad smooth rise near b=0.74.
2. The place moves strongly with L, much more than the usual 1/L^4:

| L | hot start stays low up to / cold start stays high down to | mixed start changes between | b_c from equal free energy | e low, e high at b_c | jump |
|---|---|---|---|---|---|
| 6  | tunnelling                    | equal weight 0.8836 | 0.8826 | 0.311, 0.442 | 0.131 |
| 8  | 0.950 (0.955 jumped) / 0.940  | -             | 0.9460 | 0.329, 0.485 | 0.155 |
| 12 | 1.010 / 0.990                 | 1.000 - 1.010 (1.005: 2 of 3 up) | 0.9996 | 0.366, 0.512 | 0.147 |
| 16 | 1.030 / 1.010                 | 1.020 - 1.025 | 1.0211 | 0.389, 0.522 | 0.133 |
| 24 | 1.045 / 1.020 (decaying)      | 1.035 - 1.040 | 1.0391 | 0.419, 0.530 | 0.111 |
| 32 | 1.050 / 1.040 (lowest tried)  | 1.045 - 1.050 | 1.0467 | 0.441, 0.533 | 0.092 |
| 48 | 1.050 / 1.050 (lowest tried)  | -             | (1.053, rough) | b=1.05: 0.4546, 0.5318 | 0.077 |

   "Equal free energy": ln Z of the disordered branch by integrating 4L^4 e from b=0; ln Z of the ordered branch from b=infinity, where
   ln Z = 4N^2 b - (N-1)^2 [ln(2 pi^2) - (3/2) ln(2 pi/b)] + 3(N-1) ln N - 3(N-1) sum_{p!=0} ln lam(p), N=L^2 (Gaussian integral over the
   3(N-1)^2 transverse modes times the exact volume of the orbit k(x)h(y)). No tunnelling is needed. It agrees with the direct
   histogram at L=6 (0.8826 / 0.8836) and with the mixed starts at L = 12, 16, 24, 32. For L = 24, 32 the ordered branch above b=1.11 is
   interpolated from L=8,12,16.
3. Why it moves: the ordered state on a torus has 2L^2-1 free SU(2) factors k(x), h(y); each is worth a few units of ln Z, so the ordered state is
   favoured by O(L^2) on L^4 sites, i.e. a shift of order 1/L^2 in b (coefficient about 5 to 7 between L=6 and 16) as long as L is not larger than the
   correlation length of the ordered side. Small lattices therefore put the transition much too low, and at fixed b the ordered branch is too high
   (b=1.04: e_cold = 0.5493, 0.5399, 0.5306, 0.5254 for L = 12, 16, 24, 32).
4. L -> infinity: b_c lies between 1.045 (L=32, mixed start: the disordered state wins) and 1.0525 (L=48: the hot start drifts without a plateau to the upper branch).
   Estimate b_c(infinity) = 1.050 +- 0.004. The jump shrinks with L (0.155, 0.147, 0.133, 0.111, 0.092 for L = 8, 12, 16, 24, 32), because b_c(L) moves to larger b where
   the disordered branch rises steeply (4L^4 var e = 1.3, 1.8, 2.4, 3.9, 6-7 at b = 1.02, 1.03, 1.04, 1.045, 1.05). At FIXED b=1.05 the gap is nearly the same at L=32
   (0.4562 / 0.5362, gap 0.080) and L=48 (0.4546 / 0.5318, gap 0.077).
   At L=48 (5.3 million matrices) both states at b=1.05 are stable over 950 sweeps each, their distance is more than 100 times the fluctuation of e.
5. How sure: that finite tori with 6 <= L <= 48 show a first-order (two-state) transition: practically certain (two programs, histogram, hysteresis, free energies).
   That it stays first order for L -> infinity: likely, with a jump of e of about 0.07 to 0.09, but this rests on L = 32 and 48 only; the jump has fallen by a factor of two since L=8 and
   the specific heat of the lower branch grows quickly towards b_c, so a transition that becomes much weaker for still larger L is not excluded by these data.
   There is no sign of any second transition between 0.5 and 1.5: outside the hysteresis hot and cold starts agree within errors at every b tried.
6. Loops r x 1 at L=16, b=1.02: lower state 0.387 0.179 0.091 0.049 0.028 0.017 0.012 0.010 (r=1..8), upper state 0.521 0.356 0.278 0.235 0.208 0.192 0.183 0.180.
   So the lower state has a short correlation length (below 2), the upper state a long one, comparable with these lattices.

Remarks on the runs. Errors are from 20 blocks; near the transition autocorrelations make them somewhat too small. C = 4L^4 var(e) = de/db inside one state.
Two runs at L=48, b=1.0525 were stopped by me before the end (hot after more than 715 recorded sweeps, running mean of the last 50: 0.531; cold after more than 276 sweeps, 0.5346), they are not in the tables.
Runs whose e has a large error and a large "4L^4 var" (for instance L=8 b=0.955 hot, L=12 b=0.98 cold, L=48 b=1.055 hot) changed state during the run.
L=24, b=1.02 cold: e = 0.5009 with a variance four times normal: this state was already decaying.

## Tables
("half" = mixed start: g=1 on half of the y-torus, random on the other half; their thermalisation contains the whole history; time series are in ts/)
