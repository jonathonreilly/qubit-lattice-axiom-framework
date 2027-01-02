Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2399; copied unchanged from ~/ym4d-lead/r6check-grok/check.md (home and tmp paths masked); not an audit.

Grok 4.7, effort high, commit eaa094b2a2bf9f0c77aebb3e5cbc8f2fd0396749, not an audit.

Started 2026-12-09T18:26:08Z. Checker only. Tasks 1-5 from primary sources before any earlier check, owner-decision file, or the r6 repair table. Committee folders not opened.

Label key: PROVED, CHECKED, ARGUED, GUESSED, CITED.

## Sources for tasks 1-5

CHECKED. Official PDF fetched read-only from https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf into dl/yangmills.pdf. Size 195976 bytes. SHA-256 3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09. The renderer shows 14 pages; printed pages 5-6, 11-12 and page 2 were read as images. `file` reported "6 pages"; that count was not used.

CITED. Contract under test: library/cmtev-contract-r6.md lines 34-191 (section 0.0 through 0.3 and the proof standard). Section 0.4 and the repair tables were not used as evidence for tasks 1-5. 0.4 sits in the same file and was visible; its "none found" cells are the editor's, not findings of this check.

CITED. GOAL.md lines 10-20. FINISH.md rules 2, 12, 13, 14 (lines 64, 69, 70, 71) and the yardstick (line 73). Skeleton S1-S16 and section 2, library/cmtev-skeleton-r1.md. October group class: FINISH row 2062 (line 2147) and library/gap-e2-read-luna.md line 13. S9 witness conjuncts: lean/gapchain/GapChain/Stage0.lean lines 177-185 and 298-329. SeedConsumer.lean is not in the lane tree.

No Lean job was started. No numeric run. The spectral and group facts below are ARGUED from the texts, not kernel-checked here.

## 1. What a solution must establish, from Jaffe-Witten alone

Each item is CHECKED against the rendered official pages unless marked ARGUED. At most one short quote per item.

1. Quantifier and group. For every compact simple gauge group, not one example. "any compact simple gauge group G". JW do not define "simple". Their examples are connected (SU(3); SO(N) and Sp(N) appear only in the 1/N remark).
2. Spacetime. One theory on four-dimensional Euclidean or Minkowski space, the non-compact space. "exists on R^4".
3. The object. A quantum theory whose classical Lagrangian is (1), pure gauge. "whose classical Lagrangian has been given in (1)".
4. Not the problem. Theories with further fields, confinement, chiral breaking, and the theory on a general 4-manifold. "natural extensions of the Millennium problem".
5. Axioms. Properties at least as strong as the cited Wightman and Osterwalder-Schrader papers. "at least as strong as those cited in [45, 35]".
6. What JW themselves spell out on page 5. A Hilbert space carrying a representation of the Poincaré group, positive energy, one vacuum. "unique up to a phase".
7. Locality and covariance of the gauge-invariant fields, Bose case included. "commuting of the field operators".
8. Euclidean route. The Osterwalder-Schrader equivalence is an allowed way in. "equivalence between Lorentzian and Euclidean axiom schemes".
9. Field content. Local operators corresponding to the gauge-invariant local polynomials in the curvature and its covariant derivatives. "gauge-invariant local polynomials in the curvature F".
10. Footnote 1 is an expectation, and it denies a rigid classical-to-quantum bijection. "One expects".
11. Short distance. The correlations of those operators agree at short distances with asymptotic freedom and textbook perturbative renormalization, and that package includes a stress tensor and an OPE. "prescribed local singularities predicted by asymptotic freedom".
12. Mass gap, on the Hamiltonian of that same theory. No spectrum in (0, Δ) for some Δ > 0. "no spectrum in the interval (0, Δ)".
13. Finite mass. The supremum of such Δ is m, and the vacuum-only spectrum is not enough. "we require m < ∞".
14. Positive energy and HΩ = 0 are part of the same statement. "spectrum of H is supported in the region [0, ∞)".
15. Not required. An isolated one-particle eigenvalue. "an upper gap, in addition to the mass gap".
16. Clustering is derived from the gap. It is not a further demanded property beyond the axiom schemes and the gap. "important consequence of the existence of a mass gap".
17. Methods that count. An exact solution, or a limit of approximations whose limit is shown to have the properties. "convergence of these solutions to the desired limit".
18. Weak existence does not count by itself. "exclude weak-existence (compactness)".
19. Lattice limits, when used. Spacing to zero and volume to infinity, with no order stated. "lattice spacing tends to zero and as the volume tends to infinity".
20. Uniqueness of the limit is not demanded. In the two-dimensional discussion, distinct phases are distinct solutions. "each characterized by its ground state or phase".
21. A uniform gap in finite volume is a possible tool, not the theorem. "may play a fundamental role".
22. A construction on a compact four-dimensional space is a breakthrough and is not the solution. "major breakthrough".
23. The 1/N remark is a possible starting point for large N, not a solution at a finite N by itself. "for sufficiently large N".
24. What may be existential. The theorem is an existence claim. JW require no algorithm, no numerical value of Δ, and no single Δ for every G. "Prove that ... exists".

