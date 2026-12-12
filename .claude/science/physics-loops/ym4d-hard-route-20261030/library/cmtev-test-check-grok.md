Provenance (lead): grok-4.7 xhigh, laptop, grok CLI 1.0.77, read the lane at 3b8e9eeae, 2026-12-09; FINISH row 2366; file copied unchanged from ~/ym4d-lead/grok-testcheck/check.md (home paths masked); not an audit.

# Check of cmtev-skeleton-r1.md section 0 (FINISH row 2366)

Provenance: Grok 4.7, highest bar, commit c745c276eb2d00d96c7d8faeaf06dbc58b734b16 (lead-wmix), not an audit.

Scope: section 0 (0.1 Done, 0.2 MS1–MS3, 0.3 does not count) of library/cmtev-skeleton-r1.md as GOAL.md "Target contract" adopts it, plus the Feeds and State claims that section 0 relies on for MS1–MS3 only. Earlier checks unread until tasks 1–5 are written. Committee folders unread.

Labels used below: PROVED, CHECKED, ARGUED, GUESSED, CITED.

The repair record inside `library/cmtev-skeleton-r1.md` names earlier verdicts. Those labels were not used as reasons below. `library/cmtev-skeleton-check.md` and `library/cmtev-skeleton-recheck.md` were not opened while tasks 1–5 were written.

## Sources read for tasks 1–5

CITED. Official problem: `dl/jw-official/yangmills.pdf`, fetched read-only from `https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf`. Size 195976 bytes. SHA-256 `3558403ca14c11e382f73a09e548222708540bfdf478cf96aa11c52d43e23e09`. PDF catalog `/Count 14`. Text extracted with pypdf (14 page breaks). Producer MiKTeX pdfTeX, creation date D:20060804164831. No local copy was treated as verified.

CITED. GOAL.md lines 1–20 and the Target contract paragraph (lines 22–24). FINISH.md rules 12, 13 and 14 (lines 69–71), read in full. Cited rows extracted by the row-start pattern from FINISH.md: 692, 1455, 2059, 2062, 2080, 2206, 2208, 2245, 2260, 2274, 2279, 2280, 2281, 2289, 2297, 2304, 2313, 2316, 2334, 2344, 2348, 2357. Where a row names a note and the row summary does not contain the cited claim, that note was read: `library/gap-phi-engine-astra62.md` (all-group step), `library/cmte-contraction-opus.md` (what 2206 did not check), `library/cmtei-selectedfields-opus.md` §7–8, `library/cmtep-check-crux-carbon.md` (scalar scope), `ym4d-exercise-1208/fable/CHECK.md` S8. No Lean run: this comparison uses no exact finite computation.

## 1. What a solution must establish (Jaffe–Witten only)

Each item is CHECKED against the extracted PDF. One short quote each.

