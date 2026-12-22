# One light left-handed 16 on a lattice with exact on-site Spin(10): written proofs for supplied fermion Hamiltonians and for nearest-neighbour time steps, almost stationary with one pure state or exactly stationary with a mixed state

Date: 2026-12-22

This is a research record on supplied models. No axiom of this repository enters. It adds no row to the audit ledger and has no audit status. Landing it grants no standing.

## What is proved in the texts

The question: can a local lattice Hamiltonian have an on-site `Spin(10)` symmetry, a unique symmetric ground state, and one left-handed Weyl field in the 16-dimensional half-spin representation as its only light excitation, with no mirror partner?

| Statement | Text | In plain words |
|---|---|---|
| Theorem A | [parts/w2h.md](parts/w2h.md) | A fermion model coupled to a fixed unit 10-vector field. For a fine enough lattice, all modes except one light 16 have a gap, for every field of the stated interpolated class |
| Theorem B | same | The 10-vector field fluctuates. There is one symmetric ground state, and below a fixed energy the spectrum is that of one free left-handed 16. Interactions decay faster than any power |
| Theorem C | same | The same with a finite-dimensional register in place of the 10-vector field |
| Theorem D | [parts/w2-finite-range.md](parts/w2-finite-range.md) | Strictly finite range. The rescaled low-energy spectrum and the two-point function converge to those of one free left-handed 16 |
| Theorem E | [parts/w2-nn.md](parts/w2-nn.md) | Fermions only. Quadratic hopping between nearest-neighbour cells and even interactions inside a cell, with the same low-energy conclusions |
| Corollary of E | same | Two-site symmetric gates in six layers whose generators add up to this Hamiltonian |
| Theorem F | [parts/w2-tick.md](parts/w2-tick.md) | A discrete time step `U` of size `tau`: ten layers of symmetric gates on nearest-neighbour bonds. For each even order `N` there is a Hamiltonian with the same low-energy conclusions whose ground state changes, under `U`, by at most a constant times `tau^(N+1)` per unit time in local observables, up to a power of the elapsed time. Along step sizes that shrink with the length scale, the two-point function under `U` converges to the free left-handed one |
| Theorem G | [parts/w2-static.md](parts/w2-static.md) | A different, simpler law. The time step reads local registers and never changes them, so the fermions are free in each register configuration. At one fixed small step there is an **exactly** stationary, symmetric state, also on the infinite lattice, and smeared correlations of the light field converge to those of a free left-handed 16. In every register configuration no other low one-particle branch exists. The state is **mixed**. With finite registers the symmetry supplied is a finite subgroup of `Spin(10)`; with full `Spin(10)` the register is a continuous classical variable |
| Proposition H | same | Conserved finite registers and a connected symmetry group cannot give a single light left-handed 16 in every register configuration, when the time step is quadratic in the fermions for fixed registers, under the stated spectral conditions |

The bounds are uniform in the volume, for even side length. Constants such as the cell size, the register size and the coefficients exist but are not computed. The cell of Theorem E contains many modes.

## What is not proved

- **No gauge field.** `Spin(10)` is a global on-site symmetry here. Nothing is said about the gauged model.
- **No pure state that is exactly stationary under a discrete time step.** In Theorem F the state is pure on each finite torus but stationary only up to a small error; it depends on the order `N`, and nothing is shown for all times at a fixed step. In Theorem G the state is exactly stationary but mixed.
- **No symmetric mass generation in the usual sense for a time step.** In Theorem G the registers are frozen disorder: each configuration breaks the symmetry and only the average restores it. The registers are conserved, so they also add zero-frequency fluctuations that no free Weyl field has.
- **No scaling limit for one fixed time step with interacting fermions.** In Theorem F the step size shrinks with the length scale. Theorem G has the limit at a fixed step, for its law.
- In Theorem F the state is the ground state of an effective Hamiltonian. It is not shown to be the ground state of the sum of the gate generators.
- **No infinite-volume state for Theorems A to F.** Those statements are for finite tori, uniformly in the size. Theorem G has one.
- **No derivation of the content.** The fermions, the number of modes, the symmetry and the Hamiltonian are supplied. This record does not show that they follow from the axioms, and it closes no open gate of the framework.
- One family only. The model named P16 in the first text stays conditional on a table in Craig's paper that was not re-proved. The theorems use the other model, S16.

## Verification

| Item | How it is verified | Not verified |
|---|---|---|
| Clifford map, `Spin(10)` covariance, no invariant in the symmetric square of the 16 | exact integer computation, [runners/exact_algebra.py](runners/exact_algebra.py), with an `SU(5)` control that must give 1 | |
| Chain construction in Theorem E (light level at zero, order of vanishing) | one-dimensional check in 50-digit arithmetic, [runners/chain_check.py](runners/chain_check.py), with a control that must fail; it illustrates and proves nothing in three dimensions | the three-dimensional statement is by written proof |
| One-body part of Theorem F | floating-point example in three dimensions, [runners/tick_one_body.py](runners/tick_one_body.py), with a control that breaks the mirror symmetry. It prints values and does not test them; a guide only | the statement is by written proof |
| Theorem G: group theory of the finite example, low-momentum expansion, lowest levels | [runners/static_register_tick.py](runners/static_register_tick.py): exact integer count of the group invariants; floating-point expansion and lowest levels of a smaller four-flavour model at two random register configurations, with two controls. A guide only | the statement is by written proof |
| Theorems A to G, Proposition H, Lemmas 1 to 19 | read line by line and re-derived step by step by gpt-6.3-astra at maximum effort, on another provider than the author | **open obligation: no Lean proof and no exact compute check of the analytic estimates** |

