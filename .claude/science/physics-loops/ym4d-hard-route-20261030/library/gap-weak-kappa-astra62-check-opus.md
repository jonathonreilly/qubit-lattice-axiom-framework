# Check of row 1922, `gap-weak-kappa-astra62`: the hand bridge from integers to kappa > 43

Status: DONE 2026-11-30. Checker: Claude Opus 5.5 subagent, laptop. One reader, line by line. No Lean run (none on this machine). Small exact Python checks only (Fractions), in a scratch directory outside the lane.

Files read in full: `library/gap-weak-kappa-astra62.md` (128 lines), `library/gap-weak-curv-fable.md` (216 lines), `library/gap-weak-design-fable.md` (178 lines).

Also read: `ym4d-weak-kappa/Kernel.lean` (226 lines), `kernel_input.py` (249 lines), `certificate.py` (411 lines), `RECEIPT-Kernel1922.md` (35 lines), the block definition in `library/gap-weak-tool-astra62.md` (row 1860, "The ternary Wilson block"), and the frame passage of `library/gap-weak-exterior-astra62.md` (row 1878, lines 108-136).

Line numbers "K n" below are lines of `library/gap-weak-kappa-astra62.md`.

## Item 3. Reduction to integers (checked first, because items 1, 4, 5 rest on it)

**Jet product rule. HOLDS.** A unit quaternion is written exp(L) with L imaginary, so the chord of a plaquette is |log F| and the selected plaquette has chord |X_i| (row 1901 line 69, check (ii) line 71). For imaginary quaternions, ac = -a.c + a x c in the basis i, j, k with ij = k. So [A, C] = 2 A x C. BCH gives log(e^A e^C) = A + C + [A, C]/2 + O(3). With A = ta + t^2 b, C = tc + t^2 d, the t^2 term is b + d + a x c. The factor 1/2 of BCH cancels the factor 2 of the commutator. This is the rule at K49, `product` in `certificate.py` lines 188-191, and `mul` in `Kernel.lean` lines 37-40. The two-parameter form in `mul` (ht gets a1 x u2 + u1 x a2, t^2 gets u1 x u2) is the same rule applied to h a + t u. Inversion: log(U^-1) = -log U, so both coefficients change sign (`inv`, `inverse`). HOLDS.

**Plaquette terms. HOLDS.** For L = ta + t^2 b + O(t^3), |L|^2 = t^2|a|^2 + 2t^3 a.b + O(t^4), and 1 - cos r = r^2/2 + O(r^4). So 1 - cos|L| = t^2|a|^2/2 + t^3 a.b + O(t^4). The second derivative at zero is |a|^2 and the cubic coefficient is a.b (K49). The O(t^3) term of L enters only at t^4. With W = Im(F^-1 DF) = a, this gives D^2 S(0) = W^t W with no factor 2 (K26, and the float check (iv) of row 1901 line 71). In two parameters, L = h a + t z + h^2 n + ht m + t^2 b. The h t^2 coefficient of |L|^2/2 is a.b + z.m. The h^2 coefficient n pairs with t z to give h^2 t only. So the h^2 coefficient is not needed (K100, last sentence). HOLDS.

**Weights. HOLDS.** Row 1860 ("The ternary Wilson block") picks t uniformly in {-1,0,1}^4 and then one ordering of its k nonzero steps uniformly. So each (t, ordering) has weight 1/(81 k!). With m = 24/k!, the integer weights per k are 24, 24, 12, 4, 1, and the total is 24 sum_k C(4,k) 2^k = 24 . 81 = 1944 = D. The path count is sum_k C(4,k) 2^k k! = 1 + 8 + 48 + 192 + 384 = 633 (K102). `certificate.py` line 183 asserts the weight total D. HOLDS.

**Polar-mean jets v, q. HOLDS.** Each block path is A w B, with w appearing once (`certificate.py` lines 179-183 find the pivot and assert the rest are chart letters). V = Dw/|Dw| equals 1 exactly when Im(sum m A w B) = 0 and the real part is positive. Im exp(L) = L sin|L|/|L| = L + O(t^3), so through degree two the imaginary part equals the log. Let the actual jets be (a, b) for A, (v', q') for w, (c, d) for B. The log of A w B has t coefficient a + v' + c and t^2 coefficient b + q' + d + a x v' + a x c + v' x c. With L = sum m a, R = sum m c, T = sum m (b + d + a x c) in raw units (the letters in `inner` are raw), the two conditions are L + R + D v' = 0 and T + D q' + L x v' + v' x R = 0. In scaled units v = D v', q = D^2 q', this is v = -L - R and q = -DT - L x v - v x R (K60, `certificate.py` lines 215-216). The derivative of the condition in w is D times the identity at zero, so the jets are unique. HOLDS.

