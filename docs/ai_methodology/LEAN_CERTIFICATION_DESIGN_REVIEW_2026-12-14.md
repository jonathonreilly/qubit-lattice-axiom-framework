# Second review of Lean certification (2026-12-14)

**Provenance.** OpenAI `gpt-6.3-astra`, reasoning effort high, Codex
read-only sandbox, one session, 2026-12-14. It reviewed pull request 10175 as
built at commit `46697ace5b` (rules, procedure, validator, writer, status
computation and tests) against the retired audit's rubric and step 5, the
axioms and the two Lean results proposed as pilots. The brief asked for A1
to A6 and did not show it the first review. The text below is the reviewer's
final message, verbatim; line numbers refer to that commit. The lead session
wrote both the change and the brief, so the review is independent of the
author's provider but was briefed by the author (`RULES.md` section 3). What
changed because of it: the design note, section 7, items 9 to 20.

---

# Change review — Lean certification replaces audit

**ARGUED — The direction is sound. The implementation is not yet safe to authorize retained standing.** The most serious defect is that the validator establishes agreement between JSON records without establishing that Lean proved what those records describe. There are also independent ways to bypass dependency closure, non-vacuity and checker independence.

**CHECKED — The immediate exposure is limited.** Both pin values are null, and the validator refuses an unset pin. The existing effective-status summary contains 5,582 unaudited and 377 metadata rows, with no retained rows. The legacy promotion routes are disabled in the main status calculation.

`docs/audit/data/certification_pin.json:1–5`  
`docs/audit/scripts/certification.py:206–212`  
`docs/audit/data/effective_status_summary.json:85–92`  
`docs/audit/scripts/compute_effective_status.py:176–199`

**CHECKED — Review scope.** I read the requested sources, including design section 7 after forming my findings, and inspected relevant pipeline consumers, ledger shards and pilot runners. I made no edits and ran no Git, Lean, Python, repository scripts or network operations. The counterexamples below are static execution traces, not executed tests. I could not independently verify the commit against its parent under those restrictions.

## A1. Code correctness

The following abbreviations identify exact source paths throughout the review.

| Reference | Path |
|---|---|
| C | `docs/audit/scripts/certification.py` |
| E | `docs/audit/scripts/compute_effective_status.py` |
| W | `docs/audit/scripts/apply_certification.py` |
| T | `docs/audit/scripts/tests/test_certification.py` |
| P | `docs/ai_methodology/procedures/certify.md` |
| D | `docs/ai_methodology/LEAN_CERTIFICATION_DESIGN_2026-12-10.md` |
| R | `docs/ai_methodology/RULES.md` |
| S | `docs/ai_methodology/SETTINGS.md` |

**CHECKED — Baseline.** Unless specified otherwise, each example starts with the `Repo.add("x")` fixture, its populated test pin, matching file hashes and positive checker answers. Receipt mutations include recomputing the receipt hash, exactly as the fixture helper does. T:23–24,55–143.

### P0 — Invalid records can promote

