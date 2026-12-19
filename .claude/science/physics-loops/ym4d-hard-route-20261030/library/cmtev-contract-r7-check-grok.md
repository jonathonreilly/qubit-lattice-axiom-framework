Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2402; copied unchanged from ~/ym4d-lead/r7check-grok/check.md (home and tmp paths masked); not an audit.

Grok 4.7, effort as launched, commit faf9a8c5707c575bf57cb8ac17fdf58dff11701a, not an audit.

# Check of library/cmtev-contract-r7.md (FINISH row 2402)

Status: tasks 1–6 complete. Section 0 passes. First failing clause: none.

Labels: PROVED, CHECKED, ARGUED, GUESSED, CITED. A claim is CITED only with file and line. This file is the check record, not a proof of Yang–Mills.

## Provenance of sources

Lane (read only): ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030
Commit: faf9a8c5707c575bf57cb8ac17fdf58dff11701a (ym4d: land contract r7 (R96 phase of a mixed limit); start checks 2401-2402)
Text under test: library/cmtev-contract-r7.md
Skeleton (milestone routes only, where the contract relies on them): library/cmtev-skeleton-r1.md
Owner rules: FINISH.md rules 12–14, GOAL.md lines 1–20.
Jaffe–Witten: official Clay PDF, to be fetched into dl/ if no verified local copy is used.
Earlier checks (task 6 only, after 1–5): not yet read.

## 0. Jaffe–Witten copy

CHECKED (this session). Fetched read-only from `https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf` into `dl/yangmills.pdf`.

- Size: 195976 bytes.
- SHA-256: `3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09`.
- Pages: 14 (`mdls` kMDItemNumberOfPages; PDFKit `pageCount` 14). `file(1)` said 6 pages; that count is wrong.
- Text: PDFKit via Swift, `dl/jw-pdfkit.txt` (14 pages). A second extraction with pypdf is `dl/jw-pypdf.txt`. Page citations below are printed pages. Extractor line numbers are this session's PDFKit file. They are not the lane's `jw.txt` numbers.

The same size and hash are on the copy at `~/ym4d-lead/grok-testcheck/dl/jw-official/yangmills.pdf`. This session's fetch is the copy used.

## 1. What a solution must establish (from Jaffe–Witten alone)

Each item is one obligation. The quote is JW's. Page locations are CITED from `dl/jw-pdfkit.txt`.

1. **Groups.** Every compact simple gauge group. The statement is one theory per group; nothing requires one gap for all groups. JW do not define "compact simple". Quote: "for any compact simple gauge group G" (p. 6).
2. **Spacetime.** The theory is on R^4. Passage to a general 4-manifold is listed as an extension. Quote: "exists on R^4" (p. 6).
3. **Classical field content.** Pure Yang–Mills: the quantum theory of Lagrangian (1), no added matter. Theories with further fields are extensions. Quote: "whose classical Lagrangian has been given in (1)" (p. 2).
4. **Axioms, at least [45] and [35].** A quantum field theory in the sense of §3, with axiomatic properties at least as strong as Streater–Wightman and Osterwalder–Schrader. Either scheme counts; [35] is the equivalence. Informal §3 list: a Hilbert space with a Poincaré representation, a Poincaré-invariant vacuum unique up to a phase, positive energy 0 ≤ H, covariant gauge-invariant field operators, spacelike commutativity. Quote: "at least as strong as those cited in [45, 35]" (p. 6).
5. **Quantum fields.** Local operators in correspondence with the gauge-invariant local polynomials in the curvature and its covariant derivatives. A natural one-to-one map is not claimed. The dimension filtration is an expectation, not the problem sentence. Quote: "in correspondence with the gauge-invariant local polynomials" (p. 6).
6. **Short distance.** Those operators' correlations agree at short distances with asymptotic freedom and textbook perturbative renormalization theory, including a stress tensor and an OPE with the singularities asymptotic freedom predicts. No order, scheme, or summability is named. Convergence is not required: the perspective section says perturbation series in known examples are divergent. Quote: "agree at short distances with the predictions of asymptotic freedom" (p. 6).
7. **Mass gap, and the space it is on.** On the Hilbert space of that theory: HΩ = 0, the spectrum of H lies in [0, ∞), there is no spectrum in (0, Δ) for some Δ > 0, and m = sup{such Δ} satisfies m < ∞. An isolated eigenvalue at m is an extension ("an upper gap"). Quote: "no spectrum in the interval (0, ∆)" (p. 6).
8. **What may be existential.** "Prove that … exists." An exact closed-form solution is an allowed method, as is a convergent limit. A nonconstructive existence argument is not forbidden. Distinct phases may be distinct solutions. Quote: "Find an exact solution in closed form" (p. 7).
9. **What limits count.** A limit is a method, not a requirement. If the lattice method is used, both the spacing limit and the volume limit are part of that method, and JW name no order. One limit point with the properties is enough: the two-dimensional illustration treats two phases of one finite-volume family as two solutions. Compactness alone does not count. Quote: "exclude weak-existence (compactness)" (footnote 2, p. 12).
10. **Not part of the problem.** Confinement, chiral symmetry breaking, extra matter, an upper gap, a uniform numerical value of Δ, uniqueness of the limit, and a construction on a compact space (called a breakthrough, not the theorem). Clustering of the form (2) is a consequence of the gap, not a separate existence clause.

