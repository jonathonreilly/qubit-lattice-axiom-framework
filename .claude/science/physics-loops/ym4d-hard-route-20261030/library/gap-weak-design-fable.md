# Weak-step design that survives today's facts (Fable 5.2 design row)

Status: DONE (sections 0-11). Author only: Claude Fable 5.2, laptop lead subagent, FINISH row 1895, lane head `7dff462cd` at the end (started at `94cfe1d8a`), 2026-11-29T21:57Z (date -u). Nothing here is checked by a second reader. No Lean. One float guide (section 6.1), not a proof step.

Labels: PROVED (by a row on file, with its check), CITED (exact file and line), ARGUED (reasoned here, not proved), GUESSED.

## 0. Plan

1. Read `library/gap-band-ledger-opus.md` and `library/ladders/SU2.md` to the end.
2. Read `library/gap-purity-crux-card.md` and `library/ladders/README.md`.
3. Read today's weak-side rows and their checks: 1860, 1863, 1868, 1870, 1874, 1878, 1880, 1883 if present. Read FINISH.md rows 1860-1900.
4. Read uniform STEP-1 rows 1826-1830 and the Carbon checks 1875, 1884.
5. Record the fixed facts with file and line.
6. `git grep` over `library/` for each candidate design before I propose it.
7. Write the design: kept pieces, replaced pieces, first lemma with quantifiers and constants, U(1) / 5D SU(2) / K7 readings, floor and limiting link, cheapest kill test.
8. Write two proof-row briefs, each under 250 words.
9. End with one RESULT line.

## 1. Reading log

- Read to the end: `library/gap-band-ledger-opus.md` (221 lines, with the lead updates to 21:07Z), `library/ladders/SU2.md`, `library/ladders/README.md`, `library/gap-purity-crux-card.md`.
- Read: FINISH.md rows 1859, 1860, 1863, 1866, 1868-1870, 1873, 1874, 1877-1881, 1883, 1887, 1895, 1899, 1900 (full row text).
- Row 1883's file `library/gap-weak-charged2-astra62.md` is NOT present at lane head `94cfe1d8a` (branch `lead-wmix`). The bare Gaussian link is therefore undecided on file; the float guide 0.774 of row 1880 is a GUIDE.
- Read in full: `library/gap-weak-tool-astra62.md` (row 1860).
- Rows 1899 (E2 parent) and 1900 (ternary tail) are queued on the same open object. This design must not duplicate them.
- Read in full: `library/gap-weak-gauss-astra62.md` (row 1868); `library/gap-weak-exterior-astra62.md` lines 1-260 and 373-394, 503-507 (row 1878), headings and labelled claims of the rest.
- Read labelled claims and floor sections: `library/gap-weak-return-astra62.md` (row 1870), `library/gap-weak-e2-astra62.md` (row 1863), `library/gap-weak-e2-return-astra62.md` (row 1874).

## 2. Working notes (kept as I go)