ARGUED, not a JW quote. Given a unitary representation of the Poincaré group, spec(H) ⊂ [0, ∞) is equivalent to the forward-cone spectrum condition, because the joint spectrum is Lorentz-invariant and a boost sends a spacelike momentum to negative energy. [45] states the cone. "At least as strong as [45]" therefore requires the cone. A proof of 0 ≤ H together with the representation does not fall short of the cone.

## 2. Clause-by-clause comparison of 0.1 Done with that list

Verdicts: EXACT, TOO STRONG, TOO WEAK, or AMBIGUOUS. A clause is a failure only when one of the last three would reject a solution JW would accept, or accept one they would not, or leave both readings live with no operational resolution.

- Opening (every compact simple G; one theory; (E), (F), (S), (G); gap and proof may depend on G). EXACT. Matches items 1, 2, 12, 24.
- (E) Hilbert space, unitary representation, spectrum, vacuum, tempered fields, covariance, spacelike commutativity, cyclicity, and "[45] governs" where the list is shorter. EXACT. The cover is weaker than a true Poincaré representation; the governing sentence puts the missing [45] clauses back, including the Bose condition for these fields. Requiring the cover does not reject a solution that has a true Poincaré representation.
- (E) cone versus 0 ≤ H. EXACT. The clause requires the cone and records the equivalence, so neither reading drops a solution. ARGUED as in item 24's note above.
- (E) Euclidean route, both papers of [35], E0′, any other temperedness bound, any formulation that entails [45], no duty to build Euclidean contact terms on a Wightman proof, a mixture counted through one phase. EXACT. The colon fixes the growth condition as the 1975 E0′, and the next sentences accept any bound that recovers tempered fields. Reflection positivity alone is correctly not enough. A mixture is not itself the solution; one phase with the axioms is (item 20).
- (F) correspondence with the whole polynomial family, example Tr F_ij F_kl. EXACT. Item 9.
- (F1) pure theory of Lagrangian (1); a further field, including a decoupled free scalar, fails; composites are not further fields; regulator variables absent from the theory obtained are not further fields. EXACT. Items 3 and 4. The editor's note is in the clause. The tag (OPEN) records that the note was unchecked; it does not say the sentence is optional. Without that sentence the clause would be TOO STRONG, because it would reject every lattice construction JW describe in §6.5. With the sentence, it does not.
- (F2) whole family, joint correlations, renormalization mixing allowed, no predesignated assignment, any method. EXACT. Matches footnote 1's denial of a natural bijection and still requires the family, not one scalar.
- (F3) dimension filtration is an expectation, not a separate matching axiom. EXACT. The quote is "One expects". Short-distance control sits in (S), so dropping a separate degree-by-degree axiom does not accept a theory whose correlations miss the predictions.
- (F4) no theorem that every pointlike operator of a completion is already in the correspondence; (F1) still bars further fields. EXACT. JW ask for the correspondence, not a classification of every operator someone might later adjoin. Requiring that classification would reject ordinary constructions.
- (S) scope: all fields of (F), joint correlations, stress tensor, OPE coefficients and singularities. EXACT. One field or one coefficient does not meet the paragraph that says the correlation functions agree.
- (S) no convergence, no Borel summability, scheme freedom up to justified renormalizations. EXACT. JW's own two-dimensional aside, which the contract correctly calls perspective, is term-by-term asymptotic agreement, not a convergent series.
- (S) closing bar: every finite order, as an asymptotic short-distance expansion; a stated finite order is deferred, not credited as (S) and not rejected; a completed proof of the other clauses with only finite-order (S) goes to the owner. EXACT on the strict reading of "the predictions of ... perturbative renormalization theory". Those predictions are the order-by-order series. A finite-order proof has not shown agreement with the remaining orders, so withholding the (S) credit is not a false rejection of (S). The deferral means the test does not discard the proof or declare it false. That is the right treatment of the only softer reading (that the named stress tensor and the leading singularities might be all JW demand).
- (S) kind (ii), a verified scheme-independent disagreement is a falsifier of (S) for that theory. EXACT, read as disagreement with the predictions textbooks describe, not with a misprint. "Scheme-independent" and "verified" are defined in the clause: no justified change of scheme, normalization, or operator basis removes it, and the check is rule 12 (g), so the route stays alive until that check passes.
- (G) H on the Hilbert space of (E), identified with the cyclic subspace; HΩ = 0; spectrum in [0, ∞); some Δ > 0; m = sup; m < ∞; continuous spectrum allowed; no isolated eigenvalue, no numerical Δ, no common Δ. EXACT. Items 12-15. Cyclicity makes the parenthetical the whole space, so the gap is not moved onto a smaller subspace.
- (L) same limit object carries every clause used; one extraction, including a subsequence; either order of spacing and volume; cutoff gaps do not decide the limit; a limit is not required. EXACT. Items 17-19 and footnote 2. Requiring every sequence to converge would be too strong. The clause does not.
- Done (Clay): one common phase per G; no split of (S) and (G) across phases; direct construction, a limit, or a unitary equivalence; a spectral bound on a larger space may restrict to the physical subspace; a milestone label is not a clause. EXACT. One common witness is what "a theory ... has a mass gap" means. The restriction sentence still requires the other clauses on that subspace.
- Done (lane): Done (Clay) plus the proof standard on load-bearing steps; a step short of the standard keeps its label and is not rejected. EXACT relative to JW. JW require a mathematical proof and no kernel. The contract says so, and it separates Done (Clay) from the lane's extra closure rule.

