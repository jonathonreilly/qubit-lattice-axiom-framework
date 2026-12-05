# Check of gap-floor-fl2-astra62.md (row 1766), FINISH row 1769

Checker: Claude Opus 5.5 (this file). Author of the checked file: gpt-6.2-astra max (row 1766).
Clone revision at start: fb5dc325e3 on claude/ym4d-hard-route.

## Plan

1. Read library/gap-floor-fl2-astra62.md in full.
2. Read library/ladders/FLOOR.md and library/gap-floor-fl1-astra62.md (its (8a)-(8b)); read row 1751's file if FL2 cites it.
3. Check items 1-7 of the brief line by line. Use library/sa-index/ for account text. Fetch raw account ranges only where a verdict needs them, into a new empty scratch directory outside the clone.
4. Recheck item 4 (U(1) one-loop value) and other closed-form numbers with exact arithmetic in scratch scripts (python3 -I, fractions or sympy).
5. Write a verdict per item and one RESULT line.

## Log

Step 1 (done). I read the checked file in full (350 lines), FLOOR.md, row 1754's file in full and row 1751's §3.3 (gap-cont-ct4-fable.md lines 70-95). FL2 cites row 1751's rooted norm and row 1754's (2), (5), (6), (8a), (8b).

Step 2 (done). Account text. The sa-index rows for CF4-CF12 (chunk-08, outline 8467-8588) and QC3 (chunk-07, 7976-7987) agree with the uses in FL2 §"regular hard fibre". I fetched CA-I at `31a47c543775` into a new empty scratch directory outside the clone and read lines 4136-4207. The small-field theorem takes families with Bałaban's inductive properties CMP 109 (1.7), (1.18), (1.19), with analyticity read on the one-power hereditary class. It uses no real C^2 rooted norm.

Step 3 (done). Exact and symbolic checks. I wrote two scratch scripts outside the repository. `exact.py` uses `fractions` and sympy under `python3 -I`. It ran 111 checks and all passed. They cover the derivatives of r_m and of the (17) family, the Gaussian moment E d_1^2|Z|^4 = 4(n+2)g for n = 1, 3, the limit in (5), all counting constants in (6)-(7), the α = 1 numbers after (8), the fractions in (10), the trial-wave identities, the m_L bounds in the hard-fibre proof, μ_2, μ_4 and γ_m in (14)-(15) for m = 2..11 (also by a direct Taylor expansion), and the trial cost behind (16). Some inequalities on an interval were checked on a fine grid only. I mark those as float checks below. `sanity.py` is a float check and proves nothing. It builds the dyadic straight-path Gaussian in one colour on a coarse 3^4 torus (fine 6^4, 3969 free links after the increasing-coordinate tree).

Float results (sanity only): min g_p = 0.4713, max g_p = 0.4991, which is inside [1/6, 1]. Σg_p + Σv_c = 3969.000 = 49N_c. The mean of g is 0.491452 for each of the six orientations. It lies between 45/96 and (48N_c-3)/(96N_c) = 0.499614. At q = 2π/3, ||DFb||^2 = 0.2295577394706 and h(1-h/α) = 0.2295577394706. Also α(b-QFb) = hb to 6e-16. So -J_{U(1),W} is about 0.0614 on this torus, inside [15/256, 1/16] = [0.0586, 0.0625].

## Item 1. The one-step obstruction (1)-(9)

Verdict: HOLDS, for the ordered coefficient as FL2 defines it. The scope note in item 7 applies.