1. Every compact simple gauge group. "for any compact simple gauge group G".
2. The theory is on R^4. "exists on R^4".
3. It is non-trivial Yang–Mills, not a free or trivial theory and not an extension with extra fields. "a non-trivial quantum Yang–Mills theory". Section 5 lists extra fields, confinement, and an upper gap as extensions.
4. Axioms at least as strong as the cited papers: Streater–Wightman [45] and Osterwalder–Schrader [35], both the 1973 paper and the 1975 paper. "at least as strong as those cited in [45, 35]".
5. The prose in §3: a Hilbert space, a unitary Poincaré representation, H and P as generators, positive energy 0 ≤ H, and one Poincaré-invariant vacuum, unique up to a phase, with HΩ = 0. "unique up to a phase".
6. [45] is the stronger spectrum condition. The problem's own sentence "spectrum of H is supported in [0, ∞)" does not replace the cited book. The book is imported by "at least as strong as".
7. Tempered operator-valued fields on a common dense domain, covariance, positivity, and spacelike commutativity, because that is what [45] requires and §3 points to [45] for the precise axioms. "operator-valued generalized function" is the prose; the strength is the citation.
8. Local operators in correspondence with the gauge-invariant local polynomials in the curvature F and its covariant derivatives. "gauge-invariant local polynomials in the curvature F".
9. The match is by dimension, not a polynomial-by-polynomial bijection. Footnote 1: "dimension ≤ d does correspond".
10. Short-distance correlations agree with asymptotic freedom and perturbative renormalization theory as in the textbooks, including a stress tensor and an operator product expansion whose singularities are the ones that theory predicts. "agree at short distances with the predictions of asymptotic freedom". No order, no convergence, and no Borel sum is stated.
11. Mass gap of the Hamiltonian of that theory: no spectrum in (0, Δ) for some Δ > 0. "no spectrum in the interval (0, Δ)".
12. m is the supremum of such Δ, and m < ∞, so the spectrum above the vacuum is not empty. "we require m < ∞".
13. The gap is a gap of H on the Hilbert space of the theory whose fields are those in item 8. A gap on a proper subsector is not the statement. "the spectrum of H".
14. Not required: an isolated one-particle eigenvalue, an eigenvalue at the threshold, confinement, extra matter, or a general 4-manifold. "an upper gap, in addition to the mass gap".
15. Clustering of truncated vacuum expectations is a consequence of the gap. It is not a further clause once [45] and the gap are proved. On the Euclidean route, clustering is part of [35]. "consequence of the existence of a mass gap is clustering".
16. A compactness (weak-existence) limit counts only when the limit itself has the properties. Footnote 2 names the mass gap and the axioms as examples. Section 4's definition of existence also includes the fields and the short-distance agreement. "exclude weak-existence (compactness)".
17. Uniqueness of the continuum limit or of the infinite-volume limit is not required. The quantifier is "a" theory, and §6.3 treats distinct phases as solutions. "a non-trivial quantum Yang–Mills theory exists".
18. What may be existential: the theory for each G, some Δ > 0, the fields, and the limit. The approximation scheme is not fixed. Lattice spacing to zero and volume to infinity are one method (§6.5), in either order or jointly. A construction that is not a limit counts if the same properties are proved. "as the lattice spacing tends to zero and as the volume tends to infinity".

## 2. Clause-by-clause comparison of 0.1

Opening, "For every compact simple gauge group G, a quantum Yang–Mills theory on R^4 with all of". EXACT. Groups, spacetime, and one theory carrying every clause match items 1, 2 and the joint requirement. The word "non-trivial" is not repeated; items 8–12 are what make the theory non-trivial. ARGUED: that discharge works only if (F) and (S) stay at items 8–10.

**(E) Axioms. AMBIGUOUS.**

- Strong reading. "Wightman axioms in their full strength" means [45], so the spectrum condition is the closed forward light cone, and the fields are tempered on a common dense cyclic domain. The Osterwalder–Schrader list is one sufficient route, and "not an abridged axiom set" means the route may not drop an axiom of [35]. On this reading the clause is EXACT.
- Weak reading. The colon list is the test, and "(positive energy)" means what the problem's own sentence says, spectrum of H in [0, ∞). "E0'" is not defined in section 0 or in the problem. The named Euclidean list does not say symmetry-and-reality, and it does not say that the 1975 growth correction is the one in use. TOO WEAK: a relativistic theory with H ≥ 0 whose joint energy-momentum spectrum leaves the forward cone satisfies the weak reading and fails [45]. That is not a solution.
- False rejection on the strong reading: none. A solution of the problem has the forward cone.

**(F) Fields. EXACT.** Space-by-dimension correspondence, renormalization and mixing, and no basis bijection, match footnote 1's wording ("does correspond"; "a natural 1–1 correspondence ... does not exist"). Using the problem's verb "corresponds" is not a weakening. A demand for a homogeneous basis would have been too strong; the clause correctly refuses that demand.

**(S) Short distance. AMBIGUOUS.**

