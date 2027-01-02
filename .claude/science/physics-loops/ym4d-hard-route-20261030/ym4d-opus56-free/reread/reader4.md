# Reader 4: chunk4.md (log rows 1109 to 1248)

Labels: READ = stated in the row or note; WORKED OUT = my arithmetic; ARGUED = my reasoning; UNCLEAR.
Limits used (from the brief): true value c = 3 pi^2/11 = 2.692; careful limit c < 3.3646 (factor 5/4); outer limit c < 4.0376 (factor 3/2).
Per doubling: d(beta) must exceed 0.1717 (one-loop 0.2575).

Progress: complete. All rows 1109 to 1248 read; ten entries; summary at the end.

## Entries

### Page 1: rows 1109 to 1122 (read completely)

No row of the loss-in-length kind. For the record, why each stopped (READ):
1109 (INT-CMP) comparison of neutral level with vacuum level; 1110 step NR (neutral remainder) at kappa of order one; 1111 guide run;
1115 direction row (SING); 1118/1121 CONV-swap proved but its hypothesis false at every l in the window (Prop. J: a cost of order one for ring-only plaquettes, not a length);
1119/1120 entries of K_c; 1122 clause (L3) has no weaker supplier than one-scale singlet mixing. None of these depends on the size of the box.

### Page 2: rows 1123 to 1136 (read completely)

Not of the kind (READ): 1123 check; 1124, 1126 readings; 1125 found-again tree; 1127 (cost exponential in the VOLUME for absolute sheet expansions, not a length);
1128 (all three attacks already tried); 1129 (twist only, stops at (TW-line), one scale); 1130 (stops at V4 locality, twist only); 1131 (double-cover bound empty: odd winding has probability -> 1);
1133 (absolute sums grow; signed comparison open); 1134 synthesis.

CANDIDATE, to be opened at the source: 1132 + 1135 + 1136, statement (A), "full-slice commutator extraction". READ: (A) asks for a fixed probability p, uniform in box and cutoff, at a FIXED PHYSICAL TIME.
Row 1135 (ii) calls (A) "STRICTLY STRONGER than a uniform gap" because in a link-refresh model p -> 0 at every fixed physical time as the volume grows; row 1135 (i) gets p >= 1/2 at k = O(1 + log volume) steps.
ARGUED: the missing time is a coupon-collector log(volume), i.e. log(1/a) in physical units, which is free now. See entry E1 below (written after opening the note).

### Page 3: rows 1137 to 1150 (read completely)

Not of the kind (READ): 1137, 1138 (reading and check of (A)); 1139/1140 (worst-case background orders only at b >= 4.0e3; open question is mixing uniform over backgrounds at window couplings, not a length);
1141/1142 (field-built frame has defect not paid by profile energy); 1143/1144 (fixed lattice side only, n^2 = o(beta), i.e. lengths beta^(1/2); far too small, not too large);
1145-1150 exact restatements of (W): thresholds (24), (30), (15), (22) at one fixed physical size; stop = no upper bound on a signed integral at isotropic coupling.

To look at again: 1145 equation (28), "any real gap comparison loses a factor at least c/(a_j (1+beta_j))" (READ). WORKED OUT: a factor 1/a in the gap is exp(2.692 beta) on top of the physical size, total c = 5.38, OUTSIDE. WRONG as counted here (the loss is from a gap 3/beta, not from the physical size): corrected in Entry 9, INSIDE.
1147 (21), 1149 (17): "buffer needs time of order beta log n" is a time in LATTICE steps, about beta^2, far below the physical size; not a loss in the length.

### Page 4: rows 1151 to 1164 (read completely)

No row of the kind. READ: the chain (W) iff (24) iff (30) iff (15) iff (28) iff (34) iff (25) iff (13) iff (23) continues; every positive piece is non-selective or a restatement; every row stops at an absolute O(1) bound at one physical size.
1153's obstruction "exact first gap times the short-period multiplicity diverges" is a volume factor (L^3 against L), not repaired by a longer box (ARGUED: L^3 grows faster than gL).
1158 path (A): flux half follows from neutral gap plus (TUN); stops at the Jensen step of a first-moment vortex insertion, not at a length.

### Page 5: rows 1165 to 1178 (read completely)

No row of the kind. READ: 1165-1177 keep restating (W) as (physical one-cube neutral bound) + (branch selection of the flux). All stops are "OPEN: physical neutral upper bound, branch selection".
Side remark (ARGUED): 1175 says that, GIVEN the one-cube neutral bound, the flux half may be tested at each fixed fine cutoff with N -> infinity (twist cost o(N^2/log N)), so no length restriction sits in the flux half; the whole length question is in the neutral one-cube bound.

### Page 6: rows 1179 to 1192 (read completely)

CANDIDATES (loss in the length named as part of the stop), to be opened at the source:
- 1184 `gap-mini-neutral2-fable`: READ "a transport proof in the coupling needs the sharp asymptotic-scaling rate" (one of ten routes for (N-phys)).
- 1180 `gap-mini-neutral-fable`: READ "(N-phys) holds iff every fine coupling beta_j has a finite one-cube seed size nu(beta_j) and limsup_j a_j nu(beta_j) is finite ... a lower bound of asymptotic-scaling type". Nine routes. The equivalence is with the OLD (fixed physical size) target; the new target replaces "limsup a_j nu finite" by a_j nu <= a_j^(-1/2).
  1187 (check) lists R4, R7, R8 (factor-two carry), curvature remark. To be read at the source for routes stopped only by the length.
