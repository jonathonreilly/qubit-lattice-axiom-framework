import WilsonPlaneCombination
import WilsonPlaneMultiplier

/-!
A temporal SU(2) plaquette just off the shared plane has a trial
with small loss once every one-site rotation has small loss.
The finite set of required rotations is independent of the box.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i < 2)
  (r : SU) (l : L.a = 5) (h : (x 2).val = 5)
variable (β : ℝ) (op : L.opposed)

def insertion : Obs G N := ⟨fun U => YangMills.Wilson.energy G U (face x hi),
  face_cont G ct (face x hi)⟩

def loss := energyOf β (remainder ct β L (insertion x hi))

theorem fixed_one (R : Region N) : R.given ct β 1 = (1 : Obs G N) := by
  ext U
  have sub : R.sub R := fun _ v => v
  rw [← R.evaluate R ct β U sub 1 (fun _ _ => rfl)]
  simpa only [ContinuousMap.one_apply,mul_one] using R.normalize R ct β U sub

theorem constant :
    energyOf β (remainder ct β L (1-insertion x hi)) = loss L x hi β := by
  have a : remainder ct β L 1 = 0 := by
    rw [remainder,LinearMap.sub_apply,fixed_one,fixed_one,sub_self]
  rw [map_sub,a,zero_sub,loss]
  simp only [energyOf,ContinuousMap.neg_apply,neg_mul_neg]

include l h op in
theorem face_le {ι : Type} [Fintype ι] (c : ι → ℝ) (u : ι → SU)
    {ε D : ℝ} (approx : ∀ t, |τ t - ∑ j, c j * TraceApprox.shifted β (u j) t| ≤ ε)
    (bd : ∀ j, errorAt ct β (leg i (u j)) N 2 ≤ D) :
    loss L x hi β ≤ 8*ε^2 + 2*bill c (cap β)*D := by
  let f := fun j => halfRatio ct β (leg i (u j)) x L true * correction L x hi (u j) β
  rw [← constant]
  refine combination ct β L c f _ ?_ ?_
  · intro j
    have a := compensated ct β L l (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
      op (leg i (u j)) x h _ (correction_read L x hi (u j) l h β)
      (correction_bound L x hi (u j) β)
    exact a.trans (mul_le_mul_of_nonneg_left (bd j) (sq_nonneg _))
  intro U
  have k : (1-insertion x hi : Obs G N) U = τ (Response.loop (face x hi) U) := by
    change 1 - (1-τ (Response.loop (face x hi) U)) = _
    ring
  rw [k,ContinuousMap.sum_apply]
  simp only [f,ContinuousMap.smul_apply,smul_eq_mul,multiplier L x hi _ l h β]
  exact approx _

#print axioms constant
#print axioms face_le
end ObliqueWilson.Time.Temporal