- Strong reading. The correlations' short-distance behaviour matches the predictions of asymptotically free perturbative renormalization, as a textbook asymptotic series to all orders, including a stress tensor and the singular part of the operator product expansion. Convergence is not required. On this reading a two-loop-only match is not a solution, so the reading does not reject a valid solution.
- Weak reading. Some agreement suffices: one coefficient, or an operator product expansion with unspecified singularities. TOO WEAK: the centred-trace one-loop coefficient with a non-matching expansion of the general fields would pass (S) and would not be the agreement section 4 asks for. The clause drops "as described in textbooks" and "prescribed local singularities predicted by asymptotic freedom", which makes this reading available. The problem itself does not name an order (CHECKED: no order appears in the extracted text). Leaving the order unpinned is the defect.

**(G) Mass gap. EXACT.** The gap is for H on the space that carries the fields of (F); m is the sup of admissible Δ; m < ∞ means the spectrum above the vacuum is not empty; no isolated particle and no eigenvalue at the threshold. This matches items 11–14 and does not add the upper gap of section 5. "Simple" is not required here. Under the forward-cone condition, uniqueness of the invariant vacuum already forces the kernel of H to be one line; (G) does not need to say that.

**(L) Limits. EXACT.** A subsequential compactness limit counts only with (E)–(G) proved for that limit. Footnote 2's "such as" list is examples; section 4's existence includes fields and short distance, so requiring (F) and (S) on the limit does not reject a valid solution. Uniqueness of the limit is not required (item 17). The tag "ARGUED, row 2208 A6" matches that row's own label. CHECKED: row 2208 says uniqueness of the limit is not required and is marked ARGUED there. The mathematical claim is the problem's, not that row's argument.

**Proof standard. TOO STRONG.**

- "Proved in the lane, or rebuilt or kernel-replayed" and "a citation is never load-bearing" match GOAL.md line 19 (literature lemmas the chain needs are rebuilt). Not stronger than the owner.
- "A computation counts only as a Lean-kernel proof" matches GOAL.md lines 14–16, including a certificate the kernel checks. It does not ban a written argument.
- "Every step that something builds on has a cross-provider check (rule 12 (a))" is stronger than rule 12. Rule 12 (a) requires a check of a result the next step builds on, of a band move, of a post, and of an obstruction that is acted on. Rule 12 (b) says middle reductions may run ahead unchecked, with one consolidated check before an endpoint moves. The proof standard cites (a) and drops (b). TOO STRONG: a finished argument whose middle reductions were covered by one consolidated cross-provider check, which rule 12 (b) allows and which meets GOAL.md lines 14–19, would fail this sentence. That is a valid way of recording a solution under the owner's rules.

## 3. Milestones

**MS1. Genuine on one route; not a waypoint every solution passes.** CHECKED against rows 2334, 2344, 2348 and 2208. S9 is a kernel theorem (Lean 4.33.1, axioms propext, Classical.choice, Quot.sound; row 2348 FAITHFUL) that SeedSA gives a mass gap and a unique vacuum for the fixed-observable witnesses. Row 2334's continuum item holds only for the selected scalar hierarchy: smeared elementary plaquette energies, not Wilson loops or the full gauge-invariant space. Row 2208 says a gap for tr F^2 alone is not the problem unless that operator is cyclic. Row 2357 S8 says an uncovered channel can carry small energies and that SeedSA alone does not finish the contract. So the "component, not (G)" sentence is right, and the Feeds arrow S1b → S9 → MS1 matches those rows. S1b is OPEN there. A solution of the problem restricts to a gap on this scalar, but it need not use the Sussman–Alpoge family. MS1 is credit for that family, not a gate.

**MS2. The target is genuine; the route list is TOO NARROW.** Gap and simple vacuum for one identified full-field SU(2) phase, short of (S), is something a solution has. "It still lacks (S)" is right: row 2062 records no perturbative matching. Same-phase is not claimed at MS2. The neutral option, without identification with the selected phase, matches rows 2279 and 2280: one October phase of weight at least 1/8, simple vacuum, excited spectrum, identification with the public selected phase not obtained. CHECKED: those rows support the weight, the simple vacuum, and the mass 2 log 52 / r once N(r) and the October inputs are granted. O(4) and the Wightman packaging stay on cited October declarations; row 2279 marks the Wightman-space gap ARGUED and row 2280's correction states the actor's spectrum. MS2's sentence "verify the October declarations" is what keeps that route from being free.

