import RadiusFeatureSeries

/-! A polynomial multiplier is charged to one layer for each coordinate. Products add degrees. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} {D F : Fn N} {ι : Type} [Fintype ι] (X : ι → Fn N)
  (u : ∀ i, Upper B (X i))

structure Price (B : ℕ) (X : ι → Fn N) (d : ℕ) (C : ℝ) (P : Fn N) : Prop where
  pos : 0 ≤ C
  upper : Upper B P
  bound : ∀ D, RP B D → ∀ F, Upper B F →
    energy D (fun U => P U * F U) ≤ C * energy (layer X D d) F

variable {n m : ℕ} {C E : ℝ} {P Q : Fn N} {X}

include u in
theorem coordinate (i : ι) : Price B X 1 1 (X i) := by
  refine ⟨zero_le_one,u i,?_⟩
  intro D z F a
  rw [one_mul,layer_step X u z.c a 0,layer_zero]
  exact single_le_sum (fun j _ => z.pos _ ((u j).mul a)) (mem_univ i)

theorem scalar (x : ℝ) (b : |x| ≤ 1) : Price B X 0 1 (fun _ => x) := by
  refine ⟨zero_le_one,⟨continuous_const,fun _ _ _ => rfl⟩,?_⟩
  intro D z F a
  have e (U) : D U * (x * F U * (x * F (J U))) =
      x^2 * (D U * (F U * F (J U))) := by ring
  rw [layer_zero,one_mul]
  have s : x^2 ≤ 1 := by simpa only [sq_abs,one_pow] using pow_le_pow_left₀ (abs_nonneg _) b 2
  unfold energy
  simp_rw [e,integral_const_mul]
  exact mul_le_of_le_one_left (z.pos _ a) s

include u

theorem Price.mul (p : Price B X n C P) (q : Price B X m E Q) :
    Price B X (n+m) (C*E) (fun U => P U * Q U) := by
  refine ⟨mul_nonneg p.pos q.pos,p.upper.mul q.upper,?_⟩
  intro D z F a
  have v : layer X (layer X D n) m = layer X D (n+m) := by
    funext U
    rw [layer,layer,layer,add_comm,pow_add,mul_assoc]
  have e := q.bound _ (layer_rp X u z n) _ a
  rw [v] at e
  simp only [mul_assoc]
  exact (p.bound _ z _ (q.upper.mul a)).trans (mul_le_mul_of_nonneg_left e p.pos)

theorem Price.relax (p : Price B X n C P) (h : C ≤ E) : Price B X n E P := by
  refine ⟨p.pos.trans h,p.upper,?_⟩
  intro D z F a
  exact (p.bound D z F a).trans (mul_le_mul_of_nonneg_right h ((layer_rp X u z n).pos F a))

#print axioms coordinate
#print axioms scalar
#print axioms Price.mul
#print axioms Price.relax
end Seam
end ObliqueWilson.Time.Staple.Radius
