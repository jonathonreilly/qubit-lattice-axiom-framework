Provenance (lead): grok-4.7 xhigh, laptop grok CLI, 2026-12-09, FINISH row 2378; copied unchanged from ~/ym4d-lead/r3check-grok/check.md (home paths masked); not an audit.

# Check of cmtev-contract-r3 section 0

Provenance: Grok 4.7, effort high, commit b733dd4c783e36aa7f8876936fa744166d30bf92, not an audit.

Work file for FINISH row 2378. Claims are labelled as they are established. Earlier checks, owner-decision file OD5, and the r3 repair table were unread while tasks 1–5 were written.

## Sources for tasks 1–5

CITED. Official PDF fetched read-only from `https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf` into `dl/yangmills.pdf`. Size 195976 bytes. SHA-256 `3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09`. pypdf: 14 pages. Metadata: Creator TeX, Producer MiKTeX pdfTeX-1.21a, CreationDate D:20060804164831-04'00'. Extracted text (`/tmp/jw-extract.txt`) runs printed pages 1–14 and ends at reference [50]. `file(1)` reported 6 pages; that count is discarded. The Clay HTML problem page tried (`/millennium-problems/yang-mills-and-mass-gap`) returned 404. The PDF that was fetched is the 2006 Jaffe–Witten problem text.

CITED. FINISH.md lines 69–71 (rules 12, 13, 14) and line 73 (yardstick), read in full. GOAL.md lines 1–20, read in full; lines 24–41 read for the lane target that the contract is replacing in substance. `library/cmtev-skeleton-r1.md` lines 1–121 (state labels and S1–S16), read because r3's routes cite them. FINISH rows 2194, 2197, 2208, 2334, 2340, 2344, 2348, 2357, 2371, read by `^| N |`. Lean sources cited by the MS1 route note, read at the cited ranges: `ym4d-cmteu-kernel-seed/GapChain/SeedConsumer.lean` 130–165 and `lean/gapchain/GapChain/Stage0.lean` 298–329. No Lean job: this check uses no exact finite computation as a proof step.

Normative text read: `library/cmtev-contract-r3.md` lines 23–221 (section 0). Lines 1–22 and 223–278 were not used for tasks 1–5.

## 1. What a solution must establish (from Jaffe–Witten alone)

Each item is one obligation. The quote is at most one short phrase. Page numbers are the printed pages of the fetched PDF.

1. Quantifier on the group. For every compact simple gauge group G, one theory. JW do not define "compact simple". "for any compact simple gauge group G" (p. 6).
2. Spacetime. The theory is on R^4, not on a compact space and not in another dimension. "exists on R^4" (p. 6).
3. Which theory. It is quantum Yang–Mills: the quantum theory of the pure Yang–Mills Lagrangian (1), not QCD and not a gauge theory with extra matter. Those are named as extensions. "whose classical Lagrangian has been given in (1)" (p. 2); "incorporating additional fields" are extensions (p. 7).
4. Non-trivial. The word is in the problem statement and is not defined there. The surrounding text contrasts it with free or trivial four-dimensional theories. "a non-trivial quantum Yang–Mills theory" (p. 6).
5. Axioms, as a floor. Existence includes axiomatic properties at least as strong as Streater–Wightman [45] and Osterwalder–Schrader [35]. "at least as strong as those cited in [45, 35]" (p. 6).
6. What section 3 puts in that floor. A Hilbert space carrying a representation of the Poincaré group; H and P the self-adjoint generators of time and space translations; positive energy 0 ≤ H; a vacuum vector invariant under the Poincaré group and unique up to a phase; gauge-invariant field operators acting on that space and covariant; spacelike commutativity. "unique up to a phase" (p. 5). The forward-cone spectrum condition is part of [45], which the problem cites, and is stronger than 0 ≤ H taken alone.
7. Either side. A Euclidean construction counts when it reconstructs that Minkowski theory. [35] is the cited equivalence. "equivalence between Lorentzian and Euclidean axiom schemes [35]" (p. 5).
8. Field content. Local quantum field operators in correspondence with the gauge-invariant local polynomials in the curvature F and its covariant derivatives, the example being Tr F_ij F_kl(x). "gauge-invariant local polynomials in the curvature F" (p. 6).
9. What the correspondence is not. Footnote 1: a natural one-to-one map does not exist, because of renormalization. The dimension filtration (classical polynomials of dimension ≤ d corresponding to local operators of dimension ≤ d) is an expectation, not a sentence of the problem. "One expects that the space" (p. 6, footnote 1).
10. Short distance. The correlation functions of those operators agree at short distances with the predictions of asymptotic freedom and perturbative renormalization theory as textbooks describe them. Those predictions include a stress tensor and an operator product expansion with the local singularities asymptotic freedom predicts. JW name no loop order, no scheme, and no summability. "agree at short distances with the predictions of asymptotic freedom" (p. 6).
11. Mass gap, and the space it is on. HΩ = 0; the spectrum of H lies in [0, ∞); there is no spectrum in (0, Δ) for some Δ > 0; m is the supremum of such Δ; require m < ∞. The operator is the Hamiltonian of that quantum field theory. "we require m < ∞" (p. 6).
12. What m < ∞ adds. If the only spectrum is {0}, every Δ > 0 is a gap and the supremum is infinite, which is excluded. So the theory has some spectrum in (0, ∞). An isolated eigenvalue at m is not required. "an upper gap, in addition to the mass gap" is an extension (p. 6).
13. Clustering. Exponential clustering of local operators orthogonal to the vacuum is a consequence of the gap, not a separate clause of the problem. "An important consequence of the existence of a mass gap is clustering" (p. 6).
14. What may be existential. The problem asks that a theory exist. It does not ask for uniqueness of the theory, a uniform gap for all G, a numerical value of Δ, an algorithm, or a particular construction. "Prove that" (p. 6). Section 6.1 allows an exact solution or a limit of approximations.
15. Which limits count. Weak existence by compactness does not solve the existence half unless other techniques establish the properties of that limit, including the axioms and a mass gap. "exclude weak-existence (compactness)" (p. 12, footnote 2).
16. Lattice limits, if used. Both the spacing tending to zero and the volume tending to infinity are named, and no order is named. One limit object whose expectations have the required properties is enough. "as the lattice spacing tends to zero and as the volume tends to infinity" (p. 11).
17. Not required for the solution. A uniform gap for finite-volume approximations "may play a fundamental role" in a proof and is not the statement to be proved (p. 6). A complete construction on a compact four-dimensional space is called a major breakthrough and is explicitly not the infinite-volume problem (pp. 7 and 12). Confinement, chiral symmetry breaking, extra fields, and an arbitrary 4-manifold are extensions (pp. 3 and 7). Borel summability is not asked for; section 6.1 says resummation has limited applicability.