No 0.1 clause is TOO STRONG, TOO WEAK, or unresolved AMBIGUOUS.

## 3. Milestones

None of MS1-MS6 is a gate. The preamble says a proof may establish the solution through none of the named routes. CHECKED against the preamble, lines 119-120.

Entailment by a solution, ARGUED from the definitions:

- MS1. Entailed. The full family of the fields of (F) is a sub-family, the cyclic subspace is the whole space, and (G) gives the gap, the simple vacuum, and a vector orthogonal to Ω because m < ∞. The text says this.
- MS2. Entailed. A solution has (E), (F), (G) and the Yang-Mills identification. (S) is extra and is not required here. That is a real intermediate, not a softer substitute for Done.
- MS3. Entailed. It is MS2 for every G.
- MS4. Entailed. It is the Clay statement for one G, and a solution has it for every G.
- MS5. Entailed. A solution has (E), (F), and (S). The gap is not required, so MS5 is the existence half, which the solution also has.
- MS6. Not entailed. A solution on R^4 need not contain a compact-space construction. JW call that construction a breakthrough on another domain. The contract says MS6 need never occur. That is correct. Making MS6 a step every solution passes through would be too strong.

Valid partials outside MS1-MS6 are not excluded from credit. 0.2 (a)-(d) credit a reduction that meets rule 13 (d), any proved statement at its scope, a volume-uniform finite-volume gap, and a falsifier. A proved statement that meets none of those is deferred, and a deferral "never denies recognition at the proved scope" and never parks a route. So no proved partial is refused recognition.