The failure is the closed route list. Section 0 and §2 define MS2 as four routes: S1a+S10, S1b+S3(a) then S10, S1b+S9+S3(b), S1c+S11. S1f is a direct bound on an identified full-field phase (dense subspace of the orthogonal of the vacuum, then spectral calculus). It is valid progress toward (G), and on the problem's terms it is the SU(2) gap. It is not MS1, not MS2, and not MS3. FALSE REJECTION of a direct proof.

**MS3. Genuine as the statement "MS2 for every compact simple G"; the route words are narrow in the same way.** A solution passes through the content. S8 as an alternative for a quotient, not an extra step, matches row 2059 item 3 (HOLDS WITH CORRECTION, covariant local vacuum fields) and the problem's local field content. ARGUED: if a quotient's Wightman theory had superselection sectors not generated by the cover's local curvature fields, S8 would be short of that group. The problem asks for local operators in F, so this is not now a demonstrated false acceptance.

**Done paragraph. The same-phase sentence is EXACT and necessary.** Ultraviolet agreement in one phase and a gap in another is not a solution. One construction, one limit, and one phase per group matches the existential quantifier. "On the neutral route, prove the missing short-distance clauses at its atom" keeps the same phase and does not demand that the atom be the selected phase. That is right.

"Admissible limit" is AMBIGUOUS. Reading A: a limit that meets (L). EXACT. Reading B: an "admissible" sequence in the October or Sussman–Alpoge technical sense. TOO STRONG: a continuum construction, or a lattice limit outside that technical class, with (E)–(G) proved, would be a solution and would fail the word.

**Valid partial results excluded from all three milestones.**

- A direct full-field gap, S1f, as above.
- The problem solved for one compact simple group other than SU(2). MS1 and MS2 are SU(2). MS3 is every group at once. A completed SU(3), G2 or E8 theory is not any of the three.
- The existence half without a gap: axioms, field correspondence and short-distance agreement on R^4. That is half of section 4. None of MS1–MS3 credits it. Section 0.3 does not ban it either, so the milestone list omits it rather than expressly denying it. At this bar the omission still matters, because rule 14 (a) makes the milestone list a test used to deny credit.

## 4. Does-not-count list, against rule 13 (d)

Rule 13 (d), word for word: "no bridge, wrapper or reformulation row: a reduction is recorded as progress only if its new input is proved, or a check shows it strictly weaker than the old one".

**Equivalent restatement; conditional whose new premise is neither proved nor checked strictly weaker. none found.** CHECKED: "neither proved nor checked strictly weaker" is the negation of "proved, or checked strictly weaker", which is the rule's condition, with "premise" for "input" and "checked strictly weaker" for "a check shows it strictly weaker". An equivalent restatement is not strictly weaker and its input is not a new proved statement, so the rule already withholds credit. A proved implication, or a check that the new input is strictly weaker, is outside the exclusion.

**A new bare-coupling strong endpoint. Wrongful denial.** The yardstick (FINISH.md line 73) records the owner's 2026-12-05 choice: further bare-beta increments are not the target, the reason given being that they have no consumer. The clause omits that condition. Honest progress it would deny: a proved bare Wilson bound at higher β that a checked consumer on a continuum family takes as an input. The next bullet already covers the no-consumer case.

**A gap at one cutoff, one volume or one bare coupling with no consumer on a family. none found for that half.** One cutoff, one volume or one bare coupling, with nothing that uses it on a family, is not the theory on R^4.

**A statement on a family with no consumer. Wrongful denial.** Honest progress: a mass gap uniform in the volume for the finite-torus approximations, constants independent of the volume, before an infinite-volume reconstruction is attached. The problem says this "may play a fundamental role in the proof of existence of the infinite-volume limit" (p. 6). It is a statement on a family. It need not yet have a consumer.

