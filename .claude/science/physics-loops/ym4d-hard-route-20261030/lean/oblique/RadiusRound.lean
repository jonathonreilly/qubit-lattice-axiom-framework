import RadiusBudget

/-! The score is rounded at one half. Approximate closed
thresholds by continuous scores from above, allowing atoms. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Sweep
variable {a b s i j : ℕ}

open Filter Topology

theorem unit_soft (i n : ℕ) (x : ℝ) : 0 ≤ soft i n x ∧ soft i n x ≤ 1 :=
  ⟨le_max_left _ _,max_le zero_le_one (min_le_left _ _)⟩

theorem approach (x y : Obs G N) (i : ℕ) :
    Tendsto (fun n => Q β (smooth x i n - smooth y i n)) atTop
      (𝓝 (err β (flag x i) (flag y i))) := by
  let μ := law G N β
  let d n := smooth x i n - smooth y i n
  let F n (U : Field G N) := d n U * d n U
  have b (n : ℕ) : ∀ᵐ U ∂μ, ‖F n U‖ ≤ 1 := by
    apply ae_of_all
    intro U
    have a := unit_soft i n (x U)
    have c := unit_soft i n (y U)
    have h : |d n U| ≤ 1 := by
      change |soft i n (x U) - soft i n (y U)| ≤ 1
      rw [abs_le]
      constructor <;> linarith only [a,c]
    unfold F
    rw [Real.norm_eq_abs,abs_mul]
    exact mul_le_one₀ h (abs_nonneg _) h
  have l : ∀ᵐ U ∂μ, Tendsto (fun n => F n U) atTop (𝓝 |flag x i U - flag y i U|) := by
    apply ae_of_all
    intro U
    apply (tendsto_const_nhds (x:=|flag x i U - flag y i U|)).congr'
    filter_upwards [exact_bit (x U) i,exact_bit (y U) i] with n h k
    change |bit (x U) i - bit (y U) i| = (soft i n (x U) - soft i n (y U)) *
      (soft i n (x U) - soft i n (y U))
    rw [h,k]
    unfold bit
    split_ifs <;> norm_num
  exact tendsto_integral_of_dominated_convergence (F:=F)
    (f:=fun U => |flag x i U - flag y i U|) (fun _ => (1:ℝ))
    (fun n => (mul_int μ (d n) (d n)).aestronglyMeasurable) (integrable_const _) b l

def roundScore (z : Obs G N) (i : ℕ) : Obs G N :=
  ⟨fun U => z U + ((i:ℝ)+1) - 1/2, by fun_prop⟩

theorem pointwise (x v z : ℝ) (i : ℕ) :
    |bit x i - bit (z + ((i:ℝ)+1) - 1/2) i| ≤ 4 * (|bit x i - v| + (v-z)*(v-z)) := by
  unfold bit
  split_ifs <;> norm_num
  · exact add_nonneg (abs_nonneg _) (mul_self_nonneg _)
  · linarith [le_abs_self (1-v),sq_nonneg (v-z-1/2)]
  · linarith [le_abs_self v,sq_nonneg (z-v-1/2)]
  · exact add_nonneg (abs_nonneg _) (mul_self_nonneg _)

#print axioms approach
#print axioms pointwise
end Sweep
end ObliqueWilson.Time.Staple.Radius
