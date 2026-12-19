Provenance (lead): grok-4.7 xhigh, laptop grok CLI, 2026-12-09, FINISH row 2370; copied unchanged from ~/ym4d-lead/r2check-grok/check.md (home paths masked); not an audit.

# Check of library/cmtev-contract-r2.md section 0

Provenance: Grok 4.7, effort highest-bar independent check, commit 7bcdabfdd4cdf7384b42a0f99a5e51d141b3f116, not an audit.

Status: tasks 1–5 were written before the two earlier check files were read. A heading search had already shown the repair table. That exposure is recorded in section 6. Committee folders were not read.

## Source record

Official PDF fetched read-only from `https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf` into `dl/yangmills.pdf`.

- Size: 195976 bytes. SHA-256: `3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09`. CITED (file bytes).
- pypdf: 14 pages. Metadata: Creator TeX, Producer MiKTeX pdfTeX-1.21a, CreationDate D:20060804164831-04'00'. CITED (pypdf).
- Text extract: `dl/yangmills.txt`. Page numbers below are the printed page numbers in that PDF.
- `file(1)` reported "6 pages". That count is wrong. pypdf reads 14 pages and the extract runs through the references. CITED.

Lane rules read in full: GOAL.md lines 1-95 (the file ends at line 96); FINISH.md lines 69-71, which are rules 12, 13 and 14. CITED.

## 1. What a solution must establish, from Jaffe-Witten alone

Each item is a requirement of a solution of the problem as stated. One short phrase is quoted. Page numbers are the PDF's printed pages.

1. **Groups.** The result is for every compact simple gauge group, not for one named group. Quote: "for any compact simple gauge group G" (p. 6). JW do not define "simple". The classical setup on p. 1 allows any compact G; the prize sentence narrows it.

2. **Spacetime.** The theory is a theory on R^4. A theory only on T^4, on R^2 or R^3, or on a general 4-manifold does not finish the problem. Quote: "exists on R^4" (p. 6). Extensions off R^4 are listed as further wishes (p. 7).

3. **Field content.** Pure Yang-Mills: classical Lagrangian (1), curvature F = dA + A∧A, no quark or Higgs field. The quantum fields are local operators corresponding to gauge-invariant local polynomials in F and its covariant derivatives. Quote: "gauge-invariant local polynomials in the curvature F" (p. 6).

4. **Correspondence, not a bijection.** A natural one-to-one map from classical differential polynomials to operators is not required. The stated expectation is that the two spaces match by dimension. Quote: "some standard subtleties involving renormalization" (p. 6, footnote 1).

5. **Axioms.** Existence includes axiomatic properties at least as strong as the Wightman axioms [45] and the Osterwalder-Schrader axioms [35]. Quote: "at least as strong as those cited in [45, 35]" (p. 6). Section 3, which "the above sense" points at, includes: a Hilbert space carrying a Poincaré representation; self-adjoint generators H and P of time and space translations; a Poincaré-invariant vacuum unique up to a phase; positive energy 0 ≤ H; covariant gauge-invariant field operators; spacelike commutativity. The Euclidean and Minkowski schemes are equivalent under the reflection-positivity theory they cite (p. 5), so either scheme, with that equivalence, meets the citation of both papers.

6. **Short-distance behaviour.** Correlations of those operators agree at short distances with asymptotic freedom and perturbative renormalization, including a stress tensor and an operator product expansion whose local singularities are the ones asymptotic freedom predicts. Quote: "agree at short distances with the predictions of asymptotic freedom" (p. 6). No order, scheme, or error term is named.

7. **Mass gap, and the space it is on.** On the Hilbert space of that theory, the spectrum of the Hamiltonian H contains no point of (0, Δ) for some Δ > 0. The supremum m of such Δ is finite. Quote: "no spectrum in the interval (0, Δ)" (p. 6), with the next sentence requiring m < ∞. H is the generator of time translations (p. 5). Clustering of truncated correlators is stated as a consequence (p. 6), not as the definition. An upper gap, confinement, and asymptotic completeness are not part of the problem (pp. 6-7, 9).

8. **Non-trivial, as far as the text fixes it.** The prize sentence requires a non-trivial theory. The text gives no separate formula. A theory with spectrum {0} only has m = ∞, so m < ∞ already excludes it. Agreement with asymptotic freedom excludes a free or Gaussian stand-in that does not match those predictions. Quote: "a non-trivial quantum Yang–Mills theory" (p. 6).