**A sub-sector gap reported as the gap of the theory. none found.** The clause denies the false report. MS1 still credits the scalar result as a component. Reason: row 2208's tensor-product example shows why the report would be false, and 0.2 already keeps the honest credit.

**Lower-dimensional, large-N or modified-theory results, except as falsifiers. AMBIGUOUS, and too strong on the wide reading.** Rule 13 does not contain these words. "Clay only" does support refusing a 2D or 3D theory, or a theory with extra fields, as a solution. It does not support refusing every large-N result. Honest progress the wide reading denies: a proof of the axioms and the mass gap for SU(N) for every N ≥ N0. Those groups are part of "any compact simple gauge group". Section 6.6 treats a large-N argument as a possible proof for sufficiently large N, not as a different problem. The narrow reading, "only the planar N = ∞ theory", would not deny that proof. The clause does not say which reading is meant.

**Monte Carlo or floating-point output as a proof step. TOO STRONG.** GOAL.md line 16 forbids "Monte Carlo, floating-point evaluation without checked error bounds, fits and extrapolations". The same lines allow interval arithmetic with every rounding bounded and checked by the Lean kernel. Honest progress this bullet denies: a kernel-checked interval bound used as a proof step.

**MS1 or MS2 reported as a solution. none found.** They remain milestones under 0.2. The clause blocks calling them a solution.

**Results on S2–S8 reported as movement of the band endpoints. none found.** It blocks a false yardstick report. It does not say those results are not progress. Section 3 of the same file already says to report them beside the yardstick.

## 5. Proof standard against the owner and the problem

CHECKED. Compared with GOAL.md lines 14–19 and FINISH rules 12 and 13.

Stronger than the owner's rules: the cross-provider sentence, as in §2. Rule 12 (b) is part of rule 12. Rule 13 (d) is matched by the first 0.3 bullet and is not raised. Nothing in the proof standard exceeds what the problem needs except through that owner-rule overrun: Jaffe–Witten does not require a cross-provider check at all, and the owner requires less than "every step".

Not stronger: rebuild-or-replay, citations not load-bearing, computations only through the kernel. Those are GOAL.md lines 14–19, additional to the problem, and the paragraph labels them as owner requirements.

## Feeds and State claims used by MS1–MS3

CHECKED against the rows, not re-proved.

