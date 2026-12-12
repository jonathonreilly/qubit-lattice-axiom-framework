lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-30T06:50:27Z

# Mid-band tool for 4D SU(2), beta about 0.5 to 2.2 (FINISH row 1867)

Started 2026-11-29T18:50:27Z (date -u). Worker pinned at commit 4c745a15e. Direction row: no endpoint is claimed to move here unless a section says so.

Labels: PROVED (argument written here), CITED (exact reference; UNVERIFIED if I did not re-read the source), ARGUED, GUESSED.

## Plan

1. Repo search: what is on file for each tool family the brief names (sections 3 of rows 1832, 1838, 1844, 1854, 1858; open-core).
2. Fix what "carry a proved, signed estimate" must mean in the band (the statement a tool must output, and the three tests: U(1) twin, 5D, K7).
3. Range over tool families; one short verdict each, with the first failing step.
4. Best candidate: first lemma with quantifiers and constants; U(1) twin; 5D and K7 readings; cheapest kill test.
5. RESULT line.

Status: all five steps done (sections 1 to 5). No endpoint of the band moved.

## 1. Repo search (what is on file for each tool family of the brief)

Method: `grep -l -i -F` over `library/*.md` and `parts/*.md`, then the RESULT text of the rows named. Every family the brief names is on file. No family is new. Counts are files that contain the term.

| Family (brief) | On file (rows, anchors) | Where it stopped |
|---|---|---|
| Local block (Dobrushin-type) criteria | rows 836, 1840, 1843, 1845, 1852, 1854 (checks 841, 1848, 1853, 1865, 1871); Lemma FLOOR row 1858 | edge 0.50212; pin-rule ceiling 0.52 |
| The same with any worst-case exterior | **Proposition CA-FAIL** (row 1072, `gap-bridge-exercise-opus.md` L337; checks 1074, 1075); Proposition TB2 (`gap-compress-opus.md` RESULT) | CITED: no boundary-uniform mixing above beta = 4 G_3, about 1.0109 (a pinned slab is an ordered 3D O(4) model, Frohlich-Simon-Spencer) |
| Typical (annealed) exterior | row 845 Theorem AG (check 852); row 1858 (DEC) | path-sum form open, no supplier |
| Multiscale chain with a running coupling | row 1751 (groups R, W, O, IR; (IR-X)); row 1832 tool T3 | no block step at order one; (G-k) open (row 1812, check 1819) |
| Migdal-Kadanoff, Tomboulis | row 1025 (`gap-cr-tomboulis-max.md`); 133 files name Tomboulis | group-blind; interpolation step unproved |
| Reflection positivity, chessboard | 187 files; ORD-S, CB-S (row 1787, check 1811); SHEET (row 1801, check 1806) | bounds rare events and means; gives no decay |
| Loop equations, positivity certificates | LOOPEQ rows 1714, 1726 (checks 1725, 1747); ISO-SD row 1787 (KERNEL row 1815); KL-WALL; rows 1835, 1851 (BG-SD-FLOW dead for the straight pin) | absolute contraction ends at 0.276; duals cannot bound Y_out(0+) |
| Certified finite-volume computation | row 1326 `gap-verified-compute-sizing-fable.md` (Lemma DIM: exact contraction costs at least 2^(2 abs(slice) + 1); Theorem O with Remark OS: a local loop-equation certificate needs a patch as large as a seed box) | cost; decision NO for the trajectory |
| Computer-assisted fixed point | 7 files name Koch (`gap-rg-step-sizing-astra62.md`, `gap-dim-carry-fable.md`); hierarchical flow is group-blind (`parts/gap.md` L237) | no contraction known for the full lattice map |
| Finite-size criterion with no exterior | **Theorem S, SH, Corollary S3'** (`gap-crux-restate.md` L174-L217; KERNEL rows 1508, 1525) | exists and is kernel-checked; needs one seed |
| Entropy, compression, SDPI | row `gap-compress-opus.md` (Proposition Q: squared-SDPI gains over Dobrushin are false on lattices) | restates the seed |
| Knabe form, Witten Laplacian, Bakry-Emery | rows 750, 818, 1812; 17 files name the Witten Laplacian | curvature fails above 17/9; forest gauge fails at 1/3 |
| Centre (Z_2) split, Mack-Petkova, Frohlich | 48 + 32 files; area law row 825 (beta < 2/3) | bounds charged loops only |