- NOTE 1 (first observation, to be tested below). Row 1868 (6) is PROVED and checked (1879): for two parents that differ by the plaquette quartic jet, `b0(alpha) - b0(0) = alpha (m+2) 3^(d-4) (2/d)(1 - 3^(-d))`. Wilson minus the geodesic action is `100/243 = 0.41152` for 4D SU(2) and `20/81` for 4D U(1). The float guide `b0 ~ 0.77446` minus `100/243` is `0.36294`, inside the window `[0.3457, 0.4707]`. The on-file U(1) enclosure (13) `[239/1296, 20/81]` is exactly `[20/81 - 1/16, 20/81]`. So the excess over the window looks like the Wilson tadpole (a scheme offset of the first step), not a share of the one-loop drop that the regular return must carry. To check: the charged file, and whether this reading is already on file.
- NOTE 2 (repo check of NOTE 1). The tadpole reading IS on file. CITED: `library/gap-band-carbon.md` L350-L386 (Carbon row 1885, Proposition 4.2: the U(1) twin fails the naive j = 0 window, so the excess is a one-time scheme shift; two-bracket (W-par) with a separate entry bracket; check 1894, `library/gap-band-carbon-check-opus.md` L452 and L474: (4.4) HOLDS, item 1 ARGUED). CITED: `library/gap-k2-signed-readout-fable.md` L268-L312 (row 1479: first-step decrement holds the Wilson tadpole; U(1) decrements sum to 1/4; "what separates SU(2) from U(1) is the decrement that persists along the orbit"). So I do not present the two-bracket split as new. Carbon's open item (ii), `b_j -> c` for j >= 1, is not attacked on file.
- NOTE 3 (dead ends tried here, kept). (a) Gaussian domination for the bare Wilson law (on file: `library/gap-d2-inputs.md` Lemma GD) gives an operator covariance bound at the BARE stiffness. The fibre covariance at depth j has the running stiffness y_j < y_0, so the bare bound cannot be the returned ceiling v. (b) A pure two-sided C^2 band returned by Brascamp-Lieb below and Jensen above loses O(1) per step, so it covers only a fixed fraction of the way down from y_0 and gives no y_0-free floor (agrees with FL2, row 1766). (c) One-shot composite blocks from the bare law have logarithms (j/y)^n and need the same scale-by-scale control. (d) Chessboard bounds for depth-j marks under the bare law need the constrained free energy to relative accuracy 81^(-j), which is the same stability bound.
- NOTE 4. Row 1859 Lemma T (`library/gap-weak-step2-fable.md` L83-L96; check 1866 HOLDS) is tree marginality as an INEQUALITY for the cell-averaged block: `S_y(theta) >= S'_(L^(d-4) y)(Q theta)`. The same Jensen step works for the ternary path mean (section 6.1). Its consequence for covariances is not on file: `git grep` over the weak, floor and ladder files for curvature covariance, plaquette marks and the projection gave only row 1868 L102 (the projection, used for a trace) and rows 1862/1878 (plaquette coordinates, used for energies).
- NOTE 5. Where the on-file prices come from (section 4): three constants of the root-fixed gauge slice, `v = 16`, `r = 1/28` and `rho = 1/1568`. None is a property of the Wilson law.
- NOTE 6. Row 1883's file is still absent at `7dff462cd`. Rows 1899 and 1900 have no output yet.

## 3. The fixed facts, with their sources

| # | Fact | Source |
|---|---|---|
| F1 | Both roads wait on one object: the return under the formed, interacting parent | CITED: `library/gap-weak-e2-return-astra62.md` L301-L316 (row 1874; check 1881 HOLDS); `library/gap-weak-exterior-astra62.md` L375-L392 (row 1878; check 1887 HOLDS) |
| F2 | Bare Gaussian decrement: float guide `0.2369 + 0.5375 = 0.7744`; integer check `Q_4 f in [0.509199, 0.549049]`; window `c +- 1/16 = [0.3457, 0.4707]`, `c = 11 log 3/(3 pi^2) = 0.40815` | CITED: `library/gap-weak-charged-astra62.md` L41 and L138, and FINISH row 1880 for the integer interval (author only, no check); `c` from check 1879 (FINISH row 1879). Undecided: row 1883 has no output |
| F3 | Diagonal data cannot give the covariance bound: a coherent test law on the polar fibre has covariance eigenvalue times y at least n/192 | CITED: `library/gap-weak-exterior-astra62.md` L386-L388 |
| F4 | The raw exterior law (raw nonpivot links as coordinates) is not Lipschitz in the coarse field: total variation at least `c sqrt t` | CITED: same file L239-L251. The same passage says the signed integral after invariant grouping can still have two derivatives |
| F5 | Uniform STEP-1 is open; the Carbon reformulations are not simpler | CITED: FINISH row 1830; `library/ladders/SU2.md` (STEP-1 rung; lead notes of 18:29Z and 19:18Z, checks 1875 and 1884) |
| F6 | The exact ternary block carries each sector mass with zero loss, so the step pays nothing toward the purity budget; a strong-side exit for effective actions is not on file | CITED: `library/gap-weak-tool-astra62.md` L29 and L71; `library/gap-band-ledger-opus.md` section 1 caveat and 2.4 |