ARGUED, not a second primary text. The equivalence "unitary Poincaré representation and 0 ≤ H if and only if the joint spectrum lies in the closed forward cone" is the standard consequence of Lorentz invariance of the joint spectrum: a backward-cone point already has negative energy, and a spacelike point can be boosted to negative energy. It is used below only to judge the contract's equivalence sentence.

## 2. Clause-by-clause comparison with 0.1

Verdicts: EXACT, TOO STRONG, TOO WEAK, or AMBIGUOUS. A clause fails only when its own words would reject a valid solution or accept a non-solution, and no guard in the same clause blocks that.

### 0.0 terms that 0.1 uses

- Compact simple group. EXACT. JW do not define the term (CHECKED against p. 6). The contract's reading, compact and connected with simple Lie algebra, central quotients included, disconnected groups excluded, is the reading on which SU(2) is included and O(2n) is not a simple group (its identity component is a normal subgroup). Row 2371, as quoted in FINISH, pins the same reading. A theorem for a wider class is correctly said to add no further obligation. Requiring every central quotient is what "any" asks for, not an extra group.
- Theory, fields of (F), full-field. EXACT. They point at (E) and (F) and do not add a requirement.
- Sector. EXACT. Closure of the polynomial span, and a generator restricted to the sector only when time translations preserve it. This matches the way a sector gap can be stated without pretending it is the gap on a larger space.
- Phase, and "one phase". EXACT. A mixture is not the solution; one component with a unique vacuum is, which matches JW's uniqueness axiom and their treatment of phases as distinct solutions in section 6.3. "Common member of the sets" blocks the false proof that proves each clause almost everywhere on a different set. "No selection rule" matches item 14: existence, not a named rule.
- Limit that meets (L). EXACT. It imports (L) and refuses to hide a lattice family or a coupling trajectory inside the word "limit".
- Scope statement. EXACT. It is a rule about how a result is described. Properties are credited on the domain where they are proved. An existence proof may be nonconstructive (item 14). Gauge invariance plus a leading bare-coupling law are not promoted to a solution. At Done the four clauses are in one vacuum theory (items 1, 5, 11).
- Non-trivial. EXACT. JW leave the word undefined. Supplying it by (F) with (F1), by (S), and by m < ∞ does not add a fifth clause, and a free or vacuum-only theory fails at least one of those. The warning that a nonzero excitation, a field list, or a non-Gaussian composite is not by itself interaction is aimed at milestone wording. The Wick-square remark is correct and does not withdraw credit.
- Transfer. EXACT. Only the assertion in use moves, and its hypotheses must be discharged on the target.
- Consumer. EXACT. Credit does not depend on a consumer, so the absence of a consumer cannot reject a proved statement. The "essentially" gloss is marked OPEN; it only polices the word "consumer", which is not a condition of credit.
- Reduction, strictly weaker, wrapper. EXACT against rule 13(d), judged in task 4. "For example a case" does not make a concrete counterexample the only admissible evidence.
- Falsifier, credited at scope, deferred, band endpoints, cross-provider check, load-bearing step, state labels. EXACT against rules 12 and 14 and the skeleton header (lines 15–16). A deferral "never parks a route, never denies recognition at the proved scope, and never stops a line" is rule 14(b). State labels match the skeleton header word for word in substance.

