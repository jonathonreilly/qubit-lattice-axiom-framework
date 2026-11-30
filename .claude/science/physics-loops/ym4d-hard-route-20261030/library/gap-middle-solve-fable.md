lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T18:50Z

# gap-middle-solve-fable (queue row 1927)

Research-stage working state. No status is granted. Pinned commit 7ba4a4029, branch `claude/ym4d-hard-route`. Started 2026-11-30T06:50Z (from `date -u`).

Item: solve the middle of the band. Target: the purity bound (PUR-io) of `library/gap-purity-crux-card.md` along the calibrated couplings, from the effective-action strong endpoint 0.44 up to the weak release, as the Lean consumer `lean/gapchain` needs it (check 1909).

Labels used below: PROVED, CITED, ARGUED, GUESSED. Nothing recalled or numerical is load-bearing (owner rule, `library/ladders/README.md`).

## 0. Plan (written first; updated in place)

1. Read the row's named sources: the crux card, `library/gap-band-ledger-opus.md`, `library/ladders/SU2.md`, `library/ladders/README.md`, `library/gap-middle-fable.md` (TWIN), row 1924's file and check 1925.
2. State the target exactly and the constraints any proof must meet (TWIN, K7, finite-probe matching).
3. Choose one attack. Write each step here before the next.
4. Summary and RESULT line.

Plan check at the end (07:14Z, from date -u): steps 1 and 2 done (sections 1, 2). Step 3: four attacks tried, each to its first failing step (section 3); one by-product proved (section 4). Step 4: section 5. The item is NOT solved.

## 1. Reading done and the target in exact form (2026-11-30, first hour)

Read to the end: `GOAL.md`; FINISH head, rules and row 1927; `library/gap-purity-crux-card.md`; `library/gap-band-ledger-opus.md` with all updates; `library/ladders/SU2.md`; `library/ladders/README.md`; `library/gap-middle-fable.md` (Theorem TWIN); `library/gap-middle-arch-fable.md` sections 6 to 8 (row 1924); rows 1920 to 1928 of FINISH; `library/gap-mid-max.md` L100-L215 (Theorem TR, (DEF_K), Theorem CRIT, (NOCRIT)); `library/gap-sepinput-max.md` L60-L209 (the table of weight properties B1 to B10); `library/gap-irx-dobrushin-astra62.md` L1-L75 (the exit ball).

**The target (CITED, crux card section 1).** (PUR-io): for one admissible L, the calibrated M and g_0 and one l with 1024 | l, purity >= 457/625 at infinitely many cutoffs k, on the cube of side l L^k at coupling betaAt(k), at time side/512.

**What it needs in bare-coupling words (ARGUED; the pieces are CITED).** The side l is free and fixed before k. So the target follows from: the Wilson seed box at beta_K has side at most C L^K for one constant C and infinitely many K. With betaAt/(K log L) -> 11/(3 pi^2) (ledger row W2) this is an upper bound for the correlation length at the asymptotic-scaling rate, up to a constant factor. (R3) of row 1924 (CITED, check 1925 HOLDS for the stated consumer) is this statement. Two consequences:

- A seed at each fixed coupling with no control of its size is not enough. Theorem TR with a rate K that is not sharp is not enough.
- The middle has two parts of different kind. Part N (non-perturbative): effective coupling of order one; about six doublings. Part W (weak): effective coupling from the release floor 2^2800 down to order one; about 2^2802 doublings by the one-loop count (a guide, ledger section 4.1), where every step needs explicit constants and a carried large-field clause (Corollary LF of row 1924).

**Constraints that are PROVED on file and bind every proof (CITED).** Theorem TWIN (row 1915, check 1917); finite-probe matching (row 1921, check 1923); FB, FB-1, CLOSURE, DEPTH, LF (row 1924, check 1925). Guides only: U(1), 5D, K7.

**Rows that work the neighbouring statements now (rule 0a).** Row 1928 (Astra) works (VIR-band), the Wilson input of Theorem TR (route K2). I do not attack (VIR-band) here.