## 4. Diagnosis: what sets the on-file prices

The ternary road prices its repeat floor as `max{Y_form, (16A)^2, 196 v s_*/eta^2}` (CITED: `library/gap-weak-tool-astra62.md` L251, (8)). I traced each number.

1. `v = 16` is the covariance ceiling in LINK variables on the root-fixed orthogonal slice (CITED: same file L196 and L215, (5): 15 at bare entry). The check says the same proof in 2D is about 13 times too large (CITED: FINISH row 1869). For the dyadic block, row 1862's float guide puts the gauge-orthogonal fibre gap at 1.42, against its proved Hessian constant 1/250 (CITED: `library/gap-weak-e1-fable.md` L262 and L320).
2. `r = 1/28` is the radius of the gauge-fixing Jacobian chart, `sqrt(2H) r <= 1/2` with `H = 98` (CITED: `library/gap-weak-tool-astra62.md` L95, L163 (4), L176). H is the escape time of a walk to the roots. It is a property of the root-fixed slice.
3. `rho = min(r/4, 1/(16H)) = 1/1568` is the complex radius of the regular class. The Cauchy bound on the stored regular family is `1/(2 rho^2 sqrt y)` per link, and it is below `5y/128` only for `y^(3/2) >= 320^3`, that is y >= 102400 (CITED: `library/gap-weak-return-astra62.md` L54-L65).

ARGUED. So the three numbers 313600, 102400 and the Cauchy threshold all come from the gauge slice, not from the Wilson law. F3 says the ceiling v cannot be recovered from one-cell data in that slice. A design that needs no gauge-fixing determinant and states its covariance in gauge-invariant variables removes all three at once. Section 5 is that design. It is the ternary road written in the E2 road's variables (plaquettes), with one new lemma.

What no change of variables removes: the return of the regular class and the payment of marked histories under the reached law (F1). I found no way round it; the routes I tried are in NOTE 3.

## 5. The design: CURV-L (curvature chart, Gaussian ladder)

**ARGUED design.** One exact ternary step, as in row 1860. Two changes.

**(L) The ladder replaces the single window.** The Gaussian decrement at depth j is a number `b_j` that does not depend on y. The test is not `|b_j - c| <= 1/16` at every depth. It is: an entry bracket at j = 0, centred at `c + tau_0` with `tau_0 = 100/243`; brackets at j = 1, ..., J_0 - 1 from the composite block on the BARE action; a stationary window for j >= J_0. This is Carbon's two-bracket step (CITED: `library/gap-band-carbon.md` L370-L386; check 1894: (4.4) HOLDS, item 1 ARGUED) with two changes: the centre of the entry bracket is the proved tadpole number, and the later depths are computed on the bare action, where every vertex is explicit (section 6.2).

**(C) The curvature chart replaces the root-fixed link chart.**
- Coordinates: the exact exterior coordinates `(b, v)` of row 1878, (1)-(2), with b in the 240 relative-plaquette coordinates per cell `G_i = exp(X_i)` (136 internal, 104 relative crossings). The site Jacobian is exactly one in tree coordinates. The hard constraint is solved by one collective rotation per face. No gauge-fixing determinant appears.
- Window: let `W X` be the linearised chords of ALL fine plaquettes in the double cells. The window is the polytope `P(s) = {X : |(W X)_p| <= s for every p}`. It is convex. The selected plaquettes are rows of W, so `W^T W >= I`.
- Regular set: every fine plaquette chord in a double cell at most 1/16. There the face matrix has condition number below 2 (CITED: `library/gap-weak-exterior-astra62.md` L184-L191, (14); author proof, spot-checked only by check 1887).
- Marks: plaquettes only. A face with condition number above 2 contains a fine plaquette with chord above 1/64 (CITED: same file L214), so no separate face mark or link mark is needed.
- Covariance: a relative form bound, not a number v. The hypothesis at depth j is (RF_j): on `P(s)`, the Hessian in X of the full conditional negative log density is at least `(1 - eps) y_j W_j^T W_j`. Then the Brascamp-Lieb inequality gives the curvature covariance as an OPERATOR bound, `Cov(W X) <= Pi/((1 - eps) y_j)`, Pi an orthogonal projection (Lemma CV below). This is the answer to F3.
- Derivatives in the coarse field: only in the coordinates (b, v), on regular faces. The fold of F4 lives in the raw nonpivot coordinates and does not occur there (CITED: row 1878 L251).