### 0.1 opening

EXACT. "For every compact simple G there is one theory (one phase) for which (E), (F), (S) and (G) all hold. The theory, the proof and the gap may depend on G." This is item 1 and item 14. No uniform Δ and no uniform proof are smuggled in.

### (E) Axioms

EXACT.

- Hilbert space, continuous unitary representation of the cover of the proper orthochronous Poincaré group, forward-cone spectrum condition, vacuum unique up to a phase, tempered fields on a common dense domain invariant under the fields and under U, covariance, spacelike commutativity, cyclicity for the fields of (F). Where the recall is shorter than [45], [45] governs. That is item 5 and item 6, not a stricter list.
- The cover is the weaker object, as the contract says. It does not admit a bad pure Yang–Mills solution: the fields of (F) are bosonic and Ω is invariant, so the 2π rotation cannot act as −1 on the cyclic space. ARGUED from the contract's own covariance and cyclicity clauses.
- Cone versus 0 ≤ H. With U present the two are equivalent (section 1, last paragraph). The contract says no solution is lost on either reading. That is right. Without U, the cone is stronger; the contract says that too.
- Cyclicity for the fields of (F) is [45], not an extra.
- Euclidean route. Both papers of [35], named with the 1975 growth condition E0′, Euclidean invariance, reflection positivity, symmetry, reality and clustering, are one sufficient route. A shorter list does not suffice. Another bound counts only when it recovers tempered fields. Any other formulation counts if it entails [45]. A Wightman proof has no extra duty to build Euclidean contact terms. A mixture counts through one phase. This matches items 7 and 14 and does not drop the OPE, which stays in (S).

### (F) Fields, (F1)–(F4)

EXACT.

- The family is the gauge-invariant local polynomials in F and its covariant derivatives, example Tr F_ij F_kl. Item 8.
- (F1) pins the theory to Lagrangian (1) and excludes a further field, including a decoupled free scalar. Item 3. The editor's note that regulator and auxiliary variables absent from the theory obtained are not further fields is the difference between the theory and the method. With that note, a lattice, gauge-fixing, or Pauli–Villars construction is not rejected. The note is marked OPEN as an editor gloss; the sentence itself is in the clause and is the reading used here.
- (F2) requires the whole family, jointly, up to renormalization mixing, and says a label is not a correspondence. A lone scalar tower does not meet JW's plural "polynomials". Not too strong: no predesignated bijection is required (item 9). (S) is what tests the correspondence.
- (F3) treats the dimension filtration as an expectation. That is footnote 1. The parenthetical count, 2 for each F and 1 for each derivative, is the ordinary engineering dimension in four dimensions. ARGUED. It is not a separate axiom, so a dispute about the count cannot reject a solution.
- (F4) does not require a theorem that every pointlike operator is already in the correspondence. The footnote's converse is "one expects", not the problem sentence. (F1) still blocks an extra fundamental field. Not too weak.

### (S) Short distance

EXACT.

- Scope is every field of (F), their joint correlations, the stress tensor, and the OPE coefficients and singularities. One coefficient or one field does not meet (S). Item 10.
- Borel summability and a named scheme are not required. Item 17 and section 6.1. Schemes may differ by justified renormalizations. Footnote 1.
- Every finite order, as an asymptotic series, any method, including one argument that gives every order at once. JW say "agree with the predictions" and name no integer order. The predictions textbooks describe are the renormalized series as an asymptotic series, not a finite truncation. A finite truncation is not those predictions, so withholding the (S) label is not rejection of a solution. The structural all-orders argument is explicitly accepted, so the clause does not demand a separate estimate for each order.
- A full-scope proof to a finite order only is deferred, not credited as (S) and not rejected, and a completed (E)(F)(G) with only that goes to the owner. Deferral does not close Done. Row 2371, as quoted in FINISH, pins this. Rule 14(b) allows deferral. This does not reject the partial result: the proved orders stay credited at scope (0.2(b) and the partial-results bullet).
- Kind (i) rejects only the claim that full (S) has been met when a required piece is missing, and keeps the partial credit. Kind (ii) rejects (S) for that theory only for a disagreement that is verified under rule 12(g) and that no justified scheme or basis change removes. An unchecked disagreement cannot fire. The two glosses are marked OPEN; the operative guard is rule 12(g), which is in the same bullet.
- JW's two-dimensional term-by-term remark (p. 8) is correctly called perspective, not the problem.