9. **What may be existential.** The statement is an existence theorem: at least one such theory for each G. An exact solution or a limit of approximate theories is allowed (p. 7). JW do not require a named construction, the Wilson action, a unique phase, a numerical value of Δ, or matter fields. Where several phases exist, their scalar-field example treats each phase, with its own unique vacuum, as a solution of the axioms (p. 10). Quote: "a non-trivial quantum Yang–Mills theory exists" (p. 6).

10. **What limits count.** Removing cutoffs counts when the limit is shown to have the axioms and the mass gap. Compactness of approximating measures, with no such properties of a limit, does not. Quote: "exclude weak-existence (compactness)" (p. 12, footnote 2). A completed construction on a compact four-manifold is called a breakthrough and is not the R^4 theorem (p. 7). A mass gap uniform in the volume is described as a missing idea for the limit T^4 → R^4 (p. 12), not as an extra clause once the theory on R^4 is in hand.

Label of this list: CITED from the PDF, with the grouping ARGUED by the checker. No lemma was sent to Lean. Nothing here is a proof of Yang-Mills.


## 2. Clause-by-clause comparison with that list

Verdicts use the four labels in the brief. Quotes from the contract are the words under test. Quotes from Jaffe-Witten are from `dl/yangmills.txt`.

### 0.0 Terms

- **Compact simple group G.** EXACT. Connected, compact, simple Lie algebra, central quotients included: this is the standard meaning of the class in the prize sentence "for any compact simple gauge group G" (p. 6). SO(4) and U(1) stay out because their Lie algebras are not simple. Disconnected groups with a simple Lie algebra (for example O(2n)) stay out; they are not simple Lie groups. JW do not define the term. CITED (p. 1 allows any compact G; p. 6 narrows the prize). ARGUED for the boundary.
- **Theory, fields of (F), sector, full-field.** EXACT as labels for the data in (E) and (F). They add no extra requirement.
- **Phase and one phase.** EXACT. Existence of one theory in which the named clauses hold together, with a unique vacuum inside it, matches the prize's "a ... theory exists" and the unique-vacuum assumption on p. 5. No selection rule is required. JW's two-phase scalar example (p. 10) treats each phase, with its own vacuum, as a solution of the axioms. The same-theory requirement is stated again under Done.
- **Limit that meets (L).** EXACT. It means clause (L) and nothing else. It does not import a lattice family.
- **Construction of G Yang-Mills.** EXACT for the job it is given (what may be called a Yang-Mills construction when a milestone uses the term). (ii) admits any construction once (F) and (S) are proved, so a non-lattice proof is not shut out of that name. (i) admits a lattice continuum limit whose bare coupling follows the leading asymptotic-freedom law. A construction that has shown neither is not yet identified as Yang-Mills. Noted, not failed: a torus construction in the sense of p. 7 that has the fields and the short-distance behaviour falls under (ii); one that has not shown those is not yet the breakthrough JW describe.
- **Non-trivial.** EXACT as a reading of the undefined word on p. 6. (F), (S) and m < ∞ exclude a Gaussian stand-in and the vacuum-only theory. MS1 and MS6 are required to state their own condition, and they do.
- **Transfer, consumer, reduction, strictly weaker, falsifier, band endpoints, cross-provider check, load-bearing, credited / recorded / deferred, state labels.** EXACT as bookkeeping for the owner's rules. "Strictly weaker" is logical weakness (O implies N, and not conversely), which is what rule 13 (d) says. Deferred, not rejected, matches rule 14 (b). The consumer may be an implication that is not one of S1-S16; that avoids freezing the skeleton's current lines into the test.

### 0.1 Done

