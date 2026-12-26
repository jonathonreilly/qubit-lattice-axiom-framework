# Check of PLAN (row 2498), FINISH row 2499

Status: complete, 2026-12-18. Parts 1-5 below; the RESULT line is last.

## Checker and sources

Checker: Claude Opus 5.5 (fresh agent, laptop), FINISH row 2499. Not the author of PLAN (row 2498 author: gpt-6.3-astra max).
Pins read: LANE tip 4ef74c7d9 (PLAN written against 5a3a0e2ec; the only later lane commits touch ym4d-plan-2498/ logs and FINISH rows 2498-2499).
BUILD SHA-256 verified: 0632697f3404976c0d5ceb8c90bfcf9053f34d29fe43932c33266d7ef00d846d (matches PLAN line 46).
Read in full: BRIEF.txt; PLAN (library/next-plan-astra63.md, 510 lines); committee-Y/BRIEF-2498.txt; FINISH rules 12-14 (lines 69-71);
FINISH rows 2337, 2340, 2480, 2487-2499; library/cmteq-owner-decisions-neon.md Q5 (gate text); r8 contract lines 1-229;
library/check-november-pressure-carbon.md (row 2480, all 376 lines); ym4d-plan-2498/Arithmetic.lean.
BUILD read at: sections 67 (8408-8427), 77-80 (8896-9047), 137, 161 (13818-13847), 237-238 (17281-17349), 248 (17753-17773),
256 (18212-18275), 418 (26658-26700), 535 (31612-31656), 559 (32647-32676), 575 (33573-33630), 590-592 (34428-34535),
993 (52497-52532), 1004-1005 (53085-53199), 1050-1054 (54948-55161).

Labels. PROVED = complete written proof (mine unless attributed). CHECKED = I checked a written proof line by line.
ARGUED, GUESSED, CITED (file:line) as in the brief. "HOLDS / FAILS / OPEN" are my verdicts at the stated scope.
A finite example or float is a guide only. Lean results are in Part 4.

## Part 1. The pressure argument (PLAN lines 44-78)

### 1.1 Common limits, normalization, factor 1/8

Objects. For the matched family (BUILD:8412-8425, selection Lemma 198), mesh d_N, coupling beta_N, spatial side n, period B,
f_N(L1,L2,L3,L4) = d_N^4/(L1 L2 L3 L4) * log Z (BUILD:9000-9003, unnormalized Wilson exponent, probability Haar).
T positive, ||T|| = lambda_1, G_B = log Tr (T/lambda_1)^B.

(i) Exact identity (PROVED here). log lambda_1 = lim_S S^-1 log Tr T^S, so
  G_B = (n^3 B/d_N^4) [ f_N(n,n,n,B) - f_N(n,n,n,inf) ]  and  (B/n)^3 G_B = (B/d_N)^4 [ f_N(n^3,B) - f_N(n^3,inf) ].
  The spatial volume cancels exactly. With B/d_N -> t this is t^4 times the excess log density.

(ii) Order of limits (PROVED here from CITED BUILD:9008 (541), 9032 (542), 9045 (543); all three are uniform in N and tuning period).
  Opening one spatial side from n to infinity at transverse lengths (n,n,B) lowers f by at most
  V^-1 log M(n; n,n,B) <= CQ (n^2 B/d_N^3)/(n^3 B/d_N^4) = CQ d_N/n  (by (541) and the second line of (542)).
  The same holds with B = infinity ((542) allows a limit in one coordinate). Hence, uniformly in N and B,
  | [f_N(n^3,B) - f_N(n^3,inf)] - [f_N(inf^3,B) - f_N(inf^3,inf)] | <= 6 C Q d_N/n = 6CQ/L.
  So t^4 times the excess density differs between "refine at fixed physical L, then L -> inf" and "open space at fixed mesh,
  then refine" (the definition of p_1 in section 256, BUILD:18212-18275) by at most 6CQ t^4/L, uniformly in the mesh.
  The two orders give the same Pi(t) on one extraction, whenever either limit exists; limsup and liminf agree after L -> inf.
  This is the "theorem justifying another order" that PLAN line 51 allows. Requires t, L >= Q (BUILD:9032).
  HOLDS. BUILD itself states the refine-first order at (3459) (BUILD:52505) and the open-first order in section 256;
  the bridge above is not written in BUILD near (3459); it is a two-line consequence of (541)-(543).

(iii) One extraction. The grid t_j = 2^j t_*, both members of each pair (B and 2B at the same N, so same coupling and same
  spatial side), and a countable set of L can be put on one diagonal subsequence. No other compatibility is needed for the counting.
  HOLDS.

(iv) Factor of the doubled time (PROVED here). (B/n)^3 G_2B = (1/8) (2B/n)^3 G_2B -> (1/8)(2t/L)^3 log Tr e^{-2tH_L} -> Pi(2t)/8.
  So C_j = lim (B/n)^3 D_B = 2P_j - P_{j+1}/8 with D_B = 2G_B - G_2B = 2 log Z_B - log Z_2B (bulk lambda_1 cancels exactly
  before any limit). HOLDS (PLAN line 53).

(v) Sandwich. mu_i = lambda_i/lambda_1 in [0,1], mu_1 = 1, so 0 <= G_2B <= G_B. Divide by the factors in (iv):
  0 <= P_{j+1}/8 <= P_j, hence P_j <= C_j <= 2 P_j.  HOLDS (PLAN line 55).
  Stronger, from CITED (1689) (BUILD:26667) with j = 0 and p_0 = 0: t^2 p_1(t) is nonincreasing for t > Q, so
  P_{j+1} <= 4 P_j and C_j >= (3/2) P_j. PLAN does not need this.