### (G) Mass gap

EXACT.

- H is the generator on the Hilbert space of (E), identified with the closed span of the fields of (F) applied to Ω. With the cyclicity clause in (E) that is the whole space. Item 11.
- No spectrum in (0, Δ), Δ > 0, m = sup, m < ∞. The parenthetical that a positive gap plus m < ∞ means some spectrum in (0, ∞), possibly continuous, is the spectral definition. CHECKED as a reading of the definition: if (0, ∞) is empty of spectrum then every Δ > 0 qualifies and the sup is infinite; if some E_1 > 0 lies in the spectrum then every gap Δ is at most E_1. An isolated eigenvalue, an eigenvalue at threshold, a numerical Δ, and one Δ for all groups are excluded. Item 12.

### (L) Limits

EXACT. Items 15 and 16.

- Claimed clauses, for Done all four, must hold for one and the same limit object. A milestone limit does not have to carry the clauses it does not claim.
- One extraction: subsequential, iterated, or joint. No quantifier over all extractions, no effective selection, no uniqueness. Item 14.
- Spacing and volume in either order. Item 16.
- A gap at every cutoff does not prove (G) for the limit, and cutoff gaps that tend to zero do not refute it. Neither direction is a theorem. Not too weak: 0.3(c) blocks reporting the cutoff fact as (G).
- A limit is not required. Item 14. The contract cites a Lean check that "must come from a limit" is strictly stronger in logical form. That citation was not replayed here. The logical point itself is ARGUED and is correct: JW section 6.1 lists an exact solution as a method.

### Done (Clay)

EXACT. Same theory for (E), (F) with (F1), (S) and (G), for every G. (S) in one phase and (G) in another do not suffice: the sets of phases may be disjoint. A direct construction, a limit that meets (L), or several presentations linked by a vacuum-preserving unitary equivalence, all count. A property-specific transfer counts when the other clauses are proved on the same witness; the spectral-restriction example still requires those other clauses. A milestone label never replaces a clause. The neutral-route example keeps (S) on that same component and does not demand equality with a selected phase. None of these accepts a non-solution or rejects an exact solution, a one-phase solution, or a solution whose gap is proved by restriction to the physical subspace.

### Done (lane)

EXACT relative to the owner's addition. It is Done (Clay) plus the proof standard on load-bearing steps. A step short of the standard keeps its label and is not rejected. That is rule 14(b), and it is the sentence that stops the lane standard from rejecting a valid mathematical solution.

## 3. Milestones (0.2)

None of MS1–MS6 is a gate. The opening sentence says so, and says a finished proof may establish MS2, MS4 and MS5 together without using the named routes. Routes are sufficient, not exhaustive. That is the right shape: JW do not prescribe a route (items 14 and 16).

Entailment. A finished solution has, for each G, one theory with (E), (F), (G) and (S). That is MS4(G) and MS5(G), and MS3 is MS2 for every G. MS2 adds a simple vacuum (kernel of H spanned by Ω) and an identification of the dynamics. (E) sends the exact vacuum axiom to [45] and points at this simple-vacuum discussion. MS2 itself says that uniqueness of the Poincaré-fixed vector plus the spectrum condition does not give a simple vacuum, and that [45]'s translation-unique vacuum does. Under that reading of [45], a finished solution has a simple vacuum and entails MS2. ARGUED. If [45] asked only for a Poincaré-fixed vector, MS2 would be slightly stronger than (E). That would not reject the solution: Done is the clauses, and "a milestone label never replaces a clause." MS1 and MS6 are not entailed. The contract says they need never occur. They are credit for partial results JW discuss, not stages a solution must pass.

