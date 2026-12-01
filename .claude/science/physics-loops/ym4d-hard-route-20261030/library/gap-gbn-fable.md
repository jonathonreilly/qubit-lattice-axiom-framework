lead: anthropic/claude-fable-5-2/medium mac-mini-worker
lease_until: 2026-12-02T00:10Z

# Hypothesis (a) of Theorem G-BN at one beta_1 > 1011/1000: second-provider attack (row 2011)

Provenance: Claude Fable 5.2, medium effort, Mac mini worker, checkout pinned at commit 44cac7ffd, started 2026-12-01T12:10Z (from `date -u`). One session. No subagents. This is working state; it is not an audit and it grants no status.

Labels: PROVED (argument written here, not yet checked by another provider), CITED (a row or a paper, with its place), ARGUED (reasoning with a named missing step), GUESSED.

## 0. Plan (written before the reading)

1. Read the target: Theorem G-BN (row 2005, `library/gap-crux-after-bn-fable.md` Section 4) and its check (row 2007).
2. Read row 2009 (`library/gap-gbn-astra62.md`), its check, and rows 2012-2018 if their files are in the checkout; record its method, so that this row takes a different route.
3. Repo search: `library/open-core.md`, FINISH rows, `lean/`.
4. Choose the attack and write it step by step.

Sections are appended as each step ends.

## 1. Reading log and matches (CITED)

Read in full: the queue row 2011; GOAL.md; FINISH.md rules (L52-L82, L299-L352); row 2005 (`gap-crux-after-bn-fable.md`, all); row 2009 (`gap-gbn-astra62.md`, all). Read at the row line and RESULT line: rows 1992, 1994, 1995, 1999, 2002, 2006, 2007, 2008, 2010, 2012, 2013, 2014, 2016. Row 2015 (`gap-gbntool-astra62`, design of a finite condition) runs in parallel; its file is not in this checkout.

What is on file for hypothesis (a), so that this row does not repeat it:

| Item | Row | Status |
|---|---|---|
| (a) implies (b); (a) gives every Gibbs limit | 2009 (1), (2); check 2013 | PROVED, checked |
| abar_G = beta^4/128 + O(beta^5) at fixed torus | 2009 (8) | PROVED, checked |
| Sufficient: gap of the bridge law >= 1 and remainder M <= 1/4 | 2009 (12) | open inputs |
| Sufficient: link-resampling inequality with constant 3/5 | 2009 (15) | open input |
| No Schatten-p bound; no pointwise local score remainder | 2009 (4), (13) | PROVED, checked |
| No common pointwise curvature bound at 51/50; no Kotecky-Preiss bound with absolute six-cycle activities at beta >= 1011/1000 | 2014 | PROVED (author only) |
| GUIDE: (2 abar_G)^2 about 7e-5 at 51/50, falling with volume; NO ROOM at 3.00 on one 4^3 pair | 2008, 2010, 2012 | numerical, no proof weight |

