Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-09, FINISH row 2384; copied unchanged from ~/ym4d-lead/r5check-grok/check.md (home paths masked); not an audit.

Grok 4.7, effort as launched (unspecified in the session prompt), commit 2c9a3fcaf537ca682824b805cc309c74a87b6490, not an audit.

Tasks 1–5 below were written before the r4 checks, the owner-decision file, and r5’s diff summary were opened. The repair tables inside r5 were already in the read that took section 0 (the file is continuous); they were not used as the verdict.

## Sources for tasks 1–5

CHECKED. Official PDF fetched read-only from the page the Clay site links, `https://www.claymath.org/millennium/yang-mills-the-maths-gap/` → `https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf`, into `dl/yangmills.pdf`. Size 195976 bytes. SHA-256 `3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09`. 14 pages. Producer MiKTeX pdfTeX, creation date 2006-08-04. Byte-identical to the copy the contract names. Text extracted with pypdf 6.11.0 to `dl/jw-pypdf.txt` (726 lines). Citations “JW p. N” are printed pages.

CHECKED. FINISH.md lines 69–71 are rules 12–14. Rule 13 (d), verbatim: “no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one;”. Rule 14 (a)–(d) read in full. GOAL.md lines 1–20 read in full.

CITED, read here. October class: FINISH row 2062 (line 2147) and `library/gap-e2-read-luna.md` line 13. Sussman–Alpoge scope: that same reading record, lines 45–47, and skeleton S9, S15. Route statements checked against `library/cmtev-skeleton-r1.md` lines 89–121. The MS1 witness inequalities were read in `Stage0.lean` 177–185 and 298–329 and `SeedConsumer.lean` 130–138.

## 1. What a solution must establish, from Jaffe–Witten alone

1. Group. For every compact simple gauge group G. JW do not define the term (p. 6). The only reading that includes their own examples SU(2) and SU(3) is: compact and connected, Lie algebra simple. A result may depend on G. Quote: “for any compact simple gauge group G”.
2. Spacetime. The theory exists on R⁴. A compact four-manifold is an extension (p. 7) and a compact-space construction is a breakthrough, not the solution (pp. 7, 12). Quote: “exists on R⁴”.
3. Non-trivial pure theory. The quantum theory of classical Lagrangian (1), not a theory with further fields (pp. 2, 6–7). Quote: “whose classical Lagrangian has been given in (1)”.
4. Axioms, minimum. Properties at least as strong as Streater–Wightman [45] and Osterwalder–Schrader [35], both papers. Either side is enough because [35] is the equivalence (p. 5). Quote: “at least as strong as those cited in [45, 35]”.
5. Field content. Local operators in correspondence with the gauge-invariant local polynomials in the curvature and its covariant derivatives. A natural one-to-one map does not exist. The dimension filtration is what “one expects” (footnote 1), not a separate sentence of the problem. Quote: “in correspondence with the gauge-invariant local polynomials”.
6. Short distance. Correlations of those operators agree at short distances with asymptotic freedom and textbook perturbative renormalization, including a stress tensor and an OPE with the predicted local singularities. No order, scheme, or summability is named. Their own standard for a solved model is term-by-term agreement (p. 8). Quote: “agree at short distances with the predictions of asymptotic freedom”.
7. Mass gap, on the theory’s Hilbert space. HΩ = 0, spectrum of H in [0, ∞), no spectrum in (0, Δ) for some Δ > 0, and m = sup{such Δ} finite. Continuous spectrum is allowed. An isolated one-particle state is an extension (pp. 6–7). Quote: “H has no spectrum in the interval (0, Δ)”.
8. Existence may be non-constructive. One phase with a unique vacuum is a solution; distinct phases are distinct solutions (p. 10). Uniqueness of the phase is not required. Quote: “each characterized by its ground state or phase”.
9. Limits. An exact solution needs no limit (p. 7). A limit counts only when that limit object has the axioms and the gap. Weak compactness alone is excluded (footnote 2). Lattice spacing and volume are both named, in no order (p. 11). One subsequential limit is enough. Quote: “exclude weak-existence (compactness)”.
10. Not required. Confinement, chiral symmetry breaking, an upper gap, extra matter, an extension to every 4-manifold, a numerical value of Δ, one Δ for every group, convergence of the perturbation series.

