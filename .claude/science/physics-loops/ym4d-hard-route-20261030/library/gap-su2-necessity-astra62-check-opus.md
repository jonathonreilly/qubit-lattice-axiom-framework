# Check of gap-su2-necessity-astra62.md (row 1804), FINISH row 1807

Checker: Opus 5.5 (this file). Author of the checked note: gpt-6.2-astra max.
Status: done (all nine plan steps). Verdicts at the end.

## Plan

1. Read the note in full. Read the context: ladders/SU2.md rungs SW-a to SW-e,
   gap-su2-wells-fable.md (Theorem B) and its check, the row 1753 planar block
   (gap-cont-wellsearch-fable.md, lean/well/WellCert.lean), the row 1783 chimney
   cell (gap-o1step-neon.md section 3, lean/well/ChimneyCert.lean).
2. Write my own exact code (python3 -I, fractions or sympy) in a new directory
   under /private/tmp/claude-501/. Replay the planar family: critical point,
   Hessian modulo gauge, non-global, fine traces, staple norms, limit.
3. Same replay for the chimney cell.
4. Check the uniform-threshold claims (delta_* < 2, 4D threshold below 5,
   a/b = 5/2).
5. Check the R3 one-well failure claim.
6. Barrier: Theorem B bound; order 1 or order beta.
7. U(1) and 5D readings.
8. Realizability and typicality of the exteriors.
9. RESULT against body.

## Log

- Step 1 done. Read in full: the checked note (240 lines); row 1753 sections 1 to 9;
  row 1783 section 3.1 and the start of 3.2; row 1794 sections 3 and 5; SW rungs
  of ladders/SU2.md. Lean files not read (the note does not rely on them for the
  new certificates).
- Scripts go in /private/tmp/claude-501/row1807-check/ (new, outside the clone).
  My own code: a d-dimensional periodic lattice with exact quaternion links
  (fractions), the full Wilson sum over every face that meets a non-identity
  link, and the kernel terms of row 1753. Gradient and Hessian come from
  multilinearity (each term is affine in each free link), not from the note's
  square identities. This is a different data path from the note's.

- Step 2 (planar) done. Script planar.py, logs planar_*.log in the script folder.
  The lattice action is the sum of c(U_p) over every face that meets a free link,
  plus the row 1753 kernel a Re(conj(V_i) A_i B_i). It equals the note's field
  form exactly (difference 0 at three random rational points). Results, all
  exact:
  - printed example (d = 4, u = 24/25, tau = 1e-8): coarse holonomy 1, V_i pure
    gauge, det(Q_0..Q_3) != 0; m g_i = a(1 - V_i) - eps; 5 far links per boundary
    link, all distinct, none free; staple |f|^2 = 25 on all eight boundary links
    and 16 on all four spokes; gradient 0; -Hessian has 36 positive pivots
    (smallest 0.168); higher point unit, Re(Q_j w) = 1, |w|^2 = v^-4; gain
    F(high) - F(low) = 16 eps v^4 = 3.5e-8 exactly; 224 faces touch a
    non-identity link, min c(U_p) = 0.9216 > 1/3. Kernel mismatch at the well:
    c(conj(V_i) W_i) = C = -0.8432 on each block edge.
  - 5D (m = 7), same t: norms^2 49 and 36, 36 positive pivots, gain = 16 eps v^4,
    min c = 0.9216.
  - family, tau = v r^4/1e7: t = 1/10 and t = 1/50 (4D), t = 1/50 (5D). All pass.
    min c = 0.9608, 0.9984. Smallest pivot falls: 0.051 (t = 1/10), 1.0e-4
    (t = 1/50). Gain falls: 5.6e-10, 1.7e-15.
  - fixed stiffness a = 5/2 (field level): t = 1/7, 1/20, 1/100 pass; |f_i| =
    4.800, 4.975, 4.999 < 5; smallest pivot 0.163, 3.8e-3, 6.4e-6.
  - The algebraic far links of the fixed-stiffness exterior: checked by hand
    (unit, sum p(1 + (m - 1) h0) = f_i, deficits sum to m v^2 + eps). Not run.
  Verdict (1): HOLDS. No gauge direction is left: every site of the block meets
  a frozen link, so "modulo gauge" is all 36 directions, as the note says.

- Step 3 (chimney) done. Script chimney.py, logs chimney_*.log. Placement as row
  1783 section 3.1 on an 8^4 torus; far links as the note's table; H^bot_i =
  gamma - sigma q_i. Results, all exact (SU(2)):
  - all links unit; no non-identity link lies on a coarse line (so every
    straight coarse path is 1);
  - gradient 0 at the identity; -Hessian has 36 positive pivots (smallest 1.596);
  - outer staple |f|^2 from the lattice: A 219/25 + (26/5)gamma - gamma^2
    (= 8.761), B 16, M 5 + 4 gamma (= 5.0008). All twelve exceed 5. Caps are 4, 4, 3;
  - higher rational point (A_i = (1 +- i +- j +- k)/2, M_i = rho + eta b_i):
    F(high) - F(low) = 0.04206 > 1/40 - 56/5000;
  - 125 faces touch a non-identity link. min c(U_p) = gamma^2 = 4.0e-8 exactly
    (the D-faces at t = 1, 3). Many faces sit at c = gamma = 2.0e-4.
  Verdict (2): HOLDS. Remark: the margin is thin. A mark with any
  delta_* >= 1 + gamma^2 catches the four D-faces. So "delta_* <= 1" is sharp
  for this certificate, as stated, and no more.