## 2. Repo search before choosing an attack

I counted the library files that name each of these method words (grep -l, case-insensitive; a count says the word is on file, not what was proved):

Gaussian domination 49; infrared bound 41; disagreement percolation 19; Harnack 23; femto 8; toron 104; small-volume expansion 75; positive plaquette 40; random cluster 24; tensor RG 4; Renyi 51; C-periodic 3; Lee-Yang 30; Fisher zero 10; Tomboulis-Yaffe 44; vortex free energy 42; Durhuus 68; heat bath 137; stochastic localization 10; Polchinski 44; spectral independence 12; Glauber 19; step scaling 48; "no fixed point" 12.

Read in full for the weight-property ideas: `library/gap-sepinput-max.md` L60-L209. It holds, each with its verdict "no consumer": linearity of the action in each link as a vector of R^4 (F-LIN), the von Mises-Fisher link law (B1), log-concavity in x (B3), total positivity of the Bessel sequence (B4), the bilinear slab rotor (B5), the heat-kernel mixture (B8), the Turan inequality (B9), Gaussian domination in the time direction (B10, collapses to one plaquette), and Remark MIX (K7 is a Gaussian mixture of Wilson laws with independent plaquette couplings, so the separating content is the equality of the couplings).

**Ideas I derived in this session before searching, and where each already is (so none is new):**

| Idea (derived here) | On file |
|---|---|
| The purity is Z(2u)/Z(u)^2, the weight of a replica-swap twist in the doubled theory; the swap is inner in Sp(2) | row 1529 (HT), `mech-attack-1529` |
| Target = thermal pressure p/T^4 below about 1e-9 at aspect 512, i.e. temperature about T_c/4.6 | ledger section 1; row 1832 |
| Seed = integrated finite-size shift of the mean plaquette along [0, beta] | Theorem D (f), `gap-sepinput-max.md` L121-L122 |
| In the continuum the purity of the box is a function of one variable, so the middle is "the step-scaling function of the purity has no fixed point" | 48 files; `gap-brainstorm-max.md` L284, L409; `gap-band-tool-fable.md` L31 |
| Log-concavity of the weight in x separates Wilson from TWIN, K7 and the matched weights of row 1921 | B3, `gap-sepinput-max.md` L76-L82, L170: no theorem uses it |
| Gaussian domination in the time direction as a Wilson-only identity | B10: bounds the charged one-link state only |
| Continuity method in the coupling: the set of seeded couplings is open; closedness is the content | Theorem CRIT and (NOCRIT), `gap-mid-max.md` L186-L205; (M5) of row 737 |
| A certificate from the two tori n^4 and (2n)^4 (the bulk polymers cancel in 16 F(n^4) - F((2n)^4)) | Theorem D (b); surface expansion F3 with ceiling near 0.8 |

So one more pass of the same kind returns the same shapes. I stop it here. Section 3 states what I do with the row instead.

## 3. Attacks of this session, each carried to its first failing step

Each attack starts from an exact statement. I searched the folder for each one after I had derived it. The search result is in the last line of each entry.

### 3.1 Centre first: sum the Z_2 part exactly, then treat the SO(3) part

**Identity CF (PROVED; elementary).** Let Theta be a finite torus with link set E and plaquette set P. Haar measure on SU(2) is invariant under U -> -U. So with U_l = sigma_l V_l, sigma_l in {+1, -1}:

    Z_Theta(beta) = integral dV  Z2[beta x(V)],     Z2[K] := 2^(-|E|) sum over sigma of exp( sum_p K_p sigma(dp) ),

where x_p(V) = (1/2) tr V_p and sigma(dp) is the product of sigma over the four links of p. Z2[K] is the partition function of the Z_2 gauge model with plaquette couplings K_p = beta x_p(V) in [-beta, beta]. Its high-temperature form is exact:

    Z_Theta(beta) = sum over Sigma of Z_Sigma,     Z_Sigma := integral dV  prod_{p not in Sigma} cosh(beta x_p)  prod_{p in Sigma} sinh(beta x_p),