## 2. Clause-by-clause comparison with 0.1 Done

Verdicts: EXACT, TOO STRONG, TOO WEAK, or AMBIGUOUS. A clause is EXACT when both error directions were looked for and neither reading accepts a non-solution or rejects a solution JW would accept.

### 0.0 terms that change Done

- **Compact simple group.** EXACT on the reading JW's undefined phrase gets in this problem: compact and connected, Lie algebra simple, every global form (SO(3) included), disconnected groups such as O(6) not included. O(6) is not a simple group. A theorem for a wider class still covers Done. CHECKED against FINISH row 2062 (line 2147) and `library/gap-e2-read-luna.md` line 13: October's predicate is a closed subgroup of a finite unitary matrix group whose Lie algebra is simple (nonzero bracket, no proper ideal), with no connectedness hypothesis. The contract's report of that larger domain matches line 13. October's extra groups add no Clay obligation. ARGUED: every compact connected simple Lie group has a faithful finite-dimensional unitary representation, so an October-style theorem instantiated on that image covers the contract's class. This session did not replay October's Lean.
- **Theory, Fields of (F), Sector, Full-field.** EXACT. Labels for the data (E) and (F) already require. The sector definition adds time-translation invariance only where a clause restricts a generator to a sector.
- **Phase / One phase.** EXACT. A mixture is not itself the solution; one theory in the decomposition, with a unique vacuum, is. JW p. 10 (PDFKit lines 465–471) describe two phases, each a solution, from one finite-volume family. "No selection rule" and "common member, including by an almost-everywhere argument" match an existence proof. The common-member words block the false acceptance in which (S) holds almost everywhere and (G) holds almost everywhere on a different set. Done repeats the common-witness requirement.
- **Limit that meets (L).** EXACT. It adds nothing beyond (L).
- **Scope statement.** EXACT. It forces a partial result to name its objects and what is still open, allows a nonconstructive existence proof, and says gauge invariance plus a leading bare-coupling law establish only those two properties. At Done it requires (E), (F) with (F1), (S) and (G) in one theory per G.
- **Non-trivial.** EXACT. JW use the word and do not define it. Supplying it by (F) with (F1), (S), and m < ∞ adds no further test. A free theory fails (S) (the predictions are those of asymptotic freedom). A vacuum-only theory fails m < ∞. ARGUED: the Wick square of a free massive scalar has connected higher correlations, so a non-Gaussian composite is not interaction.
- **Transfer, Consumer, Reduction, Strictly weaker, Wrapper, Falsifier, Credited at scope, Progress, Deferred, Band endpoints, Cross-provider check, Load-bearing step, State labels.** EXACT as inventory rules. Checked against rule 13 (d) in section 4 and against the skeleton header (lines 15–18) for the state labels. "A consumer is not a condition of credit" blocks a false rejection of a proved lemma that has no consumer yet. "Absence of a recorded proof does not create dependence" blocks a false consumer. The "essentially" gloss is flagged OPEN by the editor; the gloss matches the sentence it explains and does not add a rejection.