| # | CHECKED — Input and predicted output | ARGUED — Required correction |
|---|---|---|
| 1 | **The positive test itself is a false certificate.** The module proves `True`. The receipt asserts a universally quantified predicate and reports an absent joint declaration. The expected output is `retained_bounded`. T:55–76,88–121,160–162. C:220–245,284–289. | Establish receipt provenance through trusted kernel replay or authenticated issuance. Keep this fixture as a negative integration test. |
| 2 | Remove `x.main` from `accepted_declarations`, leaving only `x.joint`. Delete `forbidden_constructs` and `used_declarations`. The record still validates and promotes. C:227–245,276–289. | Require the complete receipt schema and explicit acceptance of the main theorem. Missing reports must fail closed. |
| 3 | Set `joint_model.declaration` to `x.main`. It is already in the accepted list, so validation succeeds. An unrelated proof of `True` works equally well. C:284–289. | Check the model's elaborated proposition against the existential joint realization of the actual hypotheses. Check its own axioms and dependencies. |
| 4 | Change only `certified_claim_type` to `no_go`, remove the joint model and answer obstruction scope `not_applicable`. The unchanged bounded theorem receives `retained_no_go`. C:184–189,284–289,152–161. E:191–194. | Bind type and scope to a reviewed statement specification. Require obstruction evidence and restrict the exemption to actual emptiness conclusions. |
| 5 | Delete `provenance`, use the author's session as checker, and remove all answer evidence. Validation succeeds. Delete both commit fields in a stored record and their equality also passes. C:130–161. | Require authenticated author, formalizer, certifier and checker identities, complete lineage, nonempty frozen revision and answer evidence. |
| 6 | Leave the row and certificate citing `minimal_axioms`, with no Framework module or declaration used. The fixture already does this and promotes. C:247–275. T:73–109,160–162. | Require an approved, versioned formal foundation and actual use. Until available, require the named conditional premise specified by S:18. |
| 7 | Give the receipt an additional used project declaration `hidden.main`, absent from the row and certificate dependencies. Validation succeeds. C:253–279. | Reconcile actual project dependencies in both directions, including imports and definitions used in types. |
| 8 | Give the theorem an explicit load-bearing hypothesis, such as positive gap, while leaving `named_hypotheses` empty. Matching receipt and record types still produce unconditional `retained_bounded`. C:232–233,280–282,296–302. | Require a complete hypothesis inventory extracted from Lean and a checked classification for every entry. |

**ARGUED — Finding 1 is the decisive failure.** A SHA-256 digest authenticates the bytes that were hashed. It does not establish who produced them, what executable ran, or what the kernel accepted. The existing test demonstrates the distinction unusually clearly.

### P0 — Dependency changes and withdrawals

| # | CHECKED — Input and predicted output | ARGUED — Required correction |
|---|---|---|
| 9 | Create `x → y` with `Repo.depend`, then remove `y` from `x`'s ledger `deps` while retaining the certificate binding. Edit `y`'s note. Its record digest is unchanged. `y` becomes `unaudited`, while `x` stays `retained_bounded`. C:253–279. E:126–136,223–240. T:124–132. | Require exact reconciliation of scientific edges and traverse the validated scientific graph. |
| 10 | Make `y` conditional before binding `x` to its digest, again omitting the ledger edge. `y` is pending, but `x` promotes. The same works with a withdrawn record if the consumer binds its post-withdrawal digest. C:259–266. E:186–194. | A matching digest is insufficient. Require the referenced record to exist for a known row, validate successfully and satisfy the standing required by its consumer. |
| 11 | Change the content of an approved premise document while preserving its canonical ID and all certificate-listed files. The certificate remains valid and promotes. C:247–252. `docs/audit/scripts/premise_nodes.py:33–66`. | Bind the foundation source, approved formal interface and relevant premise revision to the certificate. |
| 12 | Withdraw `x`, commit the withdrawal, then submit its old evidence again with the new packet commit. The writer clears `withdrawn` and overwrites the same file. It requires no resolution of the adverse check. W:55–70,83–96,100–113. | Keep immutable withdrawal history. Require a new issuance to identify and resolve the adverse check. Enforce the suspension rule. |

**CHECKED — An ordinary digest-bound withdrawal does work.** Changing a properly referenced dependency's record changes its digest and invalidates its direct consumer. A stale dependency note, with the ledger edge intact, makes the consumer pending. T:223–236 and C:259–265 support both cases.

**ARGUED — The failures above concern incomplete edges, invalid dependencies accepted as inputs, and reissuance.** They do not establish that all withdrawal propagation is broken.

### P1 — Incorrect refusals, statuses and crashes

