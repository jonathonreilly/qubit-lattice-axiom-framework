# Gap constraint audit (Opus, FINISH row 1907)

Auditor: Claude Opus 5.5, laptop lead subagent, 2026-11-29 (date -u). Lane head
`0a4392f2d` (branch claude/ym4d-hard-route). Read only. No proof, no Lean run, no
numeric job. This file is the only file written.

Owner rule (2026-11-29T22:56:21Z, `library/ladders/README.md`, last block): no
recalled or other non-Lean constraints. A constraint that steers the work counts
only when it is proved in the repository. This file lists the constraints that
steer the YM4D work now and grades each one at its source.

## Plan

1. Read the rule at the end of `library/ladders/README.md`.
2. Read the sources: `gap-band-ledger-opus.md`, `ladders/SU2.md`,
   `gap-purity-crux-card.md`, `gap-band-mid-fable.md`, `gap-vir-band-fable.md`,
   `gap-weak-design-fable.md`, FINISH.md rows 1839-1907.
3. List each steering constraint: statement, where it steers, grade, advice.
4. Check each grade at the source: open the Lean files, receipts and check
   files that the summaries cite.
5. End with a table and a RESULT line.

Status: all five steps done.

## 0. Grades and method

- **PROVED IN REPO**: a Lean file with a receipt, or a hand proof with a
  recorded cross-provider check. I give the files.
- **CITED**: a theorem from the literature that the repository does not rebuild.
- **ARGUED**: reasoning on file that no proof or check makes a theorem.
- **NUMERICAL/RECALLED**: simulation values, float guides, recalled numbers.

What I opened to grade (beyond the six sources and rows 1839-1907):
`gap-bridge-exercise-opus.md` L337-L341 and `gap-bridge-exercise-check-astra.md`
section 2 (CA-FAIL); FINISH rows 1072, 1074, 1075; `lean/strongedge/RECEIPT-BigBlockEdge.md`
and `BigBlockEdge.lean` L572-L580; `gap-strong-bigblock-astra62-check-opus.md`
(d); `gap-strong-typical-fable.md` L38-L144; `gap-strong-cluster-astra62-check-opus.md`
F0-F5; `gap-blockcrit-check-astra.md` section 9 and RESULT; `gap-gk-neon.md`
Theorem 6 and `gap-gk-neon-check-opus.md` RESULT; FINISH rows 1464, 1467, 1326,
1747, 1763, 1789, 1785, 1769, 1795, 1798, 1803, 1811, 1828 (RESULT texts);
`gap-weak-step-fable-check-grok.md` head and RESULT; `gap-bgsd-reconcile-opus.md`
L91-L101; `gap-verified-compute-sizing-fable.md` L165; `library/prior/gap-lit-u1.md`
L9-L31; `gap-skeleton-max-b.md` L134; `gap-crux-fp.md` L283; `lean/well/` listing.
I did not open the bodies of the Lean certificates beyond the line named, and I
did not re-derive any proof. A grade says what the record holds, not that the
mathematics is right.

## 1. Method ceilings and "route is dead" claims

### A1. CA-FAIL: worst-case thin or planar criteria are false above 1.0109

- **As used.** "Every worst-case thin-block criterion, including today's
  strong-edge family, is false above 1.0109 (believed 0.94), so that family can
  gain at most about 0.5 in beta and never reaches 2.2" (row 1867 RESULT).
  Owner refocus 22:35Z: "strong-edge work stops (local methods cap near 1.0)".
- **Steers.** Band split A/B (row 1867 section 2.2; SU2.md 19:37:46Z note);
  the target of row 1889; requirement (B1) of row 1867 2.6; row 1897 DROPPED;
  no new strong-edge rows.