Consequence (ARGUED). The row is a direction row on a field where every named family has a file. Its use is to say which family can still move, and with which first lemma. Section 2 fixes the frame. Section 3 gives one verdict per family. Section 4 gives the candidate.

Status: step 1 done 2026-11-29T18:58:14Z (date -u).

## 2. The frame

### 2.1 What a tool must output

The band of this row is in the bare coupling at a fixed lattice: 0.50212 < beta < about 2.2, 4D SU(2) Wilson weight exp(-beta (1 - (1/2) tr U_p)). A tool "carries a proved, signed estimate" across it when, for each beta in the band, it gives one of:

- (O1) a seed: S(a; (r a)^3) below the threshold of Theorem SH for one a >= 3 (1/1650 at r = 2; 3/10 at r >= 24). Here 1 + S(a; B) = Tr T_B^a / lambda_0(B)^a (`gap-crux-restate.md` L174). Theorem S then gives the gap on every larger cube (KERNEL rows 1508, 1525).
- (O2) volume-uniform exponential clustering of local invariant functions, or a volume-uniform gap of a local dynamics, with explicit constants.

Both are statements at one fixed beta. Neither is a statement on the calibrated trajectory. A move of the strong edge is not a purity input by itself (ledger, section 2, head).

### 2.2 The band splits at a proved ceiling (CITED)

Proposition CA-FAIL (row 1072, `gap-bridge-exercise-opus.md` L337; checks 1074, 1075). Pin every spatial link of two adjacent time slices to 1. The temporal links between them are then the 3D O(4) model with coupling beta in the normalisation beta s.s'. Above the Frohlich-Simon-Spencer threshold 4 G_3 = 1.0109 it has long-range order. So no mixing statement that is uniform over all volumes and all pinned exteriors holds for beta > 1.0109 (believed threshold: the 3D O(4) critical coupling, about 0.94). The statement is group-blind.

So the band has two parts.

- **Band A: 0.502 < beta < about 0.94 (proved bound 1.0109).** Criteria with a supremum over exteriors of thin blocks are not refuted. The strong-edge rows of today (836 to 1854) are of this kind. They can move only inside band A.
- **Band B: about 0.94 < beta < 2.2.** Every criterion that takes a supremum over the exterior of an arbitrary finite set is false there: proved above 1.0109, believed between about 0.94 and 1.0109. A tool for band B is of another kind.

Remark FAT (ARGUED, mine; I found no line on file that states it). The proof of CA-FAIL uses a thin set (one layer of temporal links) whose exterior pins both adjacent slices. It does not refute strong mixing restricted to fat cubes (Martinelli-Olivieri regular volumes) with pinned exteriors. Reason: at the face of a fat cube the free normal links Phi(x), Phi(x + e_i) meet in a plaquette with one pinned link and one FREE interior link U_i(x + e_n). A gauge change at the interior sites sets Phi = 1 and leaves a field term (beta/2) tr U_i on the first tangential layer. No two normal links are coupled directly, so no 3D O(4) model appears. Whether restricted strong mixing on cubes holds on band B is open, and Theorem WELL (row 1753) shows that pinned cubes have second wells at large beta. This remark does not give a tool: the certificate for a fat cube is an integral over all its links with a supremum over the exterior, and no evaluator on file computes it (section 3, family F1).

### 2.3 Width of the band in scale (GUESSED: values recalled from the numerical literature, UNVERIFIED here)

String tension in lattice units: sigma a^2 is about -log(I_2/I_1) = 2.1 at beta = 0.5 (leading strong-coupling order) and about 0.2 at beta = 2.2 (recalled Creutz-ratio values). The ratio is about 10 in sigma, about 3.2 in length: **about 1.7 doublings of the lattice spacing**. The lightest mass at beta = 2.2 is about 1.6 per lattice unit (recalled), so the correlation length is below one lattice spacing on the whole band.