(vi) Scalar tests (PLAN line 64). Constant P = c gives C_j = 15c/8: A holds, B fails. p_1 = c/t^2 gives P_j = c t_j^2,
  C_j = (3/2) c t_j^2 -> inf: A fails, B holds. Both satisfy (1689) (t^2 p_1 = c'/t^2 decreasing, resp. constant).
  HOLDS, as statements about functions only. Lean: Part 4 (timeFactors').
  PLAN's GUIDE (guide.py, guide.log) reproduces the stated toy fractions; no proof role. I read both files; I did not rerun it.

(vii) Equivalent forms. C and P give the same A and the same B (factor-2 inclusions from (v)). PLAN claims no progress
  for this change of variables (line 66). Correct.

### 1.2 The counting implication: A and B on one extraction give the hypotheses of Theorem 1731 (PLAN lines 66-72)

Theorem 1731 as written (BUILD:55128-55136, CITED): there are alpha, tau, xi > 0 such that for every sufficiently large fixed h_0
there are eps, d > 0 with: if x >= s_0, Pi(2^x) <= eps, and for every h >= h_0 the set {s in [x-h,x] : F(s) >= tau G(h)} contains
no family of disjoint-interior intervals, each of length >= alpha log h, of total length >= xi h, then m_chi >= d 2^-x in every
supported simple-vacuum character of section 1003. F(s) = Pi(2^s) for s >= s_0, "set to zero below s_0 just in integrals"
(BUILD:53119). G(h) = (log(2+h)/loglog(e^e+h))^2, increasing at large h (BUILD:55121-55126).

Order of choices in PLAN, checked step by step (CHECKED by me):
 1. alpha, tau, xi from the theorem. delta from B: sup_{l<M} limsup_J rho_J([l,M]) <= 1 - delta. lambda with 0 < lambda < min(1, xi/2).
 2. A at tolerance lambda*delta/4 gives one M and arbitrarily large J with #{j<J: C_j > M} < lambda delta J/4 ("bad").
    A allows a different prefix sequence per tolerance; only one tolerance is used. HOLDS.
 3. h_0: large for the theorem, alpha log h >= 2, and tau G(h) > max(M, initial bound) for all h >= h_0. The initial bound
    sup_{[s_0,s_*]} F is finite by (1689): Pi(T) <= (T/u)^2 Pi(u) for Q < u <= T. G increases to infinity. HOLDS.
 4. eps, d from the theorem at this h_0. Then 0 < l < min(M, eps). HOLDS (no exchange of choices: eps is chosen after the past budget).
 5. B at (l, M): for all large J, #{j<J: C_j in [l,M]} <= (1 - delta/2) J. On the J of step 2 this holds eventually.
    Then #{C_j < l} >= J - (1-delta/2)J - lambda delta J/4 > delta J/4 (uses lambda < 1). HOLDS.
 6. Discarding (PLAN line 70). Discard j if some block [j-r, j), 1 <= r <= j, holds >= lambda r bad indices. Then
    #discarded <= #bad/lambda < delta J/4. The greedy right-to-left cover is correct (witness blocks disjoint, each removed
    run of r endpoints paid by >= lambda r bad indices). An amortized induction proves the same bound (Part 4, cover).
    So some j < J has C_j < l and survives. HOLDS. Lean: Part 4, cover and slack (general delta).
 7. x = s_* + j. Then x >= s_* >= s_0 and Pi(2^x) = P_j <= C_j < l < eps. HOLDS.
 8. Past test. Suppose for some h >= h_0 a forbidden family exists. Grid points s_* + i inside its intervals satisfy
    F >= tau G(h) > M, so P_i > M and C_i >= P_i > M: i is bad. tau G(h) > initial bound puts every such point above s_*
    (i >= 1); points below s_0 are excluded under either reading of the convention. Points lie in [x-h, x), so
    i in [j - floor(h), j) intersected with [0, j): a block [j-r, j) with r = min(j, floor(h)).
    Count: total length >= xi h; each interval has length l_k >= alpha log h >= 2.
    DEFECT (presentation only): PLAN takes the intervals "left-closed and right-open". If a family interval is open at its left
    end, its left end need not lie in the forbidden set, so the left-closed version can contain one grid point outside the set.
    Repair: count grid points in the open interiors. An open interval of length l >= 2 contains at least ceil(l) - 1 >= l/2
    unit-grid points; interiors of disjoint-interior intervals are disjoint. Same bound xi h/2 follows. This is why length >= 2
    (not >= 1) is needed. With the repair: >= xi h/2 bad indices in a block of length r <= h, while survival gives < lambda r
    <= lambda h < xi h/2. Contradiction, also for r = 0 (j = 0). HOLDS after the repair.
 9. Convention at s_0. If F is extended by zero only inside integrals, the theorem's set is undefined below s_0. The proof of
    Theorem 1731 applies the past test only to the intervals (3616) (BUILD:55138-55151), whose log times exceed s_0
    ("the log times i + log_2(beta_*/Y) exceed s_0"). So checking the past test on families inside [s_0, inf) suffices for the
    theorem's conclusion. HOLDS, as PLAN line 72 says. If the zero extension is read pointwise, the set is empty below s_0. HOLDS.
 10. Conclusion: m_chi >= d 2^{-x} in every supported simple-vacuum character, conditional on every premise of Theorem 1731.
    One x suffices. HOLDS as an implication.

Verdict 1.2: PROVED by PLAN in writing; CHECKED by me; HOLDS with the endpoint repair of step 8 (a defect of the proof text,
not of the statement). The implication is "A and B on one common extraction (the extraction on which Theorem 1731's
characters, fields and pressure live) imply the two pressure hypotheses of Theorem 1731". Nothing else of Theorem 1731
is supplied.

Independent cross-check of strength (PROVED here, not needed by PLAN): A and B give, for some delta' > 0, that for every l > 0
the upper density of {j : P_j < l} is at least delta'/4. With (1689) (Pi(t) <= 4 P_j on [t_j, 2 t_j]) this gives an upper
log-density bound for {Pi < 4l}. I record this only to show the two questions buy a *frequency* of low points, not a rate.

### 1.3 Theorem 1731: conclusion, checked scope (row 2480), unverified dependencies

Conclusion (BUILD:55134): m_chi >= d 2^-x in EVERY supported simple-vacuum character of section 1003. It is an all-phase
statement. Its hypothesis Pi(2^x) <= eps uses the full-trace pressure of (3459), so any supported phase with a positive
limiting thermal coefficient makes the hypothesis fail.

Row 2480 (FINISH:2588), pinned scope: Gemini 4 Carbon (gemini-4-carbon-high, one session) checked line by line Theorems 1658,
1662, 1729, 1731 and Corollaries 1663, 1730, 1732: HOLD, "conditionally on the upstream continuum/ANEC/mass-wave package
H1-H4, leading UV stress/anomaly inputs (1965)+(3126), Theorem 943, Theorem 961, Theorem 1375, (1689), (2195), (3035), and
sections 859-908". Its Task 2 (strict weakening of (H-Pi)) is Carbon checking its own committee's claim: not independent.
Task 3(b) is a negative selectivity finding: no premise of the stress-dispersion chain separates pure Yang-Mills from gapless
Banks-Zaks. First unproved step: (H-Pi) itself. Dependency levels (library/check-november-pressure-carbon.md:147-171, read in
full): H1 CITED and not replayed; H2 checked (row 2469) without the requested Lean replay; H3, H4 cited and proved in BUILD;
leading H5 anomaly (1965) checked (row 2472); sections 859-908 (ANEC, mass-wave) have no second check. The row records
"high" effort; the row does not say whether that is the model's top effort (relevant only if row 2480 is used as a test).

PLAN line 74 states this scope correctly in substance. Its list of preserved dependencies names (1689), (2195), (3035), H1-H4,
leading H5, ANEC and mass-wave; the pinned list above also names Theorems 943, 961, 1375 and (3126). PLAN's "including" covers
them, but the lead should carry the full pinned list. Row 2480 did not check PLAN's new implication (1.2); this row does.

Not in Theorem 1731, and still due for the Clay target (PLAN line 74 says so): existence of a supported character,
nontriviality, field identification (F), (S), uniqueness of the vacuum used, all groups.

### 1.4 Are A or B already known, blocked as an equivalent or stronger seed, or a change of object?

Known? On the lane record, no. BUILD marks limsup Pi < inf as unproved (BUILD:55159, "the upper pressure assumption in this
corollary is unproved"); row 2480's first unproved step is (H-Pi). What is on record is weaker: Pi(t) = O(t^2) from (1689), and
Pi(t) <= C Q t^3 from the eigenvalue count after (543) (BUILD:9047; my one-line integration). Neither bounds the frequency
of large values. No literature or novelty verdict is given (brief).

Equivalent or stronger seed? (a) Neither A nor B is on the G2 blocklist ((3.7)/L_low, (BI)/(BI-chi), H4/cylinder tail;
library/cmteq-owner-decisions-neon.md:67). No implication between A, B and SA's seed (34)/E(r) or October's inputs is on record
in either direction, so neither is a "known restatement". (b) A and B together imply (H-Pi) (1.2); (H-Pi) does not imply A or B
(a single x says nothing about frequencies). So A and B together form a STRONGER input than (H-Pi), not a weaker one; replacing
(H-Pi) by A and B is a reduction that rule 13(d) counts only if A and B are proved. PLAN claims no progress for it (line 66).
Correct. (c) A alone holds for radiation (constant Pi), so A alone is not of gap strength. B alone holds for Pi -> inf profiles.
(d) Comparator exposure under G2's clause "stronger than target in a comparator" (exact text, cmteq-owner-decisions-neon.md:67):
take a coexistence twin in which a gapped phase coexists with a radiative phase. The one-phase target (PLAN line 14, "One
qualifying phase per group suffices") can hold there, while the full-trace pressure tends to a positive constant, so B fails.
A does not fail there. The same exposure belongs to Theorem 1731's own hypothesis (all-phase conclusion), so B inherits it from
its consumer; it is not created by B. This is a comparator fact. Per the brief I do NOT infer from it that B is stronger than
the target on the SU(2) matched class; that comparison is OPEN (no case of that class is known in which the target holds and B
fails). PLAN does not mention this exposure. G2 has not met rule 14(b) (1.5 below), so it can at most defer B.

Change of object? A and B are statements about Pi of (3459) on the November matched family, the object of Theorem 1731. No
change relative to the consumer. They require one common extraction with Theorem 1731's characters and fields (PLAN lines 120,
146 and return rule 3 say so; a B on a disjoint witness does not combine: correct). Relative to the Phase Y crux (SA seed) and
October, this is a change of object, which PLAN states (line 14). Section 5 uses the bare homogeneous Wilson measure, then the
matched slope beta/log d_N -> 88/(24 pi^2) (BUILD:45680-45684, (2983), CITED) only to place (A3) in range: no change of object.

### 1.5 Status of the gates and rule texts that PLAN's dispatch relies on

Gates G1'/G2/G3 and the row 2340 pause/triggers are tests under rule 14(a) (FINISH:71 names them). Registry entry T-07
(library/test-registry.md:27) records no independent check of them; committee-Y/opus/index.md:46-50 says G2 "can defer a run
but not reject one". I found no later check. So today they can defer, not reject. (The registry's paraphrase "G3 is a
mechanism/consumer gate" does not match the adopted G3 text, "No uncalibrated hardcoded physical side"
(cmteq-owner-decisions-neon.md:68); the row 2337 text governs. PLAN uses the adopted text.)