### 0.1 opening and the clauses

- **Opening.** EXACT. Same quantifier, same spacetime, same gap, axioms at least [45] and [35], one theory per G, dependence on G allowed.
- **(E) Axioms.** EXACT.
  - Hilbert space, continuous unitary representation, vacuum, tempered fields, covariance, spacelike commutativity, cyclicity: these are [45], which JW require by "at least as strong as".
  - The universal cover is [45]'s convention. JW p. 5 name the Poincaré group (PDFKit lines 221–222). For the tensor fields of (F), [45]'s covariance forces a 2π rotation to act as the identity, so the cover is not a weaker physical requirement. The sentence "Where it is shorter than [45], [45] governs" keeps that.
  - The forward cone and 0 ≤ H are equivalent once U includes boosts (a boost carries a spacelike momentum to negative energy). ARGUED, standard. The contract states both readings and says no solution is lost. Energy positivity alone, without boosts, is weaker; the contract does not adopt that reading.
  - Euclidean route. EXACT. Both papers of [35], and any other growth bound that recovers tempered fields. Reflection positivity alone does not suffice. A Wightman proof has no extra duty to build Euclidean contact terms. A mixture counts through one phase. All four match JW.
- **(F), (F1), (F2), (F3), (F4).** EXACT.
  - (F1) excludes a further field in the theory obtained, including YM tensored with a decoupled free scalar. The editor's note (OPEN) says regulator fields absent from that theory are not further fields. That note is the difference between rejecting a method and rejecting a non-solution. With the note, a valid construction is not rejected.
  - (F2) requires the whole family, jointly, up to renormalizations. A label is not a correspondence. A lone scalar tower does not meet JW's "polynomials" (plural).
  - (F3) matches footnote 1: the filtration is "One expects", not a separate axiom. Requiring a degree-by-degree bijection would be too strong. Dropping the filtration as an axiom is not too weak, because (F2) still allows only the changes renormalization allows.
  - (F4) does not require a theorem that every pointlike operator is already in the list. JW do not ask for that. (F1) still blocks extra fundamental fields.
- **(S) Short distance.** EXACT.
  - Scope is every field of (F), their joint correlations, the stress tensor, and the OPE singularities. That is the problem sentence, not an extra.
  - Convergence, Borel summability, and a named scheme are not required. JW do not name them, and p. 8 says the series in known examples diverge.
  - Closing bar: agreement at every finite order, as an asymptotic short-distance expansion, by any method. That is what "the predictions of … perturbative renormalization theory" are. JW's term-by-term sentence (p. 8, PDFKit lines 400–403) is about a two-dimensional scalar model. The contract correctly calls that page perspective.
  - A scope failure, or a verified scheme-independent disagreement at a finite order, means the claim of full (S) is not met. The proved piece stays credited (0.2 (b)). That rejects a false claim of Done, not a partial result.
  - Agreement only through a stated finite order is deferred, not credited as (S) and not rejected. The closing target stays every finite order. A package whose only gap is this deferral goes to the owner. JW name no order; treating a finite truncation as Done would accept a non-solution, and rejecting the partial work would reject valid progress. The deferral is the cut that avoids both.
  - The credited bullet says "textbook renormalized perturbation theory" inside a parent sentence that already says "asymptotic freedom and perturbative renormalization theory". The parent governs. Read alone, the bullet could drop asymptotic freedom; read in place, it does not.