- S1b OPEN; Feeds S9 → MS1 and, with S3, MS2. Matches rows 2344 and 2348: the entrance is unproved; the consumer theorem is kernel-checked and FAITHFUL.
- S9 KERNEL, axioms propext, Classical.choice, Quot.sound; scope the scalar hierarchy (row 2334). Matches rows 2344, 2348 and the carbon check's continuum item. Feeds MS1. Accurate.
- S1a OPEN; Feeds S10 → MS2. Rows 2245, 2260 and 2274: the entrance is the open input. Accurate.
- S10 CHECKED by 2245, 2260 and 2274, with 2274 not independent of 2260. Matches those rows, including the non-independence sentence in row 2274. The checked statement is conditional. It gives simple vacuum and spectrum {0} ∪ [log(10/7)/(2r), ∞) for the reconstructed time generator, with a nonempty excited part, and it does not give an unrestricted mixed-field Osterwalder–Schrader construction (note §7 (a)–(f) still open). The State cell is accurate for that implication. MS2's "full-field" claim depends on verifying the cited October field declarations. Row 2062's own summary names component Wightman theories and Osterwalder–Schrader for the centred stress-trace family; row 2208 summarizes the working group as claiming full field content. Both are readings. The CITED label on S6 is accurate. Lane replay is open (row 2062). Accurate.
- S1c OPEN; S11 CHECKED WITH CORRECTION (2281, 2297); Feeds one phase to MS2. Rows 2281, 2297, 2279 and 2280 support the conditional N1–N3 theorem, the mass 2 log 52 / r, the weight ≥ 1/8, and the correction. Accurate as a conditional. The Wightman and O(4) packaging remains cited.
- S3 OPEN; no link between the two families (row 2260). Feeds MS2 only as an open bridge. Accurate.
- S7 OPEN; hand proof accepted beside the kernel. Row 2344 task 4 not done. Matches GOAL.md lines 14–15. Accurate.
- S4 used only as "MS2 still lacks (S)". Row 2062: no perturbative matching. Accurate for that use. The longer S4 state cell was not needed for MS1–MS3 and was not audited line by line.
- S2 OPEN; S5 (i) author-proved for every compact simple group with constants 1/100 and 70, and NOT CHECKED for the general group (row 2206's table: "SU(2) only checked"). CHECKED in `library/gap-phi-engine-astra62.md` (the group step is written) and `library/cmte-contraction-opus.md` line 27. The FINISH row 2080 summary does not itself say "every compact simple group"; the note it names does. The skeleton's "PROVED-unchecked" plus "NOT CHECKED in row 2206" matches that pair. S5 (ii) OPEN. Accurate.
- S8 CHECKED with correction, alternative for quotients. Row 2059 item 3: HOLDS WITH CORRECTION (covariant local vacuum fields). Accurate.
- Row 2208 A6 and A7, used by (L) and MS1. The row says what the skeleton says it says. Accurate.

No Feeds or State label that MS1–MS3 rely on was found false. The route list's omission of S1f is in the milestone wording, not in a wrong State cell. S1f's State cell says the Yang–Mills bound is OPEN, which is right, and its Feeds cell points at its own consumer, which MS2 then does not accept.

Tasks 1–5 stop here. The earlier check files were opened only after the text above was written.

Standing correction, still from the text, prompted by a reading in the recheck and checked against section 0 itself. The 0.3 floating-point bullet, read alone, is broader than GOAL.md line 16. Read with 0.1, a computation counts only as a Lean-kernel proof, so a kernel-checked interval bound is the proof step and the float is not. The false-rejection example in §4 does not survive that reading. Standing verdict for that bullet: AMBIGUOUS in isolation; no wrongful denial once 0.1 is applied. The bare-endpoint bullet, the family-with-no-consumer bullet, and the large-N bullet are unchanged.

The proof-standard sentence is AMBIGUOUS rather than uniformly too strong. At Done, rule 12 (b) already requires one consolidated check of the chain. If "has a cross-provider check" includes that consolidated check, the sentence matches the owner. If it demands a separate check of every step, it rejects a chain the owner accepts. The citation of rule 12 (a) alone makes the second reading available. The defect stands on that reading.

## 6. Earlier checks, read after tasks 1–5

CITED. `library/cmtev-skeleton-check.md` (row 2359, gpt-6.2-astra xhigh) reviews the pre-repair skeleton. `library/cmtev-skeleton-recheck.md` (row 2362, same model and effort) reviews r1 before the lead pasted its two corrected sentences. I did not re-open the October Lean sources they cite.

**Agree.**

- The pre-repair Done line was a false completion test: a gap in one phase and short-distance agreement in another. The r1 sentence I checked, one phase ξ for (E), (F), (S) and (G) together, is the repair they asked for, and it matches the problem.
- (F) is the dimension-filtered correspondence, with mixing, and without a basis bijection.
- (G) defines m as the supremum and does not require an isolated particle or a threshold eigenvalue. The gap is on the space that carries the fields, not on one scalar.
- (L) accepts a subsequential limit only with the properties proved on that limit, and does not require uniqueness of the limit. Row 2359 defines "admissible" that way. Section 0 does not repeat the definition; that is why §3 above still marks the word ambiguous.
- The current 0.3 reduction bullet matches rule 13 (d). Row 2359's UNFAITHFUL finding was the older "or" wording. The r1 "neither ... nor" wording is what that check demanded.
- MS1 is a scalar component. A neutral atom can be MS2 on its own fields. Quotient descent is an alternative, not an extra step. S7 is not compulsory where a checked hand proof is the route. Those readings match rows 2334, 2279, 2280, 2059 and GOAL.md lines 14–15.
- On a completed Wightman theory, row 2274 §7 (a)–(d) are not further axioms. [45] is enough; a second Euclidean contact theory is not required. I did not re-read the October source they used for "the component theory already has Wightman regularity."
- The Feeds and State labels I checked (S5's all-group step unchecked beyond SU(2), S9's scalar kernel, S10's conditional spectrum, S11's corrected neutral theorem) agree with their tables.
- S1f, as they corrected it, is a real sufficient form of the gap on one full-field phase. Row 2362 is right that the heat bound forces a simple ground state.

**Disagree.**

- Row 2362's section 0 verdict is FAITHFUL WITH CORRECTION, wording only, and that wording is now in the file. I do not adopt FAITHFUL. (E) still has a weak reading. The head of the clause says full Wightman strength, which is what row 2359 asked for, and then the list glosses "the spectrum condition" as "(positive energy)". The problem's own sentence uses those words for spectrum of H in [0, ∞). [45] requires the forward cone. A theory with H ≥ 0 and joint spectrum outside the cone passes the gloss and fails the problem. Row 2359's corrected reading said "the spectrum condition" and did not add this gloss. The repair reintroduced it.
- (S) is not FAITHFUL merely because the problem names no order. Row 2359's own remark is the failure mode: a leading check of one trace leaves the other correlations and the operator-product coefficients untested. The clause can be read as accepting that check. That reading accepts a non-solution. Pinning all-orders asymptotic agreement, without convergence, does not reject a solution.
- Row 2362 says 0.3 contradicts no part of rule 13, and row 2359 says to preserve the other exclusions. Neither tested false rejection. Preserving them keeps three clauses that deny honest progress: a bare-coupling bound that a continuum consumer uses; a volume-uniform finite-torus gap before a reconstruction is attached; and a proof for every SU(N) with N large. Rule 13 does not say those words.
- Neither check treats MS2's closed route list as exclusive. Section 2 of r1 writes MS2 as an equality with four routes. S1f is the gap they both accept as sufficient, and it is not one of the four. A proof of it is progress the milestone list does not count. The same hole hides a finished theory for one compact simple group other than SU(2).
- Row 2362 says the floating-point exclusion matches a Lean certificate. I now agree, for the reason in the standing correction above. I do not agree that this saves the other 0.3 bullets.
- Row 2362's OPEN item 5 says rule 12 allows one later check of intermediate reductions, and that 0.3 does not demand a check per step. That is right about 0.3. The overrun sits in 0.1's proof standard, which cites rule 12 (a) and says every step something builds on has a cross-provider check. They did not flag that sentence.

## First clause that fails

**(E) Axioms.** Corrected text:

**(E) Axioms.** The Wightman axioms at the strength of Streater–Wightman [45]: a Hilbert space with a unitary representation of the Poincaré group; the joint spectrum of energy and momentum in the closed forward light cone; a vacuum unique up to a phase; tempered fields on a common dense cyclic domain, covariant, with positivity and local commutativity. Or a Euclidean construction that recovers that theory. Schwinger functions satisfying both Osterwalder–Schrader papers cited as [35], including the 1975 growth bound that reconstructs tempered fields, Euclidean invariance, reflection positivity, symmetry and reality, and clustering, are one sufficient route. A named growth bound counts only when it recovers those tempered fields. A shorter list does not suffice.

RESULT: Section 0 does not pass as a completion test at this bar. No Yang–Mills existence or mass-gap statement was proved; this file is a comparison of texts. The first failing clause is (E): its weak reading accepts a theory with H ≥ 0 whose joint spectrum is not in the forward cone, which is not a solution of the problem as cited in Streater–Wightman. Later failures that reject valid work are the closed MS2 route list, the undefined word "admissible", and the 0.3 bars on a consumed bare endpoint, a volume-uniform finite-volume gap, and large finite N. The proof-standard sentence fails on the reading that demands a separate check of every step. Lean was not run. The first unproved step of the problem is untouched.