- (1). r_m ≤ s/m on [0, 2], so (1-1/m)S_W ≤ S_m^± ≤ (1+1/m)S_W. r_m = m s^2 - m^3 s^3 + ..., and s is quadratic in the field. So the 2-jet and 3-jet are Wilson's, and the input readout is y. Same flat minima: S_m^- ≥ (1-1/m)S_W. CHECKED (exact script).
- One-plaquette bounds. |∇s|^2 = 4(2s-s^2) holds because each of the four link gradients has squared norm 1-(1-s)^2. The Hessian bound 4 follows from (Σ|v_e|)^2 ≤ 4. r_m', r_m'' agree with sympy. The term r_m''|∇s|^2 ≤ 16ms/(1+m^2s)^3 ≤ 64/(27m). So 20/m is a loose but valid bound. The total is 24/m. Then 6 plaquettes per link and |X| = 4 give 144βe^{4κ}/m in (2). CHECKED.
- Norm. (2) uses row 1751 §3.3's rooted norm, sup_e Σ_{X∋e} e^{κ|X|}||R_X||_{C^2}, in log-density units. The perturbation ±βr_m(s_p) is a remainder term on the four links of one plaquette. So the norm is the norm of row 1751's band. Row 1751 does not fix which C^2 norm it uses. FL2's value+gradient+Hessian sum is a standard choice, and any other changes (2) only by a fixed factor. The norm is NOT the account's norm. CA-I 4136-4207 (read at `31a47c543775`) takes families with Bałaban's inductive properties CMP 109 (1.7), (1.18), (1.19), with analyticity on the one-power hereditary class. The pole of r_m at s = -1/m^2 puts the witnesses outside any fixed complex domain as m grows. FL2 says this itself (lines 20 and 338). CITED, checked against the primary text.
- (3). I derived (3) a second way. The change of (1/2) log det of the fluctuation Hessian is (1/2)tr(C δL''), with δL'' = (γ/4)Σ_p D_p^*(4|φ_p|^2 I + 8φ_pφ_p^*)D_p and φ = DFb. This gives b^*ΔHb = (n+2)γΣ_p g_p|(DFb)_p|^2. The covariance route of FL2 gives the same result. The Wick identity Cov(L_cL_e, f(Z)) = ℓ_cℓ_e E∂_1^2 f is correct for jointly Gaussian variables. The lower Taylor terms are common, the saddle moves only at O(b^3), and δL''' at the saddle is already part of δL''. So only the quartic contraction changes. The contact term is diagonal and cancels in D(q) - D(0). PROVED (re-derived).
- (4). The variational formula for (DCD^*)_pp is correct. An edge with an odd transverse coordinate is off every straight path. A unit field on it has pin 0 and curl norm^2 = 6. Root-fixed gradients leave D and Q unchanged, so the test passes to the slice. PROVED.
- (5). α(b - QFb) = Hb = hb follows from the envelope formula. The minimum then gives ||DFb||^2 = h - h^2/α. The limit is 1 (sympy). The float check agrees. PROVED.
- (9). liminf of the + shift ≥ m(n+2)/24 and |J_W| ≤ D_α. With m > 24(D_α+1)/(n+2), the ordered correction of S_m^+ has lower limit > 1 and that of S_m^- has upper limit < -1. The first entry of (9) gives admission by (2). PROVED.
- "For every y". The ordered coefficient is a τ → ∞ quantity of a fixed shape and does not depend on y. y and ρ enter only through admission, m ≥ 144βe^{4κ}/ρ. The claim is correct as stated.

## Item 2. The quartic response (12) on the regular hard fibre

Verdict: HOLDS, for the local Gaussian coefficient (saddle plus Gaussian normalizer of the regular fibre), as the body says at line 246.

- CITED inputs. CF4-CF6, CF8-CF12 and QC3 agree with sa-index chunk-07 and chunk-08 (outline 7976-7987, 8467-8588). The right inverse of P is at outline 8564-8572. I did not read these outline lines in the primary text. They are CITED and the index agrees.
- Trace. dim ker P = 4N_f - 4N_c because P is onto. ker D has dimension N_f + 3. P maps closed forms onto the coarse gradients plus the constants (S_L of a constant is L times it, and the σ part is a gradient). So dim(ker D ∩ ker P) = N_f - N_c and tr = 3(N_f - N_c). There are 6N_f plaquettes, so the mean is (1-L^{-4})/2. CHECKED.
- Axis symmetry. FL2 asserts that axis permutations preserve W_0. I confirm this by a separate route. Gradients satisfy P(dω) = d_c r_L ω, and r_L is onto. So ker P + gradients = {a : S_L a ∈ im d_c}. Hence W_0 = D(ker P) depends only on S_L. The straight average S_L is permutation covariant on cubic tori. So the type-12 mean equals the mean over all six types. PROVED (new argument).
- (13). The quadratic part in φ of E|φe_1 + Z|^4 is 2(n+2)g^H φ^2. With γ/4, two derivatives and 1/(4w) this gives (13). CHECKED. The step "the stationary points differ by O(||b||^3) and the fibre Jacobian gives the same background Hessian" is a short hand argument. Label: ARGUED, not written out in full.
- Trial field. S_L u = b. ||Du||^2 = w/m_L^4 (sympy, L = 3, 5, 7, 9). m_L ≥ 2/π. 1 - m_L ≤ q^2(L^2-1)/(24L^2). m^{-4} - 1 ≤ 64(1-m) on [1/2, 1] (float grid; the analytic proof is (1-m^4) ≤ 4(1-m) and m^{-4} ≤ 16). (8/3)π^2/4 < 11. CF12 gives ||φ||^2 ≥ w, and Pythagoras applies since φ ⊥ W_0. The limit (1-L^{-4})/2 and (12) follow. PROVED.
- U(1) twin. With γ = -1/6 and n = 1, -(1-L^{-4})/16 agrees with the general formula. CHECKED.

## Item 3. Bare SU(2) straight-block coefficient, (6)-(8)

Verdict: HOLDS.

- Words. In the increasing-coordinate tree, the first link of each straight path (2x → 2x+e_μ) is the tree bond to corner e_μ. My script builds the tree the same way. An internal link needs at most 3 adjacent exchanges. A crossing link needs at most 6 exchanges plus one straight sum. All base points lie in 2x+[0,2]^4. So each plaquette is read from at most 16 cells. Counting: 7·16·64·6 = 43008 and 7·8 = 56. The upper bound is M = 24 + 2α. CHECKED. The float check gives K's least eigenvalue 0.065, far above λ (the bound is valid but very loose).
- Neumann tail. ||I - K/M|| ≤ 1 - t, and the range is one cell per power. So the omitted entries cost at most (1-t)^d/λ ≤ e^{-td}/λ. Entries converge on growing tori. PROVED.
- Interacting bounds. The chord-distance triangle inequality, bi-invariance and ||1-U||^2 = 2s(U) carry (6) to the group. The two bounds on z(t) hold: the Gaussian integral coefficients are about 10.03 (n = 3) and 2.51 (n = 1), both ≤ 16, and 2e^{-1/2} ≥ 1. The final bound 4116/β holds. The words "below 42" are loose; the natural logarithm is below 29.2. CHECKED.
- (7). With u = 0 on the first link, M_c = 0 and N_c = -|v|^2v^1/6. This agrees with row 1754's (8a). The term (M L + L M)S_3 drops out. The disconnected term E[L_cS_3]E[L_eS_3] is zero because ⟨ξ_c⟩ = 0. I checked the constants: 105 pairings, prefactor sum 7/2, max l^2e^{-tl/2} = 16/(e^2t^2) ≤ 8/t^2, 367.5·8 ≤ 10000, and the lattice sum (1+16/t)^4. The count A = (164+4α)12^4 includes 4 more than 96+64+4α. This is a harmless overcount. The combinatorial bound is a hand estimate with large slack. I found no error in it. Label: PROVED by hand. A line-by-line recount of every Wick diagram class is UNVERIFIED.
- (8). (1-cos(qz_1))/w ≤ z_1^2/2. Together with the uniform tails, this gives the joint limit Λ ↑ Z^4, q → 0. The α = 1 example passes in exact arithmetic: 1/t = 26·43008 < 2^21, A < 2^22, 9/λ < 2^19, 1 + 32/t < 2^26, prefactor < 2^534, t(j+1)/2 > 1024. PROVED.
- Scope. This is the τ^0 (Gaussian) coefficient B. It is not the finite-β interacting readout. The body says so (line 112). The local-mean bound is for a plaquette mean only.

## Item 4. Compact U(1) value (10)

Verdict: HOLDS.

- (11). I re-derived it. K'(0) = 0 because sin 0 = 0. K''(0) = -D^*diag|DFb|^2 D - αQ^*diag|QFb-b|^2 Q. Then (1/2)tr(CK'') divided by 4w gives (11). The same value follows from (3) with γ = -1/6 (the cosine quartic) and n = 1. The angle Haar density is constant and the cosine has no cubic term, so no other order-one term exists. PROVED.
- Trial wave. Qu = b. Its cost is 16 sin^2(q/4) = w/cos^2(q/4) (sympy). tan^2(q/4) ≤ w/4 on |q| ≤ π, because cos^2(q/4) ≥ 1/2. 1/4 + 23/96 = 47/96. The pin term is at most ||QFb - b||^2 = h^2/α^2 = O(w^2). CHECKED.
- Bounds. Σg + Σv = 49N_c and v_c ≤ 1 give ḡ ≥ 45/96 = 15/32. DCD^* ≤ I on the image of D. The rank of D on the slice is 49N_c - (N_c+3) = 3(16N_c - 1), so ḡ ≤ 1/2 in the limit. Thus 15/256 ≤ -J ≤ 1/16 (exact). The slopes [75/128, 5/8] and [45/128, 3/8] are exact. The float check agrees (ḡ ≈ 0.4915 on a 3^4 coarse torus). PROVED.
- The finite-coupling U(1) bound after (11) also holds. The Hessian identity, the divergence identity on S^{d_s-1}, E X ≥ 0, 1/(1+12β), and the limit bound y - y/(1+48y), whose decrement y/(1+48y) is at least 1/49 for y ≥ 1, are all checked.

## Item 5. Family (17) and the absolute tube

Verdict: HOLDS.

- Derivatives. With v = Ms^3/(1+Ms): v'' = 2 - 2(1+Ms)^{-3}. 2s - v' = s(2+Ms)/(1+Ms)^2 ≥ 0. v' ≥ 0. v ≤ s^2 ≤ 4. The total cost is 4 + 8 + 24 = 36 per plaquette, times η. |v - s^2| = s^2/(1+Ms) ≤ 2/M. CHECKED (sympy).
- Limit argument. Assume one constant C with |Y_β^f(q) - yh/w - J_W(q)| ≤ C/β for every f in the class, at this torus and this q. Each f_M is in the class, because its change starts at degree six. At fixed β the integrands converge uniformly with the pin unchanged, so Y_β^{f_M}(q) → Y_β^{f_∞}(q). The bound passes to f_∞ = s + ηs^2. But f_∞ has the extra ordered shift (n+2)η/(4w)Σg_p|DFb|^2 ≥ (n+2)η h(1-h/α)/(24w) > 0 at q ≠ 0. Letting β → ∞ gives a contradiction. PROVED.
- Absolute tube. With W = Ms^2/(1+Ms): W ≤ s ≤ 2, W' ≤ 1, W''|∇s|^2 ≤ 16Ms/(1+Ms)^3 ≤ 64/27. So the factor 144e^{4κ}η is valid for every M, not only for M = m^2. The order counting holds: an ε^4 density correction enters β^2 Cov at O(1/β). The limit ηΣs_p gives the shift η||DFb||^2/(4w) > 0. I confirmed this value by the envelope derivative of the leading quadratic form in the plaquette coefficient. PROVED.

## Item 6. Cauchy plaquette-family bound

Verdict: HOLDS.

|a_2| ≤ E/r^2. Σ_{k≥3} E(|s|/r)^k ≤ 2E|s|^3/r^3 on |s| ≤ r/2. The ordered shift is (n+2)γḡ/4, and ḡ ≤ 1/2 gives 5E/(8r^2) for SU(2) and 3E/(8r^2) for U(1). The hard fibre gives (n+2)E(1-L^{-4})/(8r^2). PROVED. Scope: this bounds the ordered coefficient only. The text says that cubic vertices and couplings between plaquettes need separate bounds.

## Item 7. RESULT and Ladder update

Verdict: HOLDS AFTER CORRECTION.

(a) Main correction: what "impossible" means. The ladder bullet heading "FL2, full real C^2 band — PROVED impossible" and FLOOR.md's FL2 row "PROVED IMPOSSIBLE (... no finite y_a)" claim more than the body proves. FL2's target, from row 1751 (W-par), is the finite-coupling inclusion T(B(y)) ⊂ B(y') with y - δ_2 ≤ y' ≤ y - δ_1. The body proves two things: the ordered (τ → ∞) coefficient is unbounded in both directions on every ball, and no uniform O(1/β) remainder exists, by (17). Together they exclude only the route "signed ordered coefficient plus uniform remainder" on a full real C^2 band. They do not show that the finite-β step fails. Counter-indication, PROVED here: at fixed β and a fixed torus, |βr_m(s_p)| ≤ 2β/m and the pin is the same. So the coarse Hessian of βS_m^± converges to the Wilson Hessian as m → ∞, and the very witnesses of (9) have finite-β outputs that tend to Wilson's. Their O_m(1/β) remainders cancel their large ordered coefficients. Whether this convergence is uniform in volume is UNVERIFIED. The body states the separation (lines 39, 91, 336: "No limit uniform in m has been used"; "an actual finite-coupling inequality without a claimed uniform asymptotic remainder [is a] separate case"). The bullet text "no finite y_a for a signed coefficient bound" is correct only with "ordered coefficient" in place of "coefficient". Proposed wording: "FL2 by the coefficient route on a full real C^2 band: PROVED impossible (no signed ordered-coefficient bound and no uniform O(1/β) remainder). A finite-β step on that band is not excluded." FLOOR.md should say the same.

(b) Hard fibre. The bullet "(12) gives the exact quartic response on the account's regular hard fibre" and the RESULT "The hard-fibre quartic response is exact" need "for the local Gaussian coefficient (saddle and Gaussian normalizer); the further fluctuation integral of CA-I 3764-3804 is not included", as at line 246.

(c) Labels. "PROVED" on (12) contains one ARGUED Laplace step (item 2). "PROVED" on (7) depends on a hand count of Wick terms that I checked only in outline.

(d) The rest holds. The bare SU(2) Gaussian coefficient has a volume-uniform absolute bound. Its sign is open. The value -11 log 2/(12π^2) is GUESSED. The U(1) bare value lies in [15/256, 1/16]. The "ARGUED replacement" bullet is correctly labelled. The closing provenance line (author only, no Lean, no numerics) is accurate.

Other parts I spot-checked and found correct: (14)-(15) (exact for m = 2..11), the C^2 bound 30/m, (16) (the trial cost 64 sin^2(q/8) ≤ 4w, g^{(2)} ≥ 1/α_1, liminf 1/4, (n+2)m/(8α_1)), and the one-link bound 1/(1+12β), 3/(3+12β).

Provenance: one checker (Claude Opus 5.5). This check used exact rational and symbolic arithmetic in scratch scripts outside the repository, plus one float sanity run. It is not a Lean check. It is not an independent provider check.

RESULT: 1 HOLDS (ordered coefficient, row 1751's rooted C^2 norm, which is not the account's analytic class); 2 HOLDS (local Gaussian coefficient; one ARGUED Laplace step; axis symmetry confirmed via W_0 = D{a : S_L a ∈ im d_c}); 3 HOLDS; 4 HOLDS (exact arithmetic passes; float ḡ ≈ 0.4915); 5 HOLDS; 6 HOLDS; 7 HOLDS AFTER CORRECTION (the "PROVED impossible / no finite y_a" heading and FLOOR.md row must be limited to the ordered-coefficient-plus-uniform-remainder route: at fixed β and torus the witnesses' actual outputs tend to Wilson's as m → ∞; and "exact" hard-fibre response must say local Gaussian coefficient).