**Scaled units. HOLDS.** Letters get (D h, 0) and rotations (v, q). The product rule is homogeneous: scaled (a + c, b + d + a x c) = (Da + Dc, D^2 b + D^2 d + Da x Dc). So `evaluate` returns peak and energy in units D^2 and the cubic in units D^3 (K65, `certificate.py` line 233).

**Frames. HOLDS against row 1878 as far as I read it.** Internal links: U_child = G U_parent (left) or U_parent G (right), parent one step nearer the root in the largest displaced higher axis (`certificate.py` lines 119-123; `Kernel.lean` `chartJet`). Face crossings: U_e = T_near^-1 w S_e T_far, with S_child = S_parent H, so H = W_parent^-1 W_child, the quotient W_f^-1 W_e of row 1878 line 199. Transport paths take the normal step first, then the transverse steps in increasing axis order; row 1878 line 214 says exactly this ("transverse tree paths in increasing axis order. The internal prefix ... starts with the longitudinal step"). I did not check that the 240-entry index order equals row 1913's order; it only labels the columns of the witness and does not affect validity, because any point X and direction u give a valid lower bound.

**Chart scope (a note, not a gap in the argument).** Row 1878 line 132 fixes the internal plaquette variable only "up to inversion or conjugation". Inversion is a linear sign change and does not move the supremum. Conjugation by the parent (G = C P^-1 against P^-1 C) is a change of coordinates X -> X + O(X^2), and row 1901 section 5.4 (i) says such a change moves the cubic. This is why the two orders give different numbers. The certificate covers both uniform orders. A chart that mixes the two orders coordinate by coordinate is not covered. Row 1901 line 69 and row 1895 line 68 use exponential coordinates G_i = exp(X_i), as the certificate does. Row 1878 line 201 writes X_i = Im G_i instead. That change is X -> X + O(X^3), so it moves the Hessian only at order s^2 and does not change the cubic quotient.

Verdict, item 3: **HOLDS.**

## Item 1. Which constant the test bounds

**The limit. HOLDS.** Row 1901 lines 111-113 state the inequality for every y > 0, every admitted torus, every s <= s_0, every coarse V with chords at most s, and every X in P_V(s). Here -log F = yS - sum_c log J_c (row 1901 line 69). The J_c are free of y (row 1901 step 6, line 121). Divide by y and let y grow. This gives Hess S(Z; 1) >= (1 - kappa s) B for every Z in P_1(s) and 0 < s <= s_0. P_1(s) = s P_1(1) because W is linear. Fix X in P_1(1) and u. The function f(s) = u^t Hess S(sX) u is real analytic near s = 0 (row 1901 step 2, line 117). f(s) = u^t B u + s D^2 S_3(X)[u, u] + O(s^2). So s(-D^2 S_3(X)[u,u]) <= kappa s u^tBu + O(s^2), and dividing by s and letting s -> 0 gives K29. For one fixed pair this is one-variable Taylor. No uniformity is needed. The uniform-remainder paragraph (K32-K39) is only needed for the stronger statement that k(s) tends to the supremum. That paragraph is also right: P_1(1) is compact because the selected rows bound each |X_i| by one, the set u^tBu = 1 is compact because B >= I, and S is C^3 on a neighbourhood of s P_1(1) for small s. Haar and constant terms, if counted in F, are also free of y and drop out the same way.

**V = 1 and the torus are in scope. HOLDS.** V = 1 has all coarse chords zero, so it is admitted for every s. At V = 1, W_V = W, the flat frame of row 1895 line 122. The fine side 9 is divisible by 3, which is the only torus condition row 1901 states (line 33). Row 1901's own guide used the same 9^4 torus (line 71). The field depends on the cell only through (c_3 + c_4) mod 3, which is well defined on 3 coarse cells per axis. Each phase has 27 cells, and the face rotations also depend only on the phase of the near cell. So energy and cubic are 27 times the three-representative sums, and the factor cancels (K47). The peak over the torus equals the peak over the representatives. Row 1895 requires the inequality for "every admitted torus" (line 120). A lower bound on one torus is therefore a lower bound on the uniform kappa.