- MS1(G). Genuine partial of (G): a sector of a sub-family, with (E) for that sub-family, a gap, a simple vacuum in the sector, and a vector orthogonal to Ω. A full solution need not isolate a proper sector. The clause does not require it to. A sector result with only some of the axioms is excluded from the MS1 label and is credited at scope under 0.2(b). Not excluded from all credit.
- MS1 route against the skeleton. S1b is OPEN (`cmtev-skeleton-r1.md` S1b). S9 is the kernel theorem named in row 2344 and marked FAITHFUL in row 2348; the skeleton S9 line says the same. CHECKED in `SeedConsumer.lean` 133–138: one existential binds the witnesses, `HasMassGap (centredOf S)` and `HasUniqueVacuum (centredOf S)`. CHECKED in `Stage0.lean` 318–319: `0 < S 2 le_rfl X₂` and `0 < S 4 (by decide) X₄` on separated test tuples; line 329 is a separate almost-everywhere non-Gaussian conjunct. The route's scope line (scalar hierarchy, conditional on S1b, not (G)) matches skeleton S9 and S15 and row 2208's statement that a gap for tr F² alone is not the wording. S1e is a kernel reduction with two open hypotheses; S1d is not identified with S1b. Both match the skeleton. The vacuum-only argument is labelled ARGUED. It is not a grant of MS1.
- MS2(G). Genuine: (E), (F), (G) and an identification of the field algebra and the time evolution as G Yang–Mills, without (S). A list of field types is correctly said not to identify the dynamics. A partial identification is MS1 if it is a sector gap, otherwise scope credit.
- MS2 routes against the skeleton. S1a+S10 matches S10: simple vacuum, nonempty excited spectrum, rate on the registered fields, premises P2 and P3. The contract adds that full (E) and (F), totality of the vacuum words, and a check that the operators are the fields of (F) are still required, and that the public existential endpoint does not give them. That matches S6's "public existential endpoint alone" limitation and prevents a too-weak reading of S10. S7 or a checked hand proof does not supply S1a. Matches S7. S1b+S3(a) then S10: skeleton S3 says equal leading slopes fix neither the offset nor the good sets. The route says the same. S1b+S9+S3(b): S9 is scalar and both bridges are open. Matches S3 and S9. S1c+S11: conclusion on the neutral component's own fields, selected-phase equality not required, entrance open. Matches S11 and S1c. The finite-torus warning is a guard, not a new obligation. S1f's spectral conversion is the argument written in the skeleton's S1f cell. CHECKED as mathematics: a bound q < 1 for e^{−τH} on a dense subspace of Ω⊥ extends by continuity and the spectral theorem to H ≥ −log(q)/τ on Ω⊥; a nonzero vector in Ω⊥ makes the spectrum of that restriction nonempty, so the mass is finite. The Yang–Mills bound is OPEN, as the route says. The October-first sentence is marked "not part of this test", so it cannot reject the neutral route.
- MS3. Genuine: MS2 for every G. Common constants are not required (item 14). SU(2) by an MS2 route and other groups by S2+S5+S6 matches the skeleton: S5(i) is the finite propagation statement, S5(ii) is the open continuum transport, S2 is the missing entrance, S6 is cited. S8 is an alternative for a quotient, not an extra step, and unrestricted quotient Wilson pressures are not identified. Matches S8. Not requiring a gap in every charged superselection sector is EXACT: JW's Hilbert space is the one the gauge-invariant fields generate. A theorem for some groups but not all is credited per group as MS2. Not a denial.
- MS4(G). Genuine and entailed: the Clay statement for one G. Closing SU(2) solves that instance and is not Done. The S4 note matches skeleton S4: a Ward-normalized stress tensor, a leading trace coefficient, a degree-truncation OPE, and no identification of all-orders perturbation theory; high field dimension is not high loop order; the neutral trace coefficient is not all of (S); the two replayed Sussman–Alpoge headlines are scalar (S15). "No row on file warrants MS4 or MS5" matches S4's state OPEN. Finite-order (S) is deferred, not an adverse verdict, and the proved orders are credited at scope.
- MS5(G). Genuine and entailed: (E), (F), (S), gap not required. A theory may be identified before its gap is known. Partials are scope credit.
- MS6(G). Genuine credit for what JW call a major breakthrough (item 17). A solution on R^4 need not pass through it. The contract does not define the construction past JW's words. The flat-torus example, with the cutoff removed, the fields of (F), reflection positivity, torus symmetries, a justified identification and (S), is sufficient for the label. A result that meets only the weaker reading is credited at scope, not parked, and the label waits. A Hamiltonian construction without a time-reflection isometry is credited at scope. Nothing that JW would call that breakthrough is denied recognition; only the MS6 label is deferred in the disputed band. Not a false rejection.
- Other credit (a)–(d). These are what keep partials from falling out of the test. (a) is rule 13(d) progress. (b) is any proved statement at its scope, with or without a consumer, including a conditional theorem. (c) is a gap uniform in the volume for finite-volume approximations, which JW say may matter (item 17), credited before any continuum limit. (d) is a falsifier at the claim it meets, and rule 12(g) applies if it is used to steer or to close. A result that meets none of MS1–MS6 and none of (a)–(d) is recorded and deferred, and a deferral does not deny recognition at the proved scope.

Valid partials excluded from every milestone label: a cutoff estimate, a fixed-spacing infinite-volume gap, a bare-coupling bound, a piece of (S), a 3d result, a compact-space result short of the MS6 label, a sector gap with incomplete axioms. Each of these is inside (a)–(d) or the deferral sentence. None is denied recognition. No valid partial result is excluded from all credit.