- Step 4 (thresholds) done. Max-cap family: |f| = 5 exactly on all eight
  boundary links, min c -> 1 (0.9216, 0.9608, 0.9984 at t = 1/7, 1/10, 1/50).
  Fixed a/b = 5/2: |f_i| = 4.800, 4.975, 4.999 at t = 1/7, 1/20, 1/100, all < 5;
  fine traces -> 1 by the chord bound (hand check). So no fine-plaquette mark
  with delta_* < 2 and no 4D boundary threshold below 5 covers the family.
  Caveat (PROVED by the replay): in every member the kernel bond is frustrated.
  At the lower well c(conj(V_i) W_i) = C = v^2 - u^2 on all four block edges:
  -0.8432 at t = 1/7, and C -> -1 as t -> 0. The frustration moves from the fine
  faces to the four a-bonds of the Lemma RED ring. A necessity statement that
  also marks kernel bonds (c(conj(V_c) W_c) <= -1 + delta_k) is not refuted by
  the planar family. The chimney has no coarse path, so this caveat does not
  apply to it. The note says the mismatch tends to -1 (section "What the
  thresholds allow"), but its ladder line and RESULT do not.
  Verdict (3): HOLDS for the statement as posed (fine faces and staple norms).

- Step 5 (R3) done. Row 1753 R3 (GUESSED): one well if the coarse holonomy
  angle is at most pi - theta_0, or the boundary staples do not nearly cancel.
  The planar example has holonomy 1 (angle 0), staples at their caps, and a
  strict non-global maximum. R3 as written fails. The same kernel caveat
  applies: R3 did not name the kernel mismatch, and that is where the example
  puts its frustration. R4 (wells at flat V): the site gauge argument is sound;
  c(conj(V) W) is gauge invariant when the fine gauge matches at coarse sites.
  Verdict (4): HOLDS.

- Step 6 (barrier) done. Scripts pathbound.py (exact), barrier_float.py (floats,
  guide only).
  - Scaling, PROVED: F is homogeneous of degree 1 in (b, a, f). With the
    exterior shape fixed and b = beta, every barrier is exactly delta * beta.
  - Theorem B, planar max-cap: barrier <= 2 * 8 * 5 beta = 80 beta. True but
    gives no size.
  - My exact upper bounds (PROVED): F evaluated exactly at 400 (planar) or 2000
    (chimney) rational points of the rational geodesic w(s)^2/|w(s)|^2,
    w(s) = (1 + Re U**) + s Im U**, plus the interpolation error K/(8 S^2) from
    a second-derivative bound K. Results: planar printed example
    delta <= 1.85e-4; planar fixed stiffness t = 1/7 delta <= 1.78e-4; planar
    max-cap t = 1/20 delta <= 7.9e-8; chimney delta <= 0.0963.
  - Floats (string method, guide only): planar printed delta about 1.16e-4;
    chimney delta about 0.030.
  - Family limit (ARGUED, Taylor at the critical point): the two planar maxima
    are 2 v^2 apart in each of eight links, so delta = O(v^4) -> 0 as the
    traces tend to 1. The Hessian margin also tends to 0 (pivot 1e-4 at t = 1/50).
  - Height gap: planar 16 eps v^4 = 3.5e-8 beta (nearly degenerate wells);
    chimney 0.042 beta.
  Verdict (5): the barriers are proportional to beta, with small constants:
  about 1e-4 (planar; <= 1.9e-4 proved) and about 0.03 (chimney; <= 0.097
  proved). At beta <= 8 the factor exp(-delta beta) is above 0.46 (proved
  bounds). So at order-one beta these wells are harmless. They are not o(1) as
  beta grows at a fixed exterior shape. In the planar limit that defeats
  delta_* < 2 the barrier tends to 0. The note does not compute any barrier. Its
  only statement ("Theorem B still bounds the planar barrier") gives 80 beta.

- Step 7 (twins) done.
  - Circle planar (prefixes (1, P, 1, P, 1)): t = 1/7 and 1/50 max cap, t = 1/20
    fixed stiffness. 12 positive pivots; |w|^2 = 1/v^2; gain = 16 eps/|w|^2
    exactly; min c = 0.960, 0.9992.
  - Circle chimney: 12 positive pivots (smallest 2.0008); gain =
    4[(16 sigma - 13)/5 - 4 gamma] = 2.397 exactly; min c = gamma > 0.
  - 5D planar (m = 7): see step 2.
  - 5D lift of the SU(2) chimney, h_+- = kappa +- nu j, t = 1/20000, fifth side 8:
    gradients equal, H_5 = H_4 - 2 kappa I exactly, 36 positive pivots, min c =
    gamma^2 > 0 over 115534 faces, gain 0.0416.
  - Not run: the 5D lift of the planar block and of the circle twins (same
    mechanism as the run case).
  Reading: the counterexample reads neither the group nor the dimension. It is a
  no-go for a necessity lemma. It is not a group- or dimension-reading estimate.
  Verdict (6): HOLDS.

- Step 8 (realizability and typicality) done.
  - Realizable, PROVED by the replay: both exteriors are explicit unit fine
    configurations. The lattice action reproduces the note's fields exactly.
  - Planar: the fine field is near the vacuum (every link has real part >= 0.96,
    every face c >= 0.92, Wilson deficit sum(1 - c) = 9.57 b). The coarse data
    is far from the blocked fine field: c(conj(V_i) W_i) = -0.843 on the four
    block edges. The pure-gauge extension also gives mismatch Re Q_{i-1}
    (C, C^2, C) on the outer coarse edges at corners 2, 3, 4 (ARGUED from the
    formula; these are constants of the block law). Under the kernel law of row
    1794 Lemma KER (V_c given U has density exp(a c(conj(V_c) W_c))/z(a)),
    the four block edges have c <= C with conditional probability p^4, for every
    law of the fine field. Floats, a = 2.604 beta: p = 1.6e-3 (beta = 1),
    2.9e-5 (beta = 2), 4.1e-9 (beta = 4). This class is exponentially rare in
    beta. Its weight is a one-link kernel fact. It does not need SW-d.
  - Chimney: not near the vacuum. 125 faces touched, Wilson deficit 74.0 b,
    many faces at c = gamma or gamma^2 (near 90 degrees). Its weight is not
    computed (the note says it is open).
  - The note's "open sets of exteriors have positive probability" is true and
    gives no size. The note says so.
  Verdict (7): HOLDS (realizable). Typicality: atypical in both cases, in
  different ways; the planar case is kernel-frustrated with exponentially small
  kernel weight (floats for the numbers, the bound form is Lemma KER's).

- Step 9 (RESULT against body).
  - Each RESULT sentence is supported by the body and by my replay.
  - Not checked by me: the "What the marks cover" paragraph on row 1797 mark (6)
    at a fixed cutoff (UNVERIFIED; I did not read row 1797 or the flow
    definition).
  - Omissions that change the reading: (a) the planar wells carry a frustrated
    kernel bond, C <= -0.843, -> -1 in the limit; (b) the barriers are small,
    about 1e-4 beta (planar) and 0.03 beta (chimney), and the planar wells are
    nearly degenerate; (c) the chimney margin is gamma^2 = 4e-8. The ladder line
    "SW-c's frustration bounds do not cover all wells" is true for fine-face
    marks. With a kernel-bond mark the planar wells are covered by a one-link
    kernel bound; the chimney is not.
  Verdict (8): HOLDS AFTER CORRECTION. No sentence of RESULT is false. RESULT
  and the SW-e line should add (a), (b), (c).

Status: done. Labels: replays PROVED (exact, own code, different data path from
the author's); barrier upper bounds PROVED; float barriers and kernel
probabilities are guides only; mark (6) paragraph UNVERIFIED.

RESULT: (1) HOLDS: planar family replayed exactly with own lattice code (critical, 36 positive pivots, non-global gain 16 eps v^4, min fine c 0.92 -> 1, staples exactly 5 and 4 at caps, t = 1/7, 1/10, 1/50, 5D m = 7, fixed a/b = 5/2 with |f| -> 5); (2) HOLDS: chimney replayed exactly (36 pivots, gain 0.042, norms^2 8.76/16/5.0008 > 5, min c = gamma^2 = 4e-8 > 0, coarse paths 1), margin thin (delta_* >= 1 + gamma^2 catches it); (3) HOLDS for fine-face marks and staple thresholds, caveat: every planar member has kernel mismatch c(conj(V_i) W_i) = C <= -0.843, -> -1, so a kernel-bond mark is not refuted by the planar family; (4) HOLDS: R3 as written fails (holonomy 1, staples at caps), R4 positive; (5) barriers are proportional to beta with small constants, planar <= 1.9e-4 beta PROVED (floats 1.2e-4), chimney <= 0.097 beta PROVED (floats 0.030), planar barrier -> 0 along the trace -> 1 limit, so harmless at order-one beta and not o(1) as beta grows at fixed shape; Theorem B only gives 80 beta; (6) HOLDS: circle planar and chimney and 5D (m = 7, chimney lift H_5 = H_4 - 2 kappa I) replayed, reads neither group nor dimension; (7) HOLDS: realizable explicit unit exteriors; atypical: planar fine field near vacuum but kernel-frustrated (conditional kernel weight p^4, p = 1.6e-3 at beta = 1, floats), chimney rough (Wilson deficit 74 b); (8) HOLDS AFTER CORRECTION: no false sentence, but RESULT and SW-e should state the kernel frustration, the small barriers and the gamma^2 margin; mark (6) paragraph UNVERIFIED.