| # | CHECKED — Input and predicted output | ARGUED — Required correction |
|---|---|---|
| 13 | A cited but genuinely unused unaudited science row `y` is listed in `context_citations`. Validation succeeds, but `x` becomes `retained_pending_chain`, reason `chain_waiting_on:y`. C:267–275. E:126–136. | Decide whether declared context is outside scientific closure. If so, exclude verified context edges from propagation. D:64–65 and 86–88 currently give competing guidance. |
| 14 | Set `audit_status=audited_failed` and supply a stale or withdrawn certificate. Effective status becomes `unaudited`, losing the adverse effective verdict. Without that certificate it is `audited_failed`. E:186–196. | Preserve terminal adverse evidence until a **valid** replacement, as D:90–94 promises. Keep the certificate-invalid reason separately. |
| 15 | Supply a positive certificate for a row typed `open_gate`, or a `meta` row carrying a terminal audit status. The temporary copy receives the certificate type and can promote while the persisted row keeps its original type. E:184–194,273–279. | Reject incompatible row kinds and persist validated type and scope in dedicated derived fields. |
| 16 | Store a valid JSON array `[]` as a known row's certificate. `record.get` raises `AttributeError`. A receipt containing `null` likewise crashes at `receipt.get`. An axiom list containing `{}` raises `TypeError`. C:98–109,174–175,223–239,317–322. | Validate JSON shapes before access or conversion. Return an invalid result for each malformed record. |
| 17 | Supply `answers.statement="right"` instead of an answer object, or `checker.session=[]` replaced by a nonempty list. These cause `AttributeError` or `TypeError`. C:139–155. | Strictly type every nested field and reject malformed values deterministically. |
| 18 | Supply a checker from the same provider with `restricted_seat="false"`. The nonempty string is truthy and the check passes. C:148–149. | Require a Boolean and a documented restriction record. |
| 19 | Apply a legitimate newly generated `receipt.json` from step 3 in an otherwise clean checkout. It is untracked or modified, so W:79–82 refuses the draft. Conversely, another dirty file whose name ends in the draft basename is silently exempted. | Specify an exact receipt-staging transaction. Compare normalized full paths and hash the frozen source revision. |
| 20 | Invoke withdrawal with an ID such as `../certification_pin`, an existing directory as the check path, and a reason, where the certifications directory exists. W:100–112 can rewrite the pin JSON with a withdrawal field. | Validate claim IDs against the ledger and constrain resolved paths. Require a real, schema-valid adverse check for that claim. |

**CHECKED — Additional robustness defects.** `load_certificates` catches JSON parsing failures but not filesystem read errors. `validate_all(repo_root=...)` still defaults to the module-global certificate and pin paths. W:61,66 directly index draft paths and can crash before producing a structured refusal. C:91–109,305–322.

**CHECKED — The test suite misses the principal integration boundary.** The effective-status tests create successful `CertResult` objects from fixture audit statuses. They do not exercise the validator or writer. `docs/audit/scripts/tests/test_audit_pipeline.py:4689–4698`. The new tests exercise mocked receipt content, without a single writer transaction. T:38–304.

**ARGUED — Add regression tests for all twenty cases**, including multi-hop withdrawal, malformed certificates alongside valid ones, and one end-to-end kernel-generated certificate checked through apply, pipeline, lint and ledger lookup.

## A2. How an overstated claim could reach retained standing

The following are scientific failure modes beyond the malformed-input cases.

| ARGUED — Failure | ARGUED — What would catch it | CHECKED — Existing protection |
|---|---|---|
| A definition inserts Born weights, a Hamiltonian or the desired normalization, followed by a trivial theorem. | Independent inspection of all reachable definitions and their physical interpretation, with clause-level premise mapping. | P:62–70. The axioms expressly leave these structures downstream. `docs/MINIMAL_AXIOMS_2026-06-29.md:114–151,173–190`. |
| A theorem assumes its conclusion under another name, or a stronger missing lemma. | Check logical dependence, including implicit instances and structure fields. Require the exact missing premise to be surfaced and withheld from retained grade. | P:62–72. C:280–282 only checks declared names and statements. |
| Contradictory hypotheses prove any conclusion. | A kernel-checked joint witness for the actual hypotheses. For an emptiness theorem, separately establish consistency of the ambient assumptions. | R:109–117. C:284–289 only checks declaration membership. |
| A finite algebra result is presented as an infinite-dimensional analytic or physical theorem. | A statement-level row with explicit quantifiers, boundaries and separate identification obligations. | P:24–28,59–70. Both proposed pilots illustrate this risk. |
| A valid theorem about one observable is advertised as a prediction of another, or a fitted sector is called a prediction. | Check the observable map, standard labels, preregistered selection rule, calibration inputs, uncertainty and prior exposure. | R:63–67. P:68–70,78–79. |
| A correct main theorem accompanies a wrong printed coefficient or a reproducibly wrong runner. | Independently recompute the displayed formula and runner implementation, then exercise a targeted failing control. | P:73–79 is narrower than the retired formula requirement. |
| A family is restricted until a no-go becomes true, while the title excludes a larger family. | Mandatory scope reconciliation for every obstruction, explicit quantifiers and a checked account of omitted routes. | P:80–84 permits skipping obstruction scope. |
| Two nominally independent sessions repeat the same derivation, or an adverse checker disappears from the draft. | Preserve independently authored check records, their input manifests, methods, identities, disagreements and resolution history. | R:91–104. C:123–162 validates only the submitted list. |
| A previously valid theorem silently acquires a changed primitive, helper or imported project definition. | Bind all consumed scientific inputs and resolved imports to versioned digests and invalidate their consumers. | R:29–39. C:191–218,247–279 covers only declared subsets. |