Route notes were checked against skeleton lines S1a-S1f, S2-S16 and section 2, and against Stage0.lean where the MS1 note relies on the witness predicate.

- MS1 route S1b + S9. The skeleton states one existential containing the witnesses, HasMassGap (centredOf S) and HasUniqueVacuum (centredOf S), conditional on SeedSA, scalar hierarchy, OPEN at S1b. CHECKED. Stage0.lean 318-319 has `0 < S 2` and `0 < S 4` inside FixedObservableWitnesses, and 329 has the almost-sure non-Gaussian conjunct separately. CHECKED. HasMassGap alone does not produce a nonzero orthogonal vector: the bound is only for vectors already orthogonal to the vacuum, and it is vacuous in a vacuum-only space. The positive two-point is what the note uses. ARGUED: if the reconstructed space were spanned by Ω, every centred field would annihilate Ω and the connected two-point would vanish. The note's conclusion matches that argument. S1e's two open crossovers, and S1d not identified with S1b, match the skeleton. The citation "SeedConsumer.lean 130-138" names a file that is not in the lane tree. The conjuncts are in Stage0.lean. The stale name does not change what MS1 demands.
- MS1 still excludes a sector whose axioms are only partly proved, and credits it at scope. EXACT. Not a false rejection.
- MS2 routes. S1a+S10, S1b+S3(a)+S10, S1b+S9+S3(b), S1c+S11, and S1f match the skeleton's hypotheses, scalar-versus-full scope, open entrances, and the statement that identification with the selected phase is not required. CHECKED. The full-space paragraph accepts a bound for exp(−τH) on a dense subspace of the vacuum complement, a vanishing spectral projection on a total set, and a form bound on a form core. It rejects a quadratic-form bound for unbounded H on a merely norm-dense subspace. ARGUED: that last bound can hold while spectrum sits in (0, Δ). This prevents a false acceptance and does not reject a bound that does pass to the space. The award sentence gives MS1 only when every MS1 condition holds for the same sector. A partial sector gap stays at 0.2 (b).
- MS3. S2 is only the other groups; S5's finite implication and its continuum transport have different states; S8 is an alternative and does not identify unrestricted quotient Wilson pressures. CHECKED against S2, S5, S8.
- MS4 and MS5. S4's cited October pieces are a stress tensor, a leading trace coefficient, and a degree-truncation OPE, not all-order agreement for every joint field. A high field dimension is not a high loop order. CHECKED against S4. No route is said to close MS4 or MS5.
- MS6. JW's words are left undefined beyond the paper. The flat-torus list is a sufficient example, not a necessary list. The two earlier readings are recorded. The stronger one gets the label. The weaker one is credited at scope, the label waits for the owner, and the route is not parked. AMBIGUOUS only as a name. Not a failure: neither reading accepts a non-solution as MS6, and neither parks or strips credit from a compact-space result.
- 0.2 (a)-(d). A proved statement on another class is credited on that class; a Yang-Mills reading needs a proved transfer. Credit at scope is not by itself rule 13 (d) progress. A direct proof of the endpoint inequality still advances the endpoint under 0.3 (g). Consistent with the Progress term. Not too strong.

## 4. Does-not-count, and rule 13 (d)

Rule 13 (d), FINISH.md line 70, CHECKED: "(d) no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one;". The quotation in 0.3 (a) matches that wording, including "(d)" and the final semicolon.

