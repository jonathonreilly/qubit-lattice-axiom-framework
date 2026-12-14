# Lean certification replaces audit: design

**Date:** 2026-12-10. **Owner decision (2026-12-10, verbatim):** "you mean we
remove the audit process and replace it with lean formalication process? yes",
and "have codex astra 6.2 review the approach"; on 2026-12-14, "Can you have
astra 6.3 instead of 6.2 review this then proceed please". **Reviews:** OpenAI
`gpt-6.2-astra`, effort high, read-only, 2026-12-10, of the first draft:
"SOUND WITH CHANGES". OpenAI `gpt-6.3-astra`, effort high, read-only,
2026-12-14, of the pull request as built: "LAND WITH CHANGES". Section 7 lists
what changed because of each.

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

`retained` comes only from a **certification record** (schema 2),
`docs/audit/data/certifications/<claim_id>.json`. `apply_certification.py`
writes it. `certification.py` checks it against the bytes on disk, the pin
and the ledger row on every pipeline run, so a stale record promotes nothing.
One record certifies one ledger row, and one row is one proposition of type
`positive_theorem` or `bounded_theorem`, the same type the record certifies.
Obstructions are refused until a no-go policy exists. Malformed input is
refused, never raised.

**C1. Kernel.** `lean_certify.py` runs on the Mac mini inside a Lake project
at the pin (Lean, Mathlib commit and the tool's own hash). It scans the
project modules for forbidden constructs (`sorry`, `admit`, `axiom`,
`opaque`, `implemented_by`, `native_decide`, `skipKernelTC` and every command
that runs code or adds syntax at elaboration), compiles them, and reads the
result from a separate file that imports only the compiled modules and Lean,
behind a per-run nonce. The receipt names the declaration, its elaborated
type, the outcome (`accepted` only if every check passed), the axiom report,
the project declarations the proof uses transitively, every declaration the
kernel accepted in the modules, and the hypothesis inventory. A second
session replays the same run from its own clean checkout; the replay must
agree on every reported field. The record fails if a receipt field is
missing, if the main theorem is not among the accepted declarations, or if
any hashed file differs.

**Import rule.** Library imports only: the pinned Lean and Mathlib with their
dependencies. Project imports are refused in this version; a certified
dependency's module is checked together with the consumer's. Owner-approved
framework modules under `formalization/Framework/` come later. The axiom
report is checked on the theorem's actual transitive dependencies.

**C2. Premises.**
- **Hypotheses.** Every hypothesis in the receipt's inventory (every Prop
  binder, Prop-valued instances included) is classified in the record, in
  order: `domain`, a restriction of the universally quantified statement
  that the certified claim includes; or `named_premise`, assumed of the
  system. A named premise makes the record valid but conditional
  (`retained_pending_chain`, reason `certified_conditional:<names>`), not
  retained grade. A reduction is never a discharge.
- **Foundations.** Refused until an owner-approved formal interface exists.
  A row that cites an axiom it does not use declares it as context.
- **Dependencies.** Each certified dependency is a row dependency, bound to
  the digest of that record, which must itself be valid and unconditional;
  its declaration must be among those the proof uses. Every other row
  dependency is a declared context citation, which is not chain evidence.
  Every project declaration the proof uses was accepted in this receipt or in
  a certified dependency's.
- **Non-vacuity.** The tool builds the joint realization of the theorem's
  hypotheses (universes at zero, every non-Prop binder existentially
  quantified, every hypothesis conjoined) and checks by definitional
  equality that the named joint model's type is that proposition. The joint
  model's axioms are inside the allowlist.

**C3. Faithfulness.** Check records are files in the record's checks folder;
every file there must be listed, so an adverse check cannot be dropped. One
checker, or two in separate sessions for a `high` or `critical` row. Each is
identified (provider, model, effort, session, lineage), outside the lineage
of the author, the formalizer and the certifier, and from another provider
unless declared a restricted seat with its restriction. Each read a hashed
packet manifest frozen at the record's source commit, and states its
method. It answers ten questions, each with source, formal expression and
decisive check: statement, hypotheses, definitions, identification,
circularity and presentation must be `right`; displayed forms, runner
assertions and comparator may be `not_applicable` with a reason.
`procedures/certify.md` step 6 states each question.

**C4. Chain.** A certified row is retained grade only when every one-hop
dependency other than its declared context is retained grade, `meta`, an
axiom or an approved primitive (`compute_effective_status.clean_status`).

**Writer and withdrawal.** The draft names the packet commit; the writer
checks it is an ancestor of `HEAD` with every certified file unchanged since.
A refusal writes a refusal record. A replaced record moves to `history/`. A
withdrawal needs a committed check record that names the claim, and suspends
certification until the owner decides; a withdrawn record is replaced only
with the check record that resolves it.

**Legacy routes.** A clean audit verdict, a decoration verdict and the
criticality-bump soft reset no longer promote anything. Such a row reads
`unaudited`, reason `legacy_audit_not_authority`. A terminal non-clean audit
verdict stays visible until a valid certificate replaces it, even when an
invalid certificate exists. `audit_lint.py` rejects any retained-grade row
whose reason is not `certified`.

**Not certifiable.** Floating-point and Monte Carlo results; a comparison
with data beyond its exact mathematical part; a corollary without its own
declaration; obstructions, for now.