**ARGUED — The kernel is well suited to deciding mathematical entailment.** Faithfulness, empirical identification and premise selection remain indispensable independent judgments. The certificate must preserve evidence for those judgments sufficiently well that a later reviewer can challenge them.

## A3. Lost protections

**CHECKED — Comparison baseline.** The retired rubric is `docs/ai_methodology/skills/audit-loop/references/nature-grade-rubric.md`, abbreviated **B** below. Step 5 is `docs/ai_methodology/procedures/audit.md:58–86`, abbreviated **A**.

**ARGUED — Coverage ratings refer to the whole new path, including its written requirements.** A protection can therefore be covered in principle while its mechanical enforcement still needs the A1 fixes.

### Rubric

| CHECKED — Original protection | ARGUED — Coverage | ARGUED — Smallest recovery |
|---|---|---|
| B:7–9,23 — hostile review and hidden imports | Partial | Require a documented attempt to falsify each load-bearing interpretation. Verify the import closure. |
| B:10 — circular dependence | Covered | P:71–72 directly addresses it. |
| B:11 — definition presented as derivation | Covered | P:64–67 directly addresses it. |
| B:12,27–33 — selected carrier, readout or missing physical bridge | Covered | P:62–70 requires the map or an open bridge. Enforce that classification in the premise inventory. |
| B:13 — normalization presented as physics | Covered | P:64–67 and R:98–101 address it. |
| B:14 — favorable sector selection | Partial | Require an explicit independent derivation or calibration declaration for every selected sector, endpoint and scale. |
| B:15,65–71 — numerical staleness | Partial | Require fresh runner output and reconciliation with every headline value. |
| B:16,57–63 — wrong observable or relabelled states | Partial | Add standard observable definitions and label correspondence to identification. |
| B:17,35–42 — hard-coded runner | Partial | Require removal of the disputed bridge to make the assertion fail. Perturbing an unrelated input is insufficient. |
| B:18–20,43–55 — sign, factor, normalization, ordering, objective, boundary and expected-value errors | Partial | Restore independent formula-by-formula checking against the source and cited authorities. |
| B:21,73–79 — decoration and corollary inflation | Partial | Record parent equivalence and whether a declaration adds independent physical content or falsifiability. |
| B:81–87 — tuned numerical match | Partial | Require selection provenance and calibration disclosure even when the comparison itself is outside the certified algebra. |
| B:89–98 — exact failure, reason, repair and surviving claim | Covered in procedure, partial in tooling | P:82–84 retains all four. Persist negative answers and their evidence before refusing application. |

### Audit step 5