Verdict, item 1: **HOLDS.**

## Item 2. The price and the decision line

**Arithmetic. HOLDS.** g(s) = s^2 (1 - kappa s) has g' = 0 at s = 2/(3 kappa) and g = 4/(27 kappa^2) there (exact check). So min 25/(s^2(1 - kappa s)) = 675 kappa^2/4. At 43 this is 312018.75. At 44 it is 326700. Equality with 313600 is at kappa^2 = 50176/27, kappa = 224/(3 sqrt 3) = 43.109. A positive kappa' only raises the price.

**Decision line. HOLDS, with one precision.** Row 1895 states 43 as the kill line twice: line 157 ("If the loss is above 43 s, CURV-L gives no gain") and line 163 ("the design is dead if kappa > 43"). Its table line 146 rounds the price at 43 to 313600. Strictly, kappa > 43 alone gives a price above 312018.75, which is 0.5% below 313600. The exact break-even is 43.109. The generated certificate also proves the conjunct `rescaled`: 4M <= (225D)^2 and 2N > 44 . 225 D E, for both orders (I regenerated both files; see item 5). That gives kappa > 44 and a linear-law price of at least 326700. So the old-price comparison is settled too, not only the rounded line. My exact integer check also gives 27 N^2 > 50176 M E^2 for both orders, that is, the ray quotient exceeds 43.109. This check is mine and is not in the Lean files.