Reading of the number 1011/1000 (ARGUED; used for direction only). 4 G_3 = 1.01092 (row 2016 item (1)) is the infrared bound for the critical coupling of the O(4) model on Z^3 with weight exp(beta n.n'). The relative frame h of the two ends in a flat middle slice is that model. So above 1011/1000 the frame field is ordered at some configurations, and every estimate that takes a worst case over the middle slice fails. The invariant constant abar_G does not read the frame. Its size at 51/50 is about beta^4/128 = 0.0085, against the threshold 1/2.

## 2. Choice of attack, and three exact forms of (a) (PROVED; short proofs)

Notation of row 2009: M = SU(2)^E, V = e^(beta S), k(x, w) = Phi_x(w), bridge law nubar_xy proportional to V k(x, .) k(y, .) sigma, H_f(x, y) = nubar_xy(f), a(x, y) the constant of (a) at the end pair, abar_G its supremum. For a tangent vector v at x put s_v(w) := d_(x,v) log k(x, w). It is smooth and gauge-invariant in w. Row 2005: d_(x,v) H_f = Cov_nubar(f, s_v).

Search before calling these new: `grep -ci` for "Fisher information", "posterior", "replica", "dual norm", "Killing" gives 0 hits in `library/open-core.md` and 0 to 2 hits in the files of rows 2005-2014 (the hits are row 2009 Section 3, "draw one end last", which is Form 2 for one end). So Forms 1 and 3 are not on file for this bridge; Form 2 extends row 2009 Section 3 from one end to both.

**Form 1 (dual norm; PROVED).** Fix x, y. Let Hs be the Hilbert space of smooth invariant f modulo constants with the norm (nubar |grad f|^2)^(1/2), completed. Let gamma_xy be the invariant Poincare gap of nubar_xy. For each v there is one phi_v in Hs with nubar<grad f, grad phi_v> = Cov(f, s_v) for all f in Hs, and

    a(x, y) = sup over unit v of norm(phi_v),      norm(phi_v) <= (nubar abs(Y)^2)^(1/2) for every vector field Y with nubar<grad f, Y> = Cov(f, s_v) for all invariant f,      (2.1)
    Var(s_v) / (nubar abs(grad s_v)^2)^(1/2)  <=  norm(phi_v)  <=  ( Var(s_v) / gamma_xy )^(1/2).                                                                              (2.2)

Proof. f -> Cov(f, s_v) is a bounded linear functional on Hs (Poincare inequality at fixed torus); phi_v is its Riesz vector, and a(x, y) is the norm of the map f -> (Cov(f, s_v))_v. If Y is as stated then nubar<grad f, grad phi_v - Y> = 0 for all f, so grad phi_v is the orthogonal projection of Y. Left part of (2.2): test f = s_v. Right part: Cauchy-Schwarz and the Poincare inequality for f. QED
(2.2) is stronger than criterion (12) of row 2009 by one use of the Poincare inequality, since Var(s_v) <= nubar abs(grad s_v)^2 / gamma. It has the same two open quantities.

**Form 2 (the bridge law is a posterior of the three-dimensional Wilson law; PROVED).** Let w have the law lambda := V sigma / Z (the periodic Wilson law of the slice, no end). Given w, let x := (w U)^g and y := (w U')^(g'), where U, U' are independent link noises with density proportional to e^(beta Re u) on each link (row 2009 Section 1) and g, g' are independent Haar vertex gauges. Then the conditional law of w given (x, y) is nubar_xy, for all bounded f and not only invariant f. In particular the mean of nubar_xy over the law of (x, y) is lambda.
Proof. The density of x given w is k(x, w)/c with c constant (row 2009 L89-L91), and the same for y; x and y are independent given w. So the joint density of (w, x, y) is V(w) k(x, w) k(y, w) / (Z c^2). QED
So a(x, y) is the norm of the derivative of a posterior mean in the observation, and the supremum over ends is a supremum over observations. The law lambda is invariant under translations and reflection positive; the posterior at a worst observation is neither.

**Form 3 (the variance of the score is a Fisher information and a two-replica frame correlation; PROVED).** Var_nubar(s_v) is the Fisher information I_xy(v, v) of the family x -> nubar_xy at fixed y. With (2.2): a(x, y)^2 <= sup over unit v of I_xy(v, v) / gamma_xy. Also

    nubar_xy(s_v^2) = beta^2 E[ <v^g, w> <v^(g'), w> ],                                                                                   (2.3)

the mean under the law of (w, g, g') with density proportional to V(w) k(y, w) exp(beta <x^g, w> + beta <x^(g'), w>).
Proof. The score of the family is s_v - nubar(s_v). For (2.3): s_v(w) = beta times the mean of <v^g, w> under the law of g with density proportional to exp(beta <x^g, w>) (differentiate k under the Haar integral); square it with two independent copies g, g'; the normaliser k(x, w)^2 cancels against the weight. QED
Reading: the response is small when the middle slice carries little information on the orbit of an end, in units of its own gap. At small beta, s_v = 4 r^4 sum_P d_v F_P(x) F_P(w) + ... (row 2009 (10)), so I_xy(v, v) is about 4 r^8 abs(J(x) v)^2 <= 48 r^8 and gamma is about 12: this gives a about 2 r^4, the value of row 2009 (8). At 51/50, r < 51/200 and 48 r^8 < 9e-4. The true ratio I/gamma is then about 7e-5 against the bound 1/4 that (2.2) needs. So a proof of (a) through (2.2) may lose a factor of about 3000 in I/gamma (ARGUED: the expansion is proved at fixed torus only). No proof of a volume-uniform bound for I or for gamma is known at 51/50, of any size (see Section 3).


## 3. A volume-uniform base range for (a) (PROVED, with one CITED theorem; small)

No volume-uniform upper bound for abar_G is on file at any beta > 0 (row 2009 (8) is at fixed torus). This is the plain one. It is far below the target and is recorded as the base line of the method class "pointwise curvature in frame space".

**Proposition BASE.** For every beta < 1/11, every torus and every end pair, a(x, y) <= beta/(2 - 20 beta) < 1/2.

Proof. Step 1 (frame law; CITED row 2009 Section 6, checked by row 2013). Let rho(du, dh) be the law on M x G_0, G_0 = SU(2)^(sites), with density proportional to exp(-H), H := -beta (S(u) + <x, u> + <y^h, u>). For invariant f: d_(x,v) H_f = beta Cov_rho(f, u_v), u_v := <v, u>, and rho(abs(grad_u f)^2) = nubar_xy(abs(grad f)^2).
Step 2 (Hessian of a product; PROVED). Let F(q_1, ..., q_k) = Re(a_0 q_1^(+-1) a_1 ... q_k^(+-1) a_k) with fixed unit quaternions a_i. Along the geodesic q_i(t) = q_i exp(t eta_i), eta_i imaginary, F''(0) = - sum_i abs(eta_i)^2 F + 2 sum_(i<j) Re(... eta_i ... eta_j ...), and each real part is at most abs(eta_i) abs(eta_j). So abs(Hess F(xi, xi)) <= (sum_i abs(xi_i))^2 <= k sum_i abs(xi_i)^2.
Step 3 (count). Each plaquette term has k = 4 and each link is in 4 plaquettes: at most 16 abs(xi_u)^2. The term <x, u> has k = 1: at most abs(xi_u)^2. Each term of <y^h, u> has k = 3 (one link, two sites); each link is in one term and each site in six: at most 3 abs(xi_u)^2 + 18 abs(xi_h)^2. So Hess H >= -20 beta on M x G_0.
Step 4 (CITED, unchecked: Bakry and Emery 1985; Lichnerowicz for the weighted Laplacian). Each factor S^3 has Ricci curvature 2. So Ric + Hess H >= kappa := 2 - 20 beta > 0, and Var_rho(F) <= rho(abs(grad F)^2)/kappa for smooth F on M x G_0.
Step 5. abs(Cov_rho(f, u_v)) <= (Var f Var u_v)^(1/2) <= (1/kappa) (rho abs(grad_u f)^2)^(1/2) abs(v), because f does not read h and abs(grad u_v) <= abs(v). So a(x, y) <= beta/kappa, and beta/(2 - 20 beta) < 1/2 exactly when beta < 1/11. QED

With row 2009 (1) and (2) this gives time clustering of invariant slice observables in every Gibbs limit for beta < 1/11, which is known by other means (the band's lower endpoint is 0.4838). It moves nothing.

## 4. Attacks made on (a) at 51/50, and where each one stops

Each item names the method, the number it needs and the number it gets. Items marked ARGUED are counts with the constants written; they are not proved obstructions. Proved obstructions on file are cited.

1. **Pointwise curvature (Section 3).** Frame space: needs 2 - 20 beta > 2 beta. Stops at 1/11. In invariant form the curvature is negative at a named field for every end pair at 51/50 (CITED, row 2014 (3)).
2. **Single-link gaps with mixed derivatives only (Otto-Reznikoff form; ARGUED).** The conditional law of one link, and of one frame variable, is a linear tilt of S^3 with gap at least 3 (CITED row 814). The mixed second derivatives of H give at most 12 beta + 2 beta on a link (count of Step 3 without the diagonal terms). Needs 3 - 14 beta > 2 beta. Stops near 3/16.
3. **Heat-bath (L^2 Dobrushin) matrix, criterion (15) of row 2009 (ARGUED).** One link moves the conditional mean of a neighbour link by at most beta/sqrt 12 per unit (the two constants 1/3 and 1/4 of row 2009 L594-L596). A link has 12 link neighbours and 2 frame neighbours. Row sum sqrt 12 beta + ... > 1 from beta = 0.29.
4. **Split at fixed relative frame (row 2009 (14)).** The first term is beta/sqrt 12 = 0.294 at 51/50 for every f, invariant or not. For an invariant f the two terms of (14) cancel down to about 2 r^4 = 0.007. So a bound of each term in absolute value starts with 59 percent of the budget used and gets nothing from invariance (ARGUED). I tried the case V = 1 (no spatial action in the middle slice) by hand: with the crude frame bounds E abs(grad_h F)^2 <= beta^2 E abs(grad f)^2 and E abs(grad_h G)^2 <= (3/4) beta^2 abs(v)^2 the second term needs a Poincare constant of the frame marginal below 0.224, and the constant of Haar is 1/3. So this split fails at 51/50 even with V = 1.
5. **Recursion on the dimension (ARGUED; new here, and it fails).** Theorem G-BN can be applied to the bridge law along a spatial direction: layers of the slab, with the two Higgs frames kept as layer variables and the links of that direction integrated. The hypothesis is then a response constant of a two-dimensional layer with worst neighbours, and so on down to one link. With frames present the invariant functions of a layer include dressed single links, so the response is of order beta and not beta^4. First step from one link: a_0 = beta/sqrt 12 = 0.294, rate q_0 = 0.326, chain Poincare constant about (1/3)/(1 - q_0)^2 = 0.73, next response at most about beta (0.73 x 0.55)^(1/2) = 0.65 > 1/2. The recursion does not close at 51/50.
6. **Polymer expansion of k(x, w).** CITED row 2014 (13)-(16): fails for beta >= 1011/1000 with absolute activities. Reason in one line (ARGUED): the hopping parameter is r = I_2/I_1 = 0.245 and the connective constant of Z^3 is above 106/25 (row 2016 item (3)), so r mu > 1.
7. **Bounded likelihood ratio (Form 2; ARGUED).** k(x, w)/k(x, w') <= e^(2 beta n) when w, w' differ on n links. This gives nubar_xy(A) <= e^(4 beta n) lambda(A given the exterior) for an event A on n links, uniformly in the ends. The factor is e^16 for one plaquette. It controls only events that are very rare under Haar measure. It gives no bound of order one.
8. **Continuity in beta (ARGUED).** (a) uniform at beta gives four-dimensional clustering in every periodic Gibbs limit (row 2009 (2)), and by isotropy in the spatial directions. It does not give the spatial mixing of the bridge law at worst pinned ends, which is what a bound for d a/d beta needs. So I found no open-closed argument in beta.

**What is common (ARGUED).** Every method above takes a worst case over the middle slice somewhere. By (2.2), (a) needs two statements for the three-dimensional gauge law with two integrated Higgs fields, uniformly in the two backgrounds: a lower bound for its invariant gap and an upper bound for the Fisher information of an end. Both are statements of typical disorder of the middle slice. The best worst-case tools on file reach 0.29 to 0.49 on comparable laws (four to six plaquettes on a link). The target coupling is a factor 2 above that. The numerical room (a factor of about 3000 in I/gamma) does not help a method that returns a negative gap.

## 5. Two remarks for the lead (GUIDE and ARGUED; no proof weight)

**5.1 The scans are below the proved leading term.** Row 2009 (8): abar_G = beta^4/128 + O_Lambda(beta^5) at fixed torus with periods at least 6, from the plaquette response at the end of its (11). At 51/50 the leading term gives (2 abar_G)^2 = 16 r^8, about 2.1e-4, independent of the volume. The scans of rows 2008, 2010, 2012 report 7e-5 on 4^3, falling to 1.3e-6 on 10^3. Their winner on 4^3 is the winding sum. Its value has a closed form in the noise kernel without spatial action: f = sum of the P real winding loops of length l, end x^alpha of row 2009 (13) at alpha = pi/2, v = (l/P)^(1/2) d_alpha: response r^l (l P)^(1/2), energy (3/4) l P, ratio (2/sqrt 3) r^l, so (2a)^2 = (16/3) r^(2l) = 6.9e-5 at l = 4 and r = 0.2447. This equals the scan number on 4^3. So the scans found the winding response and did not find the plaquette response of the staggered end of (11), which is larger by a factor 3 on 4^3 and by orders of magnitude on 10^3. The margin at 51/50 stays large (about 5e3 in the square). But "falls with volume" is not the expected behaviour of the supremum at this coupling: it should level at about 2e-4.

**5.2 A twin where (a) holds at every coupling (ARGUED; the boundary conditions of the last step are not written out).** One-dimensional slice (a ring; no spatial action), continuous-time form near a wall: the class variable theta > 0 with kernel q(alpha, theta) = g(theta - alpha) - g(theta + alpha), g the centred Gaussian density of variance tau; bridge law proportional to q(alpha, .) q(alpha', .). Then log q = const - (theta^2 + alpha^2)/(2 tau) + log sinh(alpha theta/tau), and with z = alpha theta/tau:

    0 <= d_alpha d_theta log q = (1/tau) (coth z - z/sinh^2 z) <= 1/tau <= - d_theta^2 log q.

(The upper bound is (1 - e^(-2z))/2 <= z.) So U'' >= 2 d_theta s for U = - log of the bridge density and s the score. In one dimension d_theta (-L)^(-1) = (-L + U'')^(-1) d_theta, and by the Feynman-Kac formula 0 <= (-L + U'')^(-1) m <= 1/2 whenever 0 <= m <= U''/2. Hence a(alpha, alpha') <= 1/2 for all tau, with a -> 1/2 as tau -> 0 in the bulk. A floating-point table (`ym4d-gbnf/twin_halfline_guide.py`, one second, no lock needed) agrees: values from 0.010 to 0.500, none above. So the winding sector of a flat direction alone does not push the constant above 1/2; it only brings it to 1/2 from below at weak coupling. The value 1.047 at 3.00 on 4^3 (row 2010) therefore needs the transverse structure. This twin is a pointwise-curvature argument and gives no method for 51/50.

## 6. Summary

| Statement | Label |
|---|---|
| Hypothesis (a) of Theorem G-BN at one beta_1 > 1011/1000, uniformly in the torus | **NOT PROVED, NOT REFUTED. OPEN** |
| Form 1: a(x, y) is a dual norm of the end score; two-sided bound (2.2), Var(s_v)/norm(grad s_v) <= a_v <= (Var(s_v)/gamma)^(1/2) | PROVED (author only) |
| Form 2: the bridge law is the conditional law of a slice with the periodic Wilson law, given two noisy copies in independent Haar gauges | PROVED (author only); one-end form is row 2009 Section 3 |
| Form 3: Var(s_v) is the Fisher information of the end orbit; second moment = two-replica frame correlation (2.3) | PROVED (author only) |
| Proposition BASE: a(x, y) <= beta/(2 - 20 beta) < 1/2 for beta < 1/11, all tori, all ends | PROVED with one CITED theorem (Bakry-Emery); moves nothing |
| Eight attacks at 51/50 and the number at which each stops (Section 4) | ARGUED counts; items 1 and 6 cite proved obstructions of row 2014 |
| Recursion on the dimension through Theorem G-BN along a spatial direction | ARGUED: does not close at 51/50 (0.65 > 1/2 at the first step) |
| The scans' maxima are the winding response (16/3) r^(2l); the plaquette response 16 r^8 of row 2009 (8), (11) is larger and volume-independent | ARGUED (closed form without spatial action; GUIDE numbers) |
| Half-line twin: a <= 1/2 at every coupling | ARGUED, floating-point table agrees |
| (M-1r), lower band endpoint | unchanged: 0.4838 (row 2016 claims 0.4920, not checked) |

What a proof of (a) at 51/50 must supply, by (2.2): a lower bound gamma_0 for the invariant gap of the bridge law and an upper bound I_0 for the Fisher information of an end, uniform in the torus and in both ends, with I_0 < gamma_0/4. The expected values are gamma about 10 and I about 1e-3. Any method that reads a worst case over the middle slice fails above 4 G_3 (row 2002; Section 1) or far below it (Section 4). The missing tool is a typical-disorder estimate for the middle slice that is uniform in the two ends. Form 2 states it for one fixed law: the periodic three-dimensional Wilson law at 51/50, observed twice through the link noise. I did not find a way to use the translation invariance and reflection positivity of that law at a worst observation.

Suggested next steps (lead's choice): (i) a cross-provider check of Section 2 and Section 3 is cheap but moves nothing; (ii) the scans of rows 2010 and 2012 should add the staggered end of row 2009 (11) with the plaquette test, to confirm the level 16 r^8 (Section 5.1); (iii) the finite-condition tool of row 2015 should be stated for the pair (gamma, I) of (2.2), because the room there is a factor of about 3000 and a lossy but positive certificate is enough.

## 7. Computation, Lean, log

No proof step in this note is a computation. `ym4d-gbnf/twin_halfline_guide.py` is a floating-point GUIDE for the ARGUED remark 5.2 (run time one second; memory free 62 percent at the start; no numeric lock, the run is under one minute). No Lean file: Proposition BASE has no arithmetic beyond beta/(2 - 20 beta) < 1/2 for beta < 1/11. No Monte Carlo. No subagent. Files written: this file and the one script.

Credit: Theorem G-BN is row 2005 (check 2007). The frame law, the noise kernel, (1), (2), (8), (11)-(15) are row 2009 (check 2013). The curvature and polymer obstructions are row 2014. The scans are rows 2008, 2010, 2012. The single-link constants are rows 785 and 814. The connective-constant bound and 4 G_3 are row 2016. The one-link convolution and the transfer operator are those of Ethan Sussman and Levent Alpoge (with Claude and Codex), on Balaban's method. The curvature criterion is Bakry and Emery.

Log (UTC, from `date -u`): 12:10Z start and claim lines; 12:26Z Sections 1 and 2; 12:29Z Sections 3 to 5; 12:30Z Sections 6 and 7, end.

RESULT: Hypothesis (a) of Theorem G-BN at a beta_1 > 1011/1000 is NOT PROVED and NOT REFUTED; no band endpoint moved. PROVED (author only): three exact forms of the bridge constant (dual norm with the two-sided bound Var(s)/norm(grad s) <= a <= (I/gamma)^(1/2); the bridge law as a posterior of the periodic three-dimensional Wilson law given two gauge-scrambled noisy copies; the score variance as a Fisher information and a two-replica frame correlation), and a volume-uniform base range a <= beta/(2 - 20 beta) < 1/2 for beta < 1/11 (Bakry-Emery cited), which is below the known endpoint. ARGUED: eight attacks at 51/50 each stop between 1/11 and 0.49 or at a proved obstruction of row 2014, including a new recursion on the dimension that fails at its first step; the numerical scans found the winding response (16/3) r^(2l) and missed the larger, volume-independent plaquette response 16 r^8 of row 2009; a one-dimensional twin has a <= 1/2 at every coupling. OPEN: a lower bound for the invariant gap and an upper bound for the end Fisher information of the bridge law, uniform in the torus and the ends, with ratio below 1/4 (expected ratio about 7e-5 at 51/50); (M-1r); the band endpoint.