Meaning (ARGUED). The band is not a long renormalisation flow. It is one or two block steps of scale 2. On the whole band the theory is "short-ranged" in gauge-invariant terms. The tools stop for a different reason, which 2.4 names.

### 2.4 Why the three proved strong-side tools stop near 0.3 to 0.5 (ARGUED; each line cites its row)

All three are absolute-value methods. Each sums a positive price over combinatorial objects and needs (price) x (count) < 1.

| Tool | Object | Price per unit | Count | Stops |
|---|---|---|---|---|
| Block Dobrushin (rows 836-1854) | paths of links | chord price, at least (beta/4)(1 - abs(F)^2/24) (Lemma FLOOR, row 1858) | 18 neighbours per link, reduced by blocks | 0.502; ceiling 0.52 for the pin rule |
| LOOPEQ contraction (rows 1714, 1726) | loop deformations | b | deformations per link | 0.276; obstructions at b >= 1/4 (check 1747) |
| Surface (polymer) expansion (rows 701, 811, 816; `gap-rtailsos-opus.md` RESULT) | closed surfaces | t = I_2/I_1 per plaquette, sharp for simple sheets (`gap-mini-nphys-fable.md` L432-L438) | at most 5 continuations per link for simple sheets; about 16 per plaquette in the code on file | 6/25 proved (3/10 unbranched); ceiling t < 1/5, beta about 0.8 |

The true decay is governed by the tube price: one time step maps invariant mean-zero functions with norm exactly t^4 (Lemma U4, row 1858). At beta = 2.2: t = 0.47 (lead GUIDE, row 1844), t^4 about 0.05. The 4D SU(2) strong-coupling series has its nearest singularity at abs(t) about 0.47 (row 1844, CITED there, source not opened). So the absolute methods stop at t about 0.125 and the truth extends to t about 0.47. The factor is 4 in t. It is lost to counting, not to physics.

Correction made while writing section 3: I do not claim that an absolute surface sum must diverge below t = 0.47. What is on file is weaker: an absolute sum needs t times the surface growth rate below 1, and the best count on file is 5 (simple sheets), so t < 1/5. A method that reaches t = 0.47 must beat that count by a factor 2.4, or use positivity (a spectral or variational structure), or expand around a law that is not Haar.

### 2.5 The nearest false models are all first-order (CITED: rows 1838, 1844, values verified there by the readers)

| Model | Fails at | Kind |
|---|---|---|
| 4D compact U(1), Wilson | beta = 1.0111 | bulk transition (weakly first order) |
| 5D SU(2), Wilson | beta about 1.64 | bulk first order |
| K7: 4D SU(2) mixed fundamental-adjoint | first-order line; end point near (beta_F, beta_A) = (1.5, 0.9), recalled | coexistence; purity at most about 1/2 |
| 4D SU(2), Wilson | none; crossover peak 2.23 | the shadow of the K7 end point |

So on band B the competitor is not a long correlation length. It is coexistence of a strong-coupling-like and a weak-coupling-like phase, each with a correlation length of order one. A tool for band B must show that the Wilson axis beta_A = 0 has one phase. It must lose its margin as beta_A rises to the K7 line, and it must fail for U(1) at 1.011 and for 5D at 1.64.

### 2.6 Requirements for a band B tool (ARGUED from 2.2 to 2.5 and from row 1326)

- (B1) No supremum over the exterior of a thin set (CA-FAIL).
- (B2) Priced on invariant channels (tubes, t^4), not on link paths (Lemma FLOOR, Lemma U4).
- (B3) Its evaluator reads the Wilson law itself ("in-law") and is neither exact contraction (Lemma DIM, row 1326: at least 2^(2 abs(slice) + 1)) nor a certificate on a patch smaller than a seed box (Theorem O with Remark OS, rows 760, 1326).
- (B4) It reads the distance to coexistence: it fails on the K7 line, for U(1) at 1.011 and in 5D at 1.64.

Status: step 2 done.

## 3. One verdict per tool family

Columns B1 to B4 are the requirements of 2.6. "A" means the family can act on band A only. All verdicts are ARGUED from the rows cited; none is a new theorem.

