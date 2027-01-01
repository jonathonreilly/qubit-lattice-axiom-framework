import RadiusKernelRatio

/-! A normalized boundary pairing controls the unmodified lag-three clover. Keep the degree in the exponent. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B) (bp : 0 ≤ β)
  {s : Slots N} {d : ℕ} {C : ℝ} {P : Fn N}

def pairing (β : ℝ) (B : ℕ) (s : Slots N) (P : Fn N) :=
  moment (reduced β B s) (fun U => P U * source U) / Split.Z G N β

include per size bp
theorem lag_three (small : β * s.card ≤ 1) (b : β ≤ 1)
    (h : d ≤ 16) (p : Price B (selected B s) d C P) :
    β^16 * pairing β B s P ^ 2 ≤
      (Nat.factorial 16 : ℝ) * 3 * C * V β (clover N) 3 := by
  have z := reduced_rp β per bp s
  have a := source_upper per size
  have k := price_cap β (selected_upper per s) p z bp b a h
  rw [restored β per s,full_pair β per size] at k
  have w := (extend_rp β _ (selected_upper per s) z bp).pos _ a
  rw [restored β per s,full_pair β per size] at w
  have e := mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right (reduced_mass β per size bp s small) p.pos) w)
    (show (0:ℝ) ≤ Nat.factorial 16 by positivity)
  have zp := Information.Z_pos G ct N β
  rw [pairing,div_pow,← mul_div_assoc,div_le_iff₀ (pow_pos zp _)]
  exact (k.trans e).trans_eq (by ring)

theorem power_lower {A : ℝ} (small : β * s.card ≤ 1) (b : β ≤ 1)
    (h : d ≤ 16) (p : Price B (selected B s) d C P) (ap : 0 ≤ A)
    (w : A * β^3 ≤ |pairing β B s P|) :
    A^2 * β^22 ≤ (Nat.factorial 16 : ℝ) * 3 * C * V β (clover N) 3 := by
  have k := pow_le_pow_left₀ (mul_nonneg ap (pow_nonneg bp 3)) w 2
  rw [sq_abs] at k
  refine le_trans ?_ (lag_three β per size bp small b h p)
  exact le_trans (le_of_eq (by ring)) (mul_le_mul_of_nonneg_left k (pow_nonneg bp _))

#print axioms lag_three
#print axioms power_lower
end Seam
end ObliqueWilson.Time.Staple.Radius