## Part 2. Tests in PLAN that could reject work, and what merely defers an allocation

Each item: exact text (PLAN line), comparison with the governing rule, verdict.

T-a. Weakening criterion. PLAN:252 "For a weakening require both the old and new implications to the same conclusion, old implies
new, and a verified failure of the converse on the stated common class with retained hypotheses. Include all new assumptions."
(PLAN bolds the class clause.) Also C text PLAN:190. Governing: r8:49 (Reduction: retained B unchanged on the same objects; all new assumptions are part of N),
r8:50 (Strictly weaker: "On a stated class ... O implies N there and the converse fails there. The failure of the converse needs
evidence ... A missing proof of the converse leaves the comparison open"; "a comparison on another family shows no strict
weakening"), rule 13(d). FAITHFUL. HOLDS.

T-b. K-kinds. PLAN:254 K1/K2/K3 definitions, one different-author repair for K2, K3 and K4-ending-that-way, closure only after
a checked failed repair or K1, "A missing proof alone gives no K1". Governing: rule 13(g) (FINISH:70). FAITHFUL. HOLDS.

T-c. K4 stopping rule. PLAN:254 "After two rounds without a proved lemma at a named in-band coupling or the actual running family,
stop ordinary rounds of that line (K4). Count the analytic start if used as a round, never count a check as an attempt."
Governing: rule 13(c) "two rounds of a line without a proved lemma at a named coupling in the band end that line".
FAILS to match: PLAN adds "or the actual running family". (A1)/(A4) are proved for "large beta" with no named coupling, so under
13(c) as written they do not reset the count, while under PLAN's clause they do. If section 5 is counted as A's first round, one
further A round without a named in-band lemma ends A under 13(c) but not under PLAN. "if used as a round" is undefined.
This deviation can only keep a line alive longer; it cannot wrongly reject. Least repair: apply 13(c) verbatim, and put the
running-family question (13(a) allows "a named coupling or scale"; 13(c) names only couplings) to the owner. Note: any K4 used
to close A or B is itself a test needing one rule 14(b) check.

T-d. One-check reading. PLAN:255 "The one different-model top-effort check of row 2491 supersedes older multiple-check wording,
including inherited caveats in the contract and earlier notes." Governing: rule 14(b) as amended by row 2491 (FINISH:2599):
"one check by a model other than the author, at top effort, replaces the two-provider bar"; row 2491 explicitly lifts only the
caveat in row 2487's check. r8 still restates the old bar inline at r8:55 (Deferred: "checked and confirmed by at least two
providers other than its author") and r8:87 ((S) kind (ii)). The r8 text refers to rule 14(b) by name and the owner's amendment
post-dates it, so PLAN's reading is ARGUED and plausible; it is not stated in row 2491. OPEN as a text conflict. Least repair:
record the amendment against r8:55 and r8:87 (an editorial act by the lead or owner, not a proof).

T-e. "Earns no further identical slot". PLAN:252 "A reduction alone, a dimensionful bound losing the entire volume on rescaling,
or a new name for (25) or (34) earns no further identical slot. A real local estimate can stand at that scope." This denies a
repeat slot, keeps credit at scope (r8 "Credited at scope"), and parks no route. ALLOCATION ONLY. "a dimensionful bound losing
the entire volume on rescaling" is new and not defined in rule 13 or r8; if the lead ever uses it to close a line it becomes a
test and needs pinning and one check.

T-f. Gate headers on A, B, 2F, S and the repair text (PLAN:106-108, 130-132, 156-158, 198-200, 234-236). The lead's check is
mechanical (row 2337). A: G1' names a handover gap (fixed-geometry (540)-(543) to frequency after opening space): passes as an
interface header. B: its G1' line states the target and one falsifier class (a positive constant thermal coefficient must fail;
this covers Maxwell, weak 4D U(1), a massless spectator and a twin with a radiative phase) but names neither an untried mechanism
nor a format/handover gap; "Interface" is a label, not a handover. Its G1' compliance is a reading. Its G2 line misses the
comparator exposure of 1.4(d). 2F, S, repair: interface headers name a handover; G2, G3 lines fit. Because T-07 is unchecked
(1.5), none of these can reject a brief; a flagged header can only defer it.

T-g. Row 2340 triggers as paraphrased at PLAN:255 ("a new top-model crux return, concrete qualifying source or mechanism, or owner
target/gate change"). Row 2340 (FINISH:2431): "new top model crux return; daily arXiv scan hit or new row naming a concrete
G1'-passing mechanism; or owner target/gate change". Faithful in substance; "source" stands for the arXiv-scan hit. HOLDS.

T-h. Rows 2489/2490 vs rule 13(b). PLAN:251 keeps falsifier scripts out of crux texts "as in row 2490" and supplies predeclared
analytic tests and a GUIDE in its own row. Row 2490 stripped that instruction from two briefs only; row 2489 (owner, "describe
what we want and why, don't be so explicit on the how") covers every Astra prompt. Rule 13(b) says the falsifier "runs first
inside the row". PLAN satisfies 13(b) only if the row 2498 tests count for rows A and B. Not a rejection issue; an owner point if
anyone relies on 13(b) against A or B.

T-i. Other "what counts" texts, all consistent with r8/13(d): "A different sufficient condition without a proved input or a
verified strict weakening on the same background does not advance the task" (PLAN:124,150); "A change of logarithmic cutoff by
itself does not establish the target" (PLAN:172, mathematically correct: F needs a fixed tau_0); "A claimed B on a disjoint
witness does not combine" (PLAN:253, correct: 1.2 needs one extraction); "Do not require A to separate radiation" (PLAN:188,
correct). The (S) routing at PLAN:253 matches r8:85-90 (finite-order whole-scope outcome goes to the owner). HOLDS.

T-j. Row 2337 dispatch rule (cmteq-owner-decisions-neon.md:69): "capped at one current-model proof brief per wave". PLAN:18
"Each numbered author slot is a separate wave. No extra author in that wave." Complies. Checks are separate fresh sessions by a
different model (1c, 2c, 2Fc, 3c, 4c; PLAN:22-27), which matches rule 14(b) as amended by row 2491, and "Do not count two Astra
runs as checking each other" (PLAN:31) matches the independence rule. HOLDS. (Row 2337's G1' has two branches: a named untried mechanism with
a brief-level falsifier on Maxwell, weak 4D U(1), coexistence twins and a hidden spectator, or an interface brief naming "the exact
format/handover gap it closes" (cmteq-owner-decisions-neon.md:66). PLAN's A, B, 2F, S and repair headers all use the interface
branch; see T-f for B.)

Scopes PLAN cites, pinned against the rows:
- Row 2487 (FINISH:2595; library/check-astra-thread-r63-opus.md:159, 174, 277-282): FR62 (1) exact identity HOLDS for every beta > 0, s, B; FR62 (2)
  d(t) <= 3/(t + 1/(12 beta)) HOLDS; FR62 (3) NOT rechecked; the bound D_B/s^3 <= C(1 + log beta) HOLDS only given (3) (the
  FINISH row's summary attaches it to "FR62 (2)", but the check's own table, row 13, says "HOLDS given (3)"); FR62 (7) given (3).
  force62.md is byte-identical at the row 2487 pin 72bfea1c61 and PLAN's pin 45d75281d (I diffed both; SHA-256 056aa12c...a62).
  PLAN uses only FR62 (1), which it also reproves (section 5.4). Correct scope.
- Row 2495 (FINISH:2603): (13)/(32), (33), (27) for bare SU(2) at 0 < beta <= 19/20, spatial periods even >= 4, h >= 3, zbar > 3/4
  from d = 2^16; electric sector and Wilson loops only; neutral half open; first unproved (34). PLAN:37 matches.