## 4. Does not count (0.3), against rule 13(d)

Rule 13(d), from FINISH.md line 70, word for word:

"(d) no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one;"

The contract's quotation at its (a) matches that sentence, including the semicolon.

- (a) none found. The progress bar is the quoted sentence, applied whatever the row is called and however many hypotheses it has. An equivalent restatement is not progress. A wrapper, whose conclusion is already on record from a proper part of its hypotheses, is not progress. The extra words "earns no credit" hit that redundant implication only. The same bullet says each proved statement in the work keeps its own scope, and 0.2 says a genuine implication is credited as a conditional theorem. A new estimate inside the work is therefore not stripped. A replacement that is easier in practice but not shown strictly weaker is denied the name "progress" and keeps scope credit. That is the owner's sentence, not a further cut. A strictly weaker proved input is still progress, so the wrapper wording does not swallow a real reduction: a reduction whose only hypothesis is the new input is not a wrapper.
- (b) none found. The clause denies a false report of a bare-coupling bound as a crossover, an effective-action endpoint, or a step to a clause it does not reach. The bound itself is credited at its scope. If it proves the yardstick inequality on a larger range for the same data, it moves the strong endpoint (rule 13(f) and 0.3(g)). If it refutes a claimed obstruction at a newly covered coupling, it is a falsifier. The 2026-12-05 retarget to effective actions allocates runs and is marked as not this test, so it cannot deny a proved bare bound. Rows 2194 and 2197 are the effective-action theorem and the check that says it holds, with the handover open; they are not used here to erase a bare bound.
- (c) none found. The clause denies reporting a cutoff, volume, coupling, or family estimate as (G), as a milestone it does not meet, or as the theory on R^4, when the transfer is missing. The estimate is credited, with the missing transfer stated. The examples named as credited are a mesh-uniform Ward identity for one field on one fixed torus, and a positive infinite-volume gap at fixed spacing. A cutoff-removed torus construction is sent to MS6 or 0.2(b), not denied.
- (d) none found. A sector gap is not (G) unless a proved transfer carries it to the Hilbert space of (E). Cyclicity, density, or an intertwiner counts. The sector result is MS1 when it meets MS1, and otherwise scope credit. The construction that defines the space as that closed span is such a transfer; the clause does not demand a second theorem beyond the proof that the sector is the space.
- (e) none found. Another dimension, the N = ∞ limit, extra fields, or a modified action is not a four-dimensional pure Yang–Mills result without a proved transfer. With the transfer, it is judged at its scope. JW's large-N remark (p. 12) is a possible starting point, not a theorem; the contract counts it only with controlled finite-N errors. A result for any compact simple group of finite rank is outside this clause. A lattice regularization is (c), not (e). The result is recorded for its own content and can be a falsifier. Rows 2194, 2197 and 2340, read here, support the sentence that the effective-action class is proved and the handover is open: row 2194 states the class, row 2197's verdict is HOLDS with the crossover caveat, row 2340 records that class and leaves the handover open.
- (f) none found. The list matches GOAL.md line 16: Monte Carlo, floating point without checked bounds, fits and extrapolations are not proof steps. Interval arithmetic and kernel-checked certificates are outside the clause (proof standard (ii)). Numerics may guide or search for a counterexample. A counterexample the chain consumes must be checkable by hand or by an exact kernel computation (GOAL line 20). Used to steer or to close, it also needs rule 12(g). An exact hand argument is not on this list.
- (g) none found. Reporting a milestone, including MS4 for some but not all G, as the solution of the Clay problem is a misreport (item 1). A truthful report that one named group is solved is not a misreport. A proof for an arbitrary compact simple G is Done once the quantifier is discharged. A band endpoint moves only when the endpoint inequality is proved on a larger range for the same data. A change of class, including the effective-action class, is credited at scope and does not by itself move the numerical bare endpoint. That matches the yardstick's separation of the bare number from the effective-action class (FINISH line 73; row 2340).

## 5. Proof standard against GOAL.md lines 10–20 and FINISH rules 12 and 13

The standard is not stronger than those owner rules, and it is not used as a requirement beyond what the problem needs for Done (Clay).

