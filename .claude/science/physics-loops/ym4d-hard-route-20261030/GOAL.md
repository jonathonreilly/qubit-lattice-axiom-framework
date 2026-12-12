# Yang-Mills existence along the hard-constraint route

lead: Anthropic/claude-opus-5-5/max b3f5c21a-8638-4944-b69d-c639619895d6
lease_until: 2026-11-06T02:00Z

Started 2026-10-30 at the owner's direction, on Claude. This is research-stage working state. It grants no status, and nothing here is a public claim.

**Relation to the other target.** `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/` on branch `claude/ym4d-proof-draft` (PR #10114) runs the soft-kernel route under its own lead. Read it freely with `git show`. Do not edit it.

## Computation only as a formal proof

Owner, 2026-11-20: "ok lets lift the no compute rule so long as any compute is acceptable as a formalized proof (exact) not a monte carlo aprox etc" and "I just want rock solid proofs, so the by hand was a constraint that was intended to keep them clean." This replaces the rule of 2026-11-01 ("we dont want compute assisted proofs, these all need to be able to be lean formalized"). The aim is unchanged: every step rock solid and formalizable in Lean. It binds every part of the chain, on every side.

- Every step of the proof is either a written mathematical argument that a person can check and that could be formalized in Lean, or a computation that is itself a formal proof.
- A computation counts as a proof step only when it is exact and checked by the Lean kernel: exact integer or rational arithmetic, or interval arithmetic with every rounding bounded and checked. A fast external program may produce a certificate if Lean checks the certificate. State what the trusted base is (for example, whether `native_decide` or a compiled evaluator is used).
- Monte Carlo, floating-point evaluation without checked error bounds, fits and extrapolations are never proof steps, whatever their precision.
- Until the Lean check exists, a step that rests on a computation is labelled gap (computation specified, not yet formally checked). The specification gives the exact statement, the method and the cost.
- Prefer a hand argument when one exists. A computation is for a statement with no known hand proof, such as a finite bound at order-one coupling.
- Constants are defined explicitly or by a stated existence argument, in a written order of choice. Quantifiers and limits are written out, and "standard" or "similar" is not a step. Any literature lemma the chain needs is rebuilt in `library/`.
- Approximate numerics remain a way to try to kill a statement or guide a guess. A run can show a statement false. If the chain consumes a counterexample, it has to be checkable by hand or by a formal computation as above.

## Target contract

**Current target contract (owner, 2026-12-09: "Go change the skeleton if it's the best way to continue progress here"; "We should have the highest possible bar on a test"; FINISH rows 2358-2409):** section 0 of `library/cmtev-contract-r8.md` (SHA-256 4a527a761560b4b5e5fa822d74d0c0dd1a409834c079bdf6c975b5ad81357f11): the Clay problem as stated by Jaffe and Witten, for every compact connected group with simple Lie algebra (Q2 (a)), with the three-valued (S) rule (Q1 (c)); Q1 (c) and Q2 (a) are Neon's recommendations (row 2371), adopted by the lead under the owner's standing instruction, not decisions of the owner (owner, 2026-12-09: "These are not my decisions"), milestones MS1-MS6, credit at proved scope, and the rule 14 bar on every adverse use of a verdict. It passed rule 14 (b) on 2026-12-09: gpt-6.2-astra max (row 2408) and grok-4.7 xhigh (row 2409), after seven failed rounds (rows 2365-2402). Statements S1-S16 of `library/cmtev-skeleton-r1.md` are the lane skeleton; its own section 0 is superseded. The text below (T0, T1) is the earlier target, kept for history; T0's existence clause is contract clause (E).

**T0, the earlier target (owner, 2026-11-03): "I want the theorem Open AI claims to have got first, if we get there first, fine - then we extend through alpoges work".** OpenAI announced on 2026-10-26 an existence proof of pure four-dimensional Yang-Mills, built on Balaban, with no mass gap claimed and a Lean formalization dated 2026-10-16. The write-up is held by the Gross group and was not public on 2026-11-03, so its exact statement is not known. Until it is, T0 is the existence clause of the Clay problem without the mass gap, for SU(2) first: a non-trivial quantum Yang-Mills theory on R^4 whose Euclidean correlations satisfy the Osterwalder-Schrader axioms strongly enough to reconstruct a Wightman theory. That means regularity with a factorial growth bound, full O(4) Euclidean invariance, reflection positivity, symmetry and reality, and clustering (or a decomposition into clustering components). The outline's Theorem 0 (SA lines 66-130) states this for the tr(F^2) sector of Wilson SU(2). **The Wightman theory is part of T0 (owner, 2026-11-03: "Include it"):** the reconstruction of one scalar Wightman theory per component from those Euclidean axioms is proved in the repository, so the proof runs top to bottom; Osterwalder-Schrader (OS II) and the Sussman-Alpoge YM3_I reconstruction are cited for the method we rebuild. When the write-up appears, pin T0 to its statement (gauge group, observables, axioms) and record any difference here.

**Then:** extend through the rest of the Sussman-Alpoge work: the remaining clauses of their Theorems 0 and 0' (the asymptotic-freedom normalisation of the two-point function, the canonical decomposition), more observables, and SU(N).

**T1, a milestone on the way to T0 (written by the target lead, 2026-10-31):** SU(2) lattice Yang-Mills with the Wilson action has a non-trivial, reflection-positive, hypercubic-invariant limit on R^4 as the spacing goes to zero, for local gauge-invariant observables at separated points, along a coupling trajectory the proof chooses.

**Non-trivial** (draft definition by the target lead, 2026-10-31; T1 did not define it before) means both of these hold in the limit:

- **NT1, dynamics.** H is not zero on the orthocomplement of the vacuum. A correlator that is merely non-zero does not show this: a static random constant field has a non-zero connected correlator at every separation (`gates/net-tier-upper-chain-c3242879df.md`, D1).
- **NT2, interaction (revised by the target lead, 2026-10-31, after `gates/witness-3b7fd4e57.md`).** A positive identification, with no comparison class in the definition: along the trajectory, gauge-invariant correlators at scale r equal their perturbative values at leading order in the running coupling g_r, including the part that comes from the three-gluon vertex, and g_r runs to zero as r goes to zero at the one-loop rate. So a finite family at one scale is not enough; the statement has to hold across scales. Which correlators, and with what error, is for `parts/witness.md` to propose. Current proposal: Text 8.1 of that part, stated on the reflection-positive state of T1 with an admissible blocking map, with (NT2-V) in place of a single vertex number (lead's ruling, 2026-11-01, a working draft like the rest of this definition; the owner may change it). NT2 is an ultraviolet test: by the conditional dilation mixture of `library/witness-running-tests.md` it does not determine a single vacuum, so no text may call it an identification of Yang-Mills. Separation from named classes (holonomies of Gaussian potentials, strictly local composites of range small against the rectangle) is reported as a corollary with its size, not as the definition.

  *Why the earlier wording was dropped.* It asked for a difference from every law of gauge-invariant functions of a Gaussian potential. Every law on a Polish space is a push-forward of a Gaussian, so that class has to be restricted to a named map. With the map restricted, a non-trivial law is still not what the test sees: a Gaussian measure with a non-local quadratic map has the Wilson tree values on every triple of closed paths (gate D2), and a local map or a disorder mixture can meet a finite-family test with no interaction (gate D1). This revision is a draft too, and whether the running clause excludes those laws is under test in `parts/witness.md`.

**Milestone, not T1:** "UV stability on the bounded net" (`parts/upper-chain.md`, Text 10, with the repairs in the gate above). It says the coupling stays fixed at a physical scale. It is not evidence of NT2, and it is not a Haag-Kastler net.

What T0 adds to T1 is on the critical path: full O(4) invariance, the factorial growth bound, and clustering. These are `library/sa-ledger.md` ranks 11, 12, 17-20, which `library/route-compare-2.md` had moved off T1's path. Later targets: N >= 3 beyond what the Sussman-Alpoge extension needs, and the mass gap.

## Method: port the complete account (owner, 2026-11-05)

Owner: "if porting means not REDOING their work, then yeah - duh".

- The chain to T0 is Sussman and Alpoge's complete account (CA-I, CA-II, CA-III at commit 31a47c543775). Its 1,647 numbered statements, with the status each one declares, are in `library/sa-index/ca-full/`.
- A statement they prove in full is ported: cited, rebuilt in `library/`, checked once. It is not re-derived by another route, and our own restatement does not replace theirs.
- Proof work goes only to their open statements on the T0 chain (incomplete, outstanding, cited, printed without proof, or model only), and to the T0 clauses their Theorem 0 does not assert.
- Their Theorem 0 does not assert clustering, uniqueness of the vacuum, Wightman functions, the spectrum condition beyond H >= 0, or O(4) (CA-I 2706-2710). Their O(4) clause (vi) is not proved; it follows from the far-sphere flux hypothesis, "derived nowhere in this book" (CA-III 110830-110835, 111006). These T0 clauses are ours to prove; LG1, SR1, CL1, PH1, RO1, WR1 address them.
- `library/port-map.md` maps our parts and open lemmas to their statements. Before any lane, the lead finds the step there and in the account, and writes the CA label and status into the FINISH row.
- Progress is measured by open statements closed, not by texts frozen.

## Pace

Owner's decision, 2026-10-31: usage must last the full week on each account. The two hard-core attempts run one at a time, alternating, with a rest after each cycle, and the rest follows measured usage. Each cycle is a fresh session restarted from the attempt's own file, so that file's state of attack has to carry everything the next session needs. A second worker on the Mac mini takes the queue in `FINISH.md`, one fresh session per item, paced the same way on its own account. `parts/upper-chain.md` and `parts/witness.md` are parked at their last checkpoints, with nothing of theirs unpushed; their next tasks are queue items in `FINISH.md`.

**Workers start at `FINISH.md`.**

## Critical path

(2026-11-05: re-based on the complete account's own statements; see the method section and `library/port-map.md`. The list below is the older framing.)

1. **hard-core:** all-scale UV stability for hard-constraint block RG in four dimensions, including large fields. Balaban's series (CMP 95, 96, 98, 99, 102, 109, 116, 119, 122) is the known structure. The literature carries no weight here: until rebuilt, each step is an open obligation. Raced by two attempts.
2. **upper-chain:** from the interface below to volume-free local bounds, a joint limit on R^4, and reconstruction on separated tests.
3. **witness:** non-triviality as defined above. Opened 2026-10-31, `parts/witness.md`.

## Interface statements

**UV-CT (draft, replaces UV-EXT).** Producer: hard-core. Consumer: upper-chain. The target lead owns the wording, and either part can request a change.

Exact statement: `parts/upper-chain.md`, Text section 7. In short, on one fixed physical torus of side 2 a_*:

- **CT1-CT3, sources.** A bound with an analytic local counterterm E(w) at reflection-periodic complex plaquette sources, Lipschitz at a physical scale, with E covariant and additive up to a cutoff-free tau on separated supports.
- **CT4, volume.** log Z_L(beta) >= (L/P)^4 log Z_Tor(beta) - c_F (L/a_*)^4, real and source-free.

All constants are independent of a and L. Non-vanishing of Z is not assumed. Alternatives that also close the chain: UV-LOC-C and IE_p (Theorems 7 and 6 there), and the real form of Theorem 7.8, which gives normalized exponentials rather than the linear field.

Why UV-EXT was dropped (upper-chain Theorems 3 and 4, Proposition 5): the variance of a block energy has a contact term of order a^-4 in physical units; a constant shift has zero momentum, so an explicit reflection-positive Gaussian family with one partition function has separated correlators from zero up to order a^-4; and a volume-uniform complex disc is an open infrared statement.

Gate at `gates/uv-ct-upper-chain-41489e4876.md`, same-model: the implications hold and UV-CT is open. CT3 carries all the separated content, E is forced close to log G, and CT4 cannot be verified at Gaussian order.

Credit: the form with a counterterm and position-dependent sources comes through `parts/hard-core--mapped.md` from the Sussman-Alpoge account. So the independent attempt now shares this interface wording with that account, though not its proofs.

**UV-OS (draft, alternative to UV-CT, not a replacement).** One-step statements at constant coupling, with no source in the RG: `parts/upper-chain.md`, Text 16. Ruling after `gates/field-tier-upper-chain-c3242879df.md`, same-model: the two are logically incomparable, so the swap is a trade and not a reduction, and both stay open. The hard core may deliver either; the induction at w = 0 is needed by both. Under UV-OS, the regular tier and the step from the mark to the moment bound hold given the clauses. The rough tier fails as written, so UV-OS does not yet deliver the moment bound: (K3) is not preserved, one clause is false in the free theory, and neither hard-core attempt comes near (GS_j)(e3).

## Model floors

model_floor worker: claude-opus-5-5@max, gpt-6-astra@max
model_floor checker: claude-opus-5-5@high, gpt-6-astra@low

The owner set Opus 5.5 as the Claude model for this target and left effort to judgment: max on the crux pushes, high at gate checks, and lower for routine work such as leaf lemmas and editing.

## Metric

Open obligations on the critical path, from `python3 scripts/lab_ops.py status <this folder>`. A new named lemma adds to it. Notes written are not progress.