- Row 2496 (FINISH:2604): bare strong endpoint 0.8165 at even periods >= 10^9, 0.816009490 for 26..10^9; (24) at SA sides, late k;
  (31) with error C V beta^-nu; (12), (25) equivalent to E(r) on SA; first unproved (25); (27), (28) HOLD for homogeneous Wilson
  on periodic tori, local (its check, table row 15). PLAN:37 and PLAN:295 match. (The yardstick text at FINISH:73 still begins
  with 0.8160; bookkeeping only.)
- Row 2480: see 1.3.

What merely defers an allocation (no rejection; no 14(b) check needed unless later used to reject, kill, park or close):
- "Give no slot to a third copy of the Y brief on Astra" (PLAN:12); the Y crux text stays available for the next newly eligible
  top model (PLAN:255).
- 2F "Only if 0 confirms both the §5 bound and its separation and A remains open" (PLAN:25); "No other run may assume
  that separation" (PLAN:253).
- One repair slot in total; unfunded eligible repairs stay recorded as open (PLAN:27, 254). Rule 13(g) eligibility is untouched.
- "earns no further identical slot" (T-e); "Exhausting this schedule ends the allocation, not the mathematical possibility";
  "Do not fill the balance by repetition"; take stock by the 25 December reset or a trigger; "The reset alone grants no
  scientific inference or rerun" (PLAN:33, 254-255).
- "If 0 changes the justification, withhold only the dependent job and bring the change back for decision" (PLAN:251).
- "If a target is already proved and checked, skip its repeat" (PLAN:18).
- Gate headers (T-f) and the row 2340 pause (T-g), while T-07 is unchecked.
- The dispatch ranking itself (brief: a decision, not a theorem). I give no verdict on priority.

## Part 3. Section 5 rederived from the homogeneous Wilson measure (PLAN lines 264-510)

Setting (PLAN:270): action beta sum_p H_p, H_p = 1 - ReTr U_p/2, probability Haar, even n^3 x B torus, opposite spatial rows X, Y,
independent round S^3 heat noise of time tau on each observed link, q = e^{-3 tau}, R = floor(beta^{1/64}), sigma = 1/512,
large beta, n, B >= 10R, q <= q_0. All checks below are mine (Claude Opus 5.5, this row); "CHECKED" means I rederived the step.

### 3.1 Inputs on one plaquette and one strip (PLAN:301-305)
- ||1 - U_p||_{L^k} <= C_k/sqrt(beta): |1-U|^2 = 2H, and (27) E exp(beta H_p/2) <= C (Mini return (27); its check, table row 15:
  HOLDS for homogeneous Wilson on periodic tori, no n >= beta condition). CHECKED. The electric-halving comparison uses
  I_{h+1}/I_h = mean of x under the tilt e^{beta x}(1-x^2)^{h-1/2}dx, increasing (derivative = variance): CHECKED.
- Width-one strip of length a below its longitudinal period: E|1 - U_strip|^2 <= C a/beta, from (28) with b' = 1: weights
  lambda_i^N |V_ji|^2 / sum lambda^N sum to one (V isometric), nu_j >= 0, Jensen for x^a, then Bernoulli. Any lattice direction may
  serve as transfer direction on the even torus, so temporal strips and unequal periods are covered. CHECKED. HOLDS.

### 3.2 Frames, boundary, (A5) (PLAN:307-326)
- Axial tree: the fundamental loop of edge (x, x+e_mu) is a staircase of at most three conjugated width-one strips (one per later
  axis, length <= R). So E|A_e|^2 <= C R and ||1 - V^ax_e||_k <= C_k R/sqrt(beta); ||F^ax_p - (dA)_p||_2 <= C R^2/sqrt(beta)
  (quadratic remainder of the four-factor product). CHECKED.
- Cutoff chi (zero on boundary edges, one beyond r = ceil(sqrt R), step C/r): d(chi A) lies in the range of P. Faces within r of the
  boundary: C R^3 r, each with bounded second moment of the lost curvature plus C R/r^2 from (chi differences) x A. Per unit
  four-volume: C(r/R + 1/r + R^4/beta) = O(R^{-1/2}). CHECKED.
- Boundary-first tree: the frame change at a vertex is the holonomy of a closed walk of length O(R^4) in the box; sorting it uses
  O(R^8) elementary swaps, each a conjugated plaquette inside the rectangular box; backtracks cancel. Triangle inequality:
  ||1 - h||_k <= C_k R^8/sqrt(beta); same for every box link in that frame. Curvatures change by conjugation: extra C R^16/beta per
  face. Orthogonal projection minimizes distance, pathwise. (A5): sum_p E|((1-P)F)_p|^2 <= C R^4 (R^{-1/2} + R^16/beta) <= C R^4 R^{-1/2}
  since 16/64 - 1 <= -1/128 (Lean, Part 4). HOLDS.

### 3.3 Conditional integration by parts, (A6) (PLAN:328-341)
- Lift: w = P e_p = d v_0 with v_0 zero on boundary edges; subtracting the tree gradient keeps zero on boundary edges because the
  tree spans the boundary graph first (potential constant there); |v_e| <= C R^8 (filling of the fundamental loop, |w_p| <= ||w||_2 <= 1).
  CHECKED.
- Every face incident to a non-boundary edge of the closed box lies in the box (an edge (x, x+e_mu) not in the boundary has
  0 < x_nu < R for nu != mu). CHECKED.
- Moving non-tree links by exp(h v_e i_a/sqrt(beta)) in the tree frame fixes the tree frame (tree links do not move), preserves
  Haar, moves no exterior link and no link of X. I recomputed both derivatives with ReTr(i_a W)/2 = -(Im W)_a:
  beta dH_f = sum_{g in df} (+-) v_g F_f^a + (rotation error) = w_f F_f^a + O_{L^k}(R^16/sqrt(beta)) per face, O(R^4) faces;
  dF_p'^b = 1_{a=b} w_p' + O_{L^k}(R^16/sqrt(beta)); sum_f w_f F_f^a = ((PF)_p)^a by symmetry of P. CHECKED.
- Likelihood of the readings in the conditioning: product of k_tau(U_f^{-1} z_f) over observed links; |grad log k_tau| <= C q;
  at most O(R^3) observed links move, each by C R^8/sqrt(beta): total C R^11/sqrt(beta) <= C R^12/sqrt(beta), for every value of the
  readings. CHECKED.
- Integration by parts against density e^{-beta sum H} L, tested against any bounded function of the readings and of X (which do
  not move): E[G d(beta sum H) | D] = E[dG | D] + E[G d log L | D]. Hence (A6) with error C R^20/sqrt(beta). No division by the
  probability of a conditioning event. HOLDS. (Information direction note: the readings enter only through L.)

### 3.4 Placement averaging, (A7) (PLAN:344-349)
- Translation invariance of the unconditioned torus law turns the average over box placements (a central range of order R per
  axis) of E|((1-P)F)_p|^2 into (C R^4 R^{-1/2})/(c R)^4 = C R^{-1/2}. Summing over the (m+2)^K marked faces and choosing a placement
  at or below the average fixes ONE deterministic placement for all conditionings. CHECKED.
- L^1 error of replacing PF by F: (m+2)^K R^{-1/4} (Cauchy-Schwarz); (A6) adds R^20/sqrt(beta) = beta^{-3/16}, smaller than
  R^{-1/4} = beta^{-1/256}. The L^4 norm is bounded by plaquette moments and |P_pp'| <= 1. Interpolation ||g||_2 <= ||g||_1^{1/3}
  ||g||_4^{2/3} gives R^{-1/12}. HOLDS. (Lean: exponents 1/3 + (2/3)/4 = 1/2, (1/4)/3 = 1/12.)

### 3.5 The gauge integral with arbitrary previous observations (PLAN:355-377)
- Heat kernel: eigenvalue h(h+2) on degree-h harmonics, dimension h+1, character U_h(cos theta); radial Haar 2 sin^2 theta dtheta/pi;
  (d^2 + 2 cot d) f = (g'' + g)/sin theta for g = f sin theta. E[Z_f | Y_f] = q Y_f (first harmonic). CHECKED.