**Kept (PROVED on file).** The exact block and carry (row 1860; check 1869). The bare saddle (2), both Jacobians (5), the neutral enclosure (13), the difference formula (6) (row 1868; check 1879). The exterior density (2) at every field, the posterior bound (13), the chart (14), the finite-depth locality (20)-(21), the singular-face mass (25) (row 1878; check 1887). The flat classical gap, the Cauchy bound (3), the pivot mass (7), the vertex bound 5488/y (12), and the negative result (11) (row 1870; check 1877). The Chernoff and counting step behind (6) of row 1860. The E2 payments (5a), (5b) (row 1874; check 1881). Lemma T and Lemma N (row 1859; check 1866).

**Replaced.**
| On file | In CURV-L | Why |
|---|---|---|
| One window `c +- 1/16` at every depth | Ladder (L) | F2; the U(1) twin fails the single window too |
| Link marks, `v = 16`, `r = 1/28` (row 1860 (4)-(6)) | Plaquette marks, operator bound from (RF_j) | F3; section 4 |
| Root-fixed site determinant in the step (row 1860 (1)-(3)) | Tree coordinates, Jacobian one (row 1868 (3)) | removes H from r and rho. The determinant results stay true and unused |
| `rho = 1/1568` | a curvature radius rho_F, limited by the chart (14) and by the plaquette words | GUESSED: rho_F between 1/64 and 1/16 |
| Derivatives of the raw exterior law | derivatives in (b, v) on regular faces | F4 |

**Not replaced, still open.** The return of the regular norm, the signed regular coefficient, and the payment of marked histories under the reached law. This is F1, the object of rows 1899 and 1900. CURV-L changes the coordinates in which those rows must return it and the constants they must reach. It does not prove it.

## 6. Lemmas

### 6.1 Lemma CV (curvature covariance). PROVED here, author only.

Setting: d = 4 or 5, the ternary block of row 1860 linearised at the flat field, `Q = S - d_c sigma` (CITED: `library/gap-weak-tool-astra62.md` L198). `d` is the fine curl, `d_c` the coarse curl or gradient. Norms count plaquettes. `K_j` is the Hessian at the flat field of the unit classical action at depth j, per real colour; `K_0 = d^* d`.

**(a)** For every fine cochain a: `||d_c Q a||^2 <= 3^(4-d) ||d a||^2`. Hence `K_j >= 3^(j(d-4)) d^* d` on the level-j lattice, for every j >= 0.

**(b)** For every y > 0, every j, and every subspace K of level-j cochains on which d is injective: the centred Gaussian on K with density proportional to `exp(-(y/2) K_j[a, a])` has `Cov(d a) <= 3^(-j(d-4)) I/y` as operators on plaquette cochains. For j = 0, `Cov(d a) = P_(d K)/y` exactly.

**(c)** For m colours and any k distinct plaquettes, the probability that all k have `|(d a)_p| >= s` is at most `xi_m(y s^2 3^(j(d-4)))^k`. In 4D SU(2) the Gaussian mark budget of row 1860 (6) is paid at `y >= 25/s^2`.

