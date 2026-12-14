---
claim_id: finite_total_mass_bound_bounded_theorem_note_2026-12-14
claim_type: bounded_theorem
claim_type_reason: "A finite real inequality, proved in Lean. It has no physical premise and makes no physical claim."
claim_scope: "For every finite index set s, real m and real functions e, u on the indices: if 0 <= e_i and m^2 <= e_i^2 - u_i^2 for every i in s, then (|s| m)^2 <= (sum_{i in s} e_i)^2 - (sum_{i in s} u_i)^2. The empty family is included. Nothing about dispersion, spectra, filters, locality or physical realization."
upstream_dependencies: []
runner: scripts/finite_total_mass_bound_2026_12_14.py
artifact_role: theorem
target_claim_id: null
target_blocker_text: null
source_of_blocker_text: null
next_trace_action: "Certify this statement with procedures/certify.md as the first pilot."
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

# Finite total-mass bound

**Status:** argued. A certification pilot (`docs/ai_methodology/procedures/certify.md`).

## Statement

Let $s$ be a finite index set, $m$ a real number, and $e, u$ real functions
on the indices. Assume, for every $i \in s$,

$$
e_i \ge 0, \qquad m^2 \le e_i^2 - u_i^2 .
$$

Then

$$
\bigl(|s|\, m\bigr)^2 \;\le\; \Bigl(\sum_{i\in s} e_i\Bigr)^2 - \Bigl(\sum_{i\in s} u_i\Bigr)^2 .
$$

The statement includes the empty family (both sides are zero). It does not
assume $m > 0$ or $s \neq \emptyset$.

## Lean

- Module: `formalization/current_mass_threshold/MassThreshold.lean`.
- Declaration: `CurrentMassThreshold.finite_total_mass_bound`.
- Joint model: `CurrentMassThreshold.finite_total_mass_bound_joint_model` in
  `formalization/current_mass_threshold/JointModel.lean`. Two indices,
  $m = 1$, $e_i = 1$, $u_i = 0$, satisfy both hypotheses at once.

The hypotheses `he` and `hm` restrict the domain of a universally
quantified statement. The certified claim includes them, so they are
`domain` hypotheses, not premises about a system.

## Proof

For each pair $i, j \in s$, the identity

$$
(e_i e_j - u_i u_j)^2 = (e_i^2 - u_i^2)(e_j^2 - u_j^2) + (e_i u_j - e_j u_i)^2
$$

gives $(e_i e_j - u_i u_j)^2 \ge m^4$. The hypotheses give $|u_i| \le e_i$,
so $e_i e_j - u_i u_j \ge 0$, and hence $e_i e_j - u_i u_j \ge m^2$. Sum over
all ordered pairs, cross terms included:

$$
|s|^2 m^2 \le \sum_{i,j\in s} (e_i e_j - u_i u_j)
= \Bigl(\sum_i e_i\Bigr)^2 - \Bigl(\sum_i u_i\Bigr)^2 .
$$

The Lean proof follows these steps (`reverse_minkowski_identity`,
`pair_lower_bound`, then `finite_total_mass_bound`).

## Runner

`scripts/finite_total_mass_bound_2026_12_14.py` checks the inequality in exact
rational arithmetic on the joint model and on fixed families. It runs two
controls that must fail:

- mixed-sign energies ($e = (1, -1)$, $u = 0$, $m = 1$): the right side is
  $0$, the left side $4$, so the sign hypothesis is needed;
- the sum without cross terms ($\sum_i (e_i^2 - u_i^2) = 2$ against $4$ for
  the joint model), so the cross terms carry the bound.

The runner is a check of instances, not a proof. The Lean declaration is the
proof.

## What this is not

This note makes no claim about the parent note
`CURRENT_MASS_FILTER_BOUNDED_THEOREM_NOTE_2026-10-12.md`: its dispersion,
spectral windows, filters, locality or physical realization. That row keeps
its own standing.