- **Grade: CITED, with an ARGUED link.**
  - The reduction (pin two slices, get the 3D O(4) model) is proved in the
    repo: row 1072 (Opus), cross-provider check 1074 (gpt-6-astra) HOLDS AFTER
    CORRECTION, same-provider check 1075.
  - The load-bearing input is Fröhlich-Simon-Spencer 1976 (long-range order of
    3D O(4)). Check 1074 read the original but did not rebuild it: "FSS itself
    remains a named published input".
  - The repo proves the threshold only as 2 I3 < 2 (check 1074, hand bound
    I3 <= R/4 < 1). The value 1.0109 = 2 I3 uses the printed decimal of I3.
    The value 0.94 is the numerical 3D O(4) critical coupling.
  - Check 1074 corrects the scope: CA-FAIL refutes uniform strong mixing of the
    FULL link specification, over all link sets and exteriors. "This obstruction
    says nothing by itself against mixing restricted to gauge-invariant
    observables, cubes with a restricted boundary class, or typical boundary
    data."
  - The step "today's strong-edge criteria (rows 836-1885) imply that refuted
    property" is ARGUED (row 1867 2.2: "The strong-edge rows of today ... are
    of this kind"). Some of them use tori with periods >= 2^72 and fixed pin
    rules; nobody wrote the implication for each.
- **Advice: prove or demote.** (i) The implication from each criterion used
  (row 836 Theorem R, the pin rules of 1854 and 1885) to the refuted strong
  mixing: one hand row with a check; easy to medium. (ii) FSS on a finite
  periodic torus (reflection positivity, Gaussian domination, a finite Fourier
  sum): a real project, several proof rows and a large Lean file; hard. Until
  (i) holds, the cap "near 1.0" for this family is a guide, and the stop of
  strong-edge work is a budget decision, not a proved ceiling.

### A2. "Local block criteria stop near 0.5-0.55"