## 2. Clause-by-clause comparison with 0.1 Done

Labels: EXACT, TOO STRONG, TOO WEAK, or AMBIGUOUS. A deferral that keeps scope credit is not counted as a rejection.

| Clause | Verdict |
|---|---|
| 0.0 Compact simple group | EXACT |
| 0.0 Theory, fields of (F), sector, full-field, limit that meets (L) | EXACT |
| 0.0 Phase, one phase | EXACT |
| 0.0 Scope statement | EXACT |
| 0.0 Non-trivial | EXACT |
| 0.0 Transfer, consumer | EXACT |
| 0.0 Reduction, strictly weaker, wrapper | EXACT |
| 0.0 Falsifier, credited at scope, progress, deferred | EXACT |
| 0.0 Band endpoints, cross-provider check, load-bearing step, state labels | EXACT |
| 0.1 Opening | EXACT |
| (E) Axioms, including the Euclidean route | EXACT |
| (F), (F1), (F2), (F3), (F4) | EXACT |
| (S) Short distance | EXACT |
| (G) Mass gap | EXACT |
| (L) Limits | EXACT |
| Done (Clay) | EXACT |
| Done (lane) | EXACT |

Group. The contract’s class is a compact connected Lie group with simple Lie algebra, SO(3) in, O(6) out. That is item 1. JW’s silence is recorded. A theorem for a wider class covers the class. CHECKED against the reading record, line 13: October’s `GaugeGroup` is a closed subgroup of a finite-dimensional unitary group, `IsSimple` is a nonzero bracket and no proper nonzero ideal, and connectedness is not imposed. Row 2062 states the same class as “every closed unitary matrix group with simple Lie algebra”. The contract’s three October sentences match those rows. They add no Clay obligation. Row 692’s looser phrase “every gauge group with a nonabelian simple Lie algebra” is not used as the class.

Phase. One common theory for the clauses that are named, existence allowed, including a common member of full-measure sets. Different null sets cannot be stacked: the member has to be common. A direct theory with a unique vacuum is its own phase. This matches item 8 and blocks the false acceptance in which (S) and (G) hold in different phases.

Scope statement. It tells how a result is described. An abstract lemma states its own domain. A Yang–Mills claim must justify the identification at the scope claimed. Existence may be non-constructive. At Done the full package is one vacuum theory per G. Gauge invariance plus a leading bare-coupling law establish only those two properties. No valid lemma is forced to wear a Yang–Mills label.

Non-trivial. At Done it is (F) with (F1), (S), and m < ∞. A free theory fails (S). A vacuum-only theory fails m < ∞. PROVED: if there is no spectrum in (0, ∞), every Δ > 0 is admissible, so m = ∞. A nonzero excitation, a field-type list, or a non-Gaussian composite is not called interaction by itself. PROVED as a model: the Wick square of a free massive scalar has a nonzero connected four-point function and is not Yang–Mills.

Consumer and transfer. Neither is a condition of credit. The “essentially” gloss is an inventory test, and use is read from the proof that is offered. Absence of another proof does not create dependence. That stops both the projection X ∧ O ⇒ O and a false rejection of an unconsumed lemma.

Reduction. B ∧ N ⇒ C replaces O inside an old B ∧ O ⇒ C. B may stay open. Rule 13 (d) is applied to the replacement of O by N in either presentation. C is not asserted while B is open. A proved discharge of O is credited at its scope. This is the owner’s necessary condition, and it does not deny the first branch once N is proved. Strict weakness needs a case where N holds and O fails; a missing proof of the converse leaves the comparison open. A new name is not a weakening.