| # | Family | B1 no thin-exterior sup | B2 invariant price | B3 evaluator | B4 reads coexistence | First failing step | Verdict |
|---|---|---|---|---|---|---|---|
| F1 | Worst-case blocks, thin or planar (rows 836 to 1854) | no | no (links) | yes: planar blocks are exactly computable | no | false above 1.0109 (CA-FAIL); pin rule 0.52 | A; can gain at most about 0.44 in beta |
| F1' | Worst-case fat cubes (Remark FAT; Martinelli-Olivieri type) | yes | no | **none**: an integral over all links of a 4D cube with a supremum over the exterior | no | the base case at one cube | not a tool today |
| F2 | Annealed block criterion (row 845 AG; (DEC) row 1858) | yes | no | moments along the heat-bath chain; no supplier | no | link gains stay above 1 on gauge directions (Lemma FLOOR); `gap-strong-typical-fable.md` L112: every L^2 form is a supremum over exteriors again | A at best; row 1858 expects less than 0.1 |
| F3 | Surface (polymer) expansion with sharp counting | yes | yes (t per plaquette) | exact enumeration plus a counting lemma | no | counting: needs growth below 1/t; code on file has about 16, simple sheets 5 | A; below about 0.8 |
| F4 | LOOPEQ contraction (rows 1714, 1726) | yes | yes | exact rationals | no | absolute contraction ends at 0.276; obstruction at b >= 1/4 | A, below the edge |
| F5 | Chessboard, RP alone (ORD-S, CB-S, SHEET) | yes | yes | crude energy-entropy bounds | partly (SHEET fails on K7, row 1834) | gives means and rare events, never decay; nothing is rare for beta in (1, 2) | supporting only |
| F6 | SD + RP certificates (ISO-SD; (BOOT_eps) of row 708) | yes | yes | SDP with a Lean-checked dual | **yes** (`gap-mid-max.md` L86: the proof object changes with the weight) | Theorem O with Remark OS: the patch must be a seed box; the needed bound on the coupling integral of the plaquette shift is log(450/449)/(96 n^4), about 6e-9 at n = 8 (Remark OS of row 1326 with the sufficient defect of `gap-purity-bootstrap-compare-astra62.md` RESULT, author only); published precision is about 1e-3 (`gap-mid-max.md` L87) | right kind, out of reach by size |
| F7 | Exact contraction on a seed box | yes | yes | exact | yes | Lemma DIM: 10^65 for the smallest pair | no |
| F8 | Scale chain, one or two exact-marginal block steps (rows 1751, 1781, 1810, 1812, 1834) | yes if the class is in-law | depends on the map | **none** for the block law at order one ((G-k) open; BG-SD-FLOW dead for the straight pin) | not yet | closure of a class under one step; (IR-X) for effective actions | the band is 1.7 doublings (2.3), so two steps would do; no step exists |
| F9 | Computer-assisted fixed point | n/a | n/a | n/a | n/a | no fixed point: the band is a crossover, not a critical point; a fixed-point proof applies to a hierarchical or one-dimensional map, and the hierarchical flow is group-blind (`parts/gap.md` L237) | wrong kind for this band |
| F10 | Transport in the coupling at one periodic box: Theorem TR, Corollary TR1 (row 708; thermal form row 1522) | **yes** | **yes** (traces of T) | one inequality (VIR_K) between two thermal expectations of the bare Wilson box | **yes**: K is the rate of fall of the levels; it is infinite exactly at a level crossing with the vacuum | (VIR_K) with K at most log(b/(2 t_0))/(beta_1 - beta_0); trivial bound abs(B)/m; convexity gives a square root (Lemma SQ, row 1522) | the only family that meets B1, B2 and B4 with a consumer that is PROVED and checked (row 709); input open after five attacks |
| F11 | Correlation inequalities, FKG, OSSS sharpness, random-cluster | yes | yes | differential inequality in beta | yes | 4D SU(2) has no FKG or Griffiths structure (`gap-compress-opus.md` RESULT); the Z_2 split (Mack-Petkova) gives frustrated couplings | no; would work for Z_2 |
| F12 | Weitz-type tree recursions, zero-free regions by ratio contraction | no for pinned forms; **yes** for hereditary forms (sub-complexes with free boundary; a sub-complex cannot pin a link, so CA-FAIL does not apply; ARGUED, mine) | yes if run on plaquette ratios | recursion on Z_K / Z_(K - p) | no | every induction scheme I know bounds the ratio in absolute value, which is F3 again | no tool; the hereditary remark is the only new point |

