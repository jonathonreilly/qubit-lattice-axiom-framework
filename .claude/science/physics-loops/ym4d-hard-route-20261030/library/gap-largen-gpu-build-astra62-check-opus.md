# Check of row 1720 (gap-largen-gpu-build-astra62.md), FINISH row 1743

lead: anthropic/claude-opus-5-5 laptop subagent

Started Sat Nov 28 19:31:45 UTC 2026. Checked by Claude Opus 5.5; author of the checked file gpt-6.2-astra max.

## Plan

1. Read the checked file in full (303 lines).
2. Read the sources it relies on: gap-largen-build-fable.md section 7, gap-largen-ps7-fable.md, gap-largen-ld-build-fable-check-astra62.md (check 1719), and Lemma I' in its source.
3. Check each item in the task list line by line. Recompute every rational bound with python3 -I and fractions.
4. Give one verdict per item, with labels PROVED / CITED / ARGUED / GUESSED.
5. End with one RESULT line.

## Progress

(appended below as the check goes)

Sources read in full: the checked file (303 lines); row 1708, library/gap-largen-build-fable.md (all, including section 7); row 1722, library/gap-largen-ps7-fable.md (all, including Lemma Z and Lemma I'); check 1719, library/gap-largen-ld-build-fable-check-astra62.md (all). Row 1717 (library/gap-largen-ld-build-fable.md) was read only at Lemma F (line 148), Lemma C (line 160), Lemma I steps 3 and 4 (lines 201-204) and Proposition B (line 219). The literature record prior/gap-tests-lit.md part (b) was read by grep only. No paper was read; there is no web access.

Exact arithmetic: /private/tmp/claude-501/-Users-jonreilly-Projects-Physics--claude-worktrees-peaceful-heisenberg-e2d2a0/b3f5c21a-8638-4944-b69d-c639619895d6/scratchpad/chk1743/rat.py and rat2.py (python3 -I, fractions). The square roots are compared through their squares. Printed decimals are a guide only. Each comparison is an exact rational test.

## Verdicts per item

### 1. Equations and cuts (lines 25-40). HOLDS (PROVED)

- F0 is the planar map of row 1708 section 7 without its last term. The signs agree with (SD). For a tracial w, w(p^-1) = conj w(p). So the last term of row 1708 equals i (t_e/n_e) w(l) beta sum_p Im w(p), as the file says.
- Both cuts of a pair lie at the initial vertex v0 of e. For opposite signs the arc e A e^-1 has the same trace as A. This agrees with the split of row 1708.
- Cuts are at least four letters apart. A closed walk of length 2 in Z^4 is a backtrack. Two cuts at one visit need e^-1 e adjacent. Both cases are excluded in a cyclically reduced word.
- An arc is a subword of a cyclically reduced word, so it is freely reduced and nontrivial. Its cyclic core has length at most the arc length and at least 4.
- The comparison row 2/(a^4-1) + 3 beta (a^4+a^2) and the value 1/[5(6+sqrt6)] (about 0.02367) are correct.
- Note (no correction needed for the proof): the geometric argument of section 5 below needs the cut at the maximal vertex. This means the pivot link is oriented from v. So (P) is used at both orientations of a link. The existence proof gives both orientations, because U_e^-1 is also Haar distributed. A reader of (PS') must read "every link e" as "every oriented link".

### 2. Existence at fixed coupling (lines 44-55). HOLDS (PROVED)

- Lemma C of row 1717 is stated for lambda > 0. The file uses it at lambda = 0 with J in s e_1 + [0,u]^M. The secant proof works without change: the endpoints J - s e_1 and J are within M u in l^1 of 0 and s e_1, and |dP| <= 1. This gives d_1 P(J) >= E F_1 - 2Mu/s = E F_1 - 2/k. I checked this.
- Lemma F gives total variance at most 4M/(u N^2). This agrees with row 1717 line 148.
- Source force: h(s + M u) = 1/k + 1/k^2 <= 2/k. Correct.
- The finite-rank error terms are t_e^2/N^2 <= h/N^2 <= 1/k, the covariances (bounded by the listed variance), the source terms (at most twice the source force, row 1717 Lemma I step 1) and the sourced Lemma Z error. All tend to zero along the diagonal sequence.
- Positivity, cyclicity, unitarity and normalisation are closed conditions. The limit is a tracial state of the group C*-algebra of the free group on the links. The GNS construction gives the unitaries. The one-sided inequality on Re w(p0) survives the limit.
- The periodic extension is correct: for a large side the projection of a fixed finite region of Z^4 to the torus is injective on links and plaquettes.

### 3. Conditional coexistence test (line 57). HOLDS (PROVED implication)

- The derivative of the normalised periodic pressure is (1/|P|) sum_p E Re tr U_p = E X, by the lattice symmetry of the cubic torus.
- The pressures are convex. Pointwise convergence on an open interval gives convergence of the derivatives at differentiability points of the limit. A diagonal choice gives mean plaquettes that tend to p'_-(beta_*) and p'_+(beta_*). Item 2 applied with -X on the left and X on the right gives two solutions whose plaquette values differ by at least the jump.
- The file correctly says that a nonzero limiting slope jump is not supplied. That input stays GUESSED.

### 4. Force bound (lines 61-68). HOLDS (PROVED)

- For tracial w and the cut at v0, the deformation term of one occurrence is +-i beta tau(u_L Y). I recomputed this: sum_p [tau(u_p^* u_L) - tau(u_p u_L)] = -2i tau(Y u_L).
- Sum of the six one-occurrence plaquette equations: sum_p w(p) = -i beta tau(Y A). tau(XY) is real for self-adjoint X, Y. So sum_p Re w(p) = beta tau(Y^2). Correct.
- Hence b^2 <= beta * 6m = g m, and a loop with a singleton edge has |w| <= b. With defects delta, the error in the identity is at most 6 delta. Correct.

### 5. Geometry of a deformation at a maximal vertex (lines 70-82). HOLDS (PROVED)

I checked each claim by writing the child words.
- Outward face (direction +e_j), either orientation: the child visits v+e_j once at height H(v)+1. Its two edges there cannot cancel, because the parent has no letter at that height. A cancellation chain on the other side would need a parent letter up to v+e_j, which is impossible. So the child has U. Lengths are at most n+4 or n+2.
- Corner face: the letter next to the pivot at v on the cut side goes down in a direction e_k with k != i (k = i would be a backtrack). In the cancelling orientation both the pivot and that letter cancel. The child length is at most n.
- T row: only the inward face in the direction of the other singleton f contains f. The other two inward faces keep f once at v, and v stays maximal. So these children have B.
- U row: the two inward faces that do not contain f give, in the non-cancelling orientation, the singletons f and k at v. That is T. In the cancelling orientation the used edges at v are f and k^-1. That is U. A cancellation chain cannot remove k^-1, since in a U row v has only the two used edges e and f. The face that contains f is the corner face. It gives u(x^2 + 1) = D/6 - h.
- These facts give the four weighted rows checked in item 7.

### 6. Moment bounds (lines 86-108). HOLDS (PROVED)

- Splits: at a fixed cut the bins floor(s/4) are distinct, because the cuts are at least 4 apart. They lie in 1..j-1 for n <= 4j+2. The complementary bin is at most j - floor(s/4): with s = 4k + r, r in {0,2}, floor((4j+2-s)/4) = j-k. So the split part of a row of bin <= j is at most S_j. Correct.
- A deformation child is trivial only if the parent is a plaquette word. Correct. Hence A_j <= b + S_j and A_j <= max{m, S_j + g A_{j+1}}.
- Two singletons: at most one plaquette at e contains the other singleton f. A singleton not in the inserted plaquette cannot cancel, because its inverse does not occur and the inserted letters are plaquette edges. So v <= max{m, beta(A_4 + 5b)}. The exceptional children have length <= 16, which is bin 4. Correct.
- Two-face words p q^{+-1} have six singletons. A plaquette holds at most four of them, so every child keeps two. Hence |w| <= 6 beta v = g v. A cyclically reduced 6-step loop is simple, for the reason given. Hence A_1 <= max(m, g v). Correct.
- Plaquette powers: m <= u(1 + t_2 + 10 g v); t_2 <= min{b + m^2, m^2 + u(m + t_3 + 10 v)}; t_3 <= b + 2 m t_2. I recounted: p^2 has 2 ordered split pairs with total weight w(p)^2; p^3 has 6 pairs with weight 2 w(p) w(p^2); the 20 off-diagonal children of p^2 have coefficient u/2 and three singletons (for example k'^-1 h'^-1 g'^-1 g h k e g h k). Correct.
- Split coefficient of the error row: 2 sum_j C_j z^j, by the distinct-bin argument in each direction and a^-s <= z^floor(s/4). Correct. It needs only that both functions obey the caps.
- Reading note: in the first table of section 7, K_2, K_3, K_4 are caps on A_2, A_3, A_4, not only on the powers t_2, t_3, t_4. This is valid. A_2 <= b + A_1^2 = E_2. A_3 <= b + 2 A_1 A_2 <= E_3, so max(d, d^2 + g E_3) also bounds A_2. Then K_3 >= b + S_3 and K_4 >= b + S_4. The file does not say this. Without it, the use of K_4 for A_4 in V would look unjustified. HOLDS; add one sentence.

### 7. The rational interval and how 19/200 arises (lines 110-176). HOLDS (PROVED); every bound recomputed exactly

At beta = 19/200: u = 19/400, g = 57/100.
- Quadratic: Q(b) = b^2 - 3 beta^2 [1 + b^2 + (1+60 beta) b] has Q(0) < 0 and Q(29/100) > 0. So b <= .290. From b <= .29: m <= .14379 and g v <= .1653. So A_1 <= .166. TRUE.
- First table, all four rows, computed from the unrounded formulas at the listed input caps. Every listed V, T_2, M is an upper bound. Every next cap holds: sqrt(gM) = .24324, .22963, .22585, .22480 and max(M, gV) = .10441, .09251, .08949, .08866. TRUE. Last-row example: K_2 = .16161, K_3 = .25609, K_4 = .29921, V = .1362504 < .136325, T_2 = .08989. Then gM = .050536 < .050625 = .225^2. TRUE. This is the tightest margin in the table.
- Second table, all 35 entries, in the stated order (A_3, A_2, A_4, A_5, A_6), with the next cap taken from the row above. Every computed bound is at most the printed entry. The initial values A_2 <= .234, A_3 <= .268, A_2 <= .161 are TRUE. The final row gives A_2 <= .090, A_3 <= .11367, A_4 <= .16314, A_5 <= .22902, A_6 <= .30892. So C_1..C_5 = (.090, .090, .115, .165, .230) are caps. For j >= 6, induction from A_j <= b + S_j gives A_j <= C_j. TRUE.
- g_0: the coefficients .090, .0819, .0988, .1362, .1796 are nonnegative. They do not depend on z (the text says "at 9/16"; that is only wording). g_0(9/16) = .134163 < .135. 1 - 4 g_0 > .678^2, so 2F <= 1 - sqrt(1-4 g_0) < .322 (value about .3193). The smaller-root argument (iteration from zero, monotone in each coefficient, F_k(z) <= root by induction) is correct.
- Rows at the endpoint: D = 133/150, h = 19/1200 (exact). Deformation part of row 1 = .671333 < .672; row 1 total with S = .322 is .99333 < 1; row 2 = .687167 < .69; row 3 = .595544 < .60; row 4 = .546778 < .55. TRUE. The general rows of lines 256-261 with r = (.69, .60, .55) are TRUE as well.
- All the bounds are nondecreasing in beta >= 0. In rows 1 and 4 the saving h enters through u(3(x^2+x)(1.55) - (x-1)) and u(x^2+1), and both coefficients are positive. So the endpoint values cover the whole interval [0, 19/200].
- How 19/200 arises: the file does not optimise it. It is a round sufficient endpoint. With the hand-chosen class factors, the B row is the binding constraint: (14 beta/3)(31/20) < 69/100 holds exactly for beta < 207/2170 (about .095392). The second binding item is gM < .225^2 in the last row of the first table. So 19/200 lies just below the B-row limit of this choice of factors.
- Contraction: the weighted supremum of the difference of two exact solutions is finite (|d| <= 2, factors >= .55). Each row is at most .9959 times the supremum. So the difference is zero. The beta = 0 case (induction on length; free Haar unitaries) and the symmetry consequences (translation, lattice symmetries, complex conjugation; real coefficients in (P)) are correct.
- Observation: the proof uses (P) alone. On this interval (C) is not needed for uniqueness. The file says this at line 230. This does not contradict the twin of row 1722, where the winding family exists only for beta > 1.

### 8. Free boundary with explicit constants (lines 178-230). HOLDS (PROVED), with one step ARGUED at the level of bookkeeping

- Cap recursion: each cap is a valid bound by induction. It uses the split, the absolute deformation sum, the trivial bound 6 beta, and the force bound sqrt(beta sum_p (G(p) + eta)), which comes from the six plaquette rows at the same link. Correct.
- Phi steps .570 -> .374 -> .315 -> .296 -> .290: each step is TRUE (compared through squares).
- Update count: 4(5) + 5 + 4(16) + 8 + 6(6) + 24 = 157 < 256 = K. TRUE. Each hand inequality of sections 6-7 is one update applied to all words of the class at once, and caps only decrease. I checked this mapping for the singleton, two-singleton, two-face, power, plaquette and force steps and for the A_j steps. I did not count updates word by word. Label: ARGUED (the margin 157 against 256 is large).
- Lower cap on plaquettes: G(p;0) >= u at every step, because D_e contains the identity child with coefficient u, 6 beta >= u, and sqrt(6 beta u) = sqrt3 beta >= u. Correct.
- Lipschitz step: the split part changes by at most 2HE (n_e - 1 < H products, each changes by at most 2E). The deformation part changes by at most gE, and the root part by at most sqrt3 (E + eta). Minima keep the largest change. So E_new <= eta + 2HE + 2E + sqrt3 eta <= (2H+2)E + 3 eta. Then E_K <= 3 eta (2H+2)^K/(2H+1) <= C^K eta with C = 2H+5. Correct. With eta <= eta_* this gives E_K <= 10^-4.
- Split sum for the pair w, W_beta: the tail is 2(10^-4)(9/7) + 2(9/16)^25(16/7) = .000260, so .322 + .000260 < .323. TRUE. The sentence "For the tail, z^4 < .11" (z^4 = .1001) is not used in any step that I can find. It is harmless.
- Row 1 with .323 is .99433. The quotients of rows 2-4 are .99589, .99257, .99414. All are <= q = .999. TRUE.
- Comparison: n steps; each step adds at most one lattice unit and four letters. Short arcs need K more layers and length at most H = 4J + 2 + 4K. So L = n + K + 4 and l1 = 4 + max{l0 + 4n, H} are enough. Terminal error <= 2/r. This gives |w - W_beta| <= (a^l0/r)(delta/(1-q) + 2 q^n) <= eps with the stated n and delta. Correct.
- The (C) defect is not used. So the statement holds for the (PS') class of row 1722 and for the larger class without (C).

### 9. Bulk flux test (lines 232-242). HOLDS (PROVED) for Wilson laws, beta > 0

- The phase exp(i alpha x_mu) on nu-links with both ends in the block gives e^{i alpha} on each (mu,nu) plaquette of the block and 1 on the block plaquettes of the other planes. For SU(N), alpha in 2 pi Z/N keeps every factor central in SU(N). Correct.
- Counts: P = R^2 (R+1)^2. There are (R+1)^4 - (R-1)^4 = 8R^3 + 8R <= 8(R+1)^3 boundary vertices and 24 plaquettes per vertex. A changed plaquette with a vertex outside the block meets a boundary vertex. So at most 192 (R+1)^3 faces, each costing at most 2 after division by N^2 beta. Jensen gives P Re[(e^{i alpha} - 1) Z] <= 384 (R+1)^3. The choice of alpha nearest to -arg Z gives c_N |Z| - Re Z <= 384 (R+1)/R^2. Correct.
- The consequence (real, nonnegative plaquette means in a translation-invariant planar limit of Wilson means) is correct. The file correctly limits it to Wilson limits, not to general solutions of (P), (C).

### 10. Coupling range of the test (lines 244-266). HOLDS; the negative-coupling remark HOLDS AFTER CORRECTION

- beta_test <= 1/6: row 4 has left side >= r_U (D - h), and D - h = u(6x^2 + 5x + 1) >= 6 beta. I checked the identity exactly. Correct.
- The general four rows and the savings h and h r_B agree with item 5. Correct.
- "certified set is exactly [0, beta_test)": this follows from monotonicity in beta. ARGUED, and plausible. Nothing else uses it.
- Correction: Proposition B of row 1717 (line 219) puts -I on the six exterior edges opposite one link. That sign field has product -1 only on the six plaquettes at that link. The intertwining of beta and -beta needs a sign field on all of Z^4 with product -1 on every plaquette. One exists: sigma(x, mu) = (-1)^{x_1 + ... + x_{mu-1}} (staggered signs). For mu < nu the plaquette product is sigma_nu(x+mu)/sigma_nu(x) = -1. With this field, w'(l) = sigma(l) w(l) maps splits to splits (sigma(l1) sigma(l2) = sigma(l)) and gives a factor -1 on each deformation child. It keeps (C) and positivity. With this replacement the extension to |beta| <= 19/200 holds at the level of the planar equations.

### 11. Plaquette pressure on the proved interval (lines 268-279). HOLDS (PROVED)

- Each subsequential limit of the mean plaquette is bounded above and below by plaquette values of exact solutions (item 2). There is one solution, so the derivatives converge to Re W_beta(p0). At beta = 0 the Haar mean of tr U_p is 0. |p'| <= 1 and dominated convergence give a common pressure limit.
- Lipschitz bound: the coefficient change is 12 * (|beta - beta'|/2) = 6 |beta - beta'| per row. After the weights, Delta <= 6|beta - beta'|/.55 + q Delta. This gives the displayed bound. Correct. Both W_beta and W_beta' obey the endpoint caps, and the row bounds are monotone in beta. So p is C^{1,1} on the interior, and a derivative jump is excluded there.

### 12. Application of Lemma I' (lines 281-289). HOLDS (CITED and applied correctly)

- Lemma I' (row 1722, section 5.1) replaces delta by delta/4. Check 1719 corrected the sufficient squared rank of Lemma I to 2 l1/delta + 384 M^2 l1 (l1 + 6|beta|)/(delta^2 eps) = (2/delta)[l1 + 192 M^2 l1 (l1 + 6 beta)/(delta eps)]. The file's I(xi) is this expression with xi = delta, and the file uses I(delta/4). This agrees with the corrected length factor.
- M = 8(3L+3)^4 8^{l1} and n_L = 2(L+1)^4 8^{l0} agree with check 1719.
- The other cutoffs, (8 pi (6 beta + l1)/delta)^2 and 64 pi^2 beta/delta, are the Lemma Z requirements of Lemma I': (pi/N)(6 beta + l1 eta_e) <= delta/8 with eta_e <= delta/16, and 4 pi^2 beta/N^2 <= delta/16. The cutoff 64 l1 log(4 n_L)/(delta eps) turns p = 4 n_L exp(-delta eps N^2/(32 l1)) into exp(-delta eps N^2/(64 l1)). Correct. N >= 3 is needed for Lemma Z. Correct.
- The rate exp[-k N^2 delta eps/(64 l1)] agrees with c = delta eps/(64 l1) of Lemma I'. That value is check 1719's c = delta eps/(16 l1) at delta/4.
- (PS') at the explicit (eps, l0, L, l1, delta) of item 8 is the hypothesis of Lemma I'. eps, delta <= 1 holds. The F0 defect delta/2 and the (C) defect delta/4 that Lemma I' supplies are within delta. Correct.
- The claim that W_beta is the bulk limit of unsourced Wilson loop means follows from Corollary T'(a) of row 1722 as the tolerance tends to zero. Correct.

### 13. SU(N) and U(N) remarks (line 291). HOLDS

- SU(N): the last term of (SD) comes from the 1/N part of the su(N) completeness relation (row 1708, proof of Lemma 1). Lemma Z gives (C) in the planar limit. Correct.
- U(N): E[d/d theta S(e^{i theta} U_e)] = 0 gives sum_p E Im tr U_p = 0 exactly in the unsourced law. Correct.
- The planar system is the same for the two groups. On this interval (P) alone already fixes W_beta. So the groups have the same W_beta. Correct.
- The sentence on Coulomb propagation is ARGUED. Nothing depends on it.

### 14. Repo search and literature (lines 1-9). CITED; checked only against the lane records

The lane citations (rows 1708, 1717, 1722 and check 1719) agree with the files I read. The Lucini-Teper-Wenger statement agrees with prior/gap-tests-lit.md part (b), lines 41-45. I read no paper, so the literature statements stay CITED and are not checked by me. No proof step uses them.

## Summary of corrections

1. Section "Coupling range", negative coupling: replace "the link signs of row 1717, Proposition B" with a global sign field with product -1 on every plaquette, for example sigma(x, mu) = (-1)^{x_1 + ... + x_{mu-1}}.
2. Section "A rational four-dimensional interval": say that K_2, K_3, K_4 bound A_2, A_3, A_4 (through A_j <= b + S_j and A_3 <= E_3). The proof needs this for V. The step is valid.
3. Wording only: the g_0 coefficients do not depend on z. "For the tail, z^4 < .11" is not used. (P) is used at both orientations of each link, with the cut at the maximal vertex. Lemma C is used at lambda = 0, by the same proof.

No step FAILS. The update count in the free-boundary section is ARGUED, not enumerated word by word (157 needed against K = 256).

This check is a hand check by Claude Opus 5.5, with exact rational arithmetic as a guide. It is not an independent derivation by a different method, and no Lean verification was made.

RESULT: Row 1720 HOLDS, checked line by line by Claude Opus 5.5. Tracial uniqueness of (P), (C) for 0 <= beta <= 19/200 HOLDS. Every rational bound was recomputed exactly and is true. 19/200 is a round value below the B-row limit 207/2170; the tightest margin is gM = .050536 < .225^2. Existence, force bound, maximal-vertex geometry, moment bounds, free-boundary constants, flux test, pressure section and two-solution implication HOLD. Lemma I' uses the check-1719 rank cutoff correctly. Corrections: the negative-coupling map needs a global staggered sign field, not Proposition B; state that K_2, K_3, K_4 bound A_2, A_3, A_4. The free-boundary update count is ARGUED (157 <= 256).