Not of the kind (READ): 1179 (Theorem BP: gap clause needs only (N-phys)); 1181 (no loss); 1182, 1183, 1185, 1187, 1191 checks; 1186 restatement; 1188 (Lemma PC: the commutator mechanism on a 3D slice is not below the trivial bound: a power, not a length);
1189 (route S2: fails at (SING)); 1190 (17 candidates); 1192 (rare-event form; obstruction to single-plaquette deformations).
1189 side number: rectangle bound exp(1/(64 beta)) r^(-1/(128 beta)) (READ). WORKED OUT: to become small it needs r = exp(128 beta log(1/eps)), c >= 128, OUTSIDE; and it is for the corner model, not for the theory.

### Page 7: rows 1193 to 1206 (read completely)

CANDIDATES to be opened at the source:
- 1200 `gap-mini-solve-j-fable`: READ "every other neutral quantity moves by order g^2 per doubling, so a neutral (K-flow) has no margin; a Feynman-Hellmann level flow would need a constant of about 7, which restates the gap". A statement about the rate per doubling: check whether the margin asked for is the exact one-loop rate.
- 1197 `gap-mini-solve-g-fable`: READ "every decoupling event at scale L has probability of order exp(-c/g^2(L))" (port of Ding-Huang-Yang). A cost per scale: check whether the stop is a length.
- 1198 `gap-mini-solve-h-fable`: READ thermal flow form, stops at (ANOM) of row 931. Probably not a length; check.
- 1202 `gap-mini-solve-l-fable`: READ "a plate-anchored frame gives a stiffness bound of order beta^(3/4) A/R_1 given an unproved local energy bound (3.9)". A power of beta; check whether that power was the objection.
Not of the kind (READ): 1193 (Lemma PC-c: the bracket family is of area order), 1194 (stops at the neutral response of one twisted sheet), 1195 ((HM), no consumer), 1196, 1203, 1206 checks, 1199 (diamagnetic comparison), 1201 (free Maxwell field passes every step), 1204, 1205.

### Page 8: rows 1207 to 1220 (read completely)

No row stopped for a loss in the length. READ: 1207/1208 (Doob calculus, estimates nothing), 1209, 1210, 1214 checks, 1211 restatement, 1212 (judgement: nothing on record at order-one coupling), 1213 (no FKG for plaquette traces; adjoint positivity has no consumer),
1215 (fixed lattice side), 1216, 1218 readings, 1217 (stops at the massless floor: every inequality of the family holds for the free photon), 1219 (ten routes, each on file), 1220 (published cube-dynamics criterion: near-Haar long transports hold also for massless Villain U(1); needs its bound at the physical scale).
1218 (reading of three preprints) says none was rejected for a loss in length.

### Page 9: rows 1221 to 1234 (read completely)

