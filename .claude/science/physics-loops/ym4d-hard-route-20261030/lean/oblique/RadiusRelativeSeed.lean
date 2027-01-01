import RadiusChannelCriterion

/-! The lag-three Wilson witness gives a fixed power of any calibrated propagation rate. Keep the exponent independent of the side and coupling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Averages

theorem seed_exponent : ∃ D : ℕ, 1 ≤ D ∧
    ∀ (N B : ℕ) [NeZero N], N = 2*B → 4 ≤ B →
    ∀ β : ℝ, 0 < β → β ≤ 1/64000 → ∃ q : ℝ, 2 ≤ q ∧ 16000*|β| * q ≤ 1 ∧
      4 ≤ q^D * |V β (clover N) 3| := by
  obtain ⟨k,w⟩ := pow_unbounded_of_one_lt (4/Seam.third_constant) (by norm_num : (1:ℝ) < 2)
  refine ⟨k+15*26,by omega,?_⟩
  intro N B nz per size β bp small
  obtain ⟨q,h,price,cal⟩ := choose_rate bp (by rwa [abs_of_pos bp])
  refine ⟨q,h,price,?_⟩
  have a := ((div_lt_iff₀ Seam.third_constant_pos).mp w).le
  have b := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by norm_num) h k)
    Seam.third_constant_pos.le
  have p : 0 < q := by linarith
  have v := (Seam.uniform_third β per size bp.le small).trans (le_abs_self _)
  have e := mul_le_mul_of_nonneg_left (one_le_pow₀ (n:=26) cal)
    (show 0 ≤ q^k * Seam.third_constant by have := Seam.third_constant_pos; positivity)
  rw [mul_one,mul_pow] at e
  rw [pow_add,pow_mul]
  refine ((a.trans b).trans e).trans ?_
  apply le_trans _ (mul_le_mul_of_nonneg_left v (by positivity))
  exact le_of_eq (by ring)

#print axioms seed_exponent
end Channel
end ObliqueWilson.Time.Staple.Radius