- **(G) Mass gap.** EXACT. The space is the cyclic space of the fields of (F), which (E) makes the whole space. m < ∞ forces some spectrum in (0, ∞) and allows that spectrum to be continuous. No isolated eigenvalue, no numerical Δ, no one Δ for all groups. The spectral note (if there is no spectrum in (0, ∞) then m = ∞; if E₁ > 0 lies in the spectrum then m ≤ E₁) is ARGUED here and is correct.
- **(L) Limits.** EXACT. This is the repaired clause.
  - Done needs (E), (F) with (F1), (S) and (G) in one theory. The theory may be the limit state, or a phase obtained from it by a proved decomposition, or another construction for which those properties are proved. JW p. 10 is the bifurcation picture: the parent limit need not be pure, and each phase is a solution. Requiring the phase to be a separate regulator limit would reject that picture.
  - "Justified" is pinned by the next sentence: existence, Yang–Mills identification, and every required property are proved for that phase. It does not admit an unnamed projection.
  - One subsequential, iterated, or joint extraction suffices. No uniqueness, no "for all extractions", no effective selector. Requiring uniqueness would reject a valid solution that has several limit points.
  - Either order of spacing and volume, or a joint limit. JW p. 11 (PDFKit lines 533–538) name both limits and no order.
  - A gap at every cutoff does not give (G). Cutoff gaps tending to zero do not, by themselves, refute (G): the units may not be physical. A proof that the physical gap tends to zero still refutes it. The words "by themselves" are what keep this from being too weak.
  - A limit is not required. Footnote 2 (p. 12, PDFKit lines 611–613) is quoted in substance: compactness is not enough.
  - For a milestone, only the properties named at that scope are required. (L) does not smuggle the rest of Done into a partial result.
- **Done (Clay).** EXACT. Same theory for every clause; a direct construction, a limit, or several presentations linked by a vacuum-preserving unitary equivalence or by a transfer that puts every clause on one witness. A spectral bound on a larger space restricts to a reducing subspace only together with the other clauses on that subspace. A milestone label is not Done. The neutral-route example requires (S) on that same component and does not require the October selected phase.
- **Done (lane).** EXACT relative to the owner. It is Done (Clay) plus the proof standard. JW prescribe no kernel. A step that misses the standard is not rejected; it keeps its state label. That is the cut between "not yet Done (lane)" and "false rejection".

No 0.1 clause is TOO STRONG, TOO WEAK, or AMBIGUOUS on the readings above.

## 3. Milestones (0.2)

Header, CHECKED against the clauses: none of MS1–MS6 is a necessary stage of a proof. A finished solution has the content of MS1 (G), MS2 (G), MS4 (G) and MS5 (G) for each G, hence MS3. MS6 is on a compact space and need not occur. Routes are sufficient, not exhaustive. That header is what stops a milestone list from rejecting a different valid proof.

- **MS1 (G).** A genuine component of a solution: the whole theory is a sector of the full family, (E) and (G) give the gap, the simple vacuum and an excitation (m < ∞), and time translations preserve the space. A sector result with only part of the axioms is not MS1; it is credited at its scope under 0.2 (b). Not excluded from all credit.
  - Route S1b + S9. CHECKED against skeleton S1b, S9, S15, S1e, S1d (lines 91–92, 94–95, 104, 109) and against the Lean the route names. `SeedConsumer.lean` lines 133–138 put `FixedObservableWitnesses`, `HasMassGap (centredOf S)` and `HasUniqueVacuum (centredOf S)` under one existential. `Stage0.lean` lines 318–319 put `0 < S 2` and `0 < S 4` on that same `S`; line 329 puts the non-Gaussian witness under a separate almost-everywhere quantifier. This session read those lines and did not replay the kernel. The route's scope (SU(2), selected scalar hierarchy, conditional on S1b, OPEN at S1b) matches the skeleton. S1d is not identified with S1b. The route does not award MS1 today.
