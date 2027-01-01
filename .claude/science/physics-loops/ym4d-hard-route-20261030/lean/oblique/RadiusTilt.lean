import RadiusTails

/-! Damp the contribution of a local response by the conditional
likelihood ratio. Even when the full ratio uses the other
planes, the multiplier uses only the specified region. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

variable (A : Region N) (v : Obs G N)

def densityAt := A.given ct β (rel β p i)
def responseAt := A.given ct β (Screen.jump β p i v)

theorem density_nonneg (U : Field G N) : 0 ≤ densityAt β p i A U := by
  have h := Information.Junction.le_given ct β A (-(rel β p i)) (B:=0)
    (fun V => neg_nonpos.mpr (rel_pos β p i V).le) U
  rw [map_neg,ContinuousMap.neg_apply] at h
  exact neg_nonpos.mp h

theorem den_pos (U : Field G N) : 0 < 1 + densityAt β p i A U :=
  add_pos_of_pos_of_nonneg one_pos (density_nonneg β p i A U)

def damped : Obs G N :=
  ⟨fun U => responseAt β p i A v U / (1+densityAt β p i A U),
    (responseAt β p i A v).continuous.div
      (continuous_const.add (densityAt β p i A).continuous)
      (fun U => (den_pos β p i A U).ne')⟩

theorem reads : A.reads (damped β p i A v) := by
  have g : A.reads (responseAt β p i A v) := project_kept _ _ ct β _
  have z : A.reads (densityAt β p i A) := project_kept _ _ ct β _
  intro U V
  simp only [damped,ContinuousMap.coe_mk,g U V,z U V]

theorem parts (f : Obs G N) (r : A.reads f) :
    bil β f (densityAt β p i A) = ∫ U, rel β p i U * f U ∂law G N β := by
  exact project_test _ _ ct β (rel β p i) f r

theorem shift_square (f : Obs G N) (r : A.reads f) :
    bil β (f*f) (densityAt β p i A) = Q β (moved β p i f) := by
  have b : A.reads (f*f) := by
    intro U V
    simp only [ContinuousMap.mul_apply,r U V]
  rw [parts β p i A _ b,Spatial.change]
  rfl

theorem multiply :
    responseAt β p i A v = damped β p i A v + densityAt β p i A * damped β p i A v := by
  ext U
  simp only [damped,ContinuousMap.add_apply,ContinuousMap.mul_apply,ContinuousMap.coe_mk]
  rw [← one_add_mul,mul_div_cancel₀ _ (den_pos β p i A U).ne']

#print axioms density_nonneg
#print axioms reads
#print axioms parts
#print axioms shift_square
#print axioms multiply
end Spatial
end ObliqueWilson.Time.Staple.Radius