- (a) none found. An unproved replacement that is only easier in practice is not progress. That is the rule. The implication stays credited at its scope. Once the new input is proved, the first branch applies even if the input is not strictly weaker, so an equivalent proved restatement is not denied. A wrapper's statement earns nothing beyond the record, but a first local verification of an unchecked result is credited, and the prior proof has to be stated before any credit is denied. Retained open premises stay in B and are not bundled into the new input, so a real discharge of one input is not refused for the line's other open premises. C is not asserted while B is open, so the clause does not accept a non-solution.
- (b) none found. The exclusion is an unsupported claim of reach. The bound, its role in a conditional theorem, and a checked extension on the original family stay credited. If the extension proves the yardstick inequality on a larger range for the same data, the strong endpoint moves. The 2026-12-05 retarget to effective actions allocates runs and is not this test. CHECKED against the yardstick: the numerical strong endpoint remains the bare Wilson inequality, and the effective-action class is a separate recorded sentence.
- (c) none found. A one-cutoff or one-volume estimate is denied only when it is reported as (G), as a milestone it does not meet, or as a theorem on R^4 without a transfer. The estimate is credited at its scope. A cutoff-removed construction on a fixed torus is sent to MS6 or 0.2 (b), so a real compact-space result is not caught here.
- (d) none found. A sector gap is denied the name (G) unless a proved transfer reaches the whole space. Any proved transfer counts. The sector result is MS1 when it meets MS1, and otherwise credited at scope.
- (e) none found. Another dimension, an uncontrolled large-N limit, extra fields, or a modified action is not four-dimensional pure Yang-Mills. With a proved transfer it is judged as one. Four-dimensional pure Yang-Mills at any finite rank, for any compact simple G, is outside the clause, so the clause does not swallow SU(N) or an exceptional group. Lattice regularizations are sent to (c). The result about the other theory is still recorded for its own content. JW's 1/N remark is a starting point for large N, not a finite-N theorem. CHECKED on printed page 12.
- (f) none found. Matches GOAL line 16. Kernel-checked interval arithmetic and kernel-checked certificates are outside the clause, as GOAL line 15 requires. A counterexample the chain consumes must be hand-checkable or exact, as GOAL line 20 requires.
- (g) none found. MS4 for one named group may be reported as the solution for that group. It may not be reported as the Clay problem. A proof for an arbitrary G is Done once the quantifier is discharged. An endpoint moves only when the same endpoint inequality is proved on a larger range, including by a theorem that also controls a new class. A checked counterexample can withdraw a bad entry. That last sentence prevents the test from freezing a false endpoint.

## 5. Proof standard against GOAL lines 10-20 and FINISH rules 12-13

The standard says it decides closure and never rejects mathematics. Done (lane) is the owner's extra bar. Done (Clay) is not.

- (i) EXACT. GOAL lines 14 and 19: a checkable argument that could be formalized, or a formal computation; constants, quantifiers, and limits written; "standard" or "similar" is not a step. It does not require that the Lean check already exist for a hand argument.
- (ii) EXACT. GOAL lines 15-17 and rule 13 (e). Exact kernel-checked arithmetic or a kernel-checked certificate; trusted base stated; the note says which statement was checked; until then the step is a gap. A kernel check of arithmetic does not certify physical hypotheses. That is rule 13 (e)'s "often arithmetic only", not a new demand.
- (iii) EXACT. Rule 2: a published result may be used at once, labelled unchecked; before it counts as closed it is re-derived in library/ and checked by another provider. GOAL line 19 adds the rebuild. The contract limits this to imported results and to Done (lane). For Done (Clay), a published theorem may be cited with its hypotheses verified. An original proof checked under (iv) need not be derived twice. A bare citation does not close a lane step. None of this exceeds the owner's closure rules, and it does not raise JW's mathematical bar.
- (iv) EXACT. The triggers match rule 12 (a), (b), (c), and (g): a consolidated check before an endpoint moves or anything goes outward; no separate check of every intermediate step; the route of an obstruction stays alive until that check passes. An internal recognition is not a third trigger. Rule 12 (b) names only the ledger move and an outward step. The contract also says Done (lane) is not declared outward before the consolidated check, which is "anything goes outward". It does not let an internal note move an endpoint.

Nothing in the proof standard is stronger than GOAL lines 10-20 or rules 12-13, and nothing in it is stronger than JW for Done (Clay).

## Tasks 1-5, before any earlier check

First failing clause: none.

Every 0.1 clause is EXACT against Jaffe-Witten. MS1-MS5 are entailed by a solution and are not gates. MS6 is optional credit on a domain a solution need not enter. No proved partial is refused recognition. Each does-not-count clause denies a misreport or a progress label the owner withheld, and leaves the proved statement credited at its scope. Rule 13 (d) is quoted word for word. The proof standard restates the owner's closure rules and does not use them to reject a mathematical step.