| CHECKED — Original protection | ARGUED — Coverage | ARGUED — Smallest recovery |
|---|---|---|
| A:60–62 — packet only, complete cited authorities, helpers, current output and rubric | Partial | Add full one-hop source texts, fresh outputs, applicable rubric and a hashed packet manifest. |
| A:62–65 — hostile packet content and exclusion of prior judgments | Partial | P:32–36 preserves most exclusions. Supply sanitized dependency certificates because complete certificates can reveal prior checker rationales. Explicitly exclude publication tables and audit history. |
| A:66–68 — closure without hidden premises, identification, circularity or tuning | Covered in procedure | Retain the five mandatory faithfulness questions and enforce premise reconciliation. |
| A:68–71 — independent formula and expected-value verification, every displayed form | Partial | Remove the restriction to forms presented as certified. Require every claim-bearing displayed form to be checked or explicitly excluded from the claim. |
| A:71 — runner success covers only executed assertions | Partial | Record the exact assertion, executed case and discriminating failure for each load-bearing runner claim. |
| A:72–74 — target-strength missing lemma | Partial | Reconcile the circularity prohibition with conditional implications. Refuse an alleged discharge, while preserving a genuinely disclosed reduction as conditional. |
| A:75–77 — only authorized foundations, correct use, no historical authority | Partial | Require approved formal versions and prohibit scientific use of metadata or historical decisions even if an edge is labelled context. |
| A:78–81 — obstruction family, quantifiers, headline scope, admissible routes and narrower outcome | Partial | Make obstruction scope mandatory for negative claims and preserve the excluded family and surviving alternatives as structured evidence. |
| A:82 — optional N1–N8 packet must agree | Lost from certification | Invoke the existing supplied-packet validator against the certification verdict. |
| A:83 — separate prose and physics verdicts | Lost | Record presentation scope separately from theorem correctness. Block misleading claims without describing a correct narrower theorem as false. |
| A:83–85 — conservative decision and actionable non-clean handoff | Partial | Preserve `wrong` and `undecided` records, including disagreements, before application. |
| A:85–86 — checker cannot repair, supply a replacement proof, consult outside sources or weigh reputation | Partial | Restore those explicit role boundaries. Permit independent checking calculations while excluding repair during adjudication. |

**ARGUED — None of these losses requires restoring the audit process.** Most can be recovered through a stronger packet, a small expansion of the existing nine questions and durable checker evidence.

## A4. Consistency and integration

| CHECKED — Conflict | ARGUED — Resolution |
|---|---|
| **Rule versus design on non-vacuity.** R:109–115 requires a joint model. D:70–72 exempts emptiness obstructions. C:284–289 exempts every `no_go`. | Define the exception once. Require a model of the ambient premises for an emptiness proof. |
| **Framework not approved.** S:18 and D:123–126 require conditional standing until formal axioms are approved. C:247–275 accepts registry membership alone. | Add an approved-interface manifest and refuse unconditional reliance on an absent interface. |
| **Context.** R:37–39 excludes nonclaim context from retained closure. D:86–88 and E:91–135 allow metadata to satisfy chain edges. | Separate evidence edges from bibliographic edges throughout the pipeline. |
| **Certification readiness.** P:13–15 requires a ready closure before certification. P:95–100 and E:186–194 allow a valid record waiting on a dependency. | Distinguish issuance eligibility from subsequent loss of upstream standing. |
| **Checker independence.** R:91–104 requires another method, recorded path, effort and disagreement resolution. S:170 specifies provider restrictions. C:123–162 requires none of the method or effort evidence and allows missing author provenance. | Make the check record schema reflect the rule. Define restricted-seat eligibility explicitly. |
| **Certifier independence.** R:129–133 prohibits self-certification. S:171 requires recording execution. W:55–96 records no required certifier identity or execution provenance. | Require and verify the certifier's identity and lineage. |
| **Packet and draft sequencing.** P:32–36 freezes before reconciliation and kernel output. P:85–91 requires a clean tree. W:79–83 rejects a newly written ordinary receipt. | Freeze the source, reconcile it, produce the receipt, then freeze and hash the complete checker packet. Define the permitted generated paths. |
| **Refusal records.** P:101–102 hands a refused record to repair. W:89–91 prints a first failure and writes nothing. | Store an immutable refusal/check record outside the active certificate directory. |
| **Measurement and suspension.** S:16 and D:141–149 require time, token and defect measurements plus suspension after a qualifying error. There is no corresponding required record or suspension check in C or W. | Add an issuance log and suspension state checked before applying new certificates. Define how twenty successful certifications are counted. |
| **Scope and standing.** C:296–302 returns scope. E:191–194,273–291 drops it and summarizes the original claim type. `.claude/commands/ledger.md:36–69` does not read certificates or certified scope. | Expose certified scope, type, declaration and conditional premises in the authoritative lookup. |
| **Negative packets.** S:27 promises validation when supplied. `docs/audit/scripts/audit_lint.py:1162–1189,1507–1516` skips unaudited rows and reads the audit verdict. | Validate supplied packets on the certification path itself. |
| **Legacy lint.** `docs/audit/scripts/audit_lint.py:1887–1936` expects an old clean verdict to yield retained or pending. E:197–198 deliberately yields unaudited. | Change the linter's authority invariant to certification and add a legacy-clean integration case. |
| **Legacy output.** `docs/audit/scripts/render_audit_ledger.py:63–90,234–251` filters detailed findings by audit status and still describes audit ratification. E:78–110 retains legacy decoration-grade helpers. | Render certificate findings and remove residual decoration authority from reusable helpers. |
| **Generated state.** The 5,582 unaudited shards still carry the previous waiting reason. The tracked summary lacks the certificate section that E:328–332 now emits. Example `docs/audit/data/ledger/cu/current_mass_filter_bounded_theorem_note_2026-10-12.json:30–35`. | Produce a reviewed pipeline refresh and demonstrate a second run without unexplained drift. |
| **Vocabulary.** `docs/ai_methodology/SCIENCE_WORKFLOW.md:69–75` maps pending status to a check given a named row. E:189–190 also uses it for named hypotheses. | Extend the mapping to distinguish conditional assumptions from upstream rows. |
| **Tool availability.** P:16–19,45–51 and D:117–122 explicitly defer the kernel tool and pin. D:189–196 describes stronger declaration and provenance checking than C implements. | Keep the unset pin until the end-to-end contract works. Describe deferred enforcement accurately. |