- **Opening.** EXACT. "For every compact simple G there is one theory (one phase) for which (E), (F), (S) and (G) all hold", with the theory and the gap allowed to depend on G, is the prize sentence, including "non-trivial" as read in 0.0.
- **(E) Axioms.** EXACT.
  - Full strength of [45], with [45] filling any shorter list, is the sentence "at least as strong as those cited in [45, 35]" (p. 6).
  - The forward cone is stronger than the printed "0 ≤ H" and is what [45] requires. A solution that only proves 0 ≤ H is not yet at that strength, so refusing it is not a false rejection.
  - The universal cover is the weaker of "Poincaré group" (p. 5) and [45]'s cover. A solution written with the Poincaré group itself still has a representation of the cover. Pure Yang-Mills fields are bosonic, so this does not demand fermions.
  - Unique vacuum up to a phase is p. 5. Cyclicity for the fields of (F) is the Wightman cyclicity axiom applied to those fields. An invisible orthogonal summand fails cyclicity; the fix is to pass to the cyclic subspace, which this clause allows.
  - The Euclidean alternative counts only when it reconstructs those properties. Both Osterwalder-Schrader papers, with the 1975 growth condition E0′ or any growth bound that recovers tempered fields, are one sufficient route. Reflection positivity alone does not suffice. A Minkowski proof has no duty to build Euclidean contact terms. A mixture counts through one phase. All of this matches pp. 5-6 and footnote 2.
- **(F) Fields.** AMBIGUOUS. The positive requirements are EXACT: correspondence with the gauge-invariant local polynomials in F and its covariant derivatives; footnote 1's refusal of a polynomial-by-polynomial bijection; spaces matched by dimension, with dimension 2 for F and 1 for a covariant derivative (the engineering dimension in four dimensions); a real tie between each field and its polynomial; (S) as the short-distance test of that tie.
  - Reading A: the last bullet only declines a classification theorem that the operator algebra contains nothing else. A pure Yang-Mills construction passes. This reading is EXACT. Footnote 1 says "one expects" the spaces correspond; it does not make a completeness classification part of the proof.
  - Reading B: the same bullet allows other pointlike local fields. Then Done accepts a non-solution: pure SU(2) Yang-Mills tensor a free massive scalar, decoupled, with (E), (F) and (S) checked only on the curvature polynomials and on a gauge stress tensor, and with (G) still true because both factors are gapped. JW's problem is the theory with Lagrangian (1) and no added fields (pp. 2-3 and 7). Page 7 lists theories with additional fields as extensions, not as the problem.
  - False rejection weighs against demanding the classification. False acceptance of reading B is still a real hole, and the bullet is what opens it. The opening word "Yang-Mills" does not close it, because the bullet tells the team not to require the absence of other local fields.
- **(S) Short distance.** AMBIGUOUS on order. The rest is EXACT.
  - Scope, every field of (F) and the joint correlations, the stress tensor and the OPE singularities: EXACT (p. 6, "include among other things"). One coefficient, or one field, does not meet (S). That correctly refuses the centred-trace leading coefficient alone.
  - Not requiring convergence, Borel summability or a named scheme: EXACT. Requiring convergence would reject a valid asymptotic proof.
  - Order. Reading A: agreement to every finite order, as an asymptotic series, is what "the predictions of ... perturbative renormalization theory, as described in textbooks" requires. JW use that meaning themselves on p. 8 ("agree term-by-term"). Reading B: JW name no order, so some finite order might meet (S). The contract says all-orders agreement meets (S) on both readings, and that a finite-order manuscript is "neither credited as (S) nor rejected" because the contract "does not decide". Not crediting it blocks false acceptance under reading A. It also withholds Done under reading B, which is a false rejection if reading B is right. The explicit "does not decide" leaves a Done clause undecided. That fails a test whose job is to decide what counts as done.
- **(G) Mass gap.** EXACT. H is the generator of time translations on the cyclic subspace of the fields of (F). No spectrum in (0, Δ), and m = sup{Δ} < ∞. That is p. 6, including the vacuum-only exclusion (if the spectrum is {0}, every Δ > 0 is a gap and m = ∞). The gap is not clustering. Not required: an isolated eigenvalue at m, a numerical value, one Δ for every group. Those are the extensions on pp. 6-7.
- **(L) Limits.** EXACT. Used only when the theory is obtained as a limit. The same limit object must carry (E), (F), (S) and (G). Footnote 2 excludes compactness alone. One subsequence suffices; uniqueness of the limit is not required (p. 10). Either order of spacing and volume is allowed (p. 11 names both and no order). A gap at every cutoff is not (G); cutoffs whose gaps tend to zero do not by themselves refute (G). A direct construction with no limit is allowed (p. 7, method (i)).
- **Done (Clay).** EXACT, given the clauses. Same theory for every clause; disjoint phase sets do not qualify; a milestone label does not replace a clause; a unitary equivalence of presentations is allowed; a limit is not required. The neutral-route example correctly keeps (S) on the component that is the theory.
- **Done (lane).** EXACT as a separation. The proof standard is the owner's addition. A step that has not met it keeps its label and is not rejected. That prevents the lane's Lean rule from rejecting a mathematical solution.

