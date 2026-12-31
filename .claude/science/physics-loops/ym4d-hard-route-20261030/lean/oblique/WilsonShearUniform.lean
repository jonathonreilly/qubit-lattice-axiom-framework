import WilsonShearEnergy

/-! The coefficient β may now run with the cutoff. These are
lattice bounds before applying powers of the mesh. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B) (bp : 0 ≤ β)

include per bp

theorem uniform_plane {c : Site N → ℝ} (s : supported [2,0] c) :
    β^2 * Q β (expand c (clover N)) ≤ 4246732800 * norm2 c := by
  have p : 0 ≤ norm2 c := sum_nonneg fun _ _ => sq_nonneg _
  apply (mul_le_mul_of_nonneg_left (plane β per s) (sq_nonneg β)).trans
  linarith only [mul_le_mul_of_nonneg_right (coupling_bound β per bp) p]

theorem uniform_sum {c : Site N → ℝ} (s : supported [0] c) :
    β^2 * (∑ d ∈ range B,
      |cross β 2 (expand c (clover N)) (expand c (clover N)) (2*d)|) ≤
      2123366400 * norm2 c := by
  have p : 0 ≤ norm2 c := sum_nonneg fun _ _ => sq_nonneg _
  apply (mul_le_mul_of_nonneg_left (along β per s) (sq_nonneg β)).trans
  linarith only [mul_le_mul_of_nonneg_right (coupling_bound β per bp) p]

theorem uniform_pair {t : ℕ} (ht : 8 ≤ t) (fit : t ≤ B) :
    ((t:ℝ)-7) * β^2 * |V β (clover N) t| ≤ 33177600 := by
  have a : 0 ≤ chi β B 2 (clover N) := div_nonneg (nonneg β _) (Nat.cast_nonneg B)
  have k := mul_le_mul_of_nonneg_left (distance β per odd ht fit) (sq_nonneg β)
  linarith only [k,mul_nonneg (sq_nonneg β) a,coupling_bound β per bp]

theorem uniform_row {t : ℕ} (ht : 8 ≤ t) (fit : t ≤ B) {c : Site N → ℝ}
    (s : supported [0] c) :
    ((t:ℝ)-7) * β^2 * |V β (expand c (clover N)) t| ≤ 1061683200 * norm2 c := by
  have a : 0 ≤ chi β B 2 (expand c (clover N)) := div_nonneg (nonneg β _) (Nat.cast_nonneg B)
  have h := odd_sum (j:=2) (Or.inr rfl) (fun x e => s x e 2 (by decide))
  rw [self] at h
  have r := Shear.tensor β per (by simp : ∀ i : Fin 4, i ∈ [0] → i = 0 ∨ i = 2) s
  norm_num at r
  have q := mul_le_mul_of_nonneg_left r (sq_nonneg β)
  have p : 0 ≤ norm2 c := sum_nonneg fun _ _ => sq_nonneg _
  have k := mul_le_mul_of_nonneg_left (distance β per h ht fit) (sq_nonneg β)
  linarith only [k,mul_nonneg (sq_nonneg β) a,q,
    mul_le_mul_of_nonneg_right (coupling_bound β per bp) p]

#print axioms uniform_plane
#print axioms uniform_sum
#print axioms uniform_pair
#print axioms uniform_row
end ObliqueWilson.Time.Shear
