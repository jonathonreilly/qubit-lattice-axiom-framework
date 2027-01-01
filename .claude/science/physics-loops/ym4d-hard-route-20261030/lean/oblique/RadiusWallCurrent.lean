import RadiusWallSlope

/-! Correct the shear before reflecting. Each of its twelve terms has an orientation on the first spatial slice. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

variable (j : Fin 3) (i : Fin 4)

def ray (N : ℕ) [NeZero N] := corrected β j i N + Ward.signal β j i N

def both (N : ℕ) [NeZero N] : Obs G N :=
  ray β j i N + ⟨fun U => ray β j i N (Ward.mirror i U),
    (ray β j i N).continuous.comp ((field_cont i).comp (Wall.rev_cont.comp (field_cont i)))⟩

def current (N : ℕ) [NeZero N] :=
  ∑ j : Fin 3, (both β j 1 N + both β j 3 N)

def contact (N : ℕ) [NeZero N] : Obs G N :=
  corrected β j i N + ⟨fun U => corrected β j i N (Ward.mirror i U),
    (corrected β j i N).continuous.comp ((field_cont i).comp (Wall.rev_cont.comp (field_cont i)))⟩

theorem decomposition :
    current β N = (4*β) • clover N +
      ∑ j : Fin 3, (contact β j 1 N + contact β j 3 N) := by
  ext U
  simp only [current,ContinuousMap.sum_apply,ContinuousMap.smul_apply,smul_eq_mul,
    ContinuousMap.add_apply,← four_terms,← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  simp only [both,contact,ray,Ward.backward,ContinuousMap.add_apply,ContinuousMap.coe_mk]
  ring

theorem ray_value (U : Field G N) : ray β j i N U =
    (Ward.score β j i U + β * Wall.impulse j 2 i true U) * mag j i N U + slope j i N U := by
  simp only [ray,corrected,Ward.signal,ContinuousMap.add_apply,ContinuousMap.coe_mk]
  ring

theorem both_value (U : Field G N) :
    both β j i N U = ray β j i N U + ray β j i N (Ward.mirror i U) := rfl

#print axioms decomposition
#print axioms ray_value
#print axioms both_value
end Surface
end ObliqueWilson.Time.Staple.Radius