- (i) matches GOAL line 14 and line 19: a written argument a person can check and that could be formalized in Lean, or a formal computation; constants explicit or by an existence argument, in a written order; quantifiers written out; "standard" or "similar" is not a step. It applies to load-bearing steps. It does not require a Lean script for a hand argument.
- (ii) matches GOAL lines 15–17 and rule 13(e). Exact kernel-checked arithmetic or interval arithmetic, or a certificate the kernel checks. The trusted base is stated and is not a substitute for exactness. Arithmetic does not certify physical hypotheses. Until the kernel check exists, the step is a gap, not a rejected theorem.
- (iii) matches rule 2 and GOAL line 19, split by design. A published theorem may be used at once, unchecked, credited by name. It is closed only after a re-derivation in `library/` and a cross-provider check. A kernel rebuild of the exact theorem used is one such re-derivation; a hand re-derivation is not excluded. A bare citation, an external replay, or a replay that drops declarations the chain needs does not close the step. For Done (Clay) a citation with hypotheses verified is enough. The rebuild is lane policy for Done (lane) only. JW prescribe no kernel and no provider review (the problem asks for a mathematical proof). The contract says this, and Done (lane) does not reject a step that has not yet met the standard.
- (iv) matches rule 12(a), 12(b), 12(c) and 12(g). Checks on what the next step builds on, on a band-endpoint move, on an outward post, and on an obstruction that is acted on. Middle reductions may run ahead. One consolidated check before ledger entry or an outward declaration. No separate check of every intermediate step. Internal recognition, once the checks the steps need have run, is not a new consolidated check and is not a ledger move. Posting also follows "What finishing means" item 4, which is the owner's posting rule. Rule 13(a), 13(b), 13(c) and 13(g) are not imported as conditions on a solution.

No requirement in the proof standard exceeds GOAL lines 10–20 or FINISH rules 12 and 13. The excess over JW is the lane's closure rule, it is labelled as the owner's addition, and it does not decide Done (Clay) or reject mathematics.

## Tasks 1–5, before any earlier check

No clause in section 0, read against Jaffe–Witten, GOAL.md lines 10–20, and FINISH rules 12–14, is TOO STRONG, TOO WEAK, or AMBIGUOUS in a way that would reject a valid solution or accept a non-solution. The first clause that fails is none.

Residual ambiguities that do not fail a clause: JW do not define "compact simple" (pinned by the contract and by FINISH row 2371); JW name no perturbative order (the all-orders reading is the textbook series, and a finite order is deferred, not rejected); the MS6 label in the band between the two historical readings waits for the owner while the result stays credited; MS2's simple vacuum is [45]'s translation-unique form as the contract describes it, and Done does not rest on the milestone label.

Task 6 was started only after the section above was written.

## 6. Earlier checks, the owner decision, and the repair table

Read after tasks 1–5: `library/cmtev-contract-r2-check-astra.md` (row 2369), `library/cmtev-contract-r2-check-grok.md` (row 2370), `library/cmtev-owner-decisions-neon-od5.md` (row 2371), and `cmtev-contract-r3.md` lines 223–278. CITED. Their PDF hash matches the file fetched here. That match was noticed only after the fetch.

Row 2369 fails r2. First failure: the term "Construction of G Yang-Mills". Arm (i) is TOO WEAK (flat continuum limit of a gauge-invariant action with the leading bare-coupling law, curvatures forced to zero). Arm (ii) is TOO STRONG (a non-lattice sector or torus result is blocked). The wrapper reading of 0.3(a) and a density-only transfer in 0.3(d) are further failures. Row 2370 fails r2. First failure: (F)'s "no classification" bullet, on the reading that accepts Yang–Mills tensored with a decoupled free massive scalar. Later failures: (S) left undecided by "does not decide"; proof standard (iii) closed by "or kernel-replayed"; the MS1 route used S15's almost-sure witness for the excitation.

Owner decision, row 2371, applied as stated in OD5. Q1 (c): credit (S) only for full-scope agreement at every finite order, as an asymptotic series; reject a scope failure or a verified scheme-independent finite-order disagreement; defer a full-scope proof to a stated finite order, and do not let that deferral close Done; a completed (E)+(F)+(G) with only that (S) goes to the owner. Q2 (a): compact, connected, simple Lie algebra, central quotients included.

Each failure, and whether r3's section 0 fixes it:

- 2369 first failure, the construction term. Fixed. The term is gone. The Scope statement is the replacement text from 2369, including the last sentence that gauge invariance and a leading bare-coupling law establish only those two properties. Partials are credited on their domain. ARGUED: the flat-limit example does kill the old arm (i). This check did not rewrite that example as its own proof.
- 2369, non-triviality at milestones. Fixed. A milestone without (S) must state the interacting content it shows. The Wick-square warning is in the term.
- 2369, consumer. Fixed. The projection is excluded, and credit does not depend on a consumer.
- 2369, strictly weaker, falsifier, deferral, sector, phase, transfer. Fixed in the terms, in the words 2369 asked for.
- 2369 and 2370 on the cone. Fixed. Equivalent given U; stronger for energy positivity alone; no solution lost. This matches the independent reading in section 1.
- 2369, (F) individual assignment and filtration-as-axiom. Fixed by (F2) and (F3).
- 2370 first failure, extra dynamical field. Fixed by (F1), with the decoupled-scalar example written out, and by (F4), which keeps the "not required" sentence 2370 asked for. The auxiliary-variable note blocks the false rejection of a regulator. It is marked OPEN. The tensor-product hole is closed without it.
- 2370, (S) undecided; 2369, proved pieces must still count. Fixed by the owner's three-valued rule, as OD5 states it, plus scope credit for a proved piece. r3 adds "no stress tensor" to the scope failures. That is JW's list, not a new bar.
- 2369, (L) on partial credit; presentations; MS3's name; MS1 as a gate; MS2's dynamics; the false simple-vacuum inference; MS3, MS4, MS5 qualifications. Fixed in the clauses named in repair rows 14–23. The simple-vacuum counterexample tests the old two-premise inference only. Removing that inference is right. Done still follows [45], and MS2 is not a gate.
- 2369, MS6 as a universal compact-space test; 2370, a torus result without the fields and the short-distance behaviour. Fixed as credit. The label in the disputed band waits, the result is credited, and the route is not parked. That is the right treatment of two readings of one JW phrase.
- 2369, wrapper accepted as progress; the rule 13(d) quote. Fixed. The full sentence, including the words before the colon, is quoted. A wrapper is not progress. A new estimate in the same work keeps its scope. CHECKED against FINISH line 70.
- 2369, default deferral, volume-uniform gap, falsifier check, October and Sussman–Alpoge route notes, 0.3(b)(c)(d)(f)(g). Fixed in 0.2(b)–(d) and 0.3, including the torus Ward identity, the fixed-spacing gap, the intertwiner, and the bare bound. Where 2370 had rated the old (b), (c) and (d) EXACT, the repair follows 2369. That is the right choice: those EXACT ratings would have denied credit to valid partials.
- 2370, proof standard (iii). Fixed. Closure needs a re-derivation in `library/` and a check. A kernel rebuild counts only when it is that re-derivation. An external replay does not close the step. Done (Clay) may still cite.
- 2369, proof standard (iv) as a fresh internal gate. Fixed. The consolidated check is required before the ledger or an outward use. Internal recognition needs no new check.
- 2370, MS1 route. Fixed. The excitation is the same-S strict positivity in `Stage0.lean` 318–319, not S15's almost-sure conjunct. The gap and the witnesses sit under one existential in `SeedConsumer.lean` 133–138. MS1 itself requires the gap and a nonzero excitation on one sector. The factorization step is labelled ARGUED. The route does not award MS1. S1b stays open.
- OD1 and OD2. Fixed. The (S) rule and the group term match the decision. The finite-order case is deferred, not rejected, and does not close Done.

Repair row 45 does not fix 2369's open items 6–8 inside section 0. It carries them to OPEN item 7. That item is accurate: skeleton §2 (lines 114–121) still writes Done with one admissible limit and closed route lists, S11's input cell is only S1c, and GOAL.md line 24 still names section 0 of the skeleton. Those files are not this test. Using them as this test would put back a mandatory limit and the old exclusions. The repair is right not to claim they were edited. "Resolution: None" means no edit inside section 0, not that the two documents now agree.

Disagreements that do not reopen a clause:

- With 2370's EXACT ratings of r2's construction term and of 0.3(b), (c) and (d). The repair is right to follow 2369.
- With treating 2370's "(S) does not decide" as still open. The owner pinned the closing target, and a finite-order manuscript is recorded rather than rejected.
- With reading repair row 45 as a completed reconciliation. It is an open bookkeeping gap outside section 0.
- The A65 and G66 line numbers carried into r3 were not re-checked here. Nothing in the verdict depends on them.
- No Yang–Mills existence or mass-gap statement was proved. The SA and October entrances remain open. That is the state of the skeleton, not a defect in the test.

## Verdicts

Terms, Scope statement, (E), (F) including (F1)–(F4), (S), (G), (L), Done (Clay), Done (lane), the proof standard, MS1–MS6, other credit (a)–(d), and 0.3(a)–(g): no clause is TOO STRONG, TOO WEAK, or AMBIGUOUS in a way that rejects a valid solution or accepts a non-solution. First failing clause: none.

RESULT: section 0 of library/cmtev-contract-r3.md passes as a completion test at this bar. Nothing in the Yang–Mills problem was proved. No clause failed. The failures named by rows 2369 and 2370 are fixed in section 0, including both first failures. The first unproved step of the problem is untouched: the entrances S1a, S1b, S1c and S1f are open. Outside this test, GOAL.md line 24 and skeleton §2 still state the older contract; they are not section 0 of r3.


