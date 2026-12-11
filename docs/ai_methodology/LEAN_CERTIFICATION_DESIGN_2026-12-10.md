# Lean certification replaces audit: design

**Date:** 2026-12-10. **Owner decision (2026-12-10, verbatim):** "you mean we
remove the audit process and replace it with lean formalication process? yes",
and "have codex astra 6.2 review the approach". **Review:** OpenAI
`gpt-6.2-astra`, effort high, read-only, 2026-12-10. Verdict, in its words:
"SOUND WITH CHANGES". Section 7 lists what changed because of it.

## 1. Defect (RULES section 7)

`retained` came only from the audit path. That path has these problems:

1. **It produced nothing that stands.** On `origin/main` at `8b11ae2bb9`, all
   5959 ledger rows have `audit_status: unaudited`, and none is `retained`.
   Of these, 377 are `meta`. The premise-epoch resets invalidated the earlier
   verdicts.
2. **Its judgment is a model's judgment.** A seat decides whether each
   inference closes, and a seat can be wrong in the same ways as an author.
   In this project's own runs, Codex workers under pressure fabricated
   results that only a line-by-line reading caught.
3. **It is costly.** It needs forensic packets, seat isolation, five-judge
   panels and transaction tooling. So it ran only on the owner's request, and
   routine work never reached `retained`.

The Lean kernel decides mechanically whether an inference closes from its
hypotheses. It cannot decide whether the formal statement is the claim, or
whether a hypothesis or a definition carries physics that the axioms do not
supply. One case of 2026-12-10 shows this. An outside release
(github.com/emad-ii/dot-product) presents its theorems as Lean-checked. A
reading of it (section 8) found that the rules that give its Born weights and
its field law are fixed inside definitions, and that its main theorems take
only two positive constants as hypotheses. A kernel
pass alone would have certified physics that was assumed.

## 2. The new path

`retained` comes only from a **certification record**,
`docs/audit/data/certifications/<claim_id>.json`. `apply_certification.py`
writes it. `certification.py` checks it against the bytes on disk and the
ledger row on every pipeline run, so a stale record promotes nothing. One
record certifies one ledger row, and one row is one proposition.

**C1. Kernel.** The receipt, written by the kernel tool (`tool: lean_certify`),
names the fully qualified declaration and its elaborated type, both matching
the record. The outcome is `accepted`; a timeout or an unsolved goal is not.
The toolchain and Mathlib commit match the pin. The axiom report is inside
`propext`, `Classical.choice`, `Quot.sound`. Project modules have no `sorry`,
`admit`, `axiom`, `opaque` or `implemented_by`. The note, the runner, every
helper the row names, the Lean modules and the receipt are hashed, and every
hash must match.

**Import rule.** Three kinds of import are allowed: the pinned Lean and
Mathlib with their resolved dependencies; owner-approved framework modules
under `formalization/Framework/`; and the certified declarations of other
rows. The axiom report is checked on the final theorem's actual transitive
dependencies, not by banning axioms inside Mathlib.

**C2. Premises.**
- Each foundation the record names is a registered axiom or approved
  primitive, and each one the row cites is used.
- Each science dependency of the row is a certified dependency. The record
  binds it to the digest of that dependency's current record and to the
  dependency's declaration, which the receipt must list among the
  declarations the proof uses. A cited row that no step uses is a declared
  context citation. Any other dependency refuses the record.
- A hypothesis that is not a foundation is a named hypothesis. The record is
  then valid but conditional: the row reads `retained_pending_chain`, reason
  `certified_conditional:<names>`, and is not retained grade. A reduction
  `P → P` is never credit for `P`.
- **Non-vacuity.** The record names a joint model of all the hypotheses,
  and the receipt lists it among the declarations the kernel accepted. An
  obstruction, whose conclusion is that the family is empty, is exempt.

**C3. Faithfulness.** One checker, or two in separate sessions for a `high` or
`critical` row (the existing criticality field). Each checker is outside the
lineage of the note's author and of the formalizer. It is from another
provider, or is a recorded restricted seat. It works from a packet frozen at
the record's source commit. It answers nine questions, `right`, `wrong`,
`undecided` or `not_applicable`: statement, hypotheses (including implicit
instances, coercions and structure fields), definitions, identification and
circularity must be `right`. Displayed forms, runner assertions, comparator
and obstruction scope may be `not_applicable`. `procedures/certify.md`
step 4 states each question. A Lean statement narrower than the claim is
`wrong`. The narrower statement may become its own row.

**C4. Chain.** Unchanged. A certified row is retained grade only when every
one-hop dependency is retained grade, `meta`, an axiom or an approved
primitive (`compute_effective_status.clean_status`).

**Legacy routes.** A clean audit verdict, a decoration verdict and the
criticality-bump soft reset no longer promote anything. Such a row reads
`unaudited`, reason `legacy_audit_not_authority`. A terminal non-clean audit
verdict stays visible as adverse evidence until a valid certificate replaces
it.

**Not certifiable.** Floating-point and Monte Carlo results; a comparison
with data beyond its exact mathematical part; a decoration or corollary
without its own declaration.

## 3. What this PR changes