## 6. Earlier checks, the owner recommendations, and the r6 repair

Opened only after the section above was in this file. CITED: `library/cmtev-contract-r5-check-astra.md` (row 2383), `library/cmtev-contract-r5-check-grok.md` (row 2384), `library/cmtev-owner-decisions-neon-od5.md`, and the row 2385 repair record plus the r5-to-r6 diff at the end of `library/cmtev-contract-r6.md` (lines 356-423). Section 0.4 and the last column of the repair table were read as the editor's commentary. They were not used as evidence for any clause verdict. Committee folders were not opened. No Lean job and no numeric run in this check.

Astra's RESULT, line 169: FAIL. First failing instruction of r5 is line 139. The four r4 defects are recorded there as repaired. Grok's RESULT, line 206: r5 passes, first failing clause none.

### Astra's failure of r5 line 139

CHECKED against the diff. r5 line 139 was: "It is credited as MS1 (G) if it is a sector gap, and otherwise at its scope under 0.2 (b)." Astra's line 56: that sentence awards MS1 to the sector gap that r5 lines 121-124 and 128 withhold, including a sector with Poincaré covariance open, while line 184 already required MS1's assumptions. The sector theorem keeps credit at its scope. Astra's corrected sentence is line 165.

r6 line 139 is that sentence, with the adaptations the repair record names: the bullet keeps "Still excludes:", so the excluded result and the credit sentence are split; "its definition at lines 121-124" is written "the definition of MS1 (G) above"; the spellings follow the surrounding text ("sub-family", "0.2 (b)", "MS1 (G)", "Yang-Mills"); a citation is added. CHECKED against the new line and against lines 121-128 and 184, which the diff leaves unchanged. The rule is the same. A partial gap is credited at its proved scope under 0.2 (b). MS1 (G) is awarded when the same sector in one phase meets every MS1 condition, including (E) for its field sub-family. Section 3 of this note, written before these files were opened, already read the new sentence that way. FIXED. The repair withdraws only the false MS1 label. It does not deny the sector theorem.

Astra's Lean block (lines 118-157), kernel-replayed by that check on Lean 4.36.0 with `-j1 -M 4000` and reported free of axioms, is CITED and was not replayed here. The new sentence requires the sector's (E) in words. The fix does not depend on that replay. The editor records that the block was read and not compiled, and that it was not added to r6. That is a note about the file, not a clause of the test.

### Grok's pass of r5

Grok's lines 100 and 128 state the rule this check uses: a sector whose axioms are only partly proved is credited at scope, and the sector result is MS1 when it meets MS1. Line 101 summarises the old fallback as "Partial identification is MS1 or 0.2 (b)" and does not test the words "if it is a sector gap" against line 128. This check's verdict on that sentence of r5 is Astra's: TOO WEAK as an instruction for awarding MS1. The pass is not evidence that the old sentence was safe.

On every clause r6 leaves unchanged, this check's sections 2-5 and grok's pass agree: those clauses do not fail. Both r5 checks call the four r4 repairs fixed, and r6 does not touch those lines. This check's earlier sections already called the resulting sentences EXACT, before either r5 check was opened:

- R38. October's statement is closed subgroups of a finite-dimensional unitary group, with no connectedness requirement. The Clay quantifier stays the connected class. O(6) sits in October's statement. SL(2, R) is not attributed to it.
- R49. Retained premises stay in B. Rule 13 (d) applies to the replacement of the old input. C is not asserted while B is open.
- R137. A bound on exp(−τH), vanishing of the spectral projection on a total set, and a form bound on a form core pass to the space. A quadratic-form bound for unbounded H on a merely norm-dense subspace does not.
- R160. A proved statement on another class is credited on that class. A Yang-Mills reading needs a proved transfer.

This check did not reopen the r4 files. The agreement is with the operative r6 sentences and with both r5 checks' disposition of those four repairs.

### Owner recommendations

