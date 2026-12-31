import WilsonPlaneSpatialLeg
import WilsonPlaneCombination

/-! A gauge-invariant contraction in directions 2 and 3, with
one forward plaquette in each plane. No continuum normalization. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]

variable (L : Slab N) (l : L.a = 5) {s : ℕ} (sp : 1 ≤ s)
  (β w : ℝ) {D : ℝ}
  (e : ∀ i : Fin 4, ∀ hi : i < 2, ∀ j : Fin 3,
    energyOf β (residue β L s (w • component j i N hi)) ≤ D)

include l sp e in
theorem mixed_bound (i : Fin 4) (hi : i < 2) :
    energyOf β (residue β L s (w • mixed i N hi)) ≤ 9*D := by
  let f := fun j => residue β L s (w • (component j i N hi * spatialComponent j i N hi))
  have a : energyOf β (∑ j, f j) ≤ 3 * ∑ j, energyOf β (f j) := by
    simpa using Junction.sum_cost ct β (fun _ => (1:ℝ)) f
  have b : ∑ j, energyOf β (f j) ≤ ∑ _ : Fin 3, D :=
    sum_le_sum fun j _ => (product_bound L l sp i hi j β w).trans (e i hi j)
  rw [mixed,Finset.smul_sum,map_sum]
  refine a.trans ?_
  simp only [sum_const,card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_ofNat] at b
  linarith only [b]

def current (N : ℕ) : Obs G N := mixed 0 N (by decide) + mixed 1 N (by decide)

omit [NeZero N] in
theorem invariant_current : Band.invariant (current N) := by
  intro h U
  rw [current,ContinuousMap.add_apply,ContinuousMap.add_apply,
    mixed_invariant _ _ h U,mixed_invariant _ _ h U]

include l sp e in
theorem current_bound :
    energyOf β (residue β L s (w • current N)) ≤ 36*D := by
  rw [current,smul_add,map_add]
  apply (SlabEnergy.triangle ct β _ _).trans
  linarith only [mixed_bound L l sp β w e 0 (by decide),
    mixed_bound L l sp β w e 1 (by decide)]

#print axioms invariant_current
#print axioms mixed_bound
#print axioms current_bound
end ObliqueWilson.Time.Tangent
