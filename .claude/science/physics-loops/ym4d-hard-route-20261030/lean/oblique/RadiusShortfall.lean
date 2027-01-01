import RadiusSpread

/-! The explicit full plane rate cannot pay the constant
required by Supply on expanding lattices. This concerns the
proved rate. Larger valid rates are not excluded. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

theorem area (h : j < N) : (plane N j).card = N^3 := by
  apply le_antisymm (Strip.area N j)
  let f := fun u : Fin 3 → ZMod N => ![u 0,u 1,(j : ZMod N),u 2]
  have b : (univ : Finset (Fin 3 → ZMod N)).card ≤ (plane N j).card := by
    apply card_le_card_of_injOn f
    · intro u _
      exact mem_filter.mpr ⟨mem_univ _,ZMod.val_natCast_of_lt h⟩
    intro u _ v _ e
    funext i
    fin_cases i
    · exact congrFun e 0
    · exact congrFun e 1
    · exact congrFun e 3
  simpa [plane,ZMod.card] using b

theorem small (h : j < N) : perSite β N j ≤ 1/(N:ℝ)^6 := by
  let D := plane N j
  have m : 1 ≤ price β D := Real.one_le_exp_iff.mpr (by positivity)
  have b : 1 ≤ budget β D := one_le_mul_of_one_le_of_one_le
    (one_le_mul_of_one_le_of_one_le (by norm_num) (Response.scale_ge _)) m
  have t : 1 ≤ fee β := by unfold fee limitAt; linarith only [Real.exp_pos (Real.sqrt (320*|β|))]
  have l : (N:ℝ)^6 ≤ chargeFor β D := by
    calc
      _ = ((D.card:ℝ))^2 := by unfold D; rw [area h,Nat.cast_pow,← pow_mul]
      _ ≤ (4*((D.card:ℝ)+1))^2 := pow_le_pow_left₀ (by positivity) (by linarith) _
      _ ≤ _ := le_mul_of_one_le_right (sq_nonneg _) (one_le_mul_of_one_le_of_one_le b t)
  have hn : 0 < N := Nat.pos_of_ne_zero (NeZero.ne N)
  rw [perSite,← one_div]
  exact one_div_le_one_div_of_le (by positivity) l

theorem short {C : ℝ} (z : 0 ≤ C) (h : C < N) {s : ℕ} (le : s ≤ N)
    (J : ℕ → ℕ) (r : ℕ → ℝ) (pay : ∀ i < s, J i < N ∧ r i ≤ perSite β N (J i)) :
    C * ∑ i ∈ range s, r i < 1 := by
  have k : (1:ℝ) ≤ N := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr (NeZero.ne N)
  have u := sum_le_sum (s:=range s) fun i b =>
    (pay i (mem_range.mp b)).2.trans (small β (pay i (mem_range.mp b)).1)
  rw [sum_const,nsmul_eq_mul,card_range] at u
  refine lt_of_le_of_lt (mul_le_mul_of_nonneg_left u z) ?_
  rw [← mul_assoc,← mul_div_assoc,mul_one,div_lt_one (by positivity)]
  have b : (s:ℝ) ≤ N := by exact_mod_cast le
  exact (mul_le_mul_of_nonneg_left b z).trans_lt
    ((mul_lt_mul_of_pos_right h (by positivity)).trans_le
      (by rw [← sq]; exact pow_le_pow_right₀ k (by decide)))

#print axioms area
#print axioms small
#print axioms short
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