CANDIDATES to be opened at the source:
- 1234 `gap-mini-solve-v-opus` (STRONG): READ Proposition LS: in the line-spin model of row 1135 (exact physical gap m at every cutoff) "the seed size in physical units diverges like (3K/m) log(1/(m a)) and (N-phys) fails at every side; so condition (b) of row 1180 (asymptotic scaling of the seed size) is independent of condition (a) even with an exact uniform gap". The whole separation between "uniform gap" and "cold box" is a log(1/a), which is free now.
- 1223 (check of 1197): READ "FAIL: row 1197's (GC) collective-coordinate obstruction as a no-go inference and its three attacks". So the recorded reason for stopping the Ding-Huang-Yang port was itself found invalid. To be read together with 1197.
- 1229 `gap-mini-solve-t-opus`: READ Claim A: "a curvature bound Ric + Hess S at least kappa uniform in volume and coupling would make the continuum limit trivial, so the curvature route can work only at one coupling". Check whether a coupling-dependent kappa was considered.
- 1231 (35) "a necessary update size for cube relaxation": check whether this is a length statement.
Not of the kind (READ): 1221, 1226, 1230, 1232 checks; 1222, 1227 restatements / fixed cube; 1224 (guide against another group's slab hypothesis); 1225 (Theorem E-N: gap clause from (N-phys)); 1228 (plate twist squeezes under tiling; no rigid group); 1233 (one-cutoff route: input list of the account).

### Page 10: rows 1235 to 1248 (read completely). The whole chunk is now read once.

CANDIDATES to be opened at the source:
- 1244 `gap-mini-solve-aa-opus` (STRONG): READ Prop. 2.3: "every flow of strength at most k loses at least (V /m_0/^2/(2048 pi^2))(log(eps_k L^2) - 1) of the spin bubble in the Jensen bound"; ARGUED there: "a Jensen bound with any bounded flow sees screening". A loss of a FRACTION of the one-loop coefficient per scale. New test: a fraction up to 1/3 of 0.2575 per doubling is free. So the size of the lost fraction decides.
- 1237 + 1240 (check) with 1229: READ "a coupling-uniform Poincare constant or Bakry-Emery bound makes every separated correlation vanish ... necessary rate gamma_j = O(a_j log(1/a_j)); a BP cube criterion needs cube side n_j a_j at least of order 1/log(1/a_j)". Only the coupling-UNIFORM form is excluded.
- 1243 (K-flow reduced to (S-V)): the sign of the non-abelian correction, to be read together with 1244.
Not of the kind (READ): 1235, 1239, 1240, 1242, 1245, 1247 checks; 1236 (static pair at fixed lattice); 1238, 1248 (ultraviolet inputs of the account); 1241 (stops at (N-tw)); 1246 (exact restatement (27)).

## Notes opened at the source (from here on)

### Source 1: record/library/gap-mini-solve-aa-opus.md (row 1244), read in full

READ. Exact split of the one-loop twist stiffness, F'' = D_K - V_K (Lemma 2.1), for every linear flow K of the fluctuations; the Jensen (direct-term) bound drops V_K. The flow K_* = -(1/2) G M_1 has V = 0.
READ. Model of 2.2: spin coupling M_1 = constant matrix m_0, propagator 1/lambda(p). Prop. 2.3 (i): V_K = 2 sum_p || Herm K(p) + m_0/(2 lambda(p)) ||^2. (ii): flows with |K(p)| <= k lose at least (V |m_0|^2/(2048 pi^2)) (log(eps_k L^2) - 1), eps_k = min(1, |m_0|/(4 sqrt(n) k)).
READ. Conclusion (l.206-211, 248-250, ARGUED there): "a Jensen bound with a bounded flow sees one-loop SU(2) Yang-Mills as a screening theory"; "It cannot be ... any flow of the fluctuations of bounded strength".

WORKED OUT, how large the PROVED loss is. Whole spin bubble = (1/2)|m_0|^2 sum_p lambda^-2 = V |m_0|^2/(32 pi^2) log(L^2). The proved loss is 32/2048 = 1/64 of it. In units of the coefficient 11/3 = 4 - 1/3 that is (4/64)/(11/3) = 1.7 per cent.
New test: 0.1717/0.2575 = 0.667, so a third of 11/3 = 1.222 may be lost, i.e. 30.6 per cent of the spin part 4 (careful limit 5/4: 20 per cent of 11/3 = 0.733, i.e. 18.3 per cent of the spin part).
So a FRACTION of the one-loop coefficient may be lost at every scale now; before, any fixed fraction was fatal. c = 2.692/f with f the kept fraction; f > 2/3 is inside.

ARGUED (mine, to be checked by the lead): the conclusion "every bounded flow sees screening" does not follow for the twist that is actually used. Prop. 2.3 keeps m_0 FIXED while L grows. A twist by a fixed angle theta over a cell of side L has field strength of order theta/L^2,
so m_0 = c/L^2. Then eps_k L^2 = c/(4 sqrt(n) k) is a constant and the bound of (ii) is EMPTY (the note itself says at l.228: empty if eps_k <= mu^2). And K_*(p) = -m_0/(2 lambda(p)) has size at most c/(2 (2 pi)^2): bounded uniformly in L.
The note says the same in its own item 2 (l.251-252: "each mode is moved ... by the twist angle on the longest modes"). So K_* is itself a bounded flow; what it is not is a flow of FINITE RANGE. A flow with range rho L loses only the modes below 1/(rho L), i.e. O(log 1/rho) once per step, not per scale.

### Source 2: record/library/gap-mini-solve-z-opus.md l.60-207 (row 1243) and gap-short-step-max.md l.213-285 (row 1018 section 4), for the definition of the step

READ. Lemma FLOW (row 1018, PROVED): cell stiffness H_c = -E[V Psi_V] - Var(Psi_V) <= -E[V Psi_V] for EVERY extension V of a boundary rotation; equality iff Psi_V is constant.
READ. (S-V) (row 1243 3.1, OPEN): "construct an explicit V for SU(2) at order-one coupling whose direct term is provably below the abelian (classical) value on typical fields, by a margin of order NA."
READ. The boundary move in Lemma FLOW is a rotation of the pinned links by exp(s B), i.e. a fixed angle over the cell, so the field strength of the twist over a cell of side l is of order (angle)/l^2 (ARGUED from the definition).
READ. Row 1243 stops by a process rule ("after two reductions with no closure, stop"), not because of a length.

**ENTRY 1. Rows 1244 (with 1243): Jensen form of a short step for the twist stiffness ("K-flow").**
1. Approach: bound the stiffness of a pinned cell at scale 2l by the direct term of an explicit flow V that moves the background twist and lets the fluctuations respond. (READ)
2. Recorded stop: row 1244, "a Jensen bound with any bounded flow sees screening ... so the 2D short step has no 4D copy even at weak coupling". This is a loss of a part of the one-loop coefficient at every scale. (READ)
3. Length: c = 2.692/f, f = fraction of the one-loop coefficient that the bound keeps. Inside for f > 0.667 (careful limit f > 0.80). Pure background twist without fluctuation flow: f = (-1/3)/(11/3) = -1/11, no length at all. Any flow that keeps at least 69.4 per cent of the spin part (81.7 per cent for the careful limit) is inside. (WORKED OUT)
4. Verdict: INSIDE is possible. The proved loss (Prop. 2.3) is only 1/64 of the spin part, and for a twist of fixed angle over a cell (m_0 = O(1/L^2)) the bound is empty. The recorded conclusion is stronger than what is proved. (WORKED OUT / ARGUED)
5. First unproved step apart from the loss: (S-V) at order-one coupling: an explicit extension V (candidate named in the note, l.261-265: the covariant Green's function of the actual field applied to its spin coupling, defined on every configuration) whose direct term -E[V Psi_V] on typical SU(2) fields is below the abelian value. OPEN. After it: (L3), from cell stiffness to mixing of neutral observables.
6. U(1): the spin coupling m_0 is 0 and delta H = 0 exactly for the Gaussian form (READ, row 1243 2.1), so the flow gives no gain and the argument stops there. Good.
7. Charged/flux only. Neutral states need (L3), which rows 1115 to 1123 found to be no weaker than one-scale singlet mixing.

### Sources 3 and 4: gap-council-op-astra.md (row 1132, read in full) and gap-slab-a-astra.md l.80-101, 146-183 (row 1135)

**ENTRY 2. Rows 1132, 1135, 1136, 1137, 1138: statement (A), "full-slice commutator extraction".**
1. Approach: show that the two-slice law of the transfer matrix over a slab of time t dominates p times a law in which EVERY output link is multiplied by an independent Haar commutator. The commutator multiplier on spin j is (2j+1)^-2, so the transfer norm over t is at most 1 - 3p/4 on every sector. (READ; consumer checked in 1136)
2. Recorded reason: 1135 l.101 "(A) is strictly stronger than a uniform gap as a spectral hypothesis", because p_* <= 4/(N q^2 - 4), q = exp(-4mt), "at even one fixed physical side N grows without bound as a -> 0"; and l.154 "at fixed lattice thickness the constant subdensity ... fails". Both are the missing LOG of the number of links. (READ)
   1132 asks the same t, p, delta at every cutoff and box.
3. Length: the refresh model has p >= 1/2 once N_links exp(-m t) <= 1/2, i.e. t = (1/m) log(6 (L/a)^3): a time log(1/a)/m. The strong-coupling bound (3) says the same: k = O(1 + log|E|) suffices. Then gap >= (3p/4)/t and a box of side about (log(1/a))^2/m is enough. c = 2.692, up to powers of beta. (WORKED OUT)
4. Verdict: INSIDE. With t = C log(1/a) the objection "strictly stronger than a gap" falls for the class of models used to prove it. (ARGUED)
   Also void: 1135 (iv), "extraction plus gap does not bound the torus excess", D >= 4 (L/a)^3 log(1 + 4 exp(-mL)) -> infinity at FIXED L. For L = C log(1/a), C > 3/m, this D tends to 0. (WORKED OUT)
5. First unproved step apart from the loss: the sign lemma at bare beta outside 18 beta < 1: a subdensity 0 <= g <= j_k with both marginals p and D_(E,y) g >= 0 (D_E = prod_e (1 - Delta_e)) for the full Wilson slab at time t = C log(1/a). "A proof must bound the integrated signed contribution [of the magnetic plaquettes], including the Perron density" (1132, section 3 end). Nothing on file above beta = 1/48. Second open step: the count (free-energy side), i.e. (NS-gap) of row 700.
6. U(1): fails at a named line: a commutator is the identity, q_G = 1, margin p(1 - q_G) = 0. (READ) Good.
7. Covers ALL sectors, neutral states included (Z-UNB on every sector). (READ)
Caution (ARGUED): at t = C log(1/a) the sup-norm statement j_k >= p everywhere is a mixing statement as strong as the gap itself; no weaker than the target, only no longer stronger than it.

### Source 5: gap-mini-solve-v-opus.md l.40-253 (row 1234)

**ENTRY 3. Rows 1234, 1180 (condition (b)), 1135 (iv), also the wording in 1225, 1233: "a uniform gap does not give the box of fixed physical size".**
1. Approach: get the cold box from a spectral gap (or decay rate) that is uniform on periodic cubes, plus a count of light levels. (READ)
2. Recorded reason: Prop. LS: in a local, reflection positive model with exact gap m the least cold size lies between (K/eps)(3 log(K/eps) + 6.9) and (K/eps)(4 log(K/eps) + 12), eps = m a, so "in physical units it diverges like (3K/m) log(1/(m a))" and (N-phys) "fails at every side although the physical gap is exactly m at every cutoff". Conclusion there: "whichever route is taken must obtain [the cutoff-uniform count] from the account's ultraviolet control". (READ)
3. Length: exp(2.692 beta) times (4K/m)(2.692 beta + log(K/m)) : c = 2.692, one power of beta. (WORKED OUT)
4. Verdict: INSIDE. This reason is void. A count of light levels that grows like a power of 1/a per physical volume is harmless now: (L/a)^3 exp(-mL/K) -> 0 for L > (3K/m) log(1/a). So the separate condition "limsup a_j nu(beta_j) finite" of row 1180 becomes a_j nu(beta_j) <= a_j^(-1/2).
5. First unproved step apart from the loss: (NS-gap), row 700: does a uniform gap force a cold box at the same coupling? Known: only if D(b) <= c b with c < m_0/64 (Corollary Z2). OPEN; no counterexample known (READ). Before it, of course, the gap itself.
6. U(1): the gap hypothesis fails (rate 2 pi/L); the implication is harmless for U(1).
7. Full trace, all sectors.

### Sources 6 and 7: gap-mini-neutral-fable.md l.60-283 (row 1180) and gap-mini-neutral2-fable.md l.60-240 (row 1184)

**ENTRY 4. Rows 1184 route 3 and 1180 R3: transport of a level (or of the whole excited trace) in the coupling, from strong coupling at a fixed lattice box.**
1. Approach: bound -d(log E_i)/d(beta), by Feynman-Hellmann the plaquette excess of state i over the vacuum in units of its energy, along the whole path [0, beta]; then n m stays above a threshold at n = exp(c beta). (READ)
2. Recorded reason (1184, "sharp-rate remark"): "A bound with B' < B gives a lower bound on the mass in lattice units that falls faster than the lattice spacing, so it gives nothing in the continuum limit. A bound that suffices has the sharp constant up to an integrable error. So a transport proof contains asymptotic scaling of the gap itself." RESULT: "needs the sharp asymptotic-scaling rate". (READ)
3. Length: rate bound r = 1/B' gives gap >= exp(-r beta), so c = r. True 1/B = 3 pi^2/11 = 2.692. Allowed r < 4.0376, i.e. B' > 0.2477 against B = 0.3715 (careful limit: r < 3.3646, B' > 0.2972). Only the MEAN rate over [0, beta] counts. (WORKED OUT)
4. Verdict: INSIDE for any mean rate up to 1.5 (1.25) times the true one. The reason is void. (= S1 of the lead's list.)
5. First unproved step apart from the loss: 1180 R3: "a signed bound on this response at couplings of order one" = the bound -d log E_i/d beta <= r (or for log X(u; n)) on the part of the path at order-one coupling; false for positive-character weights with a first-order point (Prop. V, `gap-crux-fp.md` L356), so it must use the Wilson weight; for Wilson it is (NOCRIT), (VIR-log) of row 708, OPEN. (READ)
6. U(1): the step fails at the transition coupling: the level falls from order one to 2 pi/n inside a window of beta that does not grow with n, so the rate there is at least of order log n, unbounded. (ARGUED)
7. Neutral states: yes, it is stated for every excited level and for the neutral trace.

**ENTRY 5. Row 1180 R8 (also 1233, 1234): seed at one coupling, then a carry to finer cutoffs.**
1. Approach: a cold box at one coupling beta_J, then nu(beta_(j+1)) <= 2 nu(beta_j) for each halving of the cutoff. (READ)
2. Recorded reason: "the carry needs the thermal trace AT A FIXED PHYSICAL SHAPE to converge as the cutoff is removed, with an error o(1) in the total. The ultraviolet bounds give errors per unit physical volume." (READ)
3. Length: nu may now grow by 2^k per halving of the cutoff, any k < 3/2 (careful limit 5/4): c = 2.692 k. (WORKED OUT)
4. Verdict: INSIDE as far as the size goes. Consequence (WORKED OUT): the errors need not be summable over the cutoffs. With k = 3/2 there is one spare doubling of the side per two halvings of the cutoff, and Phi(2D) <= 70 Phi(D)^2 repairs a fixed loss: start 0.005, add eta twice, then 70 (0.005 + 2 eta)^2 <= 0.005 holds for eta <= 0.0017. So a two-cutoff comparison of Phi with a FIXED absolute error of about 0.0017 per halving is enough.
5. First unproved step apart from the loss: the seed itself, a cold box at ONE coupling inside the window where the ultraviolet account starts (1180: "the seed at a fixed coupling in the band"); then the two-cutoff comparison (inputs listed in 1233, 1242).
6. U(1): no cold box at any weak coupling, so the seed fails. The carry alone is blind.
7. Full or neutral trace, so neutral states are covered.

Other routes in these two notes and the length (ARGUED): 1180 R1 (one gap times an extensive count) is not repaired, because the count c_0 (L/l)^3 grows faster than M L; R2, R4, R5, R6, R7 stop for other reasons; R9 = Entry 3. 1184 route 8, "a sign alone gives no rate": still true, but the rate now asked for is any drop that adds up over 5.825 beta doublings instead of 3.883 beta (= 4.0376/ln 2 and 2.692/ln 2).

### Source 8: gap-mini-solve-j-fable.md l.55-160, 187-263 (row 1200)

**ENTRY 6. Row 1200 step 7 (and attack 3 of row 1128): flow of a neutral level DOWN from weak coupling at a fixed lattice box ("(VIR)", virial / Feynman-Hellmann with a LOWER bound on the rate).**
1. Approach: kappa_i = -beta d log(E_i - E_0)/d beta = (electric excess - magnetic excess)/(total excess). Start in the perturbative small box (n m_ev about 2 pi or 4.12 g^(2/3)), keep n fixed, lower beta: n m_ev is multiplied by exp(integral of kappa dbeta/beta). (READ)
2. Recorded reason: "Let the box grow by a factor 100 in physical units between the two ends ... the mean of kappa_1 must be at least about 7.3. That is the value of a massive level in a large box. First failing step: a lower bound on kappa_1 of about 7 ... So the bound restates the gap." RESULT: "a Feynman-Hellmann level flow would need a constant of about 7, which restates the gap". The factor 100 is the old demand of a fixed physical size. (READ)
3. Length: the box may now grow by a^(-1/2). At fixed n = exp(4.0376 beta_1) the flow runs from beta_2 = 1.5 beta_1 down to beta_1, a range of 0.5 beta_1 instead of 1.71. Any end point with n <= exp(4.0376 beta_1) counts. (WORKED OUT)
   Needed gain 56 (from 2 pi to 355): mean of kappa over dbeta/beta >= log 56/log 1.5 = 9.9, a constant, while the true value is 2.692 beta and grows without bound.
   Per unit of beta: mean rate -d log E/d beta >= 4.03/(0.5 beta_1) = 8.06/beta_1 -> 0, against the true 2.692. With a count growing like a power of 1/a one needs n m_ev >= C beta, i.e. a mean rate of order (log beta)/beta, still -> 0. (WORKED OUT)
   Careful limit c < 3.3646: range 0.25 beta_1, mean rate >= 16.1/beta_1, kappa >= log 56/log 1.25 = 18.
4. Verdict: INSIDE, and the demand is now weaker than the truth by a factor that grows with beta: any positive constant lower bound delta on the rate, uniform in beta, for boxes of physical side between a fixed size and a^(-1/2) is enough. In terms of z(L) = L x gap(L): z(2L) >= (1 + d) z(L) with d of order (log beta)/beta.
5. First unproved step apart from the loss: a lower bound kappa_1(beta; n) >= kappa_0 (constant about 10, or a multiple of log beta) for the lowest neutral level, on average over [beta_1, 1.5 beta_1] at fixed n = the statement that the magnetic excess of the level is negative and at least (kappa_0 - 1)/(kappa_0 + 1) of its electric excess. Nothing on file proves any positive lower bound beyond the small box (there 1/3 or 0). Then the count of levels (Entry 3).
6. U(1): kappa = 0 for the free photon (READ, side fact (ii)), so the needed bound is false there. Good. For frozen groups kappa = -1 with a true gap, so the bound is not necessary for a gap (READ).
7. Neutral states: yes, stated level by level in the neutral sector.

**ENTRY 7. Row 1200 step 5.4: "a neutral (K-flow) has no margin" (rule (RGI): q(2l) >= q(l) + c q(l)^2).**
1. Approach: a non-perturbative neutral coupling q that grows at every doubling, from first passage to order one, then a one-scale exit. (READ)
2. Recorded reason: "must lose less than c g^2(L) per doubling at every scale ... a proof must be sharp at order g^2"; "neutral (K-flow) has no margin". (READ)
3. Length: with coefficient f times the one-loop one, c = 2.692/f. (WORKED OUT)
4. Verdict: INSIDE for f > 0.667 (0.80): there is now a margin of a third (a fifth) of the order g^2 term at EVERY scale. Order g^2 must still be right; errors of order g^2 with a coefficient below 1/3 of 2 b_0 log 2 are free, but an error of order one per doubling is not.
5. First unproved step: such a q with a proved increment beyond first passage; and the exit (large q at L gives a cold box at K L).
6. U(1): q is constant, no increment. 7. Neutral if q is neutral; none is named.
   Flux analogue in the same note, (X): R(2L) >= min(kappa R(L), r_0) for the crossed-twist ratio, semiclassical kappa = 2^(11/3) = 12.7. WORKED OUT: R starts at exp(-pi^2 beta), so c = pi^2 ln 2/ln kappa; c < 4.0376 needs kappa > 2^(22/9) = 5.44 (careful limit 2^(44/15) = 7.64). So a loss of a factor 2.33 (1.66) per doubling is free; kappa only a little above 1 is outside (kappa = 2 gives c = 9.87). Flux only, stops at purity order / reflection positivity across the twist / pinned weight, not at the length.

### Source 9: gap-council-rg-fable.md l.195-232 only (row 1128, attack 3 "THERMAL", ranked last)

READ. (VIR): "There is kappa > 0 such that for every box, every beta in the band and every level i: -beta d log(E_i - E_0)/d beta >= kappa." (MONO): plaquette mean on the torus of side n is at most that on side 2n, i.e. Phi_4(n; beta) is non-decreasing in beta.
READ. Reason for ranking it last: "(VIR) only bounds gaps at strong coupling below by gaps at weak coupling, which are small. So attack 3 cannot give (Z-UNB)." And (MONO) gives the count half only "up to a slowly growing term".
WORKED OUT. Both reasons are length reasons and both change: the gain is (beta_2/beta_1)^kappa = 1.5^kappa now, where a fixed physical size gave beta_2/beta_1 -> 1. The slowly growing term (order log beta at fixed lattice size, READ in row 1143) is harmless, because m L may be as large as a^(-1/2).
READ. U(1): "(VIR) fails with equality, kappa = 0 (virial theorem for the photon)". Fails also on the levels of a massless factor; wrong sign for frozen groups.
=> added to ENTRY 6: rows 1128 (attack 3) and 1200 (step 7) are the same line. Its two unproved statements are (VIR) with kappa_0 of about 4 to 10 (or a multiple of log beta) and (MONO).
   (kappa_0 = 3.4 if m L = 25 is enough, i.e. a gain of 4 from 2 pi; 9.9 for m L = 355.)

Caution on Entry 6 (ARGUED): the AVERAGED bound over [beta_1, 1.5 beta_1] is only the target written as an integral. The usable input is the POINTWISE bound kappa_1 >= kappa_0 for boxes whose physical side is at least a fixed L_1. There the true value is about 2.692 beta, so the margin is real and grows with beta; below L_1 the true value is 1/3 or 0 and no such bound holds.
It also needs a start value: n m_ev >= c g^(2/3) (periodic) or about 2 pi (twisted) at first passage, uniform in the cutoff. The row uses it as recalled; I saw no proof on file (UNCLEAR).

### Entries from the row text alone (no further note opened)

**ENTRY 8. Rows 1229 (Claim A), 1237 (Prop. UNI), 1240 (check), with 1218/1220 (cube dynamics BP): relaxation gap of a local or cube heat bath, curvature.**
1. Approach: a volume-uniform Poincare constant gamma of a heat bath with blocks of side b gives covariance decay at lattice rate min(1, gamma/(e^2 Delta))/(b + 2). (READ, 1237 (a), HOLDS in 1240)
2. Recorded reason: "a coupling-uniform Poincare constant or Bakry-Emery bound makes every separated correlation vanish", so the curvature route "can work only at one coupling of order-one correlation length"; "a BP cube criterion needs cube side n_j a_j at least of order 1/log(1/a_j)"; 1220: the cube route "needs BP at the physical scale". (READ)
3. Length: these exclude only a gamma that does NOT depend on beta. With gamma = a^x and b = a^-theta (lattice units) the length is a^-(theta + x) by 1237 (a), or a^-(theta + x/2) if the square-root law for frustration-free block generators applies (cited by the lead from memory).
   True gamma, using the lead's topological count for objects of block size: x = (10/3)(1 - theta). WORKED OUT:
   - single links (theta = 0): c/2.692 = 10/3 (linear) or 5/3 (square root, c = 4.486): OUTSIDE both ways, as the lead has it.
   - blocks: square root law c/2.692 = 5/3 - (2/3) theta: INSIDE (3/2) for theta >= 1/4, inside 5/4 for theta >= 5/8. Linear law c/2.692 = 10/3 - (7/3) theta: inside for theta >= 11/14 = 0.79 (5/4: 25/28 = 0.89).
4. Verdict: single-link dynamics OUTSIDE, cube dynamics INSIDE, already for cubes whose physical side a^(1 - theta) goes to zero, where the coupling at the cube scale is (1 - theta) beta, still weak.
5. First unproved step: the volume-uniform relaxation gap gamma >= a^x itself, which is the decay statement in another form; nothing on file proves it beyond strong coupling. Pointwise curvature fails beyond beta = pi^2/4 (1180, Lemma R7).
6. U(1): gamma -> 0 as the volume grows (massless), so the step fails there. 7. Neutral: all local observables.

**ENTRY 9. Rows 1145, 1146 (and 1147): from the proved strip in the spatial coupling to the isotropic point.**
1. Approach: at temporal coupling beta and spatial coupling s in [0, c/(1 + beta)] a gap >= 2 log(I_1(beta)/I_2(beta)), about 3/beta, uniform in the volume, is PROVED; carry it to s = beta. (READ, checked in 1146)
2. Recorded obstruction: (28) "any real gap comparison loses a factor at least c/(a_j (1 + beta_j))"; also (21) a complex zero within C/beta of s = 0, (26) the absolute series diverges at s beta of order one. (READ)
3. Length: a loss a^-1/beta is only the truth (gap 3/beta at one end, order a at the other). Now any loss up to a^(-3/2) is allowed, so c lies in [2.692, 4.0376): the comparison may be wrong by a^(-1/2). One-loop shape of the true rate along s: 1.346 sqrt(beta/s), mean 2.692; a bound rho sqrt(beta/s) with rho < 2.02 suffices. (WORKED OUT; anisotropic one-loop form ARGUED)
   This corrects my page 3 remark, which counted the loss from the physical size and called it outside.
4. Verdict: INSIDE; (28) is no obstruction to the new target. (21) and (26) are not length reasons and stand.
5. First unproved step: a bound on -d log(gap)/ds, or on the integral (24) at one size below a^(-1/2), for s beta of order one and above.
6. U(1): the start holds as well ("the proof uses no SU(2)-specific step", 1146), so the whole selectivity must sit in the unproved step, which fails for U(1) at its transition. 7. All gauge-invariant sectors.

**ENTRY 10 (partly of the kind). Rows 1109, 1113, 1115: descent from the O(4) sheet (GH2-DESC), monotone form.**
1. Approach: neutral decay rate of the 2D gauge-Higgs model at every gauge coupling beta_L at least the rate at beta_L = infinity (two O(4) sheets, exponent pi). (READ)
2. Recorded: "the monotone form needs sharp rates at both ends"; check 1113: that claim FAILS; GUIDE: on a two-site strip the monotone form fails from b about 3.1. 1115: face gap "deeper than the anchor", so "no advantage". (READ)
3. Length: the rate need not reach the anchor's: between pi and 4.0376 there is room for a factor exp(-0.896 beta) (careful limit exp(-0.223 beta)). (WORKED OUT)
4. Verdict: INSIDE for a weak form with rate >= exp(-4.03 beta); the monotone form is not needed. 5. First unproved step: (INT-CMP), a box-uniform comparison of the first neutral level with the vacuum level of S* D S at interior beta_L, failed three ways; this, not the length, is why the row stopped.
6. U(1): the statement is false there at large beta_M (READ), so the step must fail. 7. Neutral pair states, yes, but in the 2D model only.

### Remarks

- 1190 / 1196 (Lee-Yang in the coupling field): rejected in HALF-PLANE form only. What the new target needs is a strip of half-width between 0.389 (careful 0.467) and 0.584 (c = pi/(2W)); the row does not discuss that. (WORKED OUT) Same line as S7 of the lead.
- Compatibility of the flux statements with a longer box: with n = exp(c beta) the slope beta/log n is 1/c. Row 1167/1168 needs slope above 1/3 (recovery of a 2D sheet, d < 6 kappa), i.e. c < 3; row 1173 needs slope above 1/6, i.e. c < 6. So for c between 3 and 4.04 the sheet recovery of 1167 with fixed radius is not available as written. (WORKED OUT)
- Neutral side only: by 1179 (Theorem BP) the gap clause needs only the neutral one-cube bound, so Entries 1 and (X) in Entry 7 (flux) are off the shortest path.

### Rows dropped for another reason that I think is wrong

- 1197 (port of the Ding-Huang-Yang mechanism): stopped at "(GC): every decoupling event at scale L has probability of order exp(-c/g^2(L))". Check 1223 found that this fails as a no-go inference, and so do its three attacks. In this chunk nobody took the line up again. (READ) It would give charged decay at most (READ, 1197).
- 1244: "every bounded flow sees screening" does not follow for a twist of fixed angle, see Entry 1. (ARGUED)


## Summary

All 140 rows (1109 to 1248) read completely, in ten pages. None of my responses was stopped by a safeguard. c = exponent of the length in exp(c beta); limits 4.0376 (outer) and 3.3646 (careful).
Verdicts "inside" speak only about the length; every line still has an open step at order-one coupling.

| Entry | Rows | Approach | c | In/out | First unproved step apart from the loss | U(1) | Neutral? |
|---|---|---|---|---|---|---|---|
| 6 | 1128 (attack 3), 1200 (step 7) | (VIR): level flow in beta at fixed lattice, from the weak-coupling small box down | any c < 4.0376 may be used; range of beta 0.5 beta instead of 1.71 | inside, demand now far below the truth | -beta d log(E_1 - E_0)/d beta >= kappa_0 (3.4 to 10, or a multiple of log beta) for boxes above a fixed physical size; truth 2.692 beta. Then (MONO) for the count | kappa = 0, fails | neutral, level by level |
| 4 | 1184 (route 3), 1180 (R3) | transport in beta from strong coupling up | c = mean rate r | inside for r < 4.0376 (3.3646) | upper bound r on -d log E_i/d beta at order-one coupling; false for weights with a first-order point | unbounded rate at the transition | neutral |
| 3 | 1234, 1180 (b), 1135 (iv) | uniform gap gives a cold box | 2.692, one power of beta | inside | (NS-gap), row 700: does a gap force a cold box at the same coupling; and the gap itself | gap fails | all sectors |
| 2 | 1132, 1135, 1136, 1138 | (A): Haar commutator part of the slab law | 2.692, powers of beta, with t = C log(1/a) | inside | sign lemma D g >= 0, 0 <= g <= j_k, for the full Wilson slab beyond 18 beta < 1; then (NS-gap) | commutator trivial, fails at a named line | all sectors |
| 5 | 1180 (R8), 1233 | cold box at one coupling, carried to finer cutoffs | 2.692 k, k = doublings per halving | inside for k < 3/2 (5/4) | the seed at one coupling; then a two-cutoff comparison of Phi with a fixed error of about 1/560 per halving (no longer summable) | no seed | yes |
| 7 | 1200 (5.4) | neutral coupling q with q(2l) >= q(l) + c q(l)^2; flux analogue (X) | 2.692/f; (X): pi^2 ln 2/ln kappa | inside for f > 2/3 (4/5); (X): kappa > 5.44 (7.64) | no such neutral q is named; (X) stops at purity order | no increment | neutral if q is; (X) flux only |
| 9 | 1145, 1146, 1147 | from the proved strip s <= c/(1 + beta) to s = beta | between 2.692 and 4.0376 | inside; obstruction (28) is only the truth | bound on -d log(gap)/ds at s beta of order one and above | start holds too, step must fail at the transition | all sectors |
| 8 | 1229, 1237, 1240, 1220 | relaxation gap of heat bath, curvature | single links 4.486 (square-root law) or 8.97 (linear); blocks a^-theta: 2.692 (5/3 - 2 theta/3) or 2.692 (10/3 - 7 theta/3) | links outside; blocks inside for theta >= 1/4 (square root), 11/14 (linear) | volume-uniform relaxation gap of that size | gap -> 0 with volume | all local observables |
| 1 | 1244, 1243 | Jensen short step for the twist stiffness | 2.692/f | inside for f > 2/3 (4/5) | (S-V): explicit flow with direct term below the abelian value at order-one coupling; then (L3) | no spin coupling, no gain | flux only |
| 10 | 1109, 1113, 1115 (partly) | descent from the O(4) sheet | pi, room up to 4.0376 | inside, but the length was not the stop | (INT-CMP), failed three ways | statement false | neutral, 2D model |

Order of interest (ARGUED): 6 and 4 first (same quantity, opposite one-sided bounds, both neutral, both false for U(1), both with real slack now); then 3 with 2; then 5. Entries 1 and 7 (X) are flux only and row 1179 shows the gap clause needs only the neutral half.

Rows not read: none. Notes opened: eleven, of which four only for short extracts (1018, 1128, 1243, 1223); the brief allowed about eight.

How sure: that no other row of this chunk was stopped for a length: fairly sure (full reading plus a word search). Arithmetic: checked by machine. Entry 6, that the demand falls below the truth: sure of the arithmetic, not of the value of a pointwise (VIR); the start value at first passage is recalled in the row, not proved there. Entry 8: rests on the lead's topological count and on a square-root law I did not check. Entry 9: read from the row text only. Entry 1, that Prop. 2.3 is empty for a twist of fixed angle: my own argument, should be checked by a second person.