The four reports are stored unchanged: [Theorems A to D](reports/w2h-finite-range-e4ea54138cad.md), [Theorem E](reports/w2-nn-e4ea54138cad.md), [Theorem F](reports/w2-tick-97b8e0558e77.md) and [Theorem G with Proposition H](reports/w2-static-410fe67b97.md). Each took the earlier theorems as premises. They name the texts by SHA-256:

```text
595a1e2e001ef93a62f5ae821ad8d5d7f932baec08c33adf4fde01d87e000c90  parts/w2h.md
643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e  parts/w2-finite-range.md
a5fb23a1efaf51a12341f651c5d391479fb74fad84fbef3c7af2ce36203dbadc  parts/w2-nn.md
e9d4022ce6fd5dfd29ec7da20a239500019dbf87edfee175bcd4564658d1ad4f  parts/w2-tick.md
0e2be4ab2ca7d947b6fee0faa9f78b745e828bd56665b6dfb5652139fdf889fa  parts/w2-static.md
```

Earlier versions were found wrong and repaired. The faults: a quantifier over reference fields in Theorem B, uniformity in the volume in Theorem C, a claim of smallness at every spatial order in Theorem D, most of the first proof of Theorem E, and in Theorem F a residue wrongly said not to depend on the step size and a wrong order of quantifiers. In Theorem G: an ambiguous root in the choice of an angle, gates of the continuous version that are not unitaries of the stated algebra, spectral windows ending on a level, and missing hypotheses in Proposition H. The earlier reports and the check records are on the branch `claude/w2-light16-20261221`, in `.claude/science/physics-loops/w2-light16-20261221/checks/`. Several repairs use estimates which a checker proposed. The final versions of Theorems E, F and G were each read by a new session. The checker of the final version of Theorems A to D had also read the version before it.

Two wording faults are known and left in place, so that the hashes above stay valid. In `parts/w2-nn.md`, line 109, the condition `N^2 >= 1/2` alone is not enough for the velocity bound quoted there. The order in which the constants are chosen gives the bound. The Theorem E report explains this under Claim 1. In `parts/w2-tick.md`, line 93, the lower bound on `|d_tau(p)|` holds for the momenta changed in that step, `|p| <= mu/2`, not for all momenta.

Three cautions on section 6 of `parts/w2-static.md`, from its report. The discussion of superpositions of register configurations applies to the version with finite registers only. The remark that finite registers and a continuous group cannot be combined holds under the hypotheses of Proposition H: a continuous symmetry that acts trivially on the registers can be present in addition, and the report gives an example with `Spin(6)`. The speed `v` is in units of the fine lattice.

## Reading notes

- "W2", "SMG1", "NN-a" and "R-GEN" in the texts are names from the repository's planning notes for the chirality question. The theorems do not depend on them.
- The lines `lead`, `lease_until` and `Obligations` at the top of each text are working fields, kept because the files are byte-identical to the checked ones. The standing is stated above, not there.
- The logs which the texts name are the runner caches here: [exact_algebra](../../logs/runner-cache/exact_algebra.txt), [chain_check](../../logs/runner-cache/chain_check.txt), [tick_one_body](../../logs/runner-cache/tick_one_body.txt), [static_register_tick](../../logs/runner-cache/static_register_tick.txt).
- Run a script with, for example, `python3 research/chirality-light-16/runners/exact_algebra.py` from the repository root. `tick_one_body.py` needs numpy; `static_register_tick.py` needs numpy and scipy, and takes about a minute.

## Authorship and credit

Written by Anthropic Claude Opus 5.6. Checked by OpenAI gpt-6.3-astra. An intermediate version of Theorem E was also read by Anthropic Claude Fable 5.2.

The construction follows N. Craig, "Hamiltonian Formulation of Chiral Lattice Gauge Theories" (December 2026), which this record simplifies and changes; the list of differences is at the end of `parts/w2h.md`. The mechanism, giving mirror fermions a gap by symmetric interactions, goes back to work of Eichten and Preskill, Kitaev, and Wen. The time-step estimate follows the theory of fast periodic driving of Abanin, De Roeck, Ho and Huveneers and of Kuwahara, Mori and Saito. The estimates use methods of Kato, Lieb and Robinson, Hastings, Bachmann, Michalakis, Nachtergaele and Sims, Nachtergaele, Sims and Young, and Michalakis and Zwolak. Theorem G uses Wilson's mass term, the argument of Nielsen and Ninomiya, and the idea, as in Kitaev's honeycomb model, of a model that is free in each sector of conserved local variables; symmetry that holds only on average over disorder is studied by Ma and Wang (arXiv:2209.02723). No claim of priority is made.

Earlier work here: [`SPIN10_SYMMETRIC_ATOMIC_GAPS_MIRROR_BOUNDARY_PROJECTION_AND_CURRENT_RESPONSE`](../../docs/SPIN10_SYMMETRIC_ATOMIC_GAPS_MIRROR_BOUNDARY_PROJECTION_AND_CURRENT_RESPONSE_BOUNDED_THEOREM_NOTE_2026-09-14.md) gives an exact symmetric gap for one site and shows that freezing such sites on a Wilson slab leaves partner modes. It leaves a chiral many-body phase at finite coupling as an open obligation. The model here is a different one.