**Scope of the price.** The bound concerns the uniform linear loss y(1 - kappa s) of Lemma PC_V. Row 1901 section 8 (line 187) also writes a finite-s price [25/s^2 + kappa']/(1 - L(s)) with the true loss L(s). Its float guide puts that near 2 x 10^5 (line 198). A lower bound on kappa does not bound that variant. K43 says this ("This concerns the uniform linear loss through zero").

Verdict, item 2: **HOLDS.**

## Item 4. The final tests and their units

Let x = 114X be the integer input. Scaled jets give M = D^2 max_p |(Wx)_p|^2, E = D^2 ||Wu||^2 and C(z) = D^3 S_3(z).

- **Feasibility. HOLDS.** M <= (114D)^2 is the same as max_p |(WX)_p| <= 1, that is X in P_1(1). The replay gives M/(114D)^2 = 6319/6498 < 1.
- **Polarization. HOLDS.** With S_3(z) = T(z,z,z), S_3(x+u) + S_3(x-u) - 2S_3(x) = 6T(x,u,u) = D^2 S_3(x)[u,u]. So N = 2C(x) - C(x+u) - C(x-u) = -D^3 D^2 S_3(x)[u,u] = -114 D^3 D^2 S_3(X)[u,u].
- **Units. HOLDS.** The quotient is N/(114 D^3) divided by E/D^2, that is N/(114 D E). So N > 43 . 114 D E is the test kappa-quotient > 43 (K68; `certificate.py` line 269; `Kernel.lean` line 220).
- **Two-parameter form. HOLDS.** The kernel computes N as -2 sum (a.b + z.m), with a.b + z.m the h t^2 coefficient (item 3). The h t^2 coefficient of S_3(hx + tu) is 3T(x,u,u), so -2 times it is -D^2 S_3(x)[u,u]. This equals the polarization value, and `kernel_input.py` line 178 asserts the equality.
- **Normalized ray. HOLDS.** On the ray mu x, mu > 0, the peak is mu^2 M/D^2 and the quotient is mu N/(D E). It is increasing in mu when N > 0. The feasible maximum is at mu = D/sqrt M and equals N/(E sqrt M). So N > 0 and N^2 > 43^2 M E^2 is exactly "the best point on the ray beats 43" (K75; `Kernel.lean` lines 222-224). The point D x/sqrt M is irrational, but K29 holds for every real X in P_1(1), so this is allowed.
- **The point 76X/75. HOLDS.** 2x/225 = 76X/75. It is feasible iff 4M <= (225D)^2. Its quotient is 2N/(225 D E). The margin in feasibility is small (2 . 218543 = 437086 against 225D = 437400) but exact.
- **Replayed values** (my run, Python integers, exact Fractions). Right: witness 45.91677, 76X/75 46.52900, ray 46.5626. Left: witness 43.51410, 76X/75 44.09429, ray 44.1261. M/D^2 = 12638 (an integer, as K73 says). The receipt left the Right witness cell blank. Its exact value is 5446000771838/118605914469.

Verdict, item 4: **HOLDS.**

## Item 5. Do the Lean statements encode item 4 for the physical field?

**What I ran.** The lab lock script `scripts/lab_ops.py` was not present in the checkouts I could reach, so the driver could not take its lock. I imported `certificate.py` and `kernel_input.py` directly from a scratch directory, with `python3 -I -B` at nice 19. The run took 2 s and 44 MB. It called `read_witness`, `check_order` and `make_certificate` for both orders. This is the integer replay and the source generation, not a Lean run. The regenerated `Right.lean` and `Left.lean` have SHA-256 7ba77487...e92c and 84bd9db8...bc0b. Both match the receipt. Neither file contains `native_decide`, `sorry`, `admit` or an `axiom` line.

**The statements.** In both files the theorem `certificate` is the conjunction of: `chartPhase field <order> p = true` and `inputPhase field raw <order> p = true` for p = 0, 1, 2; the twelve block sums equal to `one`; `statsPass allStats = true`; `rayPass allStats = true`; `boundaryDen`; and `rescaled`. The generator writes "= true" or "= false" from the Python result (`kernel_input.py` lines 219, 224). So the receipt's Lean run is evidence only together with the generated text. I checked that text: every conjunct is "= true", and `rescaled` is present in both files. `totals` gives (M, E, N) = (47760720768, 2397087955584, 24392506753043877888) for Right and N = 23116129978371840000 for Left.

**Geometry encoded. HOLDS.** Sites are ternary numbers 0-80 with root 40; `digit` is offset + 1; stride 27, 9, 3, 1 matches the order of `OFFSETS`, and the table index 324p + 4o + mu matches `table_code`. A forward step from digit 2 moves to the next cell, and the phase advances only for axes 3 and 4. This is the side-9 torus with the field a function of (c_3 + c_4) mod 3. `squares` is the standard plaquette a b c^-1 d^-1. `planeStats` over 81 sites and 18 (phase, plane) pairs covers the 1458 representatives. `blockOffset` is row 1860's path word l . straight . b^-1 over all orderings, with weights 24/k!.

**Why the checked field is the chart field. HOLDS (hand step).** Lean does not build the field from the chart. It checks properties of a supplied field. These properties fix the needed jets. (i) The 80 tree links per cell must be `one`. (ii) Every free internal quotient and every non-central face quotient must have zero ht and t^2 coefficients; `inputPhase` reads their h and t coefficients. (iii) The central crossing of each face equals the collective rotation w, since its two transports are single tree links. Its jets are fixed by (iv), the block test, because the derivative in w is D times the identity. The cell's 324 positive links are 80 tree + 136 free + 104 non-central + 4 central crossings. Links are rebuilt from quotients in tree order, so (i)-(iv) fix every link's h, t, ht and t^2 coefficients. The h^2 coefficients are not checked and are not needed (item 3). So the stats are those of the chart family hX + tu at V = 1. `peak`, `energy` and `deficit` are the M, E and N of item 4, and `statsPass` and `rayPass` are its tests verbatim. `inputPhase` only ties the field to `witness.txt`. The conclusion does not need it, because the checked field defines its own X and u.

**Trusted base.** The Lean kernel with its integer arithmetic. The axiom lists in the receipt (propext, Classical.choice, Quot.sound for `certificate`) come from `simp`. This is standard. I did not run Lean. I did not see the Lean log. I rely on the receipt for the kernel run, and the hashes tie that run to the files I read.

Verdict, item 5: **HOLDS**, given the receipt.

## Item 6. The hand bound kappa >= 2/sqrt 3 (side 12)

**The field is a chart point at V = 1. HOLDS.** Internal links are one, so all internal coordinates and transports are trivial. On a face normal to axis 1 the crossing at offsets (v, o_3, o_4) has log v(he i + tc k). The transverse tree increments are 1 along axes 3, 4 and exp((v_c - v_p)L) along axis 2. They are exactly linear in h, t. Each offset t of the block has total weight 1/81, so v = t_2 takes each value with weight 1/3. The mean is (1 + 2 cos r)/3 > 0, so V = 1 exactly. Axis-2 faces are the same with -w t e b j. Faces normal to axes 3, 4 carry ones. Side 12 gives 4 coarse cells in axes 1, 2, which the sign e = (-1)^(m+n) needs, and 12 is divisible by 3.

**Energy 6c^2 + 2b^2. HOLDS.** Along axis 2 the k coefficients of the axis-1 crossings run -c, 0, c, -c, 0, c. The differences are c, c, -2c: 2c^2 + 4c^2 = 6c^2 per coarse square. Along axis 1 the j coefficients of the axis-2 crossings run eb, 0, -eb, then -eb, 0, eb in the next cell (e changes sign). The interior differences give 2b^2, and the boundary difference is zero. The k and j chords sit in different plaquettes except at the double cut, where the j part is zero. The (1,3), (1,4), (2,3), (2,4), (3,4) curls vanish. The X chords run -e, 0, e, e, 0, -e, so the largest is one.

**Cubic 8bc. HOLDS.** Single-cut squares have commuting logs, so their log is linear and their cubic is zero. At the double cut the word is e^A e^B e^-C e^-B with A = he i + tc k, B = -teb j, C = he i - tc k; I rederived each of the four links from the table. Then e^B e^-C e^-B = exp(-C'), C' = C + 2 B x C + O(3), |C'| = |C|. Re(e^A e^-C') = 1 - |A|^2/2 - |C|^2/2 + A.C' + O(4). So the cubic of Re is 2A.(B x C). B x C = htb k + e t^2 bc i, and A.(B x C) = 2ht^2 bc. So the cubic of Re is 4ht^2 bc, the deficit has -4ht^2 bc, and -D^2 S_3(X)[u,u] = 2 . 4bc = 8bc. With c = 1 the quotient 4b/(3 + b^2) is largest at b = sqrt 3, where it is 2/sqrt 3.

**Independent check.** I wrote an exact quaternion series in Fractions (truncated at total degree 3 in h, t) on the 12 x 12 (1,2) slice and summed all 144 plaquettes. For (b, c) = (1,1), (2,1), (3/2,1), (1,2) it gives energy per square 8, 14, 21/2, 26 = 6c^2 + 2b^2, loss per square 8, 16, 12, 16 = 8bc, and largest squared X chord 1. This is a different data path from the hand derivation. It checks the arithmetic of the stated field, not the choice of field.

Verdict, item 6: **HOLDS.** kappa >= 2/sqrt 3 = 1.155, far below 43, as the row says.

## Stale text in the target

- K104 ("The integer replay and the Lean kernel check did not run") and K128 ("RESULT: OPEN at 43 ... The rounded witness has no kernel certificate") predate the receipt. The receipt and my regeneration supersede both. K126 ("ARGUED ... Both orders should cross 43") is now proved for this pair.
- The receipt's Right witness cell is blank. The value is 45.91677.
- The driver's own Lean run failed at -M1400. The receipt's kernel pass is a hand rerun at -M6000 on the same files. This is a process note, not a gap.

## Summary

| Item | Verdict |
|---|---|
| 1. Which constant; torus side 9 and V = 1 in scope; remainder | HOLDS |
| 2. Price 675 kappa^2/4; 43 is row 1895's line (exact break-even 43.109; the `rescaled` conjunct gives kappa > 44) | HOLDS |
| 3. Jet rule, inversion, plaquette terms, v and q, weights, D | HOLDS |
| 4. Tests, polarization, units, normalized ray | HOLDS |
| 5. Lean statements encode item 4 for the physical field | HOLDS, given the receipt |
| 6. Hand bound 2/sqrt 3 | HOLDS |

Scope: the bound is for the two uniform internal orders and right-multiplied face increments, in exponential coordinates. A chart that mixes orders coordinate by coordinate is not covered. It is a necessary bound on the uniform linear constant of Lemma PC_V. It says nothing about a finite-s variant with the true loss L(s).

For CURV-L as designed: the uniform linear-loss Lemma PC_V needs kappa > 44 in the on-file chart, so its best bare-entry price 675 kappa^2/4 is at least 326700, above row 1860's 313600, and the design fails its own kill test.

VERDICT: HOLDS (kappa > 43 at this configuration is proved, given the Lean receipt; for both uniform internal orders the certificate also gives kappa > 44).