*Proof.* (a) `d_c d_c = 0`, so `d_c Q = d_c S`. S averages, over the offsets t in {-1, 0, 1}^d, the sum of the three straight steps from y + t. For one t the four terms of a coarse plaquette (y; mu, nu) are the four sides of the 3 x 3 square based at y + t. By Stokes its circulation is the sum of the 9 fine curls inside. By Jensen in t and Cauchy-Schwarz, `|(d_c S a)_P|^2 <= 9 E_t sum_(9) |(d a)_p|^2`. A fine plaquette at x lies in the square of (y, t) for exactly 9 pairs (three in each of the two plane coordinates, one in each other coordinate). Each pair has weight 3^(-d). The sum over P gives `9 x 9 x 3^(-d) = 3^(4-d)`. At the flat field the multiplier is zero, so `K_(j+1)[b, b] = min{K_j[a, a] : Q a = b}`, and induction gives the bound on K_j. (b) On K, `Cov(a) = (K_j|_K)^(-1)/y`. Since `K_j|_K >= 3^(j(d-4)) (d^* d)|_K > 0`, the inverses are in the reverse order, and `d (d^* d|_K)^(-1) d^*` is the orthogonal projection onto d K. (c) is the proof of row 1860 (6) with covariance ceiling `3^(-j(d-4))` and the same degree D = 20 (a plaquette meets 4 x 5 others on a link). QED

Remarks. (i) Part (a) is Lemma T of row 1859 moved to the path-mean block; I claim only (b), (c) and their use as new. (ii) The curvature does not depend on the slice, so (b) holds on every slice of the fibre. (iii) The test law of F3 has a curvature covariance eigenvalue of at least n/(192 y); by (b) the flat Gaussian has none above 1/y. So (b) is the statement F3 shows to be missing, at the Gaussian level. (iv) Float guide (numpy, one thread, a scratch directory outside the clone; not a proof step): the ratio in (a) on random cochains is 0.0011 (d = 4, period 9) and 0.0001 (d = 5, period 9); on a plane wave it is 0.849 (d = 4, period 18) and 0.169 (d = 5, period 9; bound 1/3). It tends to the bound as the momentum tends to 0.

**Use with an interacting law (ARGUED; Brascamp-Lieb, recalled, not rebuilt here).** If a probability density on the convex set P(s) has negative log Hessian at least `kappa_- W^T W`, then `Cov(W X) <= W (W^T W)^(-1) W^T/kappa_-`, a projection over kappa_-, and linear functionals have Gaussian exponential moments with the same constant. The account uses the same tool on its windows (CITED: `library/gap-weak-exterior-astra62.md` L30, on CA-II). So (RF_j) with eps = 1/2 prices plaquette marks inside the window at `50/s^2`.

### 6.2 Lemma TL (tadpole ladder). (1) PROVED on file; (2)-(3) ARGUED.

For the J-fold composite block on a bare plaquette action, let `B_J` be minus the readout of its complete Gaussian term (row 1868 (1) with the composite constraint), and `b_j = B_(j+1) - B_j`.

1. PROVED on file: for parents q and q - alpha q^2, `b_0(alpha) - b_0(0) = alpha (m+2) 3^(d-4) (2/d)(1 - 3^(-d))` (CITED: `library/gap-weak-gauss-astra62.md` L93-L106, (6); check 1879). Wilson minus the geodesic action theta^2/2 is 100/243 in 4D SU(2) and 20/81 in 4D U(1) (L108).
2. ARGUED (the same proof on the composite block: the two parents share the saddle jets through degree two, the curvature projector has rank (d - 1)(V_f - V_c), and the lifted wave has curl 3^(-2J) per fine plaquette): `B_J(alpha) - B_J(0) = alpha (m+2) 3^(J(d-4)) (2/d)(1 - 3^(-Jd))`. In 4D the Wilson quartic jet therefore gives `tau_j = (100/243) 81^(-j)` at depth j for SU(2), total 5/12, and `(20/81) 81^(-j)` for U(1), total 1/4. Row 1479 recalled the total 1/4 (CITED: `library/gap-k2-signed-readout-fable.md` L303).
3. ARGUED: `b_j` is the depth-j Gaussian decrement of row 1860's design (nested Laplace integrals; determinants of nested Schur complements multiply; coarea factors compose), and `b_j -> c` for SU(2), `-> 0` for U(1), at rate 9^(-j) or faster, because the composite blocks tend to one scale-covariant family (the classical fixed point of P. Hasenfratz and F. Niedermayer, recalled; credited on file in row 1479). The rate and the limit have no proof on file. This is Carbon's open item (ii).