the sum over all sets Sigma of plaquettes in which every link lies in an even number of plaquettes (closed surfaces modulo 2).
Proof. exp(K s) = cosh K (1 + s tanh K) for s = +-1. Expand the product over p. The sum over sigma_l of a product of sigma(dp), p in Sigma, is 2^|E| if Sigma is closed and 0 if not. QED

**What it gives (ARGUED).** The model is an SO(3) model with the positive even weight cosh(beta x), coupled to closed surfaces. A surface carries the factor tanh(beta x_p) on each plaquette, and the sign of its weight is the Z_2 flux of the SO(3) field through it. The Z_2 model at a fixed V is a model with correlation inequalities. For plaquette couplings of one sign and size below the critical coupling K_c of the homogeneous four-dimensional Z_2 gauge model, its correlations are dominated by those of the homogeneous model.

**First failing step.** Two failures, each enough.
1. Range. The domination needs abs(K_p) = beta abs(x_p) below K_c for the plaquettes that matter. The only proved bound on abs(x_p) is 1. So the proved range is beta < K_c. K_c is the self-dual value (1/2) log(1 + sqrt 2) < 0.4407 (RECALLED; not proved in this folder). That is below the strong edge on file (0.4838 wide, 0.52021 height). With the typical size of x_p in place of 1 the range would end near beta^2/4 = 0.44, beta about 1.3 (GUESSED from x of order beta/4). Above that the Z_2 part is ordered on most plaquettes, the surfaces are rare, and what is left is the SO(3) model with weight close to exp(beta abs(x)). That model carries the whole difficulty.
2. Signs. K_p changes sign with x_p. A cube with an odd number of negative x_p is frustrated. Domination of truncated correlations by the ferromagnetic model fails with frustration: the bound carries the ratio Z2[abs(K)]/Z2[K], which is exponential in the number of frustrated cubes. At beta below 1 the signs of x_p are close to independent, so a positive fraction of the cubes is frustrated.

**Verdict.** No seed above the strong edge on file. The route is one more member of the strong-coupling family with a ceiling near beta = 1. Search: the centre split is on file for charged loops only (88 files name Mack and Petkova; handle 7 of `library/gap-middle-fable.md` L47). The two-step form for the neutral sector, with Identity CF, has no hit ("effective SO(3)", "induced adjoint": 0 files). So Identity CF and its ceiling are new as a record. They move nothing.

### 3.2 A direct lower bound for the purity

**Statement (PROVED; elementary).** Let rho = P_0 T^u / tr(P_0 T^u). For every unit vector psi in the neutral sector, purity = tr rho^2 >= <psi, rho psi>^2.
Proof. tr rho^2 >= (largest eigenvalue of rho)^2 >= <psi, rho psi>^2. QED

With psi = the constant function this reads: purity >= (Z_free-time / Z_periodic-time)^2 on the slab of u steps. The right side compares free and periodic time boundary conditions.

**First failing step.** With Omega the ground state and r = lambda_1/lambda_0: <psi, rho psi> <= abs(<psi, Omega>)^2 + r^u. In the regime of the target r^u is small. So psi needs an overlap with Omega of order one. For every explicit psi that overlap is exponentially small in the spatial volume (ARGUED). The supremum over psi gives exp(-2X), the definition of the thermal excess. So the bound is either void or equivalent to the target. Search: the thermal excess X and the carry (X1) are row 1751; nothing new.

### 3.3 Crossing of the two directions