Wrapper. The term classifies the statement. Credit is withheld only after the prior proof’s conclusion, premises, and state label are on the record. A first local verification of an unchecked result is credited as that verification.

Progress and deferred. “Progress” is not allowed to swallow rule 13 (c)’s direct lemmas. A deferral does not park a route, deny recognition at the proved scope, or stop a line. Using it to do any of those is a rule 14 (a) use and needs a test that has passed rule 14 (b).

(E). The list is the Wightman minimum: Hilbert space, continuous unitary representation of the cover of the proper orthochronous Poincaré group, forward cone, vacuum, tempered fields on a common dense invariant domain, covariance, spacelike commutativity, cyclicity. Where the list is shorter, [45] governs, so translation-uniqueness of the vacuum is not weakened to mere Poincaré-uniqueness. The cover is [45]’s convention. A representation of the Poincaré group pulls back along the covering map, so no Poincaré-covariant solution is lost. With the full representation, 0 ≤ H and the forward cone are equivalent, because a boost sends a spacelike momentum to negative energy. The cone is the stronger statement only if energy positivity is taken alone. The contract requires neither extra reading.

Euclidean route. Both OS papers, with the 1975 growth condition, are one sufficient route. Any other bound that restores tempered fields counts, so a legitimate growth estimate is not rejected for failing a name. Reflection positivity alone does not. Any other formulation counts if it entails [45]. A Wightman proof has no duty to build Euclidean contact terms. A mixture counts through one phase.

(F1). Lagrangian (1), no further field, interacting or decoupled. Yang–Mills tensored with a free massive scalar is a non-solution (item 3). Composites of the gauge field are polynomials of this clause. The editor’s note keeps regulators and auxiliary variables out of (F1) when they are absent from the theory obtained. Without that note the clause would be TOO STRONG against ghosts, Pauli–Villars fields, and a larger BRST space. With the note, and with Done’s permission to restrict to the physical subspace, it is EXACT.

(F2). The whole polynomial family, jointly, up to the basis changes renormalization allows. A lone scalar tower does not meet the correspondence (item 5). A pre-assigned polynomial-by-polynomial matching is not required. Generators and relations count.

(F3). Footnote 1’s filtration is an expectation. Making it a separate axiom would be stronger than the problem sentence. At Done, (S) still requires the predicted singularities, which fix dimensions. Same-dimension mixing is what “renormalization allows” in (F2).

(F4). No completeness theorem for every local operator. (F1) still bars a further dynamical field. JW do not ask for a classification theorem.

(S). Whole scope: every field of (F), joint correlations, the stress tensor, OPE coefficients and singularities. One coefficient does not meet (S). Convergence, Borel summability, and a named scheme are not required. The three values match JW’s silence on order and their term-by-term standard. All finite orders, as an asymptotic expansion, are what is credited as (S). A structural proof of every order counts. A scope failure rejects the claim of (S) and still credits the proved piece (0.2 (b)). A verified scheme-independent disagreement at a finite order is a falsifier of (S) for that theory. “Scheme-independent” means no justified change of scheme, normalization, or operator basis removes it, so a disagreement that has not been shown to survive every such change does not reject. Finite-order agreement over the whole scope is deferred, recorded with its order, and sent to the owner with (E), (F), and (G). It is not rejected and it does not close Done. That is the right treatment of an unspecified order: it neither accepts a truncation as the problem nor rejects a proof Clay might later count.

(G). H is the generator of time translations on the cyclic subspace of the fields of (F). Gap (0, Δ), m = sup, m < ∞. The threshold may be continuous. No isolated eigenvalue, no numerical Δ, no Δ common to every group. This is item 7.