**CHECKED — The old axiom memo remains inconsistent with the new authority vocabulary.** `docs/MINIMAL_AXIOMS_2026-06-29.md:10–12,97–112` retains the audit-lane wording. D:127–130 explicitly recognizes this and reserves the edit to the owner.

**ARGUED — Respect that boundary.** Clarify in the governing procedure that historical audit status and certification standing are distinct pending the owner's wording decision. No physics axiom needs to change to implement this replacement.

**CHECKED — The unlinked-mention tool exists.** `docs/audit/scripts/report_closure_unlinked_mentions.py:4–14,99–130` handles explicit Markdown filenames and reports unreadable closure notes. It cannot by itself establish complete scientific dependency coverage.

## A5. The pilot

### What `lean_certify` must produce

**CHECKED — Minimal receipt accepted by the current validator.** C:206–245,276–289 requires the following information, although several missing-field cases currently slip through.

| Field | Required honest content |
|---|---|
| `tool` | `lean_certify` |
| `declaration` | Fully qualified main theorem name |
| `elaborated_type` | Actual kernel-elaborated theorem type, matching the record |
| `outcome` | `accepted` only after successful checking |
| `lean_toolchain`, `mathlib_commit` | Exact approved pin |
| `axioms` | Actual transitive axiom report, within the three-element allowlist |
| `forbidden_constructs` | Complete project scan with an empty result |
| `modules` | Repository-relative paths and SHA-256 digests of the consumed project modules |
| `used_declarations` | Actual proof dependencies, including certified imported declarations |
| `accepted_declarations` | Accepted main theorem and accepted joint-model declaration |

**ARGUED — The trusted tool must additionally establish** the verified source revision, tool identity, resolved import origins, transitive source and artifact digests, actual theorem and model types, per-declaration axioms, and complete implicit-hypothesis inventory. Its output must be reproducible or authenticated independently of the draft writer. Failed controls belong in a separate evidence manifest.

**CHECKED — Common certification record.** W:55–70 and C:165–302 require schema version 1, claim ID, source revision, certified type and scope, hashed note and runners, Lean identity and hashes, premises, joint declaration, provenance, faithfulness answers and withdrawal state. The writer also stamps application time.

**ARGUED — Both pilots should begin with newly scoped algebra rows.** Their premises should contain no framework foundation or physical assumption unless the new statement actually requires one. Record every mathematical hypothesis explicitly. Include independently reconstructed answers, source locations and decisive checks, with two checker sessions if the new row is high or critical.

### Pilot 1 — Current-mass threshold