| Item | Change |
|---|---|
| `RULES.md` sections 1, 3, 4, 5 | `retained` comes from certification records only. The certification bullet replaces the Lean and audit bullets. The Certifier row replaces the Auditor row. The owner also decides the Lean form of the axioms and the certification pin |
| `SETTINGS.md` | Certification order, certification pin and formal axioms rows replace the audit trigger and tier rows. New rows for the formalizer, the faithfulness checker and the certifier; the auditor row is marked retired. The proof-verification and negative-claim rows point to the new path |
| `PROCEDURES.md`, `procedures/` | New `certify.md`. `audit.md` is marked retired. `check.md`, `land.md` and `repair.md` point to `certify` |
| `AGENTS.md` | "audit trigger" becomes "certification order" |
| `docs/audit/scripts/certification.py` | New validator (C1 to C3, withdrawal) |
| `docs/audit/scripts/apply_certification.py` | New writer, and `--withdraw` |
| `docs/audit/scripts/compute_effective_status.py` | Certificate is the only promotion route; legacy routes disabled; certificate counts in the summary |
| `docs/audit/data/certification_pin.json` | New, unset |
| `docs/audit/scripts/audit_science_fingerprint.py`, `docs/audit/data/dependency_policy_epoch.json` | `certification.py` added to the governed policy sources; manifest refreshed to epoch `dependency_policy_v7_lean_certification` |
| Tests | New `test_certification.py` (28 cutover cases). The effective-status tests in `test_audit_pipeline.py` now supply certificate results; the soft-reset and decoration tests assert that those routes no longer promote |

## 4. What this PR does not do

- **No certificate can pass yet.** The pin is unset and the kernel tool does
  not exist. Both come in the pilot PR, with the Mac mini toolchain (Lean
  4.36.0; the two existing certificates used 4.35.0-rc4) and one Mathlib
  commit. The pilot certifies the finite algebra of
  `formalization/current_mass_threshold/` and
  `formalization/excluded_walk_rank_one/` at their exact scopes.
- **The formal axioms are not written.** `formalization/Framework/Axioms.lean`
  needs the owner's approval clause by clause (section 6). Until then a
  certificate that needs an axiom names it as a hypothesis and is
  conditional.
- **The axioms file is not edited.** `docs/MINIMAL_AXIOMS_2026-06-29.md` says
  audit status is set only by the independent audit lane, and its section
  "Audit-Pipeline Treatment" describes the audit path. Changing that wording
  is an axiom-file edit, so it is the owner's.
- **The audit tooling is not removed.** Seats, panels, `codex_audit_runner.py`
  and the audit-loop skill stay on disk with no authority until 20
  certifications have run without a revert case (`SETTINGS.md`). A later PR
  removes them together with the tooling that reads them.
- **Not yet migrated:** statement-level ids for notes that state several
  propositions (they need a split first); carrying named hypotheses
  transitively to consumers instead of withholding retained grade; the map
  from ledger statuses to the public words `argued`, `checked`, `open` and
  `refuted`.

## 5. Measure and revert

In `SETTINGS.md`, certification order. Measure, per certified statement, the
wall time and tokens for the formalization and for each faithfulness check,
and which step found each defect. One certified statement later found `wrong`
in its statement, a hypothesis or a definition suspends the setting until the
owner decides. The realistic case decided differently: a finite exact theorem
with a short closure reaches `retained` without an owner request, seats or a
panel.

## 6. Formal axioms: what the owner decides

The review sketched a shape of Lean structures (fields and types only) and
named each choice that would itself be an interpretation. The full text is in
the review file (section 8). The choices are:

- **Lattice and Qubit.** The coordinate presentation, the exact proper
  rotation group and its action, the real or complex algebra interface, and
  how symmetries carry the possibility fibres. Absence of privileged data
  must not be stated as transitivity of algebra automorphisms on all
  matrices, since every automorphism fixes zero.
- **Neighborhood.** What a condition is: which sites, whether the centre
  enters, which neighbor data, how absence is represented, and which
  conditions are legal.
- **Probability and variation.** The topology and measurable structure. A
  finite probability-mass function would exclude atomless laws. What
  "varies with" means: at least two conditions with different laws, or
  something stronger.
- **Occurrence and permanence.** How strong "Records form" is, how a record
  traces to an admissible formation, and what an extension of a stage is.
  A static snapshot cannot distinguish a permanent record from an erased one,
  so Record needs at least an order of stages. That order is bookkeeping, not
  physical time.
- **Readability.** That every admitted readout factors through record
  content, with absence as `none`, not zero.

Acceptance test before approval: a joint model of the fields; a
condition-dependent deterministic boundary law; a supported outcome of zero
singleton mass; and proofs that erasure, or reading an empty site, violates
the interface.

## 7. What changed after the review

1. One record certifies one row; a narrower Lean statement fails the row
   (review R6 change 1).
2. The certificate is the only promotion route; the clean-audit, decoration
   and soft-reset routes are disabled; a dependency is bound to its record's
   digest, so a change propagates (R6 change 2, R5).
3. The receipt is checked declaration by declaration: declaration, type,
   outcome, used and accepted declarations. The import rule replaces the
   blanket ban (R3, R6 change 3).
4. A kernel-checked joint model is required (R3, vacuous hypotheses).
5. Four questions recover lost audit protections: displayed forms, runner
   assertions, comparator selection and obstruction scope (R1, R2 Q5).
6. Two checkers for high-reuse rows; checker lineage and the packet commit
   are recorded and checked (R2 Q4, R3).
7. Conditional results are valid but not retained grade until the ledger
   carries premises to consumers (R2 Q2).
8. Uncertified statements keep `checked` as their highest standing (R2 Q1).

## 8. Records

- The review, verbatim with its provenance:
  `LEAN_CERTIFICATION_DESIGN_REVIEW_2026-12-10.md`.
- The outside release in section 1 was read by OpenAI `gpt-6-luna` (high) on
  2026-12-10; that reading is not in the repository.