PROVED, the dense-form warning in the MS2 paragraph, because (G)’s “no spectrum” must not be weakened. On L²(0, ∞), the self-adjoint extension of −d²/dx² with f′(0) = α f(0), α < 0, has eigenvalue −α² < 0, while on the norm-dense subspace C_c^∞(0, ∞) the quadratic form is ∫|f′|² ≥ 0. Shift by Δ > α²: the form on that dense set is at least Δ, and the spectrum still meets (0, Δ). So a form bound for the unbounded operator on a merely norm-dense set does not pass by itself. A bound on the bounded operator e^{−τH}, vanishing of the spectral projection on a total set, or a form bound on a form core, does pass. The contract says “by itself” and lists those sufficient routes. No valid gap proof is rejected.

(L). Footnote 2. One subsequential, iterated, or joint limit. No uniqueness, no prescribed order, no effectivity. Cutoff gaps neither prove nor refute the limit gap. A direct construction needs no limit. Requiring a limit would be strictly stronger than items 8 and 9.

Done (Clay). One phase, all of (E), (F) with (F1), (S), and (G), for every such G. A unitary equivalence is one sufficient link, not the only one. A property-specific transfer counts when the same witness carries every clause, including m < ∞ after a restriction. A milestone label is not a clause.

Done (lane). The proof standard is additional to JW and does not reject a step that has not met it. The step keeps its state label.

## 3. Milestones

None of MS1–MS6 is a gate. Routes are sufficient, not exhaustive. A solution may use none of them.

A finished solution entails MS1 (G), MS2 (G), MS4 (G), and MS5 (G) for each G, hence MS3. The full family is a sub-family of itself, the cyclic space is invariant under time translations, and m < ∞ supplies the excitation, so MS1 does not demand a proper subspace. MS6 is a compact-space breakthrough JW separate from the problem. A solution on R⁴ need not pass through it. The preamble says so. That is the right status, not a fake stage.

| Item | Genuine step a solution passes through? | Valid partial result lost? |
|---|---|---|
| MS1 (G) | Entailed. Sector gap, not (G). | No. A sector whose axioms are only partly proved is credited at scope under 0.2 (b). |
| MS2 (G) | Entailed. Full problem without (S), dynamics included. | No. Partial identification is MS1 or 0.2 (b). |
| MS3 | Entailed. One theory per G, no common constants. | No. A subcollection is MS2 per group. |
| MS4 (G) | Entailed. Clay for one G. | No. Finite-order (S) is deferred and its orders are credited at scope. |
| MS5 (G) | Entailed. (E), (F), (S), gap not required. | No. Partial existence is 0.2 (b). |
| MS6 (G) | Not entailed, and not claimed to be. JW’s compact-space breakthrough. | No. The label can wait. Scope credit is kept. The route is not parked. |
| 0.2 (a)–(d) | Credit, not stages. | A proved statement, a conditional theorem, a uniform finite-volume gap, and a falsifier each have a place. |

MS6’s two readings of “detailed” (p. 7) and “complete” (p. 12) are both JW’s words. The contract quotes both, gives a sufficient example that meets the stronger reading, and withholds only the label from the weaker reading. That does not deny the result.

Route notes against the skeleton, only where r5 uses them. CHECKED.