**CHECKED — Candidate main declaration.** `CurrentMassThreshold.finite_total_mass_bound`, in `formalization/current_mass_threshold/MassThreshold.lean:45–66`.

**CHECKED — Exact mathematical scope.** For every finite index set \(s\), real \(m\), and real-valued functions \(e,u\), assuming for each member
\[
e_i\geq0,\qquad e_i^2-u_i^2\geq m^2,
\]
the theorem establishes
\[
(|s|m)^2\leq
\left(\sum_{i\in s}e_i\right)^2-
\left(\sum_{i\in s}u_i\right)^2.
\]

There is no positive-mass or nonempty-set assumption. The proof derives the pairwise inequality and includes every cross term. `formalization/current_mass_threshold/MassThreshold.lean:15–66`.

**ARGUED — Proposed record.**

| Field | Proposed content |
|---|---|
| Claim ID | New ledger row for this finite inequality |
| Type | `bounded_theorem` |
| Scope | Precisely the quantified inequality above, including the empty family |
| Module | `formalization/current_mass_threshold/MassThreshold.lean` |
| Main declaration | `CurrentMassThreshold.finite_total_mass_bound` |
| Internal dependencies | The reverse-Minkowski identity and pair lower bound |
| Foundations | Empty for the purely algebraic statement |
| Joint model | New checked declaration witnessing, for example, two indices with \(m=1,e_i=1,u_i=0\) |
| Controls | Mixed-sign energies give total squared mass zero against bound four. Dropping cross terms gives two against four. |

**CHECKED — Honest blockers.**

- The module has five successful theorem declarations and no named joint-model theorem. `formalization/current_mass_threshold/MassThreshold.lean:15–84`.
- Its historical seal records Lean 4.35.0-rc4 and Mathlib `939d5d5d9e6f07d1d8c80a16fa3fa39a7518b716`. The first compilation failed, two controls timed out, and the later sequential control failed as intended. `formalization/current_mass_threshold/SEAL.json:18–29,46–91`.
- The existing parent ledger row concerns mass windows and spin filters, with three scientific dependencies. `docs/audit/data/ledger/cu/current_mass_filter_bounded_theorem_note_2026-10-12.json:15–33,55–56`.
- The primary runner consumes a runtime manifest and frozen helper sources despite an empty ledger helper list. `scripts/current_mass_filter_2026_10_12.py:17–18,30–49`.

**ARGUED — Split the finite theorem from its analytic parent.** Do not certify dispersion, spectral endpoints, infinite sums, filters, locality, M13 or physical realization. The README already respects those boundaries. `formalization/current_mass_threshold/README.md:3–9`.

**ARGUED — The counterexamples may support this certificate without receiving separate standing.** If the project wants independently retained claims about necessity of assumptions, give those declarations their own rows.

### Pilot 2 — Excluded-walk rank-one algebra

**CHECKED — The module contains multiple independently meaningful results over arbitrary complex inner-product spaces, with completeness assumptions where needed.** It is not confined to finite-dimensional spaces. `formalization/excluded_walk_rank_one/RankOneScattering.lean:15–30,32–180`.

**ARGUED — Use separate rows for the following claims.** A single broad scattering certificate would violate the one-proposition rule.

| CHECKED — Declaration and source lines in `formalization/excluded_walk_rank_one/RankOneScattering.lean` | ARGUED — Honest scope |
|---|---|
| `RankOneScattering.scattering_unitary`, 54–60 | Unit vector and unit phase imply unitarity of the defined rank-one update. |
| `RankOneScattering.observable_expansion`, 62–72 | Bounded self-adjoint observable, including the phase-defect term. |
| `RankOneScattering.observable_difference`, 74–80 | Unit-phase simplification. Vector normalization is unnecessary for this identity. |
| `RankOneScattering.centered_orthogonal`, 82–85 | Orthogonality follows with vector normalization. |
| `RankOneScattering.pure_contact_zero`, 93–98 | Zero contact expectation change for normalized vector and phase, with arbitrary bounded observable. |
| `RankOneScattering.coherent_normalized`, 143–158 | Normalization of the stipulated coherent state. |
| `RankOneScattering.coherent_current`, 160–180 | Signed expectation change under the explicit orthonormality, centering, self-adjointness, phase and real normalization assumptions. |
| `RankOneScattering.outgoing_amplitude` and `disjoint_transfer`, 100–112 | Amplitude and squared norm under the disjointness hypothesis. Separate rows if both receive standing. |
| `RankOneScattering.cap_normalized`, `cap_overlap`, `cap_transfer`, 114–139 | Distinct normalization, overlap and weighted transfer propositions, each with its own actual assumptions. |