Consequences. PROVED from (1) and row 1868 (13): the U(1) entry decrement of the geodesic parent lies in [-1/16, 0], because `[239/1296, 20/81] = 20/81 + [-1/16, 0]` exactly. So the U(1) twin PASSES the entry bracket centred at tau_0. GUESSED from the float guide of F2: for SU(2), `0.7744 - (c + 100/243) = -0.045`, inside +-1/16 with margin 0.017. Row 1883's enclosure decides it. If it holds, row 1860's split survives at entry with the centre moved by a proved number, and the regular return does not have to carry an order-one share of the one-loop drop. Row 1880's last sentence is then too strong.

Note on a number: Carbon's text prints c as 0.4024 (L348). `11 log 3/(3 pi^2) = 0.40815` (check 1879). No conclusion of Proposition 4.2 changes.

### 6.3 Lemma PC (plaquette-coordinate convexity at bare entry). TARGET, not proved.

For 4D SU(2), every y > 0, every admitted torus, every coarse field V with all coarse plaquette chords at most s, every X in P(s), s <= 1/17:

`Hess_X [-log F(b(X), V)] >= y (1 - kappa s) W^T W - kappa'`,

with F the exterior density (2) of row 1878 and explicit kappa, kappa' that do not depend on y, the torus or V. ARGUED: the 240 selected plaquettes do not depend on the collective rotations, so they give `y cos(s) I` at once; the 54 double-cut plaquettes per cell and `-log J_c` give the loss. GUESSED: kappa between 5 and 50. The price below is `25/((1 - kappa s) s^2)`.

## 7. Twin readings

| Piece | 4D U(1) | 5D SU(2) | K7 |
|---|---|---|---|
| Lemma CV | Holds verbatim, m = 1. It reads the block, not the group. A supporting lemma | `K_j >= 3^j d^* d`; curvature covariance at most `3^(-j)/y`. Marks get cheaper with depth; y grows | Holds with Y = beta_F + 8 beta_A/3. It does not price the second plaquette well at U_p = -1, which costs 2 beta_F |
| Ladder (L) | Entry bracket centred at 20/81: PROVED inside. Stationary limit 0 (ARGUED). So no positive lower decrement delta_1 exists and the step cannot descend. Correct for free photons | The tree term multiplies y by 3 per step and dominates every bounded bracket. The step moves away from the band. Correct | The entry number moves by 200 alpha/81 = 800/1053 at the guide point (CITED: row 1868 L108). At Y = 3.9 every hypothesis y >= price is false. The design claims nothing there |
| Chart (14), marks | Jacobian one; the chart is trivial | Same with 81 crossings, s <= 1/48 | The mark test must use the mixed weight; a Gaussian price at Y alone is false there (CITED: row 1860 L242) |
| Where the group is read | Only in the stationary window: the charged colours make `b_j -> c > 0`. Lemma CV, PC and the marks do not read the group, and must not | | |

A true proof of the step must fail for U(1) at the lower bound `delta_1 > 0` of the stationary window, and for 5D at the sign of the tree term. CURV-L has both failures in the right place. It gives no purity statement in any reading (F6).

## 8. The floor it could reach, and the link that sets it

**Price (conditional on the open return).** `max{Y_form, (16 A_F)^2, 25/((1 - eps) s^2)}`, where s is the curvature radius, eps the loss in (RF_j), and A_F the signed regular coefficient in curvature coordinates (unknown).

| Case | Mark link |
|---|---|
| Gaussian only, s = 1/16 (Lemma CV (c)) | 6400. PROVED as a bare Gaussian price; compare 294000 on file (row 1860 L240) |
| s = 1/17, kappa = 8 | about 13700 |
| best s = 2/(3 kappa), kappa >= 12 | about 169 kappa^2: 67500 at kappa = 20 |
| kappa = 43 | 313600: no gain over row 1860 |
| chart limit: (14) needs 201 s^2/2 < 1/2 | above 5025 for this block and these frames |

ARGUED. The link that sets the floor is the curvature radius s: the constant kappa of Lemma PC and the conditioning number 201 of (14). The entropy number 25 is second. The true regular term is small (the two-loop term is about 0.064/y per ternary step, from the two-loop coefficient, recalled), so the regular link sets the floor only if its PROOF constant A_F exceeds about 5.