- Gauge randomization at the sites of the observed slice preserves the joint law of (X, Y): a gauge transformation at those sites
  also moves the temporal links there, which are integrated out, and X has no link at those sites. CHECKED.
- Z_S(u) is a polynomial; Z_H = Z_{H-v} + sum over connected E' containing v of (int prod_{E'} u w) Z_{H-V(E')} (vertex-disjoint
  components factor under Haar). Induction gives |Z_H/Z_{H-v} - 1| <= 1/2 for |u| <= c/q, uniformly in H, S, z and the volume
  (closed-walk count D^{2k}, ratio chain 2^k). Hence |r(u)| <= 3 there and |r_m| <= 3 (q/c)^m. CHECKED, also on a small complex
  neighbourhood of the links (only y is complexified; the g integrals stay real).
- r_1 = r_2 = r_3 = 0 for every S: every edge set of size <= 3 in the cubic slice (no multi-edges since n >= 10R) is a forest; a leaf
  vertex integral of w_f vanishes since k_tau integrates to one. CHECKED.
- Locality: a monomial whose support has a vertex component away from e has zero coefficient; supports are connected, contain e,
  have <= m edges, so lie within graph distance m of e. CHECKED.
- Posterior identities. With the gauge-randomized representative y, p(z_e | X, z_S) = E[r | X, z_S]; since r is gauge invariant,
  this equals the conditional mean of r(Y, z) under the actual law (actual links, independent noise), which is the law in (A7).
  CHECKED. Real conditional densities >= 1 - Cq >= 1/2. HOLDS.

### 3.6 Quadratic expansion (A8) and the final sum (PLAN:379-400)
- Linear term at the flat field vanishes: constant gauges fix V = 1 and act on the tangent space by the adjoint (rotation)
  representation, which has no invariant vector; z is not rotated, and r is invariant for fixed z. CHECKED.
- Hessian vanishes when one argument is a slice-vertex gradient (differentiate the invariance identity twice; the gradient term
  is zero at V = 1); invariant bilinear forms on R^3 under SO(3) are multiples of the dot product, so colour pairings are
  1_{a=b}. Gradient subtraction is exact on the bilinear form; residual edges are fillings with C(m+2)^2 faces. CHECKED.
- Errors: cubic Taylor remainder C(m+2)^K (C_1 q)^m R^24 beta^{-3/2} (sixth moments of R^8/sqrt(beta) chords); curl-to-F replacement
  C(m+2)^K (C_1 q)^m R^16 beta^{-3/2}. Coefficients are measurable for the conditioning (readings in the support are previous
  readings or the fixed z_e). Constant and deterministic 1_{a=b} P_pp' terms cancel between the two conditionings. CHECKED.
- Sum over m >= 4: C q^4 [beta^{-1} R^{-1/12} + R^24 beta^{-3/2}] + tail (C_1 q)^{R/10-2} = C q^4 beta^{-1-1/768} (24/64 - 3/2 = -9/8
  <= -1 - 1/768). Then KL <= chi^2 with reference density >= 1/2, chain rule I(X;Z) = sum_e I(X; Z_e | Z_<e): per link
  2 (C q^4 beta^{-1-1/768})^2 = C q^8 beta^{-2-1/384} <= C q^8 beta^{-2-sigma}. Direction: the reference in each chi^2 is the
  conditional law WITHOUT X; correct for I(X;Z). (A1) HOLDS, uniformly in n, B >= 10R and in the observed subset.

### 3.7 (A2), the identity at zero noise, the heat-flow sign, (A3)-(A4) (PLAN:405-412, 283-293)
- A(tau) = Tr((K K*)^2) = sum s_i^4 with sum s_i^2 = 1, so A <= 1; A >= ||K||^4 >= <sqrt p_X, K sqrt p_Z>^4 and Jensen under the
  JOINT law gives <.,.> >= e^{-I/2}. (A2) HOLDS, with I = D(P_XZ || P_X x P_Z) (the right direction).
- p_0(x,y) = T^{B/2}(x,y)^2/Tr T^B for opposite rows (T symmetric, positive kernel); four half-period kernels close a 2B trace:
  A(0) = Tr T^{2B}/(Tr T^B)^2 = e^{-D_B}. HOLDS (also row 2487, FR62 (1)).
- d/dtau int sqrt(ab) = (1/4) int sqrt(ab) |grad log a - grad log b|^2 >= 0 for positive heat solutions: I redid the integration by
  parts. A(inf) = 1. So -log A(tau) = int_tau^inf J >= 0, nonincreasing in tau. HOLDS.
- (A4): (B/n)^3 x 2 x C x 3n^3 x q_B^8 beta^{-2-sigma} = 6C beta^{-sigma/2} with q_B^8 = beta^{2+sigma/2} B^{-3}; aspect cancels;
  q_B <= q_0 and n, B >= 10R hold eventually on the matched family (beta ~ g log d_N, (2983)). HOLDS.

### 3.8 Flat comparison (PLAN:414-422)
E H_p >= c/beta (one-link tilt of norm <= 6 beta; mean resultant length increasing; deficit >= c/beta), noisy plaquette mean differs
from q^4 by q^4 E H_p, Pinsker plus superadditivity of relative entropy against a product reference plus data processing:
D(P_Z || Q_Z) >= c n^3 q^8 beta^{-2}; D(P_XZ || P_X Q_Z) = I(X;Z) + D(P_Z || Q_Z). At (A3) the normalized cost is ~ beta^{sigma/2} -> inf.
HOLDS. It is a statement about this payment, not a lower bound on D_B (PLAN says so).

### 3.9 The separation test (PLAN:424-476)

Wilson side. X = one spatial plaquette, Y = spatial D-cube at time separation D/2 >= 3R on the D^4 torus, q^8 = y^{2+sigma/2} D^{-3},
y = beta: -log A <= 2I <= 6C y^{-sigma/2} -> 0 by the subset form of (A1). For infinite-volume periodic limit states at fixed beta:
lower semicontinuity of relative entropy (Donsker-Varadhan) under weak convergence of the joint and product laws (noise continuous)
passes the volume-uniform bound. HOLDS.

Control side (two-stiffness law, row 1953; face weight e^{-bH} + e^v e^{-kappa b H}, b = y(1+e^v)/(1+kappa e^v) in [y/kappa, y],
head slope y; hidden label eta_p; posterior h(H_p) as in PLAN:438).
- Balance: E eta_p = 1/2 at some v_L by continuity (h runs from 0 to 1 uniformly in H in [0,2]); all faces equal by the cube symmetry.
  CHECKED.
- Chessboard: CITED gap-wpar-astra62.md:74-104, bound (4); CHECKED by Opus row 1958 (gap-wpar-astra62-check-opus.md:50-63,
  section 1b HOLDS, including "uniformly for b in [1, y]"). Growing head: in (4) the only y-dependence is
  b^{(3/2)(h_L - 3 lambda_L)} with h_L = 3 + L^-4, lambda_L = (1-2/L)^4, and L^4(h_L - 3 lambda_L) = 24L^3 - 72L^2 + 96L - 47, which is
  in (0, 24L^3] for L >= 4 (Lean, Part 4). So the factor is at most exp(36 log y / L) -> 1 when log y = o(L); the fugacity cancels
  exactly; the kappa exponent tends to -3/16 for each of the < 2^24 patterns. Needs b >= 1, i.e. y >= kappa. CHECKED. HOLDS for
  L = D with y = beta (log beta ~ log log D = o(D)) and for L -> inf at fixed y.
- PAIR: CITED gap-middle-fable.md:184-186 with the integer-ceiling correction (gap-middle-fable-check-astra62.md:105-121):
  P(t of type GT and t' of type GN) <= 4u + 32u^2 + 8L u^{L/2}, u = 6400 delta <= 1/400, from (a) adjacent good cells agree (shared
  faces) and (b) n specified bad cells have probability <= delta^n. Transfer to faces: choose one cell per face; if both cells are
  good the face labels are the cell labels; so P(eta_p != eta_p') <= 2 delta_L + 2(4u + 32u^2 + 8L u^{L/2}) =: e_kappa + o(1), and
  e_kappa -> 0 as kappa -> inf. CHECKED. (A9) HOLDS for distinct cells; coincident cells give zero.
- (A10): with all other labels summed, the selected summand at half stiffness keeps its fugacity; its electric convolution is
  <= C times the summand at full stiffness in operator order (Bessel ratio monotonicity, scalar ratio about 2^{3/2}), hence
  <= C times the mixture; tensor products with the other positive electric factors and congruence by the spatial half-densities
  keep the order; Tr(T^{(N-1)/2} T' T^{(N-1)/2}) <= C Tr T^N. No reflection positivity at fixed labels is used. CHECKED. HOLDS.
- Consequences: ||bH_p||_2 <= C; E[eta_p b H_p] <= C/kappa; on the event (probability >= 1/2 - 5 e_kappa) that the six faces at a
  chosen edge of p are broad, the one-link tilt has norm <= 6b, so E[bH_p] >= c_0 > 0; E[eta_p' b H_p] <= C/kappa + C sqrt(e_kappa).
  CHECKED.
- Observation: E[phi(Z_dp) | links] = q^4 phi(U_dp) (independent noises on four distinct links), so W(Z) is conditionally unbiased
  for the average of bH_p; Var(W | links) <= b^2/(k q^8) <= C y^{-sigma/2}; E f = 1/2; Cov(f, W) <= C/kappa + C sqrt(e_kappa) - c_0/2 < 0
  for fixed large kappa. Two wirings: |E_+[fW] - E_-[fW]| <= (2 int g^2 (P_+ + P_-))^{1/2} (2(1 - A))^{1/2}. So 1 - A >= c and
  -log A >= c' > 0. Only link observations are used. CHECKED. HOLDS.

The three settings, as the brief asks:
- Balanced finite cubes (side D, fugacity v_D, y = beta growing): lower bound HOLDS.
- One translation-invariant Gibbs state of the limiting weight at each fixed y (subsequential limit of balanced tori; finite-region
  Gibbs equations pass by uniform convergence of the finite-range positive kernels and positive normalizers; balance, posterior,
  (A9), (A10) are local and pass): lower bound HOLDS for lists of any size and position; the state may be mixed.
- Finite tori at that limiting weight (fixed v_*): NOT claimed by PLAN, and not proved: finite-volume balance at v_* is not known
  (the balancing fugacity v_L depends on L). OPEN.

What the separation is: Wilson's statistic -> 0 while the coexistence twin keeps >= c', at physical separation D/2 on fixed-aspect
cubes. The mechanism is visible in the proof: (A6) uses one fixed stiffness; under the mixture the effective stiffness is a random,
long-range-ordered field, so (A6)/(A7) fail there. It is a separation from the coexistence-twin control only. It says nothing
about Maxwell, weak 4D U(1) or a spectator (PLAN says so). No proved implication consumes it.

### 3.10 Fixed noise by monotonicity, and what it means for F (PLAN:481)
-log A(tau) is nonincreasing in tau (3.7). For fixed tau_0 and D large, tau_0 < tau_D, so the control has -log A(tau_0) >=
-log A(tau_D) >= c' on the same lists. HOLDS. For Wilson at fixed tau_0 nothing is proved: (A1) gives only C D^3 q_0^8 beta^{-2-sigma},
unbounded on the physical sequence (PLAN:490 says so).
Meaning for F: F's target is the spatial DENSITY limsup_L limsup (B/n)^3[-log A(tau_0)] = 0 on full rows. The control's bound is
O(1) per list; on full rows of an L-torus it is a global bit, (B/n)^3 x O(1) -> 0 as L -> inf. So the control does not violate F:
the separation gives F no selective content, and F would not separate Wilson from the twin. PLAN states the density caveat
(PLAN:170, 481) but its dispatch line (PLAN:25) calls F the continuation "on the basis of this packet's own selective result".
The mathematical link from the separation to F is the monotonicity fact only. What F would buy if proved: the whole limit
C_j would sit in the noise interval [0, tau_0] (PLAN:170). F does not suffice for A or a gap (PLAN:170). It is also not necessary for A (ARGUED, mine: A allows bounded nonzero C_j whose cost sits at noise times above tau_0). The
2F condition at PLAN:25 is an allocation decision; on the mathematics, "0 confirms both the section 5 bound and its separation"
is met (3.1-3.9), with the scope limits above.

### 3.11 What survives the physical limits; what A still costs
- (A4) survives: uniform in aspect, refinement and L, it shows the part of C_j from noise times above tau_B (tau_B ~ (1/8) log B
  -> inf) vanishes. So C_j = lim (B/n)^3 int_0^{tau_B} J. The centering gains only beta^{-sigma} over an uncentered q^8/beta^2 bound (not proved here; comparison only),
  i.e. a shift of the cutoff by (sigma/24) log beta. Its practical value is that it does not use the unchecked FR62 (3).
- The separation survives refinement on fixed-aspect physical cubes; it does not survive division by spatial volume.
- A costs the full problem: with the vanishing remainder, A is exactly A for the low-noise integral; no part of A is paid. PLAN:490
  says the same ("still A itself. No weakening is claimed."). CHECKED.

Defects of proof vs refutations in Part 3: I found no false statement. The proofs are compressed in three places that a reader
must fill: (i) the Cauchy estimates in product charts with poly(m) variables behind "sum of coefficient bounds C(m+2)^K (C_1 q)^m";
(ii) the staircase description of the axial fundamental loop; (iii) the finite-range Gibbs-equation passage. I filled each (3.2,
3.6, 3.9) and found them correct. These are proof-text gaps, not gaps in the statements.

## Part 4. Exact finite computations: independent kernel derivation

File: ~/ym4d-lead/check-2499/work/Check2499.lean (24 theorems, SHA-256
0f7ab77a55ee17798fb70790b15ed45658c26d5bd1cae888790476ae72ab6e95), written by me without reusing
ym4d-plan-2498/Arithmetic.lean. Core Lean only (no imports beyond the prelude). Tactics: rfl, omega, decide, simp, grind
(ring normalization for the three polynomial identities of section D), and term-mode Nat/Int lemmas. No native_decide,
no `decide +kernel`, no sorry.
Run: Mac mini (ssh bridger), my folder "(SSD)/lean-replay/check-2499/" (created this row; directory creation
was accepted), with a lean-toolchain file pinning leanprover/lean4:v4.36.0 (the elan default there is 4.37.1, so the pin
matters). Free memory before the run: "System-wide memory free percentage: 72%". Command:
`nice -n 10 ~/.elan/bin/lean -j1 -M 4000 Check2499.lean`; exit 0; 2.2 s wall. Log: work/run1.log (copy of the Mini's run1.log).
Version line: Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)

`#print axioms` output, verbatim:
```text
'Check2499.cnt_zero' does not depend on any axioms
'Check2499.cnt_succ' does not depend on any axioms
'Check2499.cnt_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.cnt_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.cover' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.slack' depends on axioms: [propext, Quot.sound]
'Check2499.step_cover3' does not depend on any axioms
'Check2499.step_split' does not depend on any axioms
'Check2499.cnt_cover3' depends on axioms: [propext, Quot.sound]
'Check2499.cnt_split' depends on axioms: [propext, Quot.sound]
'Check2499.cnt_exists' depends on axioms: [propext]
'Check2499.survivor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.cube_double' depends on axioms: [propext]
'Check2499.sandwich' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.sandwich1689' depends on axioms: [propext, Quot.sound]
'Check2499.scalarTests' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.boxExponents' does not depend on any axioms
'Check2499.momentExponents' does not depend on any axioms
'Check2499.observationExponents' does not depend on any axioms
'Check2499.cellConstants' does not depend on any axioms
'Check2499.kappaExponent' depends on axioms: [propext, Quot.sound]
'Check2499.chessPoly' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.chessPolyL' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2499.chessBound' depends on axioms: [propext, Classical.choice, Quot.sound]
```
All axioms are the standard three or none; no Lean.ofReduceBool, no sorryAx.

What each theorem checks, and against which PLAN step:

| theorem | statement (cleared) | PLAN use | PLAN's own lemma |
|---|---|---|---|
| cnt_*, cnt_range | concrete counting function, monotone, unit increments | lines 66-70 | (abstract cost/lost in pastCover) |
| cover | p * #discarded endpoints in [0,n] <= q * #bad in [0,n), witness density p/q | line 70 (discard count) | pastCover |
| slack | 2(mb)+kJ <= 2(mJ), 4(m(da)) < kJ, e <= da, d >= 1 => b+a+e < J (delta = k/m, lambda = 1/d) | lines 66-70 | densitySlack (see note 2) |
| step_cover3, step_split, cnt_cover3, cnt_split, cnt_exists | partition and survivor counting | lines 66-70 | none |
| survivor | low/middle/bad partition + B count + A count + discard rule => exists j < J low and not discarded | lines 66-70, end to end for one J | none |
| cube_double | (2B)^3 = 8 B^3 | line 53, factor 1/8 | timeFactors |
| sandwich, sandwich1689, scalarTests | 0 <= P' <= 8P => P <= C <= 2P; P' <= 4P => C >= 3P/2; 15c/8; 3P/2 | lines 53-64 | timeFactors |
| boxExponents | R^4/beta, R^16/beta <= R^(-1/2); 8+8+4 = 20; 11 <= 12; R^20/sqrt(beta) <= R^(-1/4) | (A5)-(A7) | boxCosts |
| momentExponents | Hoelder 1/3; R^(-1/12) = beta^(-1/768); R^24, R^16 beta^(-3/2) <= beta^(-1-1/768); squared <= beta^(-2-1/512) | (A7)-(A8), final sum | momentCosts |
| observationExponents | sigma bookkeeping of (A3)-(A4) and of Var W | (A3)-(A4), 5.5 | observationCosts |
| cellConstants, kappaExponent | 80, 6400, 6, 5, 1/12 < 1/6, 36; kappa exponent -3/16 | 5.4, 5.5 | cellCosts |
| chessPoly, chessPolyL, chessBound | L^4(h_L - 3 lambda_L) = 3L^4+1-3(L-2)^4 = 24M^3+72M^2+96M+49 (M = L-2), in (0, 24 L^3] | 5.5 growing head (PLAN:446) | none |

Findings of Part 4.
1. Every exact finite computation PLAN's proofs use (pressure counting, time factors, exponent margins, cell constants) HOLDS
   under this independent derivation. CHECKED (Lean, this row).
2. PLAN's `densitySlack` is the integer core with budget n; PLAN:494 says it applies "when the common budget has been scaled
   to an integer" and that "the real-density count above stands by its written proof". It applies after the substitution
   b' = b - (1 - delta)J, n = delta J (then 2b' <= n, 4da < n). My `slack`/`survivor` take rational delta = k/m and integer
   counts directly, so no integrality of delta J is needed. Restricting delta to rationals and lambda to 1/d loses nothing
   (shrink delta, shrink lambda). No error in PLAN; the kernel coverage is now complete for this step.
3. PLAN's run used a local folder because the designated SSD folder refused directory creation from its sandbox (PLAN:496,
   disclosed). This row ran in the designated folder.
4. Not checked by any kernel: the real-variable steps (the open-interval grid count of 1.2 step 8, limits, extractions) and all
   analysis of section 5. Those stand on the written proofs checked in Parts 1 and 3.

## Part 5. What may be used, and the claim table

### 5.1 Statements and tests that may be used (at the stated scope)

Positive, usable downstream:
- U1. Normalization (1.1): (B/n)^3 G_B = (B/d_N)^4 [f(n^3,B) - f(n^3,inf)]; C_j = 2P_j - P_{j+1}/8; P_j <= C_j <= 2P_j; the two
  orders of limits agree within 6CQ t^4/L uniformly in the mesh, so Pi and the C_j live on one extraction.
- U2. The counting implication (1.2), with the endpoint repair: A and B on one common extraction imply, at some x >= s_0,
  Pi(2^x) <= eps and the past test of Theorem 1731 for every h >= h_0. Conditional on all premises of Theorem 1731 (1.3).
- U3. For homogeneous SU(2) Wilson on periodic n^3 x B tori, large beta, n, B >= 10R: (A1) uniformly in side, period, the
  observed subset and earlier readings; (A2); -log A(0) = D_B; -log A nonincreasing in tau; (A4) at q_B^8 = beta^{2+sigma/2} B^-3.
- U4. Separation (3.9): Wilson -> 0; the balanced two-stiffness law of row 1953 keeps -log A >= c' > 0 on balanced finite cubes
  (head y = beta growing, log D of order beta) and in one translation-invariant Gibbs state of the limiting weight at each fixed y.
- U5. Fixed noise (3.10): for the control, the lower bound persists at every fixed tau_0 on the same lists (monotonicity).
Partial or negative, usable as such:
- N1. (A4) is no weakening of A: C_j = lim (B/n)^3 int_0^{tau_B} J. No run may count (A4) as progress on A (PLAN:490 agrees).
- N2. The flat comparison loses: its normalized price diverges like beta^{sigma/2} (3.8).
- N3. The separation is from the coexistence twin only. It gives nothing against Maxwell, weak 4D U(1) or a spectator.
- N4. A global bit vanishes in spatial density: the control does not violate F's density target; F is not selective (3.10).
- N5. A and B are logically independent on scalar profiles obeying (1689) (1.1(vi)); these are scalar tests, not constructions.
- N6. B is exposed to a comparator (coexistence with a radiative phase) where the one-phase target holds and B fails; the
  exposure is inherited from Theorem 1731's all-phase hypothesis; strictness on the SU(2) class is OPEN (1.4(d)).
Not usable as stated:
- X1. The counting text with "left-closed and right-open" intervals (needs the repair of 1.2 step 8).
- X2. Any separation on finite tori at the limiting weight (not proved).
- X3. Any Wilson bound at fixed noise tau_0 (none proved; (A1) gives C D^3 q_0^8 beta^{-2-sigma}, unbounded).
- X4. Consequences resting on FR62 (3), including D_B/s^3 <= C(1 + log beta) (row 2487 scope).
Tests that may reject work, once checked under rule 14(b): rule 13(c) as written, 13(d), 13(g), r8:49-51; PLAN's restatements
T-a, T-b, T-g, T-i, T-j are faithful to them. Tests that may only defer today: gates G1'/G2/G3 and the row 2340 triggers (T-07
unchecked), PLAN's K4 clause where it differs from 13(c) (T-c), the undefined "dimensionful bound" criterion (T-e), the dispatch
ranking. Allocation-only items: Part 2, last list.

### 5.2 Claim table

| # | Claim | Hypotheses | Source | Verdict | Decisive calculation or first missing step | Permissible conclusion |
|---|---|---|---|---|---|---|
| 1 | (B/n)^3 G_B = (B/d_N)^4 [f(n^3,B) - f(n^3,inf)] | matched family, periodic, Haar | PLAN:51-53; BUILD:9000-9003 | HOLDS (PROVED here) | log lambda_1 = lim S^-1 log Tr T^S; spatial volume cancels | exact normalization |
| 2 | order of limits: open-first = refine-first | (541)-(543); t, L >= Q | PLAN:51; BUILD:9008, 9032, 9045 | HOLDS (PROVED here) | opening one side costs <= CQ d_N/n; total <= 6CQ t^4/L, uniform in mesh | one Pi on one extraction |
| 3 | factor 1/8, C_j = 2P_j - P_{j+1}/8 | as 1 | PLAN:53 | HOLDS; Lean cube_double | (2B)^3 = 8B^3 | as stated |
| 4 | P_j <= C_j <= 2P_j | 0 <= G_2B <= G_B | PLAN:55 | HOLDS; Lean sandwich | 0 <= P_{j+1} <= 8P_j; (1689) adds C_j >= 3P_j/2 | A and B are the same in C or P |
| 5 | scalar tests (constant passes A fails B; c t^2 the reverse) | functions obeying (1689) | PLAN:64 | HOLDS; Lean scalarTests | 15c/8; 3P/2 | independence of A and B on scalar profiles only |
| 6 | A and B on one extraction give Pi(2^x) <= eps and the past test of Thm 1731 | Thm 1731 constants; one extraction; B deficit delta | PLAN:66-72 | HOLDS with repair (defect of proof text) | step 8: left-closed intervals may hold one point outside the forbidden set; count open interiors: >= ceil(l)-1 >= l/2 points for l >= 2; Lean survivor/cover/slack | the two pressure hypotheses of Thm 1731 at some x; nothing else |
| 7 | past convention at s_0 | BUILD:53119 | PLAN:72; BUILD:55138-55151 | HOLDS | the proof applies the test only to intervals with log times above s_0 | either reading suffices |
| 8 | Thm 1731 gives m_chi >= d 2^-x in every supported simple-vacuum character | H1-H4, (1965)+(3126), Thms 943, 961, 1375, (1689), (2195), (3035), sections 859-908 | BUILD:55128-55153; row 2480 | CITED; row 2480 HOLDS conditionally (Carbon) | first unproved: (H-Pi); sections 859-908 no second check | conditional gap in each supported character |
| 9 | A, B not already known | lane record | BUILD:55159, 9047; (1689) | OPEN (no literature verdict) | only Pi = O(t^2), Pi <= CQ t^3 on record | not known on the record |
| 10 | A, B not a blocked seed or equivalent | G2 blocklist | neon.md:67; PLAN:107, 131 | HOLDS for the blocklist; A and B together are STRONGER than (H-Pi) | no implication to (34)/E(r) or October on record | a reduction, credited only if A and B are proved (13(d)) |
| 11 | B and the target in a comparator | coexistence with a radiative phase | 1.4(d) | comparator fact HOLDS; strictness on SU(2) class OPEN | one-phase target vs all-phase hypothesis | G2 exposure; can defer B, not reject it |
| 12 | no change of object vs Thm 1731 | November matched family | PLAN:14, 120, 146, 253 | HOLDS | same Pi of (3459) | change only vs SA/October, as PLAN says |
| 13 | (A1) I(X;Z) <= C abs(Y) q^8 beta^{-2-sigma} | homogeneous SU(2) Wilson, even n^3 x B, large beta, n, B >= 10R, q <= q_0, any subset and earlier readings | PLAN:270-400 | HOLDS (CHECKED) | (A6) error R^20/sqrt(beta); r_1=r_2=r_3=0; final q^8 beta^{-2-1/384}; Lean box/momentExponents | as stated, uniform in side and period |
| 14 | (A2), A(0) = e^{-D_B}, heat monotonicity | as 13 | PLAN:277-281, 405-412; FR62 (1) | HOLDS (CHECKED; FR62 (1) also row 2487) | A = sum s_i^4 >= norm(K)^4 >= e^{-2I}; four half-period kernels | -log A(tau) = int_tau^inf J >= 0 |
| 15 | (A4) normalized cost above tau_B <= C beta^{-sigma/2} | as 13; matched slope (2983) | PLAN:283-293 | HOLDS; Lean observationExponents | B^3 beta^{2+sigma/2} B^-3 beta^{-2-sigma} = beta^{-sigma/2} | high-noise part vanishes; C_j = low-noise integral |
| 16 | flat comparison costs >= c n^3 q^8 beta^{-2} | as 13 | PLAN:414-422 | HOLDS (negative) | E H_p >= c/beta; Pinsker; superadditivity | this payment diverges; not a bound on D_B |
| 17 | separation on balanced finite cubes | row 1953 law, y = beta, kappa large fixed, log D of order beta | PLAN:424-476 | HOLDS (inputs CITED rows 1953/1958, 1915/1917; extension CHECKED) | growing head: factor y^{36/L}; Lean chessPoly/chessBound; (A9), (A10), two-wiring bound | Wilson -> 0, control >= c' |
| 18 | separation in one infinite-volume Gibbs state at fixed y | subsequential limit of balanced tori | PLAN:453-455 | HOLDS | local laws, balance, (A9), (A10) pass to the limit | lists of any size and place; state may be mixed |
| 19 | separation on finite tori at the limiting weight | fixed v_* | PLAN:481 (not claimed) | OPEN | finite-volume balance at v_* unknown | none |
| 20 | fixed-noise consequence | monotonicity | PLAN:481 | HOLDS for the control; Wilson at tau_0: nothing proved | tau_0 < tau_D | F's density target is not separated |
| 21 | what A still costs | U1-U3 | PLAN:490 | HOLDS: A unchanged | C_j = lim (B/n)^3 int_0^{tau_B} J | first unproved input: A itself |
| 22 | PLAN return rule 2 (weakening) | r8:49-50, 13(d) | PLAN:252 | HOLDS (faithful) | same class, retained hypotheses, verified converse failure | may reject once 14(b)-checked |
| 23 | PLAN return rule 4, K4 clause | rule 13(c) | PLAN:254; FINISH:70 | FAILS to match 13(c) (adds "or the actual running family") | (A1) is a large-beta result with no named coupling | apply 13(c) as written; running-family clause to the owner |
| 24 | PLAN return rule 5, one check overrides r8 inline text | row 2491; r8:55, 87 | PLAN:255; FINISH:2599 | OPEN (text conflict; reading ARGUED) | row 2491 names only rule 14(b) and row 2487's caveat | editorial note against r8:55, 87 |
| 25 | gates as rejection tests | rows 2337, 2340 | T-07; committee-Y/opus/index.md:46-50 | defer only | no rule 14(b) check on record | flagged headers defer, never reject |
| 26 | row 2487 scope as PLAN uses it | FR62 (1) only | PLAN:281, 405-412 | HOLDS | force62.md identical at both pins; (3) unchecked | FR62 (1),(2) usable; (3) and its consequences not |

Defects of proof versus refutations. One defect of proof text (row 6, step 8 endpoint convention), repaired without changing
the statement. One rule-text deviation (row 23) and one open text conflict (row 24); these concern allocation tests, not
mathematics. No statement of PLAN is refuted. No new proof assignment is given here; no verdict on credit, novelty or priority.

Least repairs. Row 6: replace "taking them left-closed and right-open" by "counting grid points in the open interiors (an open
interval of length l >= 2 holds at least ceil(l) - 1 >= l/2 of them)". Row 23: use rule 13(c) as written for K4, and put the
"actual running family" clause to the owner. Row 24: record row 2491's amendment against r8:55 and r8:87. Row 8 (bookkeeping):
carry row 2480's full pinned dependency list (Theorems 943, 961, 1375 and (3126) included) wherever PLAN:74 is quoted.