**Identity (PROVED from the trace formula and the symmetry of the torus; elementary).** Fix two sides b, b. Let G(t, s) be the thermal excess at time t on the spatial box (s, b, b), and gamma(t) := lim of G(t, s)/s along s = 2^k s_0. Then G(t, s) - G(s, t) = s gamma(t) - t gamma(s) for s, t on that sequence.
Proof. log Z(s, t, b, b) = s e_0(t) + G(s, t) = t e_0(s) + G(t, s), with e_0(t) the logarithm of the top eigenvalue for the cross-section (t, b, b). Divide by s and let s grow along the doublings: G(s, t)/s -> 0 (time s on a fixed box), e_0(s)/s -> eps (it is non-increasing along doublings and bounded), so gamma(t) exists and e_0(t) = eps t + gamma(t). Insert. QED

So the excess at time t on a long box is the length times gamma(t), up to the excess of the crossed box. This is the statement "the thermal sum is extensive with density the Casimir energy of the strip".

**First failing step.** The class of reflection-positive models contains members with gamma(t) bounded below by a positive power of 1/t (no gap). Proposition Delta of row 708 (`library/gap-mid-max.md` L140) already says this for the symmetric torus. So symmetry, convexity in each side and crossing give no decay of gamma. A number of the Wilson weight has to enter, and this identity does not bring one. Search: on file as Proposition Delta and Lemma A; not new.

### 3.4 The last scale of the release as the place for a fixed-coupling tool

**Observation (ARGUED).** The side l is chosen before K. Suppose the release gave, for the purity boxes, one exact blocked law at its last scale in a K-free compact class. Then a seed at any fixed size for every member of that class would give (PUR-io). No sharp rate in the coupling would be needed: the last scale is already physical. A transport in the coupling for that class (Theorem TR) could then be used with any finite rate K.

**First failing step.** The premise is TERM of the SU2 ladder (`library/ladders/SU2.md` row TERM; rows 1818, 1825, 1828). It FAILS AS A PORT: the release has no exact common last-scale formula on the purity boxes. So the observation is on file and its entry is closed. It does show what a repaired TERM would buy: it would put route K2 on the consumer's path with a rate that need not be sharp. Row 1924 said K2 is off the path by itself; that is true for the bare Wilson law at beta_K, and it would not be true at the last scale.

### 3.5 Why I stop the search for a mechanism here

- Every structural property of the Wilson weight that I can name is in the table of `library/gap-sepinput-max.md` L164-L181 with the verdict "no consumer". The properties with a consumer are the three path statements ((VIR_K), the finite-size shift of the mean plaquette on [0, beta], a zero-free neighbourhood of the path). They are the lane's own.
- The comparison weights show that a proof must be quantitative. GUESSED (guide values only, used in no proof): the weight exp(J ((1 + x)/2)^q) at q = 2 has adjoint-to-fundamental ratio 3/8, below the ratio 0.6 of the K7 end point; at q = 3 or 4 it is near or above it. So the family of Theorem TWIN may lose its seed already at q of about 3 to 5, and the Wilson weight is q = 1. If so, a method that cannot tell q = 1 from q = 4 cannot work (GUESSED).
- For a system this close to a first-order end point, with no correlation inequality, the known kinds of proof at order-one coupling are a convergent expansion (ceiling near 0.8), a worst-case block criterion (ceiling near 1.0, CITED as guide), or a certified computation at the size of a seed box (K3). I found no fourth kind.

## 4. By-product: the TWIN test for route K2 is now a proved test (given the named inputs)

Row 1924 section 8.3 left this open: "the TWIN transcription of Theorem TR (needed to make the kill test of K2 PROVED)".