**ARGUED — Start with `scattering_unitary` as the smallest useful second pilot.** Its record would name a new bounded algebra row, the module `formalization/excluded_walk_rank_one/RankOneScattering.lean`, no framework foundations, the unit-vector and unit-phase hypotheses, actual internal proof dependencies, and a checked witness \(E=\mathbb C,\ v=1,\ s=i\).

**ARGUED — For subsequent certificates, use nondegenerate joint witnesses.**

- For coherent current, take \(E=\mathbb C^2\), orthonormal basis \(v,u\), the self-adjoint swap operator \(g\), \(s=i\), \(\sigma=1\), and \(r=1/\sqrt2\). The predicted expectation change is \(+1\). This discriminates the sign.
- For cap transfer, take the two coordinate projections \(A,Q\), \(v=(1,1)/\sqrt2\), and \(s=-1\). The exact squared transfer is \(4(1/2)(1/2)=1\). Omitting the incoming factor gives two.

These are proposed witnesses to formalize, not claims of completed kernel checks.

**CHECKED — Honest blockers and scope limits.**

- There is no joint-model declaration. The historical compiler report contains ten axiom reports and eight printed types. It does not provide the required new receipt for each selected theorem. `formalization/excluded_walk_rank_one/RankOneScattering.lean:182–202`, `formalization/excluded_walk_rank_one/final_compiler.log:1–58`.
- The existing `receipt.json` is historical evidence using the older toolchain. The reproduction entrypoint enforces that older version. `formalization/excluded_walk_rank_one/receipt.json:1–63`, `formalization/excluded_walk_rank_one/reproduce.py:16–19,34–42`.
- The related flux/transport ledger row has an upstream low-energy current dependency. Its runner includes exact controls and non-certified quadrature. `docs/audit/data/ledger/ex/excluded_walk_scattering_flux_transport_form_bounded_theorem_note_2026-10-11.json:15–31,53–54`, `scripts/excluded_walk_scattering_flux_transport_form_2026_10_11.py:1–20,401–467`.
- The coherent theorem assumes the centered-vector relation. It does not construct the required vector. The outgoing map is only bounded in the transfer theorem. `formalization/excluded_walk_rank_one/SCOPE_REPORT.md:20–39`.

**ARGUED — Keep physical scattering identification, detector probability, threshold regularity, coarea analysis, stationary scattering, Cook estimates and flux interpretation outside these certificates.** Preserve the historical receipt under a distinct path when introducing the new receipt format.

### Shared pilot policy problem

**CHECKED — Both modules have explicit mathematical hypotheses.** D:66–69 and P:98–100 make named non-foundation hypotheses conditional. C:280–301 determines conditionality entirely from the submitted list.

**ARGUED — Resolve this before promising retained pilot results.** The policy needs to distinguish universally quantified mathematical domain restrictions from external assumptions asserted to hold of the physical system.

Under a literal reading of the present rule, recording the energy inequalities and normalization assumptions as named non-foundation hypotheses yields `retained_pending_chain`. Omitting them solely to obtain promotion would be dishonest.

The defensible solution is to certify the universally quantified implication itself, expose its domain restrictions in the statement and hypothesis inventory, and withhold any physical application until its additional premises are established.

**CHECKED — The two parent notes themselves are absent from this sparse checkout.** I verified the related ledger entries, runners and formal artifacts. I could not establish full parent-note faithfulness or current source-hash agreement. Neither pilot has been compiled or certified during this review.

## A6. Verdict

**ARGUED — LAND WITH CHANGES — authenticate kernel evidence and joint models, enforce complete premise and dependency closure, bind statement scope and checker provenance, make withdrawals durable, reconcile pipeline and lint behavior, then prove the cutover with independently scoped pilot certificates.**