### Proof standard

Compared with GOAL.md lines 14-20 and FINISH rules 2, 12 (a, b) and 13 (e). Rule 2 is the rule (iii) cites; it is not one of 12-13, but (iii) claims to follow it.

- **(i)** EXACT against GOAL line 14. "Could be formalized in Lean" is the owner's sentence. It is stronger than JW, who prescribe no kernel, and the contract says so. It does not require that the Lean text already exist.
- **(ii)** EXACT against GOAL lines 15-16 and 20 and rule 13 (e). Exact kernel-checked arithmetic or checked interval bounds; the note names the trusted base and the statement checked; arithmetic does not certify physical hypotheses. Monte Carlo and unchecked floating point are not proof steps. This matches the owner. It is stronger than JW and is identified as such.
- **(iii)** TOO WEAK against the owner. Rule 2, verbatim: "Before it counts as closed, it is re-derived in `library/` and checked by another provider." GOAL line 19: "Any literature lemma the chain needs is rebuilt in `library/`." The clause says closed when the lane has "re-derived it in `library/` or kernel-replayed it", plus a cross-provider check. The "or" counts a kernel replay as closed when the proof was not re-derived in `library/`. One non-solution of the lane's own closure rule: the October release replayed by the kernel, left outside `library/`, and marked closed. Working conditionally on an unchecked citation is allowed, which matches rule 2's "use at once, labelled unchecked". A bare citation does not close an obligation. That part is EXACT.
- **(iv)** EXACT against rule 12 (a) and (b). A consolidated check of the whole chain before Done (lane), an endpoint move, or an outward claim; intermediate reductions may run ahead. A separate check of every step is not required. Nothing here exceeds rule 12. The clause does not import rule 12 (c)'s effort cap as a new demand.

No proof-standard bullet is stronger than the owner's rules. (i), (ii) and (iv) are stronger than JW and are the owner's. (iii) is weaker than the owner.

### 0.2 Milestones

The preamble is EXACT: credit, not gates; no milestone is a necessary stage; the named routes are sufficient and not exhaustive. Requiring every solution to pass through MS1 or MS6 would reject a direct proof on R^4. JW do not require either stage.

- **MS1 (G).** The content is a genuine partial result: a gap, a simple vacuum and a non-trivial sector for a proper sub-family, with (E) for that sub-family. A full solution need not pass through a proper sub-family. The contract does not make it a gate. That is the right treatment.
  - The on-file route is TOO WEAK. It says S1b + S9, with S15, reaches MS1, and it offers S15's non-Gaussian witness "almost surely in ξ" as the reason the sector is not spanned by Ω. Skeleton S9 concludes `HasMassGap` and `HasUniqueVacuum` for `centredOf S` (scalar hierarchy, row 2334). Skeleton S15 says the nonzero fourth-cumulant witness holds only almost surely in ξ, and that a positive mass gap does not follow from the release. Row 2334's continuum statement is a conditional gap of the smeared plaquette-energy hierarchy: the transfer bound on the orthogonal complement of Ω, and uniqueness of the invariant vector. A bound on Ω⊥ is vacuous if that complement is {0}. The route never says the gapped object and a non-Gaussian component are the same object. A team can treat the package as MS1 when that identification is open. CITED: skeleton S9, S15; `library/cmtep-check-crux-carbon.md` on the scalar hierarchy; `library/cmte-target-opus.md` A7 (a scalar gap is a component result). The name "smeared plaquette-energy hierarchy" matches that check. "Not (G)" matches row 2208's conclusion and A7.