**What CURV-L cannot reach (ARGUED).** Any step with marks needs `y s^2` of order 25 with s below about 1/14 here, and below 1 in any chart. So no step of this class goes below about 5 x 10^3 with this block, or below about 10^2 with any block (GUESSED). At beta <= 10 the mean plaquette cost is about 3/(4 beta) >= 0.075, the typical chord is at least 0.39, and the regular set is rare (CITED: `library/ladders/SU2.md`, rung G-k, "regular set exponentially rare"; row 1862: Theorem E1 is void at beta in [2, 8]). **A weak step does not reach beta of order 1 to 10.** The range from about 10^4 down to 2.2 needs a statement that is not small-field: the band-middle rows (1867, 1888) and the proved order-one facts ISO-SD, ORD-S and SHEET at beta in [2, 8].

**Two more links before any purity use (CITED: `library/gap-weak-tool-astra62.md` L260-L262).** The first-passage depth must match the available depth to an additive constant; a bracket of width 1/8 per step does not give that. The exit needs a strong-side statement for effective actions.

## 9. The cheapest tests that kill it

1. **kappa (minutes, floats, one worker).** On two adjacent ternary cells, build the bare conditional action in the 240 + 240 relative-plaquette coordinates at V = 1 and at a few regular V. At random points of P(s), s = 1/16, 1/32, 1/64, find the least eigenvalue of the Hessian against `y W^T W`. If the loss is above 43 s, CURV-L gives no gain. If the Hessian is not positive at s = 1/64, the convex-window return is dead for this block.
2. **Depth-1 neutral decrement.** If the U(1) decrement `b_1` is outside [-1/16, 1/16], the hard ternary block has no stationary window in this readout. Then the ladder, Carbon's item (ii) and every ternary repeat floor are dead, whatever the return gives.
3. **Row 1883 (already running).** If `b_0` for SU(2) is outside `c + 100/243 +- 1/16`, the entry bracket needs its own wider enclosure (Carbon's form); the design survives, the centring claim of 6.2 does not.

## 10. The next two proof rows

**Row A, `gap-weak-curv` (proof).** 4D SU(2) Wilson, ternary block of FINISH row 1860 (`library/gap-weak-tool-astra62.md`), exterior coordinates (b, v) of row 1878 (`library/gap-weak-exterior-astra62.md`, (1)-(2), (14)). Read `library/gap-weak-design-fable.md` sections 5, 6, 9 first. Prove or refute, with explicit constants. (1) Lemma CV: for the flat linearised block `||d_c Q a||^2 <= 3^(4-d) ||d a||^2`; so `K_j >= 3^(j(d-4)) d^* d` at every depth, the fibre Gaussian has `Cov(d a) <= 3^(-j(d-4)) I/y` as an operator, and the bare Gaussian plaquette-mark budget is paid at `y >= 25/s^2`. (2) Lemma PC at bare entry: in the 240 relative-plaquette coordinates X per cell, let W X be the linearised plaquette chords and `P(s) = {|(W X)_p| <= s for all p}`. For every y > 0, admitted torus, coarse V with chords at most s, X in P(s), s <= 1/17: `Hess_X(-log F(b(X), V)) >= y (1 - kappa s) W^T W - kappa'`. Give kappa, kappa'. Rebuild the Brascamp-Lieb step: the conditional curvature covariance on P(s) is at most a projection over `(1 - kappa s) y`. Report the price `25/((1 - kappa s) s^2)` at the best s; the design is dead if kappa > 43. A float guide (one numeric worker) may come first; floats never prove. Give the U(1), 5D SU(2), K7 readings (`library/ladders/README.md`). Check the repo first. Labels PROVED, CITED (file and line), ARGUED, GUESSED. Write as you go to `library/gap-weak-curv-<model>.md`. End with one line starting RESULT: that begins with the price.

**Row B, `gap-weak-ladder` (proof).** 4D SU(2) Wilson, ternary block of row 1860; bare Gaussian coefficient of row 1868 (`library/gap-weak-gauss-astra62.md`, (1), (2), (6), (12)-(13)); two-bracket step of Carbon row 1885 (`library/gap-band-carbon.md`, Proposition 4.2), whose item (ii), b_j -> c for j >= 1, is open. Read `library/gap-weak-design-fable.md` section 6.2 first. For the J-fold composite block on the bare action let B_J be minus the readout of its complete Gaussian term, and `b_j = B_(j+1) - B_j`. Prove or refute. (1) Composition: b_j is the depth-j Gaussian decrement of row 1860's design and is free of y. (2) Tadpole ladder: for parents q and q - alpha q^2, `B_J(alpha) - B_J(0) = alpha (m+2) 3^(J(d-4)) (2/d)(1 - 3^(-Jd))`; so the Wilson quartic jet gives `(100/243) 81^(-j)` at depth j in 4D SU(2), `(20/81) 81^(-j)` in U(1). (3) Kill test: the U(1) (neutral colour) decrement b_1 lies in [-1/16, 1/16]. Extend the sign argument of (12)-(13) to the 9-block, or compute it exactly on the smallest torus and bound the bulk. If it is outside, the ternary block has no stationary window; say so plainly. (4) Write the exact finite formula for the SU(2) b_1 on the bare vertices, and the enclosure width needed for `|b_1 - c| <= 1/16`. Use row 1883's b_0 if on file. Give the U(1), 5D SU(2), K7 readings. Check the repo first. Floats guide only. Labels PROVED, CITED (file and line), ARGUED, GUESSED. Write as you go to `library/gap-weak-ladder-<model>.md`. End with one line starting RESULT:.

Neither row repeats row 1883 (the bare b_0), row 1899 (the E2 parent) or row 1900 (the covariance tail (26)). Row A tells rows 1899 and 1900 in which variables the returned covariance is a relative form bound. Row B decides whether any ternary repeat step can be stationary.

## 11. Labels, and what I did not do

- PROVED here (author only, hand, short): Lemma CV (a)-(c); the identity `[239/1296, 20/81] = 20/81 + [-1/16, 0]` and its reading for the U(1) entry bracket.
- CITED: every row result named with its file and line above; verdicts are those of the checks named.
- ARGUED: the diagnosis of section 4; the design of section 5; Lemma TL (2)-(3); the Brascamp-Lieb use; the readings of section 7; the class limit of section 8.
- GUESSED: kappa between 5 and 50; rho_F; the entry centring for SU(2) from a float guide; the limit near 10^2 for any block.
- Not done. I did not run kill test 1. I did not read the bodies of rows 1863 and 1874 in full (labelled claims, floor and ladder sections only), nor the files of rows 1826-1830 (ladder and FINISH summaries only), nor the check files beyond their verdict lines and the lines cited. I recalled the Brascamp-Lieb inequality, the classical fixed-point construction and the two-loop coefficient; I opened no paper. The design does not close F1.
- Band endpoints: both moved by zero.

RESULT: No weak-step design reaches beta of order 1 to 10 (any marked step needs y s^2 near 25 with the curvature radius s below about 1/14, and the regular set is rare below beta about 10); the design that survives today's facts is CURV-L: keep the exact ternary block and its proved bare pieces, replace the single window by a Gaussian ladder with entry bracket centred at c + 100/243 (U(1) twin PROVED inside its bracket, SU(2) inside on the float guide), and replace the root-fixed link chart (v = 16, r = 1/28, rho = 1/1568) by plaquette coordinates with plaquette marks, where new Lemma CV (PROVED here, author only) gives the fibre curvature covariance as a projection over y at every depth and prices the bare Gaussian marks at 25/s^2 = 6400 for s = 1/16 against 294000 on file; conditional repeat price about 7 x 10^3 to 3 x 10^5, set by the constant kappa of the unproved bare convexity Lemma PC (dead above kappa = 43), block limit about 5 x 10^3; the interacting return (rows 1899, 1900) stays open and both endpoints moved by zero; next rows: A (Lemma CV check and Lemma PC with kappa) and B (composite Gaussian ladder with the U(1) depth-1 kill test).