- **MS2 (G).** A genuine step: (E), (F) and (G) plus an identification of the field algebra and the time evolution as G Yang–Mills. (S) is not required, so MS2 is not Done. (F1) sits inside (F); Done's phrase "(F) with (F1)" is emphasis at the place a tensor product was the known failure, not a sign that MS2 drops purity.
  - Routes match skeleton S1a, S3, S6, S7, S10, S11, S1c, S1f (lines 90–97, 100–106). Equal leading slopes do not transport S1b to S1a (S3). S10's public endpoint is not full (E) and (F). S7 does not supply S1a. The neutral route does not need the selected phase (S11). The full-space gap paragraph is the right analysis: a bound for the bounded operator exp(−τH) on a dense subspace of the vacuum complement extends; a quadratic-form bound for unbounded H on a merely norm-dense set need not (ARGUED). Other proofs are allowed. A partial identification is credited under 0.2 (b), and MS1 is awarded only when every MS1 condition holds.
- **MS3.** MS2 for every G. A solution passes through it. A theorem for some groups is MS2 for those groups, not MS3. S2 + S5 + S6 for G ≠ SU(2), and S8 as an alternative for quotients, match skeleton lines 96, 99, 102 and §2. Different states for the finite propagation argument and the continuum transport match S5. Not requiring a gap in every superselection representation of a quotient is right: JW's gap is on the Hilbert space of the gauge-invariant theory. Descent must still identify the local fields and keep an excitation.
- **MS4 (G).** The Clay statement for one G. A solution passes through it for each G. One group is not the Clay problem. Finite-order (S) is deferred, not MS4. The route note matches S4: a degree truncation is not a loop order, the neutral trace coefficient is not all of (S), and the replayed Sussman–Alpoge headlines are scalar (S15; FINISH row 2062 says Theorem 0 is SU(2) only). No row on file is treated as MS4 or MS5.
- **MS5 (G).** (E), (F) and (S), without (G). A solution has this content. Existence may precede the gap. Part proofs are credited at scope.
- **MS6 (G).** Not a step a solution must pass through. JW call a detailed compact-space construction a breakthrough (p. 7, PDFKit lines 325–326; p. 12, lines 568–571) and do not define it. The contract does not define it either. The torus example is sufficient, not necessary. The two readings of the phrase are recorded; the narrower one is credited at scope and the label waits. The route is not parked. Nothing is denied all credit.
- **Other credit (a)–(d).** A proved statement is credited at its scope with or without a consumer. A volume-uniform gap is credited before any continuum limit (JW p. 6, PDFKit lines 291–292, say such a gap may matter; they do not call it the theorem). A falsifier is credited against the claim it meets and does not disprove the target in general; steering or closing needs rule 12 (g).

**Partial results excluded from all milestones.** Many valid partial results are not MS1–MS6: one cutoff, a bare-coupling bound, a sector gap with incomplete axioms, (S) to a finite order, a 3-dimensional result, a comparison lemma. None of those is excluded from credit. Each is 0.2 (b), (c) or (d), or is recorded and deferred. A result that meets none of (a)–(d) is still only deferred, and a deferral "never denies recognition at the proved scope". No valid partial result was found that the milestone block both refuses to label and refuses to credit.

## 4. Does-not-count (0.3), against rule 13 (d)

Rule 13 (d), FINISH.md line 70, word for word: "(d) no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one;"

The contract's quotation (r7 line 170) matches that sentence, including the semicolon. CHECKED.