Reading of the table (ARGUED).

1. Band A has working tools (F1, and F3 as a second). They cannot leave band A: F1 by a proved ceiling, F3 by counting.
2. For band B no family has all four columns and an evaluator. F10 has the first, second and fourth and a checked consumer. F6 has all four and no feasible size. F8 has the right length (two steps) and no step.
3. Fixed points (F9) and long multiscale expansions answer a different question. The band is short and has no critical point. The competitor is coexistence (2.5).

Status: step 3 done 2026-11-29T19:23:43Z (date -u, read in the step before this text was written).

## 4. Answer and best candidate

### 4.1 What kind of tool (ARGUED)

- **Band A (0.502 to about 0.94; proved limit 1.0109).** The present kind works: worst-case planar blocks (F1). A surface expansion with sharp counting (F3) is a second kind; it would give constants that are not near-vacuous and small tori, but its code on file stops at 6/25. Neither can enter band B.
- **Band B (about 0.94 to 2.2).** The tool must be a statement about periodic boxes of the bare Wilson law that reads the distance to coexistence. Three shapes of it are on file. None has its input.
  1. Transport in the coupling at one box: Theorem TR and Corollary TR1 (row 708, checked row 709). Input: one thermal inequality (VIR_K).
  2. One or two exact-marginal block steps into the proved strong region (row 1751). Input: a block law at order one.
  3. A sum-of-squares certificate for (BOOT_eps) with (SYM) (row 708, C-E). Input: a certificate of the size of a seed box.
- Running-coupling expansions and computer-assisted fixed points are the wrong kind here: the band is about 1.7 doublings long and has no critical point (2.3, 2.5).

### 4.2 Best candidate: transport in the coupling (F10)

Why it ranks first (ARGUED). (a) Every object is the bare Wilson transfer operator on a periodic cube; the Lean objects exist (`Transfer.lean`). No class of effective actions has to be closed, and (IR-X) is not needed. (b) The consumer is proved and checked. (c) At a fixed coupling the box side b is free, so the input may lose a factor that grows like log b. (d) The input is false exactly where a level crosses the vacuum, which is the competitor of 2.5.

It is not new. It is row 708. What this row adds is the statement in the constants of the band, its room, and one more failed attack (4.4).

**First lemma, (VIR-band) (GUESSED; open; a specialisation of (VIR_K) of Theorem TR, `gap-mid-max.md` L120, with Remark CH at L134, to Corollary TR1 at L150).** Notation of row 708: T_B(s) is the transfer operator of the periodic cube B at coupling s, lambda_0 its largest eigenvalue, G(t; B; s) = log Tr (T_B(s)/lambda_0)^t for real t >= 4.

> Let b = 2^20, B = b^3, a = 2^19, t_0 = 20, beta_0 = 1/25600, beta_1 = 11/5. There is a continuous K >= 0 on [beta_0, beta_1] with integral at most log(a/t_0) = 19 log 2 - log 20 (about 10.17) such that for every s in [beta_0, beta_1) and for t = t_0 exp(integral of K over [beta_0, s]):
>
> limsup as h decreases to 0 of (G(t; B; s + h) - G(t; B; s))/h <= - K(s) t (dG/dt)(t; B; s).

By Lemma 4.2 of row 708 the left side is 6 t abs(B) (abar_inf - abar_t) outside a countable set, and - dG/dt is the thermal energy eps_t >= 0. So the lemma says: **on the cold cube, the mean plaquette action of the thermal box lies below that of the vacuum box by at most K(s) eps_t / (6 abs(B)).** Only the characteristic time is needed (Remark CH, CITED).