- **MS2 (G).** EXACT as content: (E), (F) and (G) for one G, without (S). Every full solution has this content. The routes match skeleton §2 (S1a+S10 with S6 and S7 or a hand proof; S1b+S3(a) then S10; S1b+S9+S3(b); S1c+S11; S1f on a phase that already has (E) and (F)). The totality sentence stops a listed set of fields from being called the whole space. Scheduling preference is marked as not part of the test.
- **MS3.** EXACT. MS2 for every G. Partial progress stays MS2 (G) per group. S8 is an alternative for quotients, not an extra obligation, matching skeleton S8 and §2.
- **MS4 (G).** EXACT. The Clay statement for one G. Finite-order (S) is kept out and recorded under (S). A solution for every G has an MS4 (G) for each G.
- **MS5 (G).** EXACT. (E), (F) and (S) without (G). This is real progress and is not Done. Footnote 2 does not let a limit count as existence without the gap and the axioms; MS5 is credit for a construction that already has the axioms and the short-distance behaviour, not credit for compactness.
- **MS6 (G).** EXACT as optional credit. JW p. 7 call a detailed construction on a compact space a breakthrough and not the theorem on R^4. The clause requires the ultraviolet cutoff removed, the fields of (F), non-Gaussian Schwinger functions, reflection positivity and the symmetries of the space. It does not require the infinite-volume limit or a gap. It is not a step every solution passes through. The contract says so.
- **Other progress (a)-(d).** EXACT. A new non-circular implication, a proved statement with a consumer, a volume-uniform gap in physical units, and a falsifier are all real progress JW or the owner recognize (uniform gap: pp. 6 and 12; falsifier: rule 12 (g)). They are not Done.
- **Coverage.** No valid partial result found that is rejected by every item of 0.2. A result that fits none is recorded and deferred (last paragraph of 0.2), unless 0.3 excludes it. Finite-order short-distance agreement, a hypercubic sector, and a continuum-regulator estimate are deferred or sent to (b), not killed. MS1 and MS6 being optional does not create a hole, because the full-theory partial results are MS2, MS4 and MS5.

### 0.3 Does not count

Rule 13 (d), from FINISH.md line 70, verbatim: "no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one".

The contract's quotation is: "a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one". The quoted sentence matches. The prefix "no bridge, wrapper or reformulation row" is carried by the criterion after the colon, not by a ban on writing the row.

- **(a)** EXACT. None found. An equivalent restatement is not progress on that input; that is the reformulation ban. A reduction counts as progress on the replaced input only under the quoted criterion, and only if the implication is valid. A new name, a prettier constant or a comparison on another family is not a proof of strict weakness. The clause does not confiscate the implication (0.2 (a)) or a proved estimate judged on its own. A strictly weaker input that has been proved is credited. That is the honest progress the sentence might have been thought to deny, and it does not deny it.
- **(b)** EXACT. None found. The denied object is a new bare-coupling strong endpoint that no consumer takes as an input. A bound a consumer takes is credited (0.2 (b)). An inequality that extends the yardstick endpoint is credited by (g), which matches rule 13 (f) and the yardstick sentence that the bare-β endpoint stays recorded (FINISH.md line 73, the 2026-12-05 strong-side sentence). Row 2194 is the owner's allocation of effort ("retarget the strong side to effective actions"; a full proof hands over an effective action, not the bare Wilson action). The clause says that allocation is not this test. A bare-β bound with no consumer and no larger endpoint range is not progress on a Clay clause.
- **(c)** EXACT on the reading the clause's own exceptions force. None found. What is deferred is an estimate at one cutoff, one volume or one coupling, or a family of such estimates, when no consumer takes it, until the missing transfer is supplied. MS6, a volume-uniform gap and a falsifier are named as outside the clause. A proof of a milestone is that milestone, not this clause. The wide reading "any statement quantified over a family, including Done" is not available: the clause says it does not credit the estimate toward (G) or a milestone, and Done is not either of those reports. A single finite-volume continuum theory on a torus is MS6, so it is not denied.
- **(d)** EXACT. None found. It denies only the report of a proper-sector gap as (G). The underlying result is credited as MS1. If a cyclicity or density theorem makes the sector the whole space, the report as (G) is allowed. That is the mitigation in row 2208 A7, and it matches the Wightman cyclicity axiom. A sector gap reported honestly as a sector is not denied.
- **(e)** EXACT. None found. An untransferred theorem about another dimension, the N = ∞ limit, extra fields or a modified action is not a theorem about four-dimensional pure Yang-Mills. It is recorded with the transfer missing, and it may be a falsifier. With a proved transfer it is judged at the scope the transfer gives. Finite-rank results for a compact simple group are kept inside the problem (p. 6, "any"; p. 12, large N as a possible starting point for large finite N, which still needs the transfer). Lattice regularizations are sent to (c), not thrown out as "another theory".
- **(f)** EXACT. None found. The banned objects are GOAL.md lines 16 and 20: Monte Carlo, unchecked floating point, fits and extrapolations used as proof steps. Kernel-checked interval arithmetic and kernel-checked certificates are outside the ban (GOAL line 15). A hand proof is not numerical output. A counterexample the chain uses must be checkable by hand or by an exact kernel computation. Nothing here exceeds the owner.
- **(g)** EXACT. None found. Calling MS4 (G) for one G, or any weaker milestone, a solution is a misreport. A result that does prove the endpoint inequality on a larger range moves the endpoint, whatever its line number. A result that does not prove that inequality does not move the endpoint. No honest endpoint advance is denied.