## Provenance of this check

Checker: Claude Opus 5.5, one fresh session, FINISH row 2499; not an author of PLAN, BUILD or the cited rows. Every verdict
above is from my own derivation or from primary files read at the pins in "Checker and sources". Lean: Part 4 (Mac mini,
designated folder). No numerics were run; PLAN's toy GUIDE was read, not rerun, and has no proof role. No repository was
edited; nothing was committed, pushed or posted. Scratch: ~/ym4d-lead/check-2499/work/ (finish-rules.txt, fr62_old.md,
fr62_new.md, Check2499.lean, run1.log).

RESULT: PLAN (row 2498) checked by Claude Opus 5.5 (row 2499); no statement refuted. HOLDS: the pressure normalization ((B/n)^3 G_B identity, factor 1/8, P_j <= C_j <= 2P_j, open-first = refine-first within 6CQt^4/L from (541)-(543)); the counting implication "A and B on one extraction give Pi(2^x) <= eps and the past test of Theorem 1731" after one proof-text repair (step 8: count grid points in open interiors, not left-closed intervals); (A1) I(X;Z) <= C|Y|q^8 beta^(-2-sigma) for homogeneous SU(2) Wilson, uniform in side, period, subset and earlier readings; (A2); -log A(0) = D_B; heat monotonicity; (A4); the losing flat comparison; the link-only separation from the row 1953 coexistence twin on balanced finite cubes and in one infinite-volume Gibbs state at each fixed head; all exact finite computations re-derived independently in Lean 4.36.0 on the Mac mini (24 theorems, exit 0, axioms standard or none). FAILS: PLAN return rule 4's K4 clause adds "or the actual running family" to rule 13(c) (least repair: apply 13(c) as written; owner decides the clause). OPEN: separation on finite tori at the limiting weight; any Wilson bound at fixed noise; rule 5's reading that row 2491 overrides r8:55/87; B's comparator exposure under G2 (inherited from Theorem 1731; strictness on the SU(2) class not shown); gates can defer, not reject (T-07 unchecked). First unproved step: A itself, on one matched extraction: arbitrarily small upper-tail frequency of C_j = lim (B/n)^3 int_0^{tau_B} J(tau) dtau, the low-noise part of the doubled-period cost; (A4) removes only the part above tau_B and pays none of A; Theorem 1731's own premises (H-Pi aside) keep their row 2480 levels.