- MS1 = S1b + S9, conditional on S1b. Skeleton S9 is the kernel theorem `su2_fixed_observable_gap_of_seed`, FAITHFUL in row 2348, scope the selected scalar hierarchy. The same existential contains `FixedObservableWitnesses` and `HasMassGap (centredOf S)` and `HasUniqueVacuum (centredOf S)`. The witness requires `0 < S 2` and `0 < S 4` (`Stage0.lean` 318–319), and `HasCumulants (centredOf S) S` ties that positivity to the gapped functional. The almost-sure non-Gaussian conjunct is a separate conjunct (line 329). S15’s almost-sure component fact is not used as the excitation. S1e’s two crossovers are open. S1d is not identified with S1b. State OPEN at S1b. The note does not say the route is closed, and it does not say the almost-sure witness is enough.
- MS2 routes match S1a+S10 (P2, P3, S6 cited, S7 or a hand proof does not supply S1a), S3 (a) and S3 (b) both open, equal leading slopes insufficient (skeleton S3), S1c+S11 on the neutral component’s own fields with identification to the selected phase not required (S11), and S1f’s semigroup bound as a written spectral conversion with the Yang–Mills estimate open (S1f). The full-space paragraph agrees with S1f: a bound on e^{−τH} on a norm-dense subspace of the vacuum complement extends by continuity. It correctly refuses the unbounded form bound that does not pass.
- MS3 matches §2: SU(2) by an MS2 route, other groups by S2+S5+S6, S8 an alternative for quotients. S5’s finite propagation and its October transport have different states in the skeleton. Descent keeps a lower bound on a reducing cyclic space and does not identify unrestricted quotient pressures (S8). No Clay duty to gap every charged superselection sector: the problem’s fields are gauge-invariant.
- MS4’s note matches S4. Degree truncation is not loop order. The neutral trace coefficient is not all of (S). The two replayed Sussman–Alpoge headlines are scalar (S15). No row warrants calling MS4 or MS5 done.

No valid partial result is excluded from the whole of 0.2. A result outside MS1–MS6 is credited under (a)–(d) or recorded and deferred without being rejected.

## 4. Does not count, against rule 13 (d)

The quotation in 0.3 (a) matches FINISH line 70 word for word, including the opening prohibition. CHECKED.

| Clause | Honest progress it would wrongly deny |
|---|---|
| (a) | None found. An unproved restatement and a wrapper are not progress, which is the rule. Once the new input is proved, the first branch holds even if it is not strictly weaker. A direct in-band lemma is not denied. A first local verification is credited. The implication stays credited at its scope while its premises are open. The case the clause still refuses, an easier unproved replacement not shown strictly weaker, is the owner’s rule. |
| (b) | None found. The exclusion is an unsupported claim of reach. The bound is credited, including a bound that discharges one hypothesis of a conditional theorem. A proved extension of the yardstick inequality on the same data moves the endpoint. The 2026-12-05 retarget, row 2194, allocates runs and is not this test. |
| (c) | None found. The exclusion is a missing transfer reported as (G), as a milestone, or as the theory on R⁴. The estimate is credited at its scope. The named examples, one renormalized field on one torus and a fixed-spacing infinite-volume gap, stay credited. A cutoff-removed torus construction is MS6 or 0.2 (b), not this clause. |
| (d) | None found. A sector gap is not (G) unless a proved transfer carries it to the whole space of (E). Any such transfer counts. The sector result is MS1 when it meets MS1, and otherwise 0.2 (b). |
| (e) | None found. Another dimension, the N = ∞ limit, extra fields, and a modified action are not four-dimensional pure Yang–Mills without a proved transfer. With the transfer, the transferred statement is judged at its scope. Four-dimensional pure Yang–Mills for any compact simple group stays outside the clause. A large-N result keeps its own credit. JW p. 12 allow large N only as a starting point for large finite N, which is what the transfer sentence requires. |
| (f) | None found. This is GOAL line 16. Kernel-checked interval arithmetic and kernel-checked certificates are outside the clause. A consumed counterexample still has to be hand-checkable or kernel-exact. |
| (g) | None found. Calling one group, or MS4 for some groups, the solution of the whole problem is a misreport. A truthful one-group report is not. An arbitrary-G proof is Done when the quantifier is discharged. An endpoint moves only when the endpoint inequality is proved on a larger range for the same data. A class change by itself does not move it. A new-class theorem that proves the old inequality on the original data does. A checked counterexample can withdraw an entry. |

## 5. Proof standard

Compared with GOAL.md lines 10–20 and FINISH rules 2, 12, and 13 (e). JW require a mathematical proof and name no kernel, rebuild, or provider.