## 3. Milestones, short form

MS2, MS3, MS4 and MS5 are content a full solution has. MS1 and MS6 are genuine progress and are not compulsory stages; the preamble says so. The MS1 route on file does not show that the gapped scalar object is not spanned by Ω. No valid partial result was found that 0.2 rejects outright. Deferral is not rejection (rule 14 (b)).

## 4. Proof standard against the owner and against JW

Nothing in (i), (ii) or (iv) is stronger than GOAL.md lines 14-20 or FINISH rules 12 (a, b) and 13 (e). All three are stronger than JW, and the contract labels that as the owner's addition and refuses to reject mathematics for it. (iii) is weaker than rule 2 and GOAL line 19, as stated above.

## 5. First failure, before the earlier checks

First failing clause: **(F), the bullet "not required: a separate classification showing that the completed theory has no other pointlike local field of dimension ≤ d".**

Corrected text:

> Not required: a theorem that every pointlike local operator of the completed pure theory is already accounted for by the correspondence above. Required: the theory is pure Yang-Mills for G. Its only dynamical field is the gauge field with Lagrangian (1). A theory with any further dynamical field, interacting or decoupled, does not meet (F). Composite operators built from that gauge field are the polynomials in this clause, not extra dynamical fields.

Later failures, not the first: the (S) order paragraph (AMBIGUOUS; it should say that asymptotic agreement to every finite order meets (S), and that a finite-order manuscript is recorded and is neither (S) nor rejected); proof standard (iii) (TOO WEAK; delete the alternative "or kernel-replayed" unless the replayed proof is the re-derivation in `library/`); the MS1 on-file route (TOO WEAK; require one and the same component to carry the gap and a nonzero excitation).

No Lean job was run. This comparison uses no exact finite computation.


## 6. Earlier checks and the repair table, read after sections 1–5

Read after the verdicts above: `library/cmtev-test-check-astra.md` (row 2365) and `library/cmtev-test-check-grok.md` (row 2366), then the repair table in `library/cmtev-contract-r2.md` lines 151–194. CITED. The heading search at the start of this session had already printed that table. Sections 1–5 were not edited after this reading.

Both files judge `library/cmtev-skeleton-r1.md` section 0, not r2. "Fixed" below means r2's section 0 no longer has the defect they named.

### Astra, row 2365

- **(F) AMBIGUOUS, their first unsafe clause** (classification of every pointlike field). The too-strong reading is blocked. r2 says a classification is not required, allows mixing, and says a label is not a correspondence. I do not call the failure fixed. The new bullet is the ambiguity in section 2: it also reads as permission for extra dynamical fields. Astra's own corrected sentence did not add that permission. Repair row 5 says the choice excludes the classification and records no remaining disagreement. I disagree with that resolution.
- **Cross-provider check AMBIGUOUS / per-step sign-off TOO STRONG.** Fixed. (iv) cites rule 12 (a) and (b) and says one consolidated check, not a check per step.
- **Done TOO STRONG if a limit is mandatory.** Fixed. Done (Clay) says a limit is not required. I did not replay their Lean file. The point is JW p. 7, which I had already used. Their kernel transcript is theirs.
- **0.3 conditional theorem TOO STRONG as a blanket ban.** Fixed. (a) withholds reduction credit only and credits the implication and the estimates.
- **Bare endpoint TOO STRONG as a permanent bar.** Fixed. (b) is limited to an endpoint no consumer takes, and it separates the owner's allocation from the test.
- **One cutoff or volume TOO STRONG for all progress.** Fixed. (c) defers; MS6 and falsifiers sit outside it.
- **Family without a consumer AMBIGUOUS.** Fixed. A consumer need not be one of S1–S16, and a volume-uniform gap is other progress (c).
- **Other theories except as falsifiers TOO STRONG.** Fixed. (e) credits a proved transfer, keeps finite-rank groups, and records an untransferred result.
- **Floating point TOO STRONG for a certified enclosure.** Fixed. (f) states the kernel-checked exemption.
- **Endpoint credit if the row number decides TOO STRONG.** Fixed. (g) follows the inequality.
- **MS1 compulsory would be TOO STRONG.** Fixed by the preamble. The new MS1 route is a different defect, below.
- **Filtered correspondence as the only proof, and a compulsory limit witness** (their comparison with rows 2359 and 2362). Fixed. (F) allows more than one method. A limit is not required.