- **(a)** none found. The clause withholds the progress label in exactly the case the rule withholds it: a replacement input still unproved and not shown strictly weaker, including one that is only easier in practice. The implication stays credited at its scope. A proved restatement meets the rule's first branch. A wrapper earns nothing beyond the proof on record, but a first local verification of an unchecked result is credited as that verification, and every other proved statement in the same work keeps its scope. A direct proof that replaces no input is not pulled under the ban; rule 13 (c) contemplates such a lemma, and 0.3 (g) advances an endpoint when the endpoint inequality is proved.
- **(b)** none found. The denial is an unsupported claim that a bare-coupling bound is a crossover, an effective-action endpoint, or a clause it does not reach. The bound is credited, including when it discharges a named hypothesis of a conditional theorem, and it moves the strong endpoint if it proves the yardstick inequality on a larger range for the same data (rule 13 (f)). FINISH rows 2194, 2197 and 2340 are the effective-action class with the handover open; the contract says the 2026-12-05 retarget allocates runs and is not this test. That stops the retarget from being used as a rejection.
- **(c)** none found. The denial is a cutoff, volume, coupling, or family estimate reported as (G), as a milestone it does not meet, or as the theory on R^4, without a transfer. The estimate is credited, with the missing transfer named. A cutoff-removed torus construction is sent to MS6 or 0.2 (b), not denied here.
- **(d)** none found. A sector gap is not (G) unless a proved transfer carries it to the whole space of (E). It is MS1 when it meets MS1, and otherwise credited at scope. JW's gap is a statement about H on the theory's space. A proper sector does not say that.
- **(e)** none found. The denial is another dimension, the planar limit, extra fields, or a modified action, reported as four-dimensional pure Yang–Mills without a transfer. With a transfer, the transferred statement is judged at its scope. Finite-rank four-dimensional pure Yang–Mills is outside the clause (JW's quantifier includes it). Lattice regularizations are sent to (c), so a Wilson estimate is not dismissed as "another theory". The result on the other theory is recorded for its own content and can be a falsifier. 0.2 (b) credits a comparison theory on its own class.
- **(f)** none found. The denial is Monte Carlo, floating point without checked bounds, a fit, or an extrapolation, used as a proof step. That is GOAL.md line 16. Interval arithmetic and kernel-checked certificates are outside the clause, as GOAL line 15 requires. A written argument a person can check remains a proof step under the proof standard.
- **(g)** none found. MS4 for one named group, reported as the Clay problem, is a misreport: JW quantify over every such G. A truthful report that one named group is solved is not a misreport. A proof for an arbitrary G is Done once the quantifier is discharged. An endpoint moves only when the endpoint inequality is proved on a larger range for the same data. A new class is credited at its scope and does not, by itself, move the numerical endpoint; if the same theorem also proves the old inequality on a larger range, it does move it. A checked counterexample can withdraw an endpoint (rule 12 (g)). That governs a correction, not an advance, so a repair is not blocked.

## 5. Proof standard against GOAL.md lines 10–20 and FINISH rules 12 and 13

The standard decides when the lane records a step as closed. The header says it never rejects mathematics. Compared item by item:

- (i) matches GOAL lines 14 and 19 (a checkable argument that could be formalized, or a formal computation; constants, quantifiers and limits written out; "standard" or "similar" is not a step). It does not add the preference for a hand proof (GOAL line 18). A preference is not a rejection test. Omitting it does not accept a non-proof.
- (ii) matches GOAL lines 15 and 17, and rule 13 (e): exact kernel arithmetic or checked interval arithmetic, certificate checked by the kernel, trusted base stated, gap label until the check exists, with statement, method and cost. "The trusted base is necessary, not sufficient" restates GOAL's exactness requirement. "Arithmetic does not certify the physical hypotheses" blocks a false acceptance. It does not ban `native_decide`; GOAL only requires the base to be stated.
- (iii) matches rule 2 and GOAL line 19 for Done (lane): use a published result at once, labelled unchecked; it is closed only when re-derived in `library/` and checked by another provider. A local kernel rebuild of the exact theorem used, hypotheses verified, is that re-derivation. A bare citation, an external replay receipt, or a replay that drops declarations the chain uses does not close the step. For Done (Clay), a published theorem may be cited with its hypotheses verified. That is JW's standard (a mathematical proof). Putting the rebuild on Done (Clay) would be stronger than the problem and would reject a valid published proof. The contract does not. An original proof checked under (iv) need not be derived twice. That matches rule 2, which re-derives imported work.
- (iv) follows rule 12 (a), (b), (c) and (g). One consolidated check, not a check of every intermediate line. Done (lane) is not declared outward before that check. An internal recognition, after the checks the steps need have already run, is not a third trigger. Rule 12 (b) requires the consolidated check before an endpoint moves or anything goes outward; it does not require a new check for an internal note. "What finishing means" item 4 (FINISH.md line 29) is already the owner's posting rule. Rule 13 (a), (b), (c) and the GUIDE rule 12 (e) are not turned into conditions of Done. Imposing them would reject a finished proof that had no GUIDE row.

Nothing in (i)–(iv) is stronger than GOAL lines 10–20 or FINISH rules 12–13, and nothing is weaker than the problem. JW require a mathematical proof and no kernel.

## Independent conclusion before task 6

First clause that fails: none.

Every Done clause was compared with the list in section 1. The milestone routes that r7 states were compared with `library/cmtev-skeleton-r1.md` lines 89–121 and with FINISH rows 2062, 2194, 2197, 2208, 2334, 2340, 2344, 2348 and 2357. Rule 13 (d) was compared word for word. The earlier checks of r6, the owner-decision file, and the r7 repair table have not been opened.

## 6. Earlier checks, the owner decisions, and the r7 repair

Opened only after sections 1–5 were in this file. CITED: `library/cmtev-contract-r6-check-astra.md` (row 2398), `library/cmtev-contract-r6-check-grok.md` (row 2399), `library/cmtev-owner-decisions-neon-od5.md`, and the row 2400 repair table and r6-to-r7 diff at the end of `library/cmtev-contract-r7.md` (lines 386–463). Committee folders were not opened. Astra's Lean block was not replayed. No numeric run.

CHECKED against the two contract files: in lines 10–383, r7 differs from r6 only at lines 10, 12, 14, 32, 96, 192, 196 and 211. The only operating clause that changes is line 96. `SeedConsumer.lean` and `Stage0.lean` are tracked in the lane at this commit. Grok's note that `SeedConsumer.lean` is not in the lane tree (G99 L91, L169), and the repair's echo of it (OPEN 9), are not true of this checkout. The cited lines were read in section 3. The note changes no award.

### Astra's failure (row 2398)

Astra's RESULT, line 208: FAIL. First failing instruction is 0.1 (L), r6 line 96. The r5 failure at line 139 is recorded there as fixed, and the four earlier repairs (R38, R49, R137, R160) as retained.

The old sentence, from the diff: "(E), (F), (S) and (G) are all proved for that limit, the same limit object." Astra's submission (A98 L52–L58): the regulators converge to one mixed state μ, with two disjoint vacuum phases, and the proof establishes (E), (F) with (F1), (S) and (G) on one phase. The parent fails vacuum uniqueness. A family with unique limit μ has no subsequence converging to the phase. JW p. 10 treats the phases as the solutions. I agree. The old sentence is TOO STRONG on that reading. Section 2 of this note, written before this file was opened, already required the clauses on one physical theory and allowed that theory to be a phase of a mixed limit. That is Astra's correction.

r7 line 96 is Astra's replacement (A98 L206), with four adaptations named in repair item 5: "(F) with (F1)" for "(F) including (F1)"; "Yang-Mills" for "Yang–Mills"; the old sentence "(L) does not require the other clauses for it" kept after the milestone sentence; the footnote 2 parenthetical kept on the compactness sentences; citations added, including JW p. 10. CHECKED against A98 L206 and against r7 line 96.

FIXED. The new sentences say the parent may remain mixed and the phase need not be a separate limit of the submitted family, and that a phase suffices when its existence, its Yang–Mills identification and every required property are proved for that phase. Astra's submission now passes. A raw mixture that itself fails (E) still does not pass. Bare compactness still does not pass.

The kept footnote 2 parenthetical still contains "properties of the limit" and cites the older phrases "the limit itself" and "for that limit" (G66 L38, L61). The repair's OPEN 4 says those citations are for the exclusion of bare compactness. I read them that way. They do not put the Clay clauses back onto the parent mixture, because the sentences they attach to call the carrier "the physical theory", which the same paragraph has defined to include a proved phase. This is a noisy citation, not an unfixed rejection. I do not rewrite the clause for it.

Adding "(F1)" by name does not raise the bar. Done already requires (F) with (F1), and (F1) is inside (F). Keeping "(L) does not require the other clauses for it" stops the Done list from being imposed on a milestone. That is the right adaptation, not a new hole: a joint claim still needs one witness, and every property that is claimed must be proved.

Astra's other r6 verdicts were EXACT, or, for the order rule, "AMBIGUOUS in JW, determinate in this test", with no justified rejection found. Those lines are unchanged. Section 2 called the order rule EXACT because the three-way split is operational: every finite order closes (S), a finite truncation is deferred, and a verified scheme-independent disagreement falsifies (S) for that theory. Astra's two readings of JW are the credited case and the deferred case, not two ways to award Done. The label differs. The decision does not. No clause fails because of that difference.

### Grok's pass (row 2399)

Grok's RESULT, line 177: r6 passes, first failing clause none. On old (L), G99 L68: "same limit object carries every clause used … EXACT." G99 L57, in the Euclidean bullet, already says a mixture is not the solution and one phase with the axioms is. That principle was not applied to the words "the same limit object". I disagree with the EXACT rating of old line 96. The pass missed Astra's submission. It is not evidence that the old sentence was safe.

On the clauses r7 leaves unchanged, grok's pass and sections 2–5 of this note agree: those clauses do not fail. Both r6 checks call the r5 repair at line 139 fixed. r7 does not touch that line. Section 3 already read it as awarding MS1 only when every MS1 condition holds.

### Owner decisions

`library/cmtev-owner-decisions-neon-od5.md` recommends Q1 (c) and Q2 (a). Q1 (c) is the three-valued (S) rule section 2 called EXACT. Q2 (a) is the connected class with central quotients, disconnected groups excluded. The same PDF size and SHA-256 are recorded there. The contract treats FINISH row 2371 as the adoption. This check did not re-read that ledger cell. The two answers match the readings already written. OD5's reversal triggers, a later Clay ruling on all finite orders or on disconnected groups, are not this test. OD5's reason that a positive-dimensional disconnected Lie group is not simple, because the identity component is a proper normal subgroup, is the same reason section 2 used for O(6). No clause verdict changes.

### Where the repair record is not a verdict

The last column of the row 2400 table is the editor's account of why grok's check would still pass. Astra's line 121 says a prediction of another checker's verdict has no review standing. This note uses its own reading. On that reading the new (L) meets the test grok stated at G99 L52: it no longer rejects a phase JW would accept, it does not accept a mixture that fails the clauses, and it does not leave both readings live. That is this check's judgment of the new text. It is not grok's verdict on r7.

## Close

First failing clause: none.

RESULT: Section 0 of library/cmtev-contract-r7.md passes as a completion test at this bar. First failing clause: none. Astra's failure of r6 at line 96 is fixed by r7 line 96: a proved phase of a mixed limit is a solution when that phase carries (E), (F) with (F1), (S) and (G), and the parent mixture need not. Grok's r6 pass rated the old "same limit object" sentence EXACT; this check's verdict on that sentence of r6 is Astra's, and the clauses r7 leaves unchanged do not fail. OD5 Q1 (c) and Q2 (a) match the readings in sections 2 and 5. PROVED in the written comparison of sections 1–5, before those files were opened: the Done clauses match the Jaffe–Witten list recorded there, the milestones do not refuse credit to a proved partial, rule 13 (d) is quoted word for word, and the proof standard does not exceed GOAL.md lines 10–20 or FINISH rules 12–13. ARGUED there, and not upgraded here: a vacuum-only theory has m = ∞, and a lower quadratic-form bound for unbounded H on a merely norm-dense subspace can coexist with spectrum in (0, Δ). CHECKED: the official PDF (195976 bytes, SHA-256 3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09, 14 pages), the rule 13 (d) quotation, the r6-to-r7 line diff, both r6 RESULT lines, and the cited lines of SeedConsumer.lean and Stage0.lean (read, not kernel-replayed). CITED and not replayed: Astra's Lean 4.36.0 block that a good phase need not make the parent good. No Lean job and no numeric run in this check. Nothing of the Yang–Mills existence and mass gap was proved. The first unproved step of that problem is unchanged: the entrances S1a, S1b and S1c, and the Yang–Mills bound of S1f, remain open.