Consequence (CITED: Corollary TR1, PROVED in row 708, checked in row 709 by a different model of the same provider): S(a; b^3; 11/5) < 5.1e-4 < 1/1650, and m(L^3) >= 0.12/b for every L >= 32 b. The same holds at every beta_1 below 11/5 with the same b. This would move the strong edge to 2.2 in one step, untwisted, on cubes of side at least 2^25.

Room (GUIDE, floats, values recalled in row 708 L158; not a proof step). The true rate is the logarithmic fall of the mass: about 1/(s log(4/s)) at small s, about 1 in the middle of the band, about 3.3 near 2.3. Its integral from 1/25600 to 2.2 is log(m(beta_0)/m(2.2)), about log(46/1.6) = 3.4. The lemma allows 10.17. So K may be three times the true rate. The trivial bound is K = 12 abs(B)/(energy of the lowest level), about 10^18 to 10^19 (abs(B) = 2^60). Lemma SQ of row 1522 (`gap-r11-thermal-solve-fable.md` 4.1) gives a square root in place of the factor abs(B). The lemma needs K of order 1 to 10.

### 4.3 Readings (ARGUED; the class statements are CITED)

- **U(1) twin.** Theorem TR and Lemma 4.2 use only the transfer structure, so they hold for 4D Wilson U(1) (CITED: `gap-r11-thermal-solve-fable.md` 5.1, everything up to Proposition CB1 holds for Wilson compact U(1)). Corollary TR1 needs a strong-coupling seed in addition; U(1) has one with other constants (ARGUED). (VIR-band) for U(1) with any b and any beta_1 in the Coulomb phase would give a mass gap there. That is false at theorem grade for large beta (Guth; Frohlich and Spencer; CITED, UNVERIFIED here; row 1066 uses beta >= 2^14 in the Villain form) and at belief grade above 1.011. So (VIR-band) passes the twin test as a statement: it must fail for U(1). Every proof of it must contain a line that is false for U(1). On the band itself U(1) binds at belief grade only (`gap-bridge-exercise-opus.md` 6c).
- **5D.** The consumer is dimension-blind. 5D SU(2) has a bulk first-order transition near 1.64 (row 1838). A collective level of the box crosses the vacuum there, so K is infinite at that point. A proof must read the dimension before 1.64.
- **K7.** On the first-order line of the mixed weight the same happens (row 708 L207, L357; RECALLED there). A proof must use a property of the Wilson weight that an adjoint term destroys. Row 708 names the only exact one known: the weight is log-linear in x = (1/2) tr U_p, so each one-link law is fixed by the staple sum.
- **Summary.** As a statement the candidate reads group, dimension and weight in the right way. The cost is that no class argument, no group argument and no dimension-blind argument can prove it.

### 4.4 One more failed attack on the input (this row; arithmetic PROVED, the model of the level ARGUED)

Idea: a continuity argument. Assume the seed at coupling s at size n. Use it as an a priori bound for the rate at s, move to s + ds, repeat.

Where it fails. The dangerous term of (VIR_K) is one collective level: energy abs(B) phi above the vacuum and slope -6 abs(B) Du in the coupling, with Du <= 2 (a second phase of the box, free-energy distance phi per site). Its rate is 6 Du/phi. The seed at size n, S(n; (2n)^3) < 1/1650, bounds its weight on that box: exp(-8 n^4 phi) < 1/1650, so phi > 0.926/n^4. Hence the a priori rate is K <= 12 n^4/0.926 < 13 n^4. In Theorem TR the time, and with it the seed size, grows by tau' = K tau. With n = tau: n' <= 13 n^5, so n^(-4)(s) >= n_0^(-4) - 52 (s - s_0). The bound is lost after

    s - s_0 = 1/(52 n_0^4) <= 1/4212, about 2.4e-4 (n_0 >= 3).

So a seed controls a second phase only at its own size, and the control degrades as the fifth power. The reach is 2.4e-4 in beta for any start. The larger cubes that Theorem S supplies at the same coupling do not help: on a larger cube the same level is higher and steeper in the same ratio. A bound for the collective level needs data from smaller boxes at the same coupling, and no theorem on file runs downward in the box size.