- **As used.** SU2.md 17:21:42Z; row 1867 brief; row 1885 brief ("appear to
  stop near 0.44-0.55").
- **Steers.** Direction row 1867 (the band-B search); the framing of band A.
- **Grade.**
  - PROVED IN REPO for ONE pin rule: ceiling 0.52 and b_hi = 0.502124603356
    (row 1854; `lean/strongedge/BigBlockEdge.lean` L572 `bigBlock_policy_ceiling`,
    receipt `RECEIPT-BigBlockEdge.md`: no axioms; check 1865 (d): "PROVED only
    for this pin rule with N >= 2^72"). It says nothing about other blocks or
    rules.
  - Lemma FLOOR (row 1858): author only, no check on file.
  - "0.5-0.55 for strips": GUESSED (row 1858 L130).
  - Counter-evidence on file: the edge moved to 0.5041 with another family
    (row 1885, check 1894).
- **Advice: demote** the general claim to a guide. Keep 0.52 for that rule.

### A3. Proposition CEIL: no worst-case vertex block works at beta >= 0.775

- **Grade: PROVED IN REPO.** Row 836 (Opus); check 841 (Codex astra), section 9:
  HOLDS AFTER CORRECTION, "a ceiling for this chosen majorant and GF's
  convergence test".
- **Steers.** Little now (row 1858 brief; the ledger 2.3).
- **Advice: keep**, with its method scope.

### A4. Absolute cluster series diverge from beta = 3/2 and 2 (row 1886)

- **Grade: PROVED IN REPO.** Row 1886 (Astra); check 1893 (Opus) HOLDS WITH
  CORRECTIONS, with independent exact replays (exhaustive support counts,
  predecessor counts). No Lean. Scope (check 1893 F4): the ABSOLUTE Mayer
  series of log Z for the elementary link gas (from 3/2, periods >= 4096;
  20/13, periods >= 10) and the face-cumulant gas (from 2; 21/10). "It says
  nothing about log Z itself, about the gap, or about a regrouped gas."
- **Steers.** Row 1892 (branched cumulants, edge 0.65); the "below the cell
  threshold" reading.
- **Advice: keep**, and quote it with its scope. It is not a limit on cluster
  methods in general.

### A5. Surface-count ceiling t < 1/5 and the series singularity |t| ~ 0.47

- **As used.** Row 1867 2.4: absolute methods stop near t = 0.125, "the truth
  extends to t about 0.47"; row 1886 brief: "toward the series radius
  t ~ 0.47".
- **Grade.** t < 1/5: ARGUED (best count on file is 5 for simple sheets).
  |t| ~ 0.47: CITED (Falcioni et al., via Grok row 1844, "not opened") plus
  lead float guides (row 1844). NUMERICAL/RECALLED as a target.
- **Advice: demote** to a guide.

### A6. LOOPEQ absolute-contraction obstructions (b >= 1/4, b >= 0.76)

- **Grade: PROVED IN REPO.** Row 1726 (Astra); check 1747 (Opus) HOLDS, with the
  correction that both obstructions exclude absolute contraction only.
- **Steers.** LOOPEQ stays a base at 0.276 (SU2.md "Kept").
- **Advice: keep.**

### A7. Curvature and Bochner methods fail above beta = 17/9

- **Grade: PROVED IN REPO**, method only. Row 1812 Theorem 5 (Neon); check
  1819 (Opus) HOLDS AFTER CORRECTION (Gamma_2 = 68 - 36 beta by exact replay).
- **Steers.** G-k rung; row 1867 F family "Knabe, Witten, Bakry-Emery".
- **Advice: keep.**

### A8. Theorem WELL and CHIMNEY-WELL: no beta-uniform sup-form block gap

- **Grade: PROVED IN REPO (Lean).** `lean/well/WellCert.lean` (row 1763) and
  `lean/well/ChimneyCert.lean` (row 1789): axioms propext, Classical.choice,
  Quot.sound only. Persistence and barrier scaling are hand proofs (checks 1757
  Astra, 1786).
- **Steers.** S2 repair (marks on fine plaquettes), SW ladder, row 1801 ff.
- **Advice: keep.**

### A9. KL-WALL: finite-range RP plus sum-rule duals cannot bound Y_out(0+)

- **Grade: PROVED IN REPO.** Row 1787 (Neon); check 1811 (Opus): HOLDS after a
  repaired moment step. The added claim "(G-k) is a PREREQUISITE" is ARGUED
  (check 1811: "FAILS as PROVED").
- **Steers.** S2k KILLED; G-k queued as a prerequisite.
- **Advice: keep** KL-WALL. **Demote** "G-k is a prerequisite" to a guide.

### A10. "The regular set is rare below beta about 10"; "no weak design reaches beta 1 to 10"

- **As used.** Row 1895 section 8 and RESULT: "A weak step does not reach beta
  of order 1 to 10"; "no step of this class goes below about 5 x 10^3 with this
  block, or below about 10^2 with any block (GUESSED)". Owner refocus 22:35Z:
  "effort goes to the middle (about 1 to 10^4)".
- **Steers.** The refocus itself; the scope of CURV-L (rows 1901, 1902, 1906);
  the split of work between weak side and middle.
- **Grade.**
  - Core PROVED IN REPO: REG-RARE (row 1812 Theorem 6, Neon; check 1819 Opus
    HOLDS, exact rationals by two methods). It says: at beta in {2, 4, 8} the
    probability that ALL links of the torus are regular is at most
    (1 - p(beta))^(|Lambda|/2). Scope (check 1819): "the global regular set".
  - The jump from REG-RARE to "a weak step cannot reach beta 1 to 10" is
    ARGUED. A global set is rare at every beta in a large volume; a weak step of
    Balaban type pays large fields locally, so global rarity does not decide it.
    The number 10 rests on a recalled mean plaquette cost 3/(4 beta) (row 1895
    section 8). "About 10^2 with any block" is GUESSED.
- **Advice: demote** "beta about 10" and "10^4" to guides. If the plan keeps
  relying on it, prove a LOCAL statement: a lower bound on the probability that
  one fixed cell is not regular, uniform in the exterior, at beta in [2, 10],
  and show that this kills the mark budget of CURV-L. One row; medium.

### A11. Weak floor y_F > 2^2800

- **Grade: PROVED IN REPO**, as a checked reading of a kernel-checked release.
  Row 1464 (Opus) read the Sussman-Alpoge YM4 Lean release 3932084a9b82; check
  1467 (Astra) HOLDS. It is a lower bound on an EXISTENTIAL floor of the
  release's construction. It is not a floor of the physics.
- **Steers.** The band ledger weak endpoint; every weak-side row.
- **Advice: keep**, quoted as "the release covers nothing below 2^2800".

### A12. The release's step form cannot go below 2^2881 (2^8089 with its margins)

- **Grade: PROVED IN REPO**, scope: the release's step form. Row 1847 (Fable);
  Grok check (`gap-weak-step-fable-check-grok.md`) HOLDS, HOLDS AFTER CORRECTION
  on printed intermediates. The "Lean elaboration of 26 scratch-edited files"
  of row 1847 is not in the repo and counts for nothing here.
- **Steers.** "The weak edge does not move inside the release's construction"
  (SU2.md 14:01Z), which sent the weak side to new constructions (rows 1850,
  1855, 1859, 1860 ff.).
- **Advice: keep.**

### A13. Row 1842: step admission and terminal separation each block a floor below 2^2800

- **Grade: ARGUED** (author only, hand proofs, unchecked). Its step half is
  superseded by A12. The terminal-separation half has no check.
- **Steers.** Rows 1846, 1847.
- **Advice: demote**, or check the terminal-separation half (cheap) if a row
  again tries to lower the release floor.

### A14. Weak-step no-gos FL2, FL3, FL3b, FL3c

- **Grade: PROVED IN REPO.** Rows 1766, 1793, 1796, 1799 (Astra); checks 1769,
  1795, 1798, 1803 (Opus) HOLD, each scoped to its route or family. The FL2b
  enclosures are in Lean (`lean/floor/FL2bEnclosure.lean`, row 1792).
- **Steers.** A new weak step must lie outside these families (ledger 5.2 (4)).
- **Advice: keep**, with the scopes of the checks.

### A15. Today's weak-road negatives

- Row 1861: (E3) false for the exactly carried readout; check 1866 (Astra)
  HOLDS for the obstruction (and FAILS the identification with STEP-1).
- Row 1870 (11): no 32/sqrt(y) operator bound; check 1877 (Opus) HOLDS.
- Row 1874 (11): no fixed complex tube across the sharp cutoff; check 1881
  (Opus) HOLDS.
- Row 1878: diagonal data cannot give v; the raw exterior law is not Lipschitz
  in the coarse field; check 1887 (Opus) HOLDS.
- **Grade: PROVED IN REPO** (hand, cross-provider). **Steers.** The CURV-L
  design (row 1895 F3, F4). **Advice: keep.**

### A16. Row 1860's single-window split fails (b^0 above c + 1/16)

- **As used.** Row 1883: b^0 in [0.752295, 0.796663]; "row 1860's single-window
  split FAILS". CURV-L moves the window to c + 100/243 +- 1/16.
- **Grade: NUMERICAL** (a rigorous interval run, but outside Lean). Check 1903
  (Opus) HOLDS WITH CORRECTION; it replayed 5.8% of the 48-point grid and
  labels the failure "ARGUED: integer check outside Lean". The SU(2) entry
  centring at c + 100/243 is a float guide (row 1895 6.2).
- **Steers.** Row 1860's design dropped; CURV-L ladder; rows 1902, 1906.
- **Advice: prove.** Replay the whole interval run, or encode the finite
  arithmetic in Lean. Medium (about 1.8 h of compute for the replay; a Lean
  interval encoding is heavier). It decides the weak design directly.

### A17. BG-SD-FLOW is dead for the straight pin

- **As used.** SU2.md 15:00:04Z: "dead for the straight pin at every kernel
  strength (fails the U(1) twin)".
- **Grade: ARGUED.** `gap-bgsd-reconcile-opus.md` L91: "Dead ... ARGUED, resting
  on these parts". The lower bound Delta y >= beta/16 for 4D U(1) is PROVED by
  the author (row 1851, Opus, no later check). The kill needs U(1) to be
  gapless at beta = 4, 8. That is numerical belief at those couplings (see C1).
- **Steers.** The BAND rung; the SD + RP engine was set aside.
- **Advice: demote** the kill to a guide. Under the new rule the engine is not
  refuted; it is undecided.

### A18. TERM fails as a port

- **Grade: PROVED IN REPO.** Rows 1825 (Luna) and 1828 (Opus) agree: the purity
  boxes are not cubic, and 1024 | l is not of the form 2 L^m. This is a fact
  about the Lean definitions.
- **Steers.** STEP-1 moved up (SU2.md TERM row). **Advice: keep.**

### A19. "No bridge from large N to N = 2" (four ladders parked)

- **Grade: ARGUED.** Direction rows 1779 (Astra), 1781 (Neon); check 1785 checks
  their PROVED pieces, not this claim.
- **Steers.** LD, PS, THM-T and large-N LANGEVIN PARKED.
- **Advice: demote** to a guide. A parking decision needs no proof, but it is
  not a no-go.

### A20. One collective level: "a seed controls a second phase only at its own size"

- **As used.** Row 1867 4.4 (reach 2.4e-4 in beta; filter "data must come from
  smaller boxes"); row 1888 (Arithmetic TW, "the burden ends at the smallest
  box").
- **Grade: ARGUED.** The model of one collective level is a heuristic picture
  (row 1867 5.3; row 1888 section 7). Check 1890 (Astra) HOLDS WITH CORRECTIONS
  on the finite-box lemmas, but "the low-action estimate does not identify a
  collective level".
- **Steers.** The brief of row 1888; the filter for every (VIR_K) proposal.
- **Advice: demote** the filter to a guide. Keep Lemmas LD, NOORD, BC
  (author proofs, check 1890).

### A21. "Certified computation: NO" (Lemma DIM, Remark OS)

- **Grade.** Lemma DIM (the invariant space of a slice has dimension at least
  2^(2|Sigma| + 1)): PROVED by the author, elementary, unchecked (row 1326
  L165). "Exact contraction costs at least that much" and "best method": ARGUED.
  Remark OS: author only, unchecked.
- **Steers.** Row 1867 F6, F7 verdicts; row 1888 section 6 item 2.
- **Advice: demote** the decision to a guide. Lemma DIM is a cheap Lean target if
  someone wants it; it bounds exact contraction only.

### A22. "Fixed-point and running-coupling tools are the wrong kind for the band"

- **Grade: NUMERICAL/RECALLED.** It rests on "the band is about 1.7 doublings"
  (row 1867 2.3, GUESSED, recalled string tensions) and on "the competitor is
  first-order coexistence" (2.5, from the numerical twins).
- **Steers.** Row 1867 F8, F9; no fixed-point row was queued.
- **Advice: demote.**

### A23. STEP-1 pays under 1.5 percent; weak boxes are deconfined

- **Grade.** "At fixed physical size the box coupling is order one": PROVED IN
  REPO as a checked reading of the Lean release (check 1831). "Under 1.5
  percent of 20.1 e-folds": ARGUED on a two-loop form that is CITED, not proved
  (row 1832 3.1). Carbon's deconfinement wall: ARGUED (check 1875).
- **Steers.** STEP-1 classed as "entry and sign, not an engine"; the BAND rung.
- **Advice: keep** the check-1831 fact; **demote** the percentages and the wall.

## 2. Target values

### B1. Crossover 2.2 / 2.23

- **Grade: NUMERICAL** (Engels-Scheideler 2.23(2), read by Luna row 1838).
- **Steers.** Upper end of band B; (VIR-band) with beta_1 = 11/5 (row 1867);
  briefs of rows 1867, 1872, 1885; the claim "move the strong edge to 2.2 in
  one step".
- **Advice: demote** (the owner rule names it a guide). The proved target is
  only that the two proved edges meet; a strong edge at 2.2 is not that.

### B2. The target itself: 457/625, time n/512, 1024 | l

- **Grade: PROVED IN REPO (Lean definitions).** `lean/gapchain/GapChain/Purity.lean`
  L25-L29, `PurIo.lean` L25; consumer `Offset.lean` L701, kernel-checked
  (rows 1679, 1681 per the crux card).
- **Advice: keep.**

### B3. Scale numbers: m l about 12,000; 20.1 e-folds; 5-6 or 3-4 doublings

- **Grade: NUMERICAL/RECALLED.** Row 1672 (GUESSED), row 1832 3.1 (GUIDE values).
- **Steers.** The framing "deep-infrared statement" (crux card section 2); the
  budget table of the ledger 4.3; STEP-1's share (A23).
- **Advice: demote.**

### B4. "The middle is about 1 to 10^4"

- **Grade: ARGUED**, from A1 or A2 (strong side) and A10 plus the GUESSED floors
  1e4-1e6 of row 1859 (weak side).
- **Steers.** Owner refocus 22:35Z; rows 1901, 1902, 1904.
- **Advice: demote.** In proved terms the band is (0.50212 or 12/25 by scope,
  y_F) with y_F > 2^2800.

## 3. Twin failures

### C1. 4D compact U(1) has a Coulomb (massless) phase

- **Grade.** At large beta: CITED. Fröhlich-Spencer 1982 was read in full by the
  reader (`library/prior/gap-lit-u1.md` L9, L31); Guth 1980 only as an
  abstract (L17). Neither is rebuilt here. Row 1066 uses the Villain form at
  beta >= 2^14. At beta = 1.0111 and in the range 1 to 10: NUMERICAL (Arnold et
  al., row 1838; check 1074's "U(1) range correction": belief grade only).
- **Steers.** The twin test (crux card section 3); gate tests (g1)-(g6); the
  pre-filter (Q3); the ladder rule for every rung; S5 PARKED through (U1-TRAJ);
  the BG-SD-FLOW kill (A17); "supporting input, not group-reading" labels on all
  strong-edge rows; requirement (B4) of row 1867.
- **Advice.** The logic "a step that U(1) satisfies verbatim cannot alone give
  the gap" is sound only where U(1) is gapless at theorem grade. On the
  trajectory (weak coupling) that is CITED; at order one it is a guide. Cheap
  replacement for weak-coupling uses: the free lattice Maxwell field is
  massless, which is elementary and Lean-checkable; but check 1821 warns that
  this is the wrong limit for some readouts, so each use must name its limit.
  Rebuilding Fröhlich-Spencer is hard (a long multiscale proof).

### C2. 5D SU(2) bulk first-order transition near 1.64

- **Grade: NUMERICAL** (Creutz, via row 1838).
- **Steers.** (B4) of row 1867; the readings demanded in every brief up to row
  1906; (Q3).
- **Advice: demote** (owner rule).

### C3. K7: the SU(2) fundamental-adjoint first-order line ending near (1.5, 0.9)

- **Grade: NUMERICAL/RECALLED** (Bhanot-Creutz; `gap-skeleton-max-b.md` L134:
  "recalled from simulations, not rigorous").
- **Steers.** The 07:21:12Z ladder rule ("the rung must read the weight through
  numbers"); (B4); row 1888 (R4).
- **Advice: demote** (owner rule).

### C4. 4D SU(5) first-order bulk transition

- **Grade: NUMERICAL** (Lucini-Teper-Wenger, "not opened", row 1888 (R4)).
- **Steers.** Row 1888 (R4): "log-linearity cannot be the deciding property; a
  proof needs a numerical margin that reads N = 2, d = 4 and beta_A = 0".
- **Advice: demote**; (R4) becomes a guide.

### C5. 3D compact U(1) is gapped (the "must agree" twin of (Q3))

- **Grade: CITED** (Polyakov; Göpfert-Mack, via row 1838).
- **Steers.** The pre-filter (Q3) only.
- **Advice: demote** to a guide with C1-C4.

## 4. Other steering readings

### D1. "Both weak roads wait on one object, the interacting return"

- **Grade: ARGUED** (rows 1874, 1878 RESULT texts; checks 1881, 1887 check the
  proofs, not this reading). **Steers.** Rows 1899, 1900. **Advice:** keep as a
  guide; it is a description, not a constraint.

The crux-card rule "equivalent is not progress" is a method rule, not a
mathematical constraint. I do not grade it.

## 5. Table

| # | Constraint | Grade | Steers (rows) | Advice |
|---|---|---|---|---|
| A1 | CA-FAIL: worst-case thin criteria false above 1.0109; "cap near 1.0" | CITED (FSS) + ARGUED link; repo proves threshold only < 2 | 1867, 1889, 1897 dropped, 22:35Z refocus | prove link (easy-medium) or demote; FSS hard |
| A2 | local criteria stop near 0.5-0.55 | PROVED for one pin rule (0.52, Lean); rest GUESSED | 1867, 1885 brief | demote |
| A3 | CEIL 0.775 | PROVED (836/841) | 1858 brief | keep |
| A4 | absolute series diverge from 3/2, 2 | PROVED (1886/1893), scoped | 1892 | keep |
| A5 | t < 1/5 count; series radius 0.47 | ARGUED; CITED unopened + floats | 1867, 1886 brief | demote |
| A6 | LOOPEQ obstructions | PROVED (1726/1747) | LOOPEQ base | keep |
| A7 | Bochner fails above 17/9 | PROVED (1812/1819) | G-k | keep |
| A8 | WELL, CHIMNEY-WELL | PROVED (Lean, lean/well/) | S2, SW | keep |
| A9 | KL-WALL; "G-k prerequisite" | PROVED; ARGUED | S2k, G-k | keep; demote second |
| A10 | regular set rare below about 10; no weak step at beta 1-10 | REG-RARE PROVED (global set, beta 2, 4, 8); extension ARGUED/GUESSED | 1895, 22:35Z refocus, 1901-1906 | demote, or prove a local form (medium) |
| A11 | y_F > 2^2800 | PROVED (1464/1467, Lean release reading) | ledger, all weak rows | keep |
| A12 | release step form: x > 2^2881, 2^8089 | PROVED (1847/Grok check) | 1850 ff. | keep |
| A13 | row 1842 double block | ARGUED (unchecked) | 1846, 1847 | demote |
| A14 | FL2, FL3, FL3b, FL3c | PROVED (checks 1769-1803; FL2b Lean) | weak designs | keep |
| A15 | rows 1861, 1870, 1874, 1878 negatives | PROVED (checks 1866, 1877, 1881, 1887) | CURV-L | keep |
| A16 | single window fails, b^0 in [0.7523, 0.7967] | NUMERICAL (interval, not Lean, 5.8% replayed) | 1895, 1902, 1906 | prove (medium) |
| A17 | BG-SD-FLOW dead | ARGUED (U(1) twin at beta 4, 8) | BAND rung | demote |
| A18 | TERM fails as a port | PROVED (1825/1828) | STEP-1 | keep |
| A19 | no bridge large N to N = 2 | ARGUED | LD, PS, THM-T, LANGEVIN parked | demote |
| A20 | one collective level; smaller-boxes filter | ARGUED (check 1890 caveat) | 1888, VIR filter | demote |
| A21 | certified computation NO (Lemma DIM) | DIM PROVED unchecked; cost ARGUED | 1867 F6/F7, 1888 | demote |
| A22 | fixed-point tools wrong kind | NUMERICAL/RECALLED | 1867 F8/F9 | demote |
| A23 | STEP-1 under 1.5%; deconfinement wall | box coupling PROVED (1831); rest ARGUED | STEP-1, BAND | keep fact; demote rest |
| B1 | crossover 2.2 / 2.23 | NUMERICAL | band B, VIR-band 11/5, briefs | demote |
| B2 | 457/625, n/512, 1024 \| l | PROVED (Lean definitions) | the target | keep |
| B3 | m l ~ 12000; 20.1 e-folds; doublings | NUMERICAL/RECALLED | framing, budget | demote |
| B4 | middle about 1 to 10^4 | ARGUED | 22:35Z refocus, 1901-1904 | demote |
| C1 | 4D U(1) Coulomb phase | CITED (large beta); NUMERICAL at order one | twin test, (g1)-(g6), (Q3), S5, A17, B4 | keep CITED at weak coupling; demote at order one |
| C2 | 5D SU(2) at 1.64 | NUMERICAL | (B4), (Q3), briefs | demote |
| C3 | K7 first-order line | NUMERICAL/RECALLED | 07:21Z rule, (R4) | demote |
| C4 | 4D SU(5) first order | NUMERICAL | (R4) | demote |
| C5 | 3D U(1) gapped | CITED | (Q3) | demote |
| D1 | weak roads share one object | ARGUED | 1899, 1900 | guide |

Count: 33 steering constraints. PROVED IN REPO in full: 12 (A3, A4, A6, A7, A8,
A9 first part, A11, A12, A14, A15, A18, B2). Proved only in a narrow part: 3
(A2: 0.52 for one pin rule; A10: REG-RARE for the global set; A23: the box
coupling fact). Of the 12, Lean-checked: A8 and B2 directly, A11 as a reading
of a Lean release, A14 in part (FL2b). CITED: A1, C1 (large beta), C5. All
others are ARGUED or NUMERICAL/RECALLED.

## 6. The three that change the plan most

1. **A1, CA-FAIL as a cap on the strong edge.** The owner stopped strong-edge
   work on it (row 1897 dropped). The repo holds a reduction to FSS (CITED) and
   proves the threshold only as below 2; the step from "this specification
   cannot mix uniformly" to "today's block criteria are capped" is not written.
   Proof of that step makes the stop a theorem. Demotion reopens band A as far
   as 2 (or beyond, for criteria that do not imply full strong mixing).
2. **A10/B4, "no weak step reaches beta 1 to 10" and the middle "1 to 10^4".**
   It sets where weak-side effort stops and where the middle begins. Only the
   global REG-RARE is proved; it does not rule out local small-field steps.
3. **C1-C4 at order one (U(1) at 1.011, 5D at 1.64, K7, SU(5)).** They set the
   band-B acceptance test (B4), the conclusion (R4) that a proof needs a
   numerical margin, and the BG-SD-FLOW kill (A17). Only U(1) at large beta is
   even CITED. Their demotion (begun by the owner rule) reopens BG-SD-FLOW and
   removes (B4)/(R4) as gates.

Runner-up: A16 (the single-window failure) is cheap to prove and decides the
weak design directly.

RESULT: 12 of 33 steering constraints are PROVED IN REPO in full (A3 CEIL, A4 series divergence, A6 LOOPEQ obstructions, A7 Bochner 17/9, A8 WELL/CHIMNEY in Lean, A9 KL-WALL, A11 y_F > 2^2800, A12 release step form 2^2881/2^8089, A14 FL no-gos, A15 today's weak negatives, A18 TERM port, B2 the Lean target), 3 more only in a narrow part (0.52 for one pin rule; REG-RARE for the global set; the order-one box coupling), 3 are CITED, and the rest (15) are ARGUED or NUMERICAL; the three whose proof or demotion would change the plan most are CA-FAIL as the cap that stopped strong-edge work (FSS cited, repo threshold only < 2, link to the edge family unwritten), the weak-reach limit "no weak step at beta 1 to 10" with the middle "1 to 10^4" (only global REG-RARE proved), and the order-one twin failures U(1) 1.011 / 5D 1.64 / K7 / SU(5) (numerical; they set (B4), (R4) and killed BG-SD-FLOW).