(i) EXACT. Load-bearing steps are GOAL’s written argument or formal computation. Constants, quantifiers, and the ban on “standard” or “similar” are GOAL line 19. “Load-bearing” is “a step a credited conclusion uses”, so the restriction does not drop a step the conclusion needs.

(ii) EXACT. GOAL lines 15 and 17, plus rule 13 (e)’s demand that the note name the statement the kernel checked. “Trusted base necessary, not sufficient” blocks a compiled numerical evaluator that is not exact. An arithmetic check does not certify physical hypotheses. Neither sentence rejects a proof GOAL would accept.

(iii) EXACT. Rule 2 and GOAL line 19, applied to published steps. Done (Clay) may cite a published theorem whose hypotheses have been verified. Done (lane) closes it only after a `library/` re-derivation and a cross-provider check. An original proof checked under (iv) is not re-derived a second time. A bare citation, an external replay receipt, or a replay that omits the declarations the chain uses does not close the step. That is rule 2, not a new bar.

(iv) EXACT. Rule 12 (a), (b), (c), and (g). Middle reductions may run ahead. One consolidated check precedes an endpoint move in the ledger and an outward declaration. A separate check of every intermediate step is not required. An internal recognition, once the checks those steps need have run, is not a third trigger. Rule 12 (e) and (f), the GUIDE row and the obstruction budget, are not imported as conditions on a solution. Importing them would be stronger than the problem and would reject mathematics the owner’s check rule does not reject.

The standard “decides when the lane records a step as closed. It never rejects mathematics.” A step short of the standard keeps its label. That is the owner’s addition, kept on the lane side of Done.

No requirement in (i)–(iv) is stronger than GOAL lines 1–20 or FINISH rules 12–13. The sentence that posted work also follows “What finishing means” item 4 cites a rule already in FINISH. It governs posting, not what mathematics counts.

## Tasks 1–5, before the earlier checks

No clause in Terms, the Scope statement, Done, the milestones, the does-not-count list, or the proof standard is TOO STRONG, TOO WEAK, or AMBIGUOUS in a way that would reject a valid solution or valid progress, or accept a non-solution. First failing clause at this stage: none.

## 6. Earlier checks, the owner file, and the repair

Read only after sections 1–5. CHECKED by reading each file in full.

- `library/cmtev-contract-r4-check-astra.md`, 160 lines, gpt-6.2-astra, row 2380. Line 160: “RESULT: FAIL.” Same PDF size and SHA-256 as this check.
- `library/cmtev-contract-r4-check-grok.md`, 188 lines, grok-4.7, row 2381. Line 188: section 0 of r4 passes, first failing clause none. Same PDF. Line 5 says the session prompt named no effort tier. r5 OPEN 1 records that FINISH line 2473 gives the launch flag xhigh.
- `library/cmtev-owner-decisions-neon-od5.md`, 36 lines. Title: “Owner Decision Recommendations.” Last line: “RECOMMENDATION: Q1 (c); Q2 (a).”
- r5’s row-2382 repair table, lines 328–353, and section B, lines 359–412.

The files decide the verdicts. FINISH rows 2380–2381 and the row 2382 brief quote them the other way round. r5 follows the files (OPEN 1). This check does the same.

### Owner file

Q1 (c) is the three-valued (S) rule section 2 already called EXACT: credit only full-scope agreement at every finite order, as an asymptotic expansion; reject a scope failure or a verified scheme-independent disagreement at a finite order; defer full-scope agreement through a stated order, recorded with that order, and never close Done on the deferral. Q2 (a) is the group class section 2 already called EXACT: compact connected Lie group with simple Lie algebra, SO(3) in, O(6) out, October’s wider predicate kept off the Done quantifier, restriction through a faithful finite-dimensional unitary realization. Astra’s line 111 records the same two dispositions and says neither is a necessity derived from Jaffe–Witten alone. This check agrees. The contract cites them as the owner decision in row 2371. CITED from grok’s r4 check, line 179: that ledger line says the answer was applied as the owner’s decision. This pass did not re-extract the cell. The title of the decision file is a recommendation. The clauses in force are the ones already rated.