This agrees with row 708 Way 3 (no proof from the class) and with the note of row 1522 (every bound that treats one level or one expectation alone keeps the factor abs(B)). It adds the reach number and the direction of the missing information (downward in size).

**Filter for later proposals (ARGUED).** A proposed proof of (VIR_K), in any form, states first how it bounds one level with energy abs(B) phi and slope 6 abs(B) Du. If it uses only data at the same coupling on the same or on larger boxes, it fails.

### 4.5 The cheapest test that would kill the candidate

- **Exact, by hand, free (the test to run on every proof idea).** Transcribe the idea to Wilson U(1) and to the K7 weight. If no line fails, the idea is dead. Row 708 Way 3 and the class of `gap-seed-shape.md` 4.1 (Ising) are the worked example.
- **Of the statement.** (VIR-band) follows from the believed picture with a factor 3 of room (4.2), and b is free. So no finite run can kill it by size. It dies only if the rate on cold cubes grows faster than log b. A guide run can test that: measure the plaquette shift abar_inf - abar_t at two sides b and 2b at the same cold t, at s = 1.0, 1.5, 1.9, 2.2. Pass: abs(B) (abar_inf - abar_t) is the same at both sides within errors (a cloud of fixed size). Fail: it grows like a power of b. I did not run it. The believed picture (a dilute thermal gas of massive states, each with a plaquette cloud of fixed size) predicts the pass, so the run would add little; I did not check the pressure digest `gap-hcrate-read-opus.md` against it. No numeric job was started in this row, and memory_pressure was not needed.
- **Of the route.** The route is dead as a proof route if no property of the Wilson weight can be turned into an inequality for a collective level. Rows 708 (three ways, `gap-mid-max.md` 4.4) and 1522 (four attacks, its Section 4) and 4.4 here found none. Rows 934, 1517 and 1520 attacked the same input in other variables (CITED from the RESULT texts as I recorded them earlier; not re-read in this session). I name no new property.

### 4.6 What I did not find (negative results of this row)

- No tool on file or in the literature I know carries a proved estimate across band B. The three shapes of 4.1 each wait on an in-law input at order-one coupling.
- No first lemma below (VIR_K), the block law (G-k), or the certificate (BOOT_eps) was found. Three blind ideas of this session were on file already: transport in the coupling (row 708), the electric and magnetic split with K = 1/s (row 708 Way 1, false by the GUIDE values), the ground-state Markov form of the thermal shift (row 1522 4.4).
- New and small: the split of the band at the CA-FAIL ceiling for the present edge family (2.2); Remark FAT (2.2); the hereditary remark (F12); the width of 1.7 doublings (2.3, GUESSED values); the failed continuity attack with its reach (4.4).

Status: step 4 done.

## 5. Ladder note, credits, result

Written 2026-11-29T19:26:46Z (date -u).

### 5.1 For the lead (ARGUED)

1. **Endpoints.** Neither endpoint moved. Strong edge 0.50212 (row 1854, check 1865); wide scope 0.438 (row 1840, check 1871). Weak edge y_F > 2^2800.
2. **The edge rows have a proved limit.** Every criterion with a supremum over the exterior of a thin or planar block is false above 4 G_3 = 1.0109 (Proposition CA-FAIL, row 1072, checks 1074 and 1075), and is believed false above about 0.94. The present method family can gain at most about 0.44 to 0.51 in beta. It cannot cross the band. Its pin rule stops at 0.52 (row 1854); the limit above is independent of the pin rule.
3. **Band B (about 0.94 to 2.2) has no tool.** The kind that fits is a statement on periodic boxes of the bare Wilson law that reads the distance to coexistence. Its best shape on file is Theorem TR with Corollary TR1 (row 708). The input (VIR_K) is open after the attacks of rows 708 and 1522 and of 4.4 here.
4. **Do not queue:** another blind tool-design pass on the band (this is the sixth that returns shapes on file: rows 1386, 1402, 1517, 1818, 1832, 1867); a running-coupling expansion or a fixed-point row for this band (wrong kind, 2.3 and 2.5); a (DEC) row for the sake of the band (row 1858 L141).
5. **Worth a row, if any:** (a) a proof row that starts from the filter of 4.4: find data on boxes SMALLER than the seed box at the same coupling that bound a collective level. The only exact property of the Wilson weight on file for it is log-linearity in (1/2) tr U_p (row 708 L357). (b) For band A: larger planar blocks while they pay; a surface expansion only if non-vacuous constants or small tori are wanted there.
6. **Twin of this row:** Neon row 1872 has the same brief. I did not read its output.