### Grok, row 2366

- **(E) AMBIGUOUS, their first failing clause.** Fixed. The "(positive energy)" gloss is gone. The spectrum condition is the forward cone, and [45] governs where the list is shorter. I agree with that repair. I do not agree that (E) is still open.
- **(S) AMBIGUOUS, one-coefficient reading TOO WEAK.** The one-coefficient reading is fixed: scope is every field and the joint correlations, and one coefficient does not meet (S). The order is not pinned. Repair row 6 says pinning all orders might falsely reject, so a finite-order manuscript is neither credited nor rejected. I agree with grok that asymptotic agreement to every finite order is what meets (S), and with r2 that a finite-order manuscript must not be rejected. I disagree with leaving "does not decide" in a Done clause. That failure stands.
- **Proof standard TOO STRONG for dropping rule 12 (b).** Fixed. (iv) includes (b).
- **MS2 route list TOO NARROW (S1f omitted).** Fixed. Routes are sufficient, not a closed list, and S1f is named.
- **"Admissible limit" AMBIGUOUS.** Fixed. The word is gone. "Limit that meets (L)" is reading A.
- **One group other than SU(2), the existence half, and a compact-space construction omitted.** Fixed by MS2 (G), MS4 (G), MS5 (G), MS6 (G) and other progress.
- **Consumed bare endpoint, volume-uniform gap, large finite N.** Fixed by (b), other progress (c), and (e), as the repair rows say.
- **Floating point.** Fixed in the clause, which matches grok's later standing correction.
- **(F) EXACT, in grok's verdict.** I disagree. Astra was right that the old wording was ambiguous, and r2's exemption is not the exact clause grok passed.

### Where I disagree with the repair

- Repair row 5. Excluding a classification was necessary. The sentence that does it is not unambiguous, and it is the first failure above.
- Repair row 6. Refusing to pin the order leaves (S) undecided. The scope repair is the part that fixes both checks.
- Repair row 13. Both checks treated "re-derived or kernel-replayed" as matching GOAL. Rule 2 and GOAL line 19 require the re-derivation in `library/`. The "or" is weaker than those sentences. I disagree with both checks and with the repair's "None".
- Repair row 17 and OPEN 4. The new sentence "the sector is not spanned by Ω" is right. The route then cites S15's almost-sure witness, and OPEN 4 says that identification was not checked. The route still reads as a sufficient way to reach MS1. That weakness is not fixed.
- Repair rows 2, 9, 10, 15, 16, 18, 22, 24, 26–33. I agree those failures of r1 are fixed in r2.

No Yang–Mills existence or mass-gap statement was proved in this file. No Lean job was run.

RESULT: Section 0 of library/cmtev-contract-r2.md does not pass as a completion test at this bar. Nothing about Yang–Mills was proved; the comparison is a reading of the Clay PDF, GOAL.md, FINISH rules 2 and 12–14, the contract, and the skeleton lines the routes cite. The first failing clause is (F)'s bullet that a classification of other pointlike fields is not required: one reading accepts Yang–Mills plus a decoupled massive field, which is not a solution. Later failures are the undecided order in (S), proof standard (iii)'s "or kernel-replayed", and the MS1 route's almost-sure witness. The failures named by rows 2365 and 2366 are fixed, except (F), whose too-strong reading was blocked and whose new wording accepts an extra dynamical field, and except the order in (S), which was not pinned. Proof standard (iii) and the MS1 route are further disagreements with the repair. The first unproved step of the problem is untouched.