### Astra’s four failures of r4

Each is fixed in the operative r5 sentence. Each of those sentences was rated EXACT in sections 2–4 before these files were opened.

1. R38, October attribution. Astra’s first failing clause (line 154). The Clay class passes. The phrase “closed matrix groups,” read in the general linear group, credits the October result with SL(2, ℝ): simple Lie algebra, closed by the determinant condition, and not compact. FINISH row 2062 says closed unitary matrix groups. Astra’s corrected text is at line 156. r5 R38 states closed subgroups of U(m), for finite m, with nonabelian simple Lie algebra, no connectedness, O(6) inside the October statement, and coverage of the contract class by restriction through a faithful finite-dimensional unitary realization. The larger domain adds no Clay obligation. FIXED. SL(2, ℝ) is no longer attributed. The Clay class sentences are the ones r4 already had.

2. R49, the reduction. Astra lines 30, 86 and 131. AMBIGUOUS, with a false-rejection reading. From an old B ∧ O ⇒ C, a proved replacement of O is denied progress if the open retained B is bundled into the new input, because the bundle is unproved and equivalent to the old bundle. The curried presentation N ⇒ (B ⇒ C) meets the first limb of rule 13 (d). Astra PROVED that the two presentations have the same mathematical content. r5 R49 states B ∧ N ⇒ C as the replacement of O inside B ∧ O ⇒ C, lists B and allows it to stay open, puts every newly introduced unproved assumption in N, applies rule 13 (d) to the replacement of O by N in either presentation, credits a demonstrated discharge at its scope, and does not assert C while a part of B is open. FIXED. It matches Astra’s corrected text at line 131. Rule 13 (d) itself still does not define “new input” while retained premises stay open. r5 OPEN 4 leaves that intent to the owner. The contract now names O and N, so the choice of presentation no longer decides the credit.

3. R137, the dense-domain sentence. Astra lines 59, 65 and 131. EXACT at the bounded-semigroup sentence. AMBIGUOUS at “a spectral bound that extends to a dense domain,” which can be read as a lower quadratic-form bound for the unbounded H on a merely norm-dense test domain. Astra PROVED an operator example: ℂΩ ⊕ L²(ℝ), H zero on Ω and the free Laplacian on L²(ℝ), smooth compactly supported functions avoiding the integers, form bound at least the squared norm, spectrum reaching arbitrarily small positive energies. This check PROVED a different example in section 2, before this file was opened: the negative-boundary Laplacian on (0, ∞). r5 names the three bounds that pass to the whole space (a bound on the bounded operator exp(−τH) on a dense subspace of the vacuum complement; vanishing of the spectral projection for (0, Δ) on a total set; a lower form bound that extends to the full form domain, as on a form core) and states that a lower form bound of the unbounded H on a merely norm-dense subspace does not pass by itself. A comparison that controls the complement remains sufficient. FIXED. The sentence does not reject a valid gap proof.

4. R160, credit under 0.2 (b). Astra lines 72, 90, 131 and 133. AMBIGUOUS, with a false-rejection reading. Read as a closed list of statements about Yang–Mills or carried to it by a proved transfer, the sentence defers a proved auxiliary lemma on its own class. Astra PROVED, in writing, a Doeblin estimate for a Markov kernel: if K(x, ·) dominates ε μ, then the mean-zero L² norm of K contracts by 1 − ε. The estimate stands on that operator class. An open application to a Wilson kernel earns no physical gap from it. r5 credits a statement on another object on the class on which it is proved, states the Yang–Mills application separately with its open hypotheses, and makes a proved transfer the condition for crediting the transferred assertion. FIXED. It matches Astra’s corrected text at line 131. The credit is scope credit. It is not a crux-row progress entry and it does not move an endpoint.

