---
claim_id: rank_one_scattering_unitary_bounded_theorem_note_2026-12-14
claim_type: bounded_theorem
claim_type_reason: "An operator identity on complex Hilbert spaces, proved in Lean. It has no physical premise and makes no physical claim."
claim_scope: "For every complex Hilbert space E (complete inner-product space), every v in E with ||v|| = 1 and every complex s with |s| = 1, the bounded operator S = 1 + (s - 1)|v><v| is unitary. Nothing about scattering, detectors, transport or flux."
upstream_dependencies: []
runner: scripts/rank_one_scattering_unitary_2026_12_14.py
artifact_role: theorem
target_claim_id: null
target_blocker_text: null
source_of_blocker_text: null
next_trace_action: "Certify this statement with procedures/certify.md as the second pilot."
actual_current_surface_status: exact-support
target_claim_type: bounded_theorem
trace_class: direct_blocker_closure
reachability_to_target: closes
conditional_surface_status: null
hypothetical_axiom_status: null
admitted_observation_status: null
audit_required_before_effective_retained: true
bare_retained_allowed: false
---

**Type:** bounded_theorem

# Rank-one phase update is unitary

**Status:** argued. A certification pilot (`docs/ai_methodology/procedures/certify.md`).

## Statement

Let $E$ be a complex Hilbert space: a complex inner-product space that is
complete. For $v \in E$ and $s \in \mathbb{C}$ define the bounded operator

$$
S_{v,s} = 1 + (s - 1)\, |v\rangle\langle v| ,
\qquad S_{v,s}\,x = x + (s-1)\langle v, x\rangle\, v .
$$

If $\|v\| = 1$ and $|s| = 1$, then $S_{v,s}$ is unitary:
$S_{v,s}^\dagger S_{v,s} = S_{v,s} S_{v,s}^\dagger = 1$.

The dimension of $E$ is arbitrary. The inner product is linear in the second
argument, as in Mathlib.

## Lean

- Module: `formalization/excluded_walk_rank_one/RankOneScattering.lean`.
- Declaration: `RankOneScattering.scattering_unitary`. The operator is
  `RankOneScattering.scattering`, defined in the same module as
  `1 + (s - 1) • rankOne ℂ v v`.
- Joint model: `RankOneScattering.scattering_unitary_joint_model` in
  `formalization/excluded_walk_rank_one/JointModel.lean`. $E = \mathbb{C}$,
  $v = 1$, $s = i$ satisfy completeness and both norm conditions at once.

The hypotheses are the completeness instance, $\|v\| = 1$ and $|s| = 1$. All
three restrict the domain of a universally quantified statement and are part
of the certified claim, so they are `domain` hypotheses, not premises about a
system.

## Proof

The adjoint of $S_{v,s}$ is $S_{v,\bar s}$, since $|v\rangle\langle v|$ is
self-adjoint. For a unit vector, $|v\rangle\langle v|$ is a projection, so
$S_{v,s} S_{v,t} = S_{v,st}$. Hence

$$
S_{v,s}^\dagger S_{v,s} = S_{v,\bar s s} = S_{v,1} = 1,
$$

and in the other order the same, because $\bar s s = s \bar s = |s|^2 = 1$.
The Lean proof follows these steps (`scattering_adjoint`, `scattering_comp`,
`phase_conj_mul`, `scattering_one`).

## Runner

`scripts/rank_one_scattering_unitary_2026_12_14.py` builds the matrix in
dimensions 1 to 3 over Gaussian rationals and checks
$S^\dagger S = S S^\dagger = 1$ exactly. It runs two controls that must fail:
a phase off the unit circle ($s = 2$), and a vector that is not a unit vector
($\|v\|^2 = 2$). The runner is a check of instances, not a proof. The Lean
declaration is the proof.

## What this is not

This note makes no claim about the excluded-walk notes, including
`EXCLUDED_WALK_SCATTERING_FLUX_TRANSPORT_FORM_BOUNDED_THEOREM_NOTE_2026-10-11.md`:
their scattering identification, detector probabilities, transport or flux.
Those rows keep their own standing. The other declarations in the module are
not part of this claim.