`library/cmtev-owner-decisions-neon-od5.md` is titled "Owner Decision Recommendations" and ends "RECOMMENDATION: Q1 (c); Q2 (a)." Q1 (c) is the three-valued (S) rule section 2 called EXACT: full-scope agreement at every finite order closes (S); a verified scheme-independent disagreement at a finite order fails (S) for that theory; full-scope agreement through a stated finite order is deferred, recorded with its order, and does not close Done. Q2 (a) is the group class section 2 called EXACT: a compact connected Lie group with simple Lie algebra, central quotients included, disconnected groups excluded, October's wider predicate kept off the Done quantifier. The same PDF size and SHA-256 are recorded there. The contract treats FINISH row 2371 as the adoption of these two answers. This check did not re-extract that ledger cell. CITED from the contract and from both r5 checks. The two answers match the readings already written. No clause verdict changes. The reversal triggers in that file, a later Clay ruling on all finite orders or on disconnected groups, are not the present test.

Astra calls the order question AMBIGUOUS in Jaffe-Witten and says the three-valued rule does not by itself reject a valid solution. This check calls the operative (S) clause EXACT on the strict reading, with the deferral carrying the softer reading. Both leave the clause in force. The MS6 label is AMBIGUOUS as a name in both r5 checks and in section 3 here, and in each case the result keeps its scope credit and the route is not parked.

### The repair record

Nine of r5's lines 10-354 change. The clause change is R139. Bookkeeping is R10, R12, R14, R32, R192, R196. Residual-risk commentary is R217 and R218. R354, r5's OPEN line, is unchanged. CHECKED against the unified diff.

The last column of the row 2385 table is the editor's reasoning about grok's r5 check. Astra's line 100 says a prediction of another checker's verdict has no review standing. This check's own reading of the new text is the one used above, and that text passes. Rows R217 and R218 record the finding and change no clause.

Two wording differences are recorded by the editor and do not fail a clause. R139 awards MS1 and also states the result at its scope; R184 says "credited as MS1 (G) when it meets MS1's assumptions, and otherwise at its scope." An MS1 item is already stated at its scope (line 119). "A simple vacuum" in the new sentence is the sector condition at line 123, because the award applies every condition to the same sector. The two sentences award the same results.

The citation "SeedConsumer.lean 130-138" remains. Section 3 already records that the file is not in the lane tree and that the conjuncts are in Stage0.lean. Astra cites a different path, `ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean`. The stale name does not change what MS1 demands.

The editor's OPEN notes are commentary. r6 is one provider's text until a second non-Anthropic check at this bar also passes. Any MS1 (G) award made under r5's line 139 is for the lead to re-examine; the editor reports none in FINISH.md or `library/test-registry.md`, and the MS1 route stays OPEN at S1b. Those notes decide no clause.

## Close

First failing clause: none.

RESULT: Section 0 of library/cmtev-contract-r6.md passes as a completion test at this bar. First failing clause: none. Astra's failure of r5 at line 139 is fixed by r6 line 139. Grok's r5 pass missed that sentence; this check's verdict on that sentence of r5 is Astra's, and the clauses r6 leaves unchanged do not fail. The four r4 repairs both r5 checks call fixed, R38, R49, R137 and R160, are the sentences sections 2-4 already called EXACT. OD5 Q1 (c) and Q2 (a) match those readings. PROVED in the written comparison of sections 1-5, before the earlier checks were opened: the Done clauses match the Jaffe-Witten list recorded there, the milestones do not exclude a proved partial, rule 13 (d) is quoted word for word, and the proof standard does not exceed GOAL lines 10-20 or FINISH rules 12-13. ARGUED there, and not upgraded here: a vacuum-only theory has m = ∞, and a lower quadratic-form bound for unbounded H on a merely norm-dense subspace can coexist with spectrum in (0, Δ). CHECKED: the official PDF (195976 bytes, SHA-256 3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09), rule 13 (d), the r5-to-r6 diff, and both r5 RESULT lines. CITED and not replayed: Astra's Lean 4.36.0 check that a gap, time invariance, a simple vacuum and an excitation do not supply the sector's (E). No Lean job and no numeric run in this check. Nothing of the Yang-Mills existence and mass gap was proved. The first unproved step of that problem is unchanged: entrances S1a, S1b and S1c, and the Yang-Mills bound of S1f, remain open.