Astra’s other notes are not remaining failures of an operative clause.

- R104. The common-witness example still needs a positive excitation after restriction. Done already requires (G), including m < ∞, for that one theory, and R137 keeps the excitation sentence. Astra records this as a note (repair item 12).
- GOAL.md line 24, skeleton §2, S4 and S11 stay unreconciled and outside the edit. Skeleton S6, line 100, still says “closed matrix group.” r5 OPEN 6 names them. They do not change a clause of section 0. Skeleton §2 still writes one admissible limit and closed route lists. Section 0 does not.
- The residual-risk rows in r4 did not record the four findings. r5 records them at R200, R205, R218, R221 and R222. Those rows change no clause. Section 0.4 is the editor’s commentary.
- Both r4 checks agree that a finished solution entails MS1 and that MS6 need not occur. This check agrees. The MS6 label stays unresolved. Scope credit is kept and the route is not parked.
- Astra’s Lean notation (lines 135–148) was not added. r5 OPEN 11 says so. It writes quantifiers. It is not a finite computation this check had to replay. No Lean job was run.
- The two Astra checks are one provider. Recorded. It is not a defect in a clause.

### Where this check disagrees with the r4 pass

Grok’s r4 check, line 188, found no failing clause in r4. On the four sentences Astra faulted, this check agrees with Astra’s readings of r4 and disagrees with the pass.

- Line 44 calls the reduction EXACT against rule 13 (d). The bundled reading of r4’s R49 denies a proved replacement of one input while a retained premise stays open. r5 removes that denial.
- Line 37 calls the group clause EXACT and does not flag “closed matrix groups.” The Clay class in that sentence is exact. The October attribution, read in the general linear group, is not. r5 replaces the attribution.
- Line 103 says the full-space gap may be proved by totality, a comparison, or a separate estimate, and line 162 calls r4’s R137 EXACT. Those three routes are sound. The phrase “a spectral bound that extends to a dense domain” also admits the bare form bound, which both operator examples refute. r5 excludes that inference and keeps the three routes.
- Line 109 reads 0.2 (b) as crediting any proved statement about this theory or its approximations. That reading is available. The closed-list reading is also available, and it defers the auxiliary lemma. r5 states the first reading.

The other 302 of the 317 lines R10–R326 are byte-identical (section B). On those lines this check agrees with the pass: they do not fail. The pass is not evidence that the four r4 readings were safe. The last column of the row 2382 table is the editor’s reasoning about that pass. r5 OPEN 13 says so. It is not a verdict from the r4 grok check. The four repairs adopt Astra’s corrected texts. Sections 2–4 of this note already called the resulting sentences exact.

CHECKED, the diff. Fifteen lines change: bookkeeping R10, R12, R14, R32, R192, R196; clauses R38, R49, R137, R160; residual rows R200, R205, R218, R221, R222. R326, r4’s OPEN line, is unchanged.

## First failing clause

None. Corrected text: none.

RESULT: Section 0 of library/cmtev-contract-r5.md passes as a completion test at this bar. First failing clause: none. Astra’s four failures of r4 are fixed in R38, R49, R137 and R160. This check disagrees with grok’s r4 pass on those four readings of r4 and agrees that the 302 unchanged lines do not fail. PROVED in writing, before the earlier checks were opened: a lower quadratic-form bound for unbounded H on a merely norm-dense set can coexist with spectrum in (0, Δ); a vacuum-only theory has m = ∞; the Wick square of a free massive scalar is not Yang–Mills. CHECKED: the official PDF (195976 bytes, SHA-256 3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09), rule 13 (d) word for word, the r5 diff, and both r4 RESULT lines. Nothing of the Yang–Mills existence and mass gap problem was proved. The first unproved step of that problem is unchanged: entrances S1a, S1b and S1c, and the Yang–Mills bound of S1f, remain open. The row 2344 kernel theorem was read and was not replayed. No Lean job was run.

