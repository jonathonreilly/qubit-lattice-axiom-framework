import ArmWeightedPeel

/-! An explicit finite-volume rate for the prescribed update.
The ratio may be extremely large and is used only to choose
a sufficient number of steps. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

def allowance (f : Obs G N) := count N * (ratio β N * Q β f)

theorem quantitative (f : Obs G N) (m : ℕ) :
    m * (Q β (run β D m f) - Q β (D.given ct β f)) ≤ allowance β f := by
  let g := D.given ct β f
  have a : D.reads g := project_kept _ _ ct β f
  have z : D.given ct β (f-g) = 0 := by
    rw [map_sub,Cylinder.self_given β D _ a,sub_self]
  obtain ⟨v,c,d,h⟩ := bounded_decomposition β D (f-g) z
  have fixed (k : ℕ) : run β D k g = g := by
    induction k with
    | zero => simp [run]
    | succ k ih => rw [step,ih,fixes β D a]
  have b := descent β D c m
  have e : Q β (run β D m f - g) = Q β (run β D m f) - Q β g := distance β D f m
  rw [← d,map_sub,fixed,e] at b
  have t : Q β (f-g) ≤ Q β f := by
    have u : bil β g f = Q β g := pair_project ct β D g a f
    rw [dual_difference,u,two_mul,add_sub_cancel_right]
    exact sub_le_self _ (nonneg β _)
  exact b.trans (mul_le_mul_of_nonneg_left (h.trans
    (mul_le_mul_of_nonneg_left t (zero_le_one.trans (ratio_ge β)))) count_pos.le)

def duration (f : Obs G N) (w δ : ℝ) : ℕ := ⌈w * allowance β f / δ⌉₊ + 1

theorem timed (f : Obs G N) {w δ : ℝ} (hw : 0 < w) (hd : 0 < δ) :
    w * Q β (run β D (duration β f w δ) f) ≤ w * Q β (D.given ct β f) + δ := by
  let m := duration β f w δ
  have a : w * allowance β f ≤ (m:ℝ) * δ :=
    (div_le_iff₀ hd).mp ((Nat.le_ceil _).trans (Nat.cast_le.mpr (Nat.le_succ _)))
  have b : 0 < (m:ℝ) := by unfold m duration; positivity
  apply le_of_mul_le_mul_left _ b
  change (m:ℝ) * (w * Q β (run β D m f)) ≤ _
  linarith only [a,mul_le_mul_of_nonneg_left (quantitative β D f m) hw.le]

#print axioms quantitative
#print axioms timed
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