## 3. What this PR changes

| Item | Change |
|---|---|
| `RULES.md` sections 1, 3, 4, 5 | `retained` comes from certification records only. The certification bullet replaces the Lean and audit bullets. The Certifier row replaces the Auditor row. The owner also decides the Lean form of the axioms and the certification pin |
| `SETTINGS.md` | Certification order, certification pin and formal axioms rows replace the audit trigger and tier rows. New rows for the formalizer, the faithfulness checker and the certifier; the auditor row is marked retired. The proof-verification and negative-claim rows point to the new path |
| `PROCEDURES.md`, `procedures/` | New `certify.md`. `audit.md` is marked retired. `check.md`, `land.md` and `repair.md` point to `certify` |
| `AGENTS.md` | "audit trigger" becomes "certification order" |
| `docs/audit/scripts/lean_certify.py` | New kernel tool (C1, hypothesis inventory, joint-model check) |
| `docs/audit/scripts/certification.py` | New validator (C1 to C4 inputs, withdrawal) |
| `docs/audit/scripts/apply_certification.py` | New writer, `--withdraw`, refusal and history records, suspension |
| `docs/audit/scripts/compute_effective_status.py` | Certificate is the only promotion route; legacy routes disabled; context excluded from the chain; certified scope in the summary |
| `docs/audit/scripts/audit_lint.py` | Retained grade requires reason `certified`; context of a valid record is not chain evidence; legacy clean rows may read `unaudited` |
| `docs/audit/data/certification_pin.json` | Lean 4.36.0, Mathlib `fc4f59e5` (tag `v4.36.0`), tool hash |
| `docs/audit/scripts/audit_science_fingerprint.py`, `docs/audit/data/dependency_policy_epoch.json` | `certification.py` added to the governed policy sources; manifest refreshed to epoch `dependency_policy_v7_lean_certification` |
| Tests | `test_certification.py` (58 cases, one or more per counterexample of the second review), `test_apply_certification.py` (6, in a temporary git repository), `test_lean_certify.py` (11, text handling and the pin). In `test_audit_pipeline.py`, effective-status tests supply certificate results and six lint fixtures carry the `certified` reason |

## 4. What this PR does not do

- **No certificate exists yet.** The pilot is a separate PR. It adds rows for
  two finite statements, `CurrentMassThreshold.finite_total_mass_bound` and
  `RankOneScattering.scattering_unitary`, their joint models and their
  receipts. Both theorems were accepted by the tool at this pin on
  2026-12-14. Their records need the rows on `main` and the faithfulness
  checks first.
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
- **Not yet built:** a replay on infrastructure outside the project's own
  sessions (a CI job at the pin), which would turn the replay from a second
  execution into a check that no session can fabricate; project imports
  between certified modules; a no-go policy; carrying named premises to
  consumers instead of withholding retained grade; the `/ledger` command and
  the rendered ledger reading certificates; validation of a supplied N1 to N8
  packet against a certification; the map from ledger statuses to the public
  words.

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

## 7. What changed after the reviews

After the first review (2026-12-10):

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

After the second review (2026-12-14), which found that the first build
checked agreement between JSON files without establishing what Lean proved
(its table A1 gives twenty counterexamples; each has a test):

9. A kernel tool now exists and writes the receipt; the pin binds its hash; a
   replay by another session must agree on every field; an incomplete receipt
   fails closed (A1 rows 1, 2).
10. The joint model is checked by the tool to be the joint realization of the
    theorem's hypotheses, not merely some accepted declaration (row 3).
11. Obstructions are refused until a no-go policy exists, and the certified
    type must equal the row's type (rows 4, 15; A4 non-vacuity conflict).
12. Provenance of author, formalizer, certifier, replayer and checkers is
    required; answers carry evidence; check records are hashed files and
    every file in the folder must be listed (row 5; A2 dropped adverse check).
13. Foundations are refused until an approved formal interface exists (row 6;
    A4 framework conflict).
14. Every used project declaration is accounted for; every hypothesis is
    inventoried by the tool and classified in the record (rows 7, 8; shared
    pilot policy problem).
15. A certified dependency must be a row edge, valid and unconditional
    (rows 9, 10); declared context is not chain evidence (row 13).
16. Withdrawal keeps history, needs a resolving check record before reissue
    and suspends certification; paths and claim ids are bounded (rows 12, 20;
    A4 suspension).
17. A terminal audit verdict survives an invalid certificate (row 14);
    malformed records are refused, never raised (rows 16 to 18).
18. The writer takes the packet commit from the draft and checks that nothing
    certified changed since; it exempts only the exact draft path; refusals
    are recorded (row 19; A4 sequencing and refusal records).
19. A tenth question, `presentation`, separates prose scope from theorem
    correctness; `displayed_forms` covers every claim-bearing form; checkers'
    role limits are restored (A3).
20. `audit_lint.py` follows the new authority (A4 legacy lint), and the
    pipeline summary shows each certificate's declaration and scope.

## 8. Records

- The reviews, verbatim with their provenance:
  `LEAN_CERTIFICATION_DESIGN_REVIEW_2026-12-10.md` and
  `LEAN_CERTIFICATION_DESIGN_REVIEW_2026-12-14.md`.
- The outside release in section 1 was read by OpenAI `gpt-6-luna` (high) on
  2026-12-10; that reading is not in the repository.