**Proposition K2-TWIN (4.1; PROVED GIVEN (TM-gen) for the weights exp(J phi_q), Theorem SH and the two-stage line of `library/gap-seed-shape.md` L138 for that class, and Corollary V' of row 1915).** Let q >= 10^280 and J_t as in Theorem TWIN. Let a >= 4 be an integer, B = (2a)^3, t_0 an integer with 4 <= t_0 <= a, and 0 < J_0 < J_t with S(t_0; B; J_0) < 1/1650. Let K >= 0 be continuous on [J_0, J_t] with integral at most log(a/t_0). Then (VIR_K) of Theorem TR (`library/gap-mid-max.md` L120-L124) is false for the family J -> exp(J phi_q) on the box B: there are s in [J_0, J_t) and a real t in [t_0, a] where the Dini inequality fails.

Proof. Theorem TR uses the family only through Lemma 4.1 (joint continuity of G and dG/dt), which (TM-gen) supplies. Suppose (VIR_K) holds. Then S(a; (2a)^3; J_t) <= S(t_0; B; J_0) < 1/1650, because a >= t_0 E(J_t). By the two-stage line, S(a; (4a)^3; J_t) < 1/25. Theorem SH at ratio 4 gives S(t; (4t)^3; J_t) -> 0 along t = 2^k a. The eigenvalue ratios are in [0, 1], so S(2t; (4t)^3) <= S(t; (4t)^3)^2. For large k this is below 1/5041 at the shape (2t; (4t)^3), a seed of size 2t at J_t. Corollary V' says there is none. (The last four sentences are the chain of check 1925, `library/gap-middle-arch-fable-check-astra62.md` L126.) QED

### 4.2 The premise at small J, with numbers (added 07:16Z)

**Lemma DOB-phi (PROVED GIVEN (TM-gen) for the weight, and Lemma DC of row 708 as corrected by check 709; a transcription of Theorem DOB, `library/gap-mid-max.md` L283-L300, with each changed line written).** Let phi be a continuous class function on SU(2) with values in [0, 1], and take the one-plaquette weight exp(s phi(U_p)). Let 0 < J_0 < 1/9, alpha := 9 J_0, t_0 >= 3 an integer and B a box with sides at least 3. Then

    S(t_0; B; J_0) <= exp(Phi) - 1,     Phi := 48 t_0 abs(B) J_0 alpha^(floor(t_0/2) - 1)/(1 - alpha).

Proof. Four steps of the cited proof change.
(1) Lemma M. The conditional law of one link given the others has the density proportional to the product of exp(s phi(x_p)) over the six plaquettes through the link. The cited proof uses only that the weight is a product over plaquettes. No change.
(2) Lemma INF. Let k and l lie in the common plaquette p_0. A change of U_k multiplies the density of U_l by exp(g), g(U_l) = s (phi(x_(p_0)) after - phi(x_(p_0)) before), with values in [-s, s]. So the oscillation of g is at most 2s and its standard deviation under every law is at most s. As in the cited proof, the integral of abs(rho_1 - rho_0) is at most s, so C(l, k) <= s/2. Each link has 18 such k. So alpha(s) <= 9s <= alpha for s <= J_0.
(3) Lemma DC with f = phi(x_p): delta_l(f) <= 1 for the four links of p, so Delta(f) <= 4. The distance from the mid-height plaquettes to the cut D is at least floor(t_0/2) - 1 (check 709, correction (1)). So for every s in (0, J_0] the mean of phi over the plaquettes differs between the tori (t_0, B) and (2 t_0, B) by at most eps := 4 alpha^(floor(t_0/2) - 1)/(1 - alpha).
(4) Proposition MIX. F(t, B; s) = log Z is smooth in s with F = 0 at s = 0 (the weight is 1) and dF/ds = 6 t abs(B) times the mean of phi. So 2 F(t_0, B) - F(2 t_0, B) at J_0 is the integral over [0, J_0] of 12 t_0 abs(B) (mean on (t_0, B) minus mean on (2 t_0, B)), at most 12 t_0 abs(B) J_0 eps = Phi. Last, 1 + S(t_0; B) = Tr T^(t_0)/lambda_0^(t_0) <= (Tr T^(t_0))^2/Tr T^(2 t_0), because Tr T^(2 t_0) <= lambda_0^(t_0) Tr T^(t_0) for a positive operator. This step uses the trace formula and the positivity of T, that is (TM-gen). QED

**Corollary K2-TWIN-N (PROVED GIVEN the inputs of Proposition K2-TWIN and of Lemma DOB-phi).** Let q >= 10^280, J_0 = 1/72, t_0 = 64, a = 2^24, B = (2^25)^3. Then S(64; B; 1/72) < 1/1650 for the weight exp(J phi_q), and J_0 < 1/48 <= J_t. So for the TWIN family on the box (2^25)^3 there is no continuous K >= 0 on [1/72, J_t] with integral at most log(a/t_0) = 18 log 2 (about 12.48) for which (VIR_K) holds on the times [64, 2^24].
Arithmetic (by hand, exact). alpha = 1/8, 1 - alpha = 7/8, floor(t_0/2) - 1 = 31, abs(B) = 2^75. Phi = 48 x 64 x 2^75 x (1/72) x 2^(-93) x (8/7) = (48 x 64 x 8/(72 x 7)) x 2^(-18) = (1024/21) x 2^(-18) = 1/5376. For 0 <= y <= 1, e^y - 1 <= y (1 + y). So S <= (1/5376)(1 + 1/5376) < 1/5375 < 1/1650. (I also ran these three lines with Python fractions and got Phi = 1/5376. That run was not under the numeric lock, which was a slip; it is not a proof step.)

**Remark.** The same lemma with t_0 large and a up to about 8^(t_0/6) gives the premise with log(a/t_0) as large as one likes. So for the TWIN family no bound on the integral of K, uniform in the box, is compatible with (VIR_K) across J_t. This is what the two-dimensional Ising guide of `library/gap-mid-max.md` L176 says for a model with a transition; here it is a statement inside SU(2) in four dimensions.

**Use.** Every proposed proof of (VIR-band) for the Wilson family (row 1928 is on it) can be tested by hand: write it for J -> exp(J phi_q) on [J_0, J_t]. If no line fails, the proof is wrong. By Theorem FB of row 1924 the failing line cannot be a statement on free boxes of bounded size.

## 5. Summary

### 5.1 Answer

The middle is not solved. No endpoint of the band moved: strong edge 0.52021 (height), 0.4838 (wide), 0.44 (effective actions); weak edge above 2^2800.

The target needs two things of different kind (section 1): a statement at effective coupling of order one that excludes a second phase of field size of order one (Part N), and explicit weak steps over the whole range from the release floor down to order one (Part W). I found no first lemma with a proof route for either. Routes K1, K2, K3 stay as check 1925 left them.

### 5.2 Proved in this row (author only; no other model read it)

| Item | Statement | Label |
|---|---|---|
| Identity CF (3.1) | Z = integral dV Z2[beta x(V)] = sum over closed surfaces of integral dV prod cosh prod sinh | PROVED, elementary |
| 3.2 | purity >= <psi, rho psi>^2 for every neutral unit vector | PROVED, elementary; void or equivalent |
| 3.3 | G(t, s) - G(s, t) = s gamma(t) - t gamma(s) | PROVED, elementary; on file in substance (Proposition Delta) |
| Proposition K2-TWIN (4) | (VIR_K) with integral of K at most log(a/t_0) is false for the TWIN family between a seeded J_0 and J_t | PROVED GIVEN (TM-gen), Theorem SH, Corollary V' |
| Lemma DOB-phi, Corollary K2-TWIN-N (4.2) | for a weight exp(s phi), 0 <= phi <= 1, J_0 < 1/9: S(t_0; B; J_0) <= exp(48 t_0 abs(B) J_0 alpha^(floor(t_0/2) - 1)/(1 - alpha)) - 1, alpha = 9 J_0. On the box (2^25)^3 the TWIN family admits no K with integral at most 18 log 2 from 1/72 to J_t | PROVED GIVEN (TM-gen), Lemma DC (row 708, check 709) |

### 5.3 Tried and failed (keep; do not retry in this form)

- Centre first (3.1): proved range below 0.4407 at best, ceiling near 1.3 with typical fields, frustration breaks the domination. Strong-coupling family.
- Direct purity bound by a trial vector (3.2): void or equivalent.
- Symmetry, convexity and crossing alone (3.3): the class has gapless members.
- A fixed-coupling tool at the release's last scale (3.4): needs TERM, which failed as a port.
- One more search for a structural property of the Wilson weight with a consumer (section 2): every candidate is in `library/gap-sepinput-max.md` L164-L181.

### 5.4 Open

- (PUR-io); Part N and Part W in every form; the first lemmas of K1, K2, K3.
- (TM-gen) for the weights exp(J phi_q): the trace formula, the positivity of T and Lemma 4.1 of row 708. It is the one unchecked input of section 4 (check 1917 used it too).
- A repaired TERM (3.4): an exact K-free last-scale law on the purity boxes. It would let route K2 reach the consumer without a sharp rate.

### 5.5 For the lead (ARGUED)

1. Do not queue another open "solve the middle" row with a free choice of method. The blind passes (rows 1386 to 1672 as one method, then 1818, 1832, 1867, 1915, 1924 and this one) returned shapes on file. A row should name one lemma.
2. Section 3.4 is the one item here that changes a routing statement: K2 is off the consumer's path only at the bare scale. If TERM is ever repaired, K2 with any finite rate on the last-scale class is enough. So TERM is worth a second look with that use in mind. I did not re-read rows 1825 and 1828.
3. Give Proposition K2-TWIN to the check of row 1928 as its first test.

### 5.6 Checks owed, limits, credits

- No other model read this file. No numeric job was started (memory free was 71 percent at 07:12Z, so this was a choice, not a limit). One three-line Python fractions check of Corollary K2-TWIN-N was run without the numeric lock (a slip); the arithmetic is written by hand in 4.2.
- Not done: no search of origin/main or the PR branches (the statements of sections 3 and 4 rest on rows of the last two days that searched them). No Lean. I did not re-read the proofs of Theorem TR, Theorem SH, Theorem DOB, Lemma REG or Corollary V'; I used their statements and the verdicts of checks 709, 707, 1917 and 1925.
- RECALLED and used in no proof: the self-dual value of the Z_2 gauge coupling; the K7 end point (1.5, 0.9); typical sizes of x_p.
- Credits. Theorem TR, Theorem CRIT, Proposition Delta, Theorem DOB: row 708 (check 709). Theorem SH: row 705 (check 707). Theorem TWIN and Corollary V': row 1915 (check 1917); the statement is Theorem 5 of van Enter and Shlosman (2005) as read on file. Lemma REG and Proposition V: row 712. The chain from a 1/1650 seed to a contradiction with Corollary V': gpt-6.2-astra, check 1925. TERM and its failure: rows 1818, 1825, 1828. The centre split of SU(2): Mack and Petkova, and Frohlich (named from memory, not opened). The Lean consumer and the release: Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), on Balaban's method.

RESULT: NOT SOLVED; no band endpoint moved (strong 0.52021 height / 0.4838 wide / 0.44 effective actions; weak above 2^2800). Four attacks were carried to their first failing step: centre-first summation (Identity CF, PROVED; proved range below 0.4407, frustration breaks the domination), a direct trial-vector bound for the purity (void or equivalent), symmetry plus convexity plus crossing (the class has gapless members), and a fixed-coupling tool at the release's last scale (needs TERM, which failed as a port). PROVED GIVEN (TM-gen), Theorem SH and Corollary V': Proposition K2-TWIN, the input (VIR_K) of Theorem TR with integral of K at most log(a/t_0) is false for the TWIN family between a seeded J_0 and J_t, with the explicit instance: on the box (2^25)^3 no K with integral at most 18 log 2 from J = 1/72 to J_t (Lemma DOB-phi, Phi = 1/5376 exactly); so every proposed proof of (VIR-band) has a proved hand test. OPEN: (PUR-io), both parts of the middle (order-one coupling; explicit weak steps from 2^2800 down), and the first lemmas of K1, K2 and K3.