### 5.2 Credits

- Proposition CA-FAIL: row 1072 (Claude Opus 5.5), checks 1074 and 1075 (gpt-6-astra); it rests on Frohlich, Simon and Spencer (1976), CITED there, UNVERIFIED here.
- Theorem TR, Corollary TR1, (VIR_K), (NOCRIT), (BOOT_eps), the K7 remark: row 708 (`gap-mid-max.md`, Claude Fable 5.2 max), check row 709 (Claude Opus 5.5).
- Thermal form, Proposition CB1, Lemma SQ: row 1522 (Claude Fable 5.2).
- Theorem S, Theorem SH: `gap-crux-restate.md`, rows 698, 699, 705, 707; Lean rows 1508, 1525.
- Strong-edge rows: 836 (check 841), 1840 (Neon; check 1871 Opus), 1843 and 1854 (Astra; checks 1853, 1865 Opus), 1845 (Carbon; check 1848 Opus).
- Lemma FLOOR, Lemma U4, (DEC): row 1858. Theorem AG: row 845 (Opus), check 852.
- Lemma DIM, Remark OS: row 1326. Theorem O: row 760 (gpt-6-astra), check 762.
- Thresholds and nearest false models: rows 1838 (Luna) and 1844 (Grok, lead digest).
- Literature named, not opened in this row: Martinelli and Olivieri (strong mixing on regular volumes); Weitz (tree of self-avoiding walks); Kazakov and Zheng (bootstrap of lattice Yang-Mills); Mack and Petkova, Frohlich (centre split); Guth, Frohlich and Spencer (U(1) Coulomb phase); Bhanot and Creutz (K7). Each is UNVERIFIED here.
- The Lean consumer and the calibrated trajectory are the release of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), on Balaban's method. I did not open their repository in this row; nothing of it is used beyond the ledger's citations.

### 5.3 Not done

- No proof. No Lean. No numeric job. No literature fetch.
- I did not re-read rows 934, 1517, 1520 or the proofs of rows 708, 1072 and 1522; I read their statements and RESULT texts.
- The string-tension and mass values of 2.3 and 4.2 are recalled or taken from row 708's GUIDE lines.
- The model of one collective level in 4.4 is a heuristic picture of a second phase, not a theorem about the spectrum.

RESULT: no band endpoint moved (strong edge 0.50212, weak edge y_F > 2^2800), and no tool that carries a proved estimate from beta 0.5 to 2.2 was found or built. CITED and connected: the band splits at Proposition CA-FAIL (row 1072): every worst-case thin-block criterion, including today's strong-edge family, is false above 1.0109 (believed 0.94), so that family can gain at most about 0.5 in beta and never reaches 2.2. ARGUED: on the rest (band B) the theory is short-ranged (the band is about 1.7 doublings of the lattice spacing, GUESSED values) and the competitor is first-order coexistence (U(1) at 1.011, 5D at 1.64, the K7 line), so the fitting kind of tool is a non-coexistence statement on periodic boxes of the bare Wilson law, not a running-coupling expansion or a fixed-point proof; of twelve families only transport in the coupling (Theorem TR with Corollary TR1, row 708, checked 709) has a proved consumer and reads group, dimension and weight; its first lemma in band constants is (VIR-band): on the cube of side 2^20 the thermal plaquette shift is at most K(s) eps_t/(6 abs(B)) with integral of K at most 10.17 (true rate about 3.4, GUIDE). OPEN: (VIR-band) itself; one more attack failed here (a seed bounds a second phase only at its own size, n' <= 13 n^5, reach 2.4e-4 in beta), which shows the missing data must come from boxes smaller than the seed box; small new remarks FAT (fat cubes are not refuted by CA-FAIL but have no evaluator) and hereditary sub-complexes (not refuted, but every known induction is absolute).